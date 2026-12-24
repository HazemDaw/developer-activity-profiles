"""Translate the figure primitives to vector PDF and rasterize for print and review."""
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
import pypdfium2 as pdfium
import reportlab
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from .canvas import WIDTH

DPI = 320
SCALE = 0.648  # 1000 drawing units = 9 inches on the PDF page.


def fonts():
    folder = Path(reportlab.__file__).parent / "fonts"
    for name, file in (("normal", "Vera.ttf"), ("bold", "VeraBd.ttf")):
        pdfmetrics.registerFont(TTFont(name, str(folder / file)))


def draw_text(canvas, node, h, boxes):
    font = node.get("font-weight")
    text = node.text
    if any(ord(c) not in pdfmetrics.getFont(font).face.charToGlyph for c in text):
        raise ValueError(f"Missing font glyph in {text}")
    size = float(node.get("font-size"))
    width = pdfmetrics.stringWidth(text, font, size)
    x = float(node.get("x")) - {"start": 0, "middle": .5, "end": 1}[node.get("text-anchor")] * width
    y = float(node.get("y"))
    top, bottom = y - size * .77, y + size * .21
    if x < 5 or x + width > WIDTH - 5 or top < 5 or bottom > h - 5:
        raise ValueError(f"Text outside print margins: {text}")
    for left, right, t, b, label in boxes:
        if left < x + width and x < right and t < bottom and top < b:
            raise ValueError(f"Overlapping text: {label} / {text}")
    boxes.append((x, x + width, top, bottom, text))
    canvas.setFont(font, size)
    canvas.drawString(x, h-y, text)


def pdf_bytes(figure):
    fonts()
    stream = BytesIO()
    h = figure.height
    pdf = Canvas(stream, pagesize=(WIDTH*SCALE, h*SCALE), invariant=1, pageCompression=1)
    pdf.setAuthor("ITMO Research Project")
    pdf.setTitle(figure.svg.findtext("title"))
    pdf.scale(SCALE, SCALE)
    boxes = []
    for node in figure.svg.findall("g/*"):
        def n(attr):
            return float(node.get(attr))

        if node.tag == "line":
            pdf.setStrokeColor(HexColor(node.get("stroke")))
            pdf.setLineWidth(n("stroke-width"))
            pdf.line(n("x1"), h-n("y1"), n("x2"), h-n("y2"))
            continue
        pdf.setFillColor(HexColor(node.get("fill")))
        if node.tag == "text":
            draw_text(pdf, node, h, boxes)
        elif node.tag == "rect":
            pdf.rect(n("x"), h-n("y")-n("height"), n("width"), n("height"), stroke=0, fill=1)
        elif node.tag == "circle":
            pdf.circle(n("cx"), h-n("cy"), n("r"), stroke=0, fill=1)
        elif node.tag == "polygon":
            path = pdf.beginPath()
            for i, point in enumerate(node.get("points").split()):
                x, y = map(float, point.split(","))
                (path.lineTo if i else path.moveTo)(x, h-y)
            path.close()
            pdf.drawPath(path, stroke=0, fill=1)
        else:
            raise ValueError(node.tag)
    pdf.showPage()
    pdf.save()
    return stream.getvalue()


def raster(pdf):
    with pdfium.PdfDocument(pdf) as doc:
        page = doc[0]
        bitmap = page.render(scale=DPI/72)
        image = bitmap.to_pil().convert("RGB")
        bitmap.close()
        page.close()
    return image


def png(image):
    stream = BytesIO()
    image.save(stream, format="PNG", dpi=(DPI, DPI))
    return stream.getvalue()


def preview(images):
    # Pair by row, preserving aspect ratio and leaving a narrow neutral gutter.
    gap, width = 24, 1200
    pairs = [images[i:i+2] for i in range(0, len(images), 2)]
    height = sum(max(p.height for p in row) + gap for row in pairs) + gap
    sheet = Image.new("RGB", (2*width + 3*gap, height), "#d8e1e6")
    y = gap
    for row in pairs:
        h = max(im.height for im in row)
        for i, im in enumerate(row):
            panel = ImageOps.pad(im, (width, h), color="white", centering=(.5, 0))
            sheet.paste(panel, (gap + i*(width+gap), y))
        y += h + gap
    return png(sheet)
