"""SYNTHETIC two-window replay. Generated records stay under ignored data/."""
from experiments.stage4a_synthetic import write_synthetic_pair
from nir_devprofiles.__main__ import DATA_DIR


def write_windows(directory):
    # Ten returners in total. Vary dates independently within ties at C=2 and C=4.
    # Each tuple is (invented account, C, D, M). No account table is exported.
    first = [(i, 2 if i <= 3 or 6 <= i <= 7 else 4) for i in range(1, 11)]
    w1 = [(i, c, 1 if i <= 5 else c, 0) for i, c in first]
    w1.extend([(11, 3, 3, 0), (12, 6, 1, 1)])
    w2 = []
    for i, c in first:
        if i in (2, 7):
            c = 4
        # One returner changes date pattern without changing volume.
        w2.append((i, c, 1 if i <= 4 else c, int(i == 3)))
    w2.append((13, 1, 1, 0))
    write_synthetic_pair(directory, [w1, w2])


if __name__ == "__main__":
    write_windows(DATA_DIR / "stage4b-synthetic")
