"""Small SVG vocabulary shared by the editable and printed figures."""
from xml.etree import ElementTree as ET

INK = "#162c40"
GRAY = "#40586a"
GRID = "#d3dfe5"
TEAL = "#006c65"
BLUE = "#0067a1"
RED = "#ad4300"
METHOD = {"A": BLUE, "B": TEAL, "C": RED}
WHITE = "#ffffff"
WIDTH = 1000


class Figure:
    def __init__(self, number, title, section, height):
        self.height = height
        self.number = number
        self.svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width=str(WIDTH),
                              height=str(height), viewBox=f"0 0 {WIDTH} {height}",
                              role="img", **{"aria-labelledby": "title"})
        ET.SubElement(self.svg, "title", id="title").text = title
        self.group("heading")
        self.rect(0, 0, WIDTH, height, WHITE)
        self.text(26, 29, f"FIGURE {number.upper()}", 15, TEAL, True)
        self.text(974, 29, section.upper(), 15, GRAY, True, "end")
        self.text(25, 68, title, 30, INK, True)
        self.line(26, 86, 974, 86, INK, 1.6)

    def group(self, name):
        self.layer = ET.SubElement(self.svg, "g", id=name)

    def add(self, kind, **attrs):
        def fmt(x):
            return str(round(x, 4)) if isinstance(x, float) else str(x)
        return ET.SubElement(self.layer, kind, {k.replace("_", "-"): fmt(v)
                                                for k, v in attrs.items()})

    def text(self, x, y, value, size=17, color=INK, bold=False, align="start"):
        node = self.add("text", x=x, y=y, fill=color, font_size=size, text_anchor=align,
                        font_weight="bold" if bold else "normal",
                        font_family="DejaVu Sans, Bitstream Vera Sans, Arial, sans-serif")
        node.text = str(value).replace("-", "−") if str(value).startswith("-0.") else str(value)

    def line(self, x1, y1, x2, y2, color=GRID, width=1.2):
        self.add("line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=color, stroke_width=width)

    def rect(self, x, y, w, h, color):
        self.add("rect", x=x, y=y, width=w, height=h, fill=color)

    def circle(self, x, y, r, color):
        self.add("circle", cx=x, cy=y, r=r, fill=color)

    def triangle(self, x, y, r, color, direction=-1):
        a = direction * r
        self.add("polygon", points=f"{x:.4f},{y+a:.4f} {x-r:.4f},{y-a:.4f} {x+r:.4f},{y-a:.4f}",
                 fill=color)

    def mark(self, x, y, method, radius=7, color=None):
        fill = color or METHOD[method]
        if method == "A":
            self.circle(x, y, radius, fill)
        elif method == "B":
            self.rect(x-radius, y-radius, 2*radius, 2*radius, fill)
        else:
            self.triangle(x, y-1, radius+1, fill)

    def note(self, *lines):
        self.group("notes")
        y = self.height - 22 - (len(lines)-1)*23
        self.line(26, y-25, 974, y-25)
        for i, line in enumerate(lines):
            self.text(26, y+i*23, line, 16, GRAY)

    def bytes(self):
        ET.indent(self.svg)
        return ET.tostring(self.svg, encoding="utf-8", xml_declaration=True) + b"\n"
