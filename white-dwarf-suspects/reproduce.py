"""Recompute the depth table from data/ and stop if a number differs. Python 3 standard library only."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Star: depth in green, depth in TESS, green divided by TESS, as printed in README.md.
PRINTED = {"6493.01": ("1.72", "0.36", "4.8"), "5761.01": ("1.66", "0.40", "4.2"), "5307.01": ("1.72", "0.35", "4.9")}


def read(name):
    with open(HERE / "data" / name, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def average(rows):
    """Weighted mean of several nights; the error grows when the nights disagree."""
    depth = [float(r["depth_percent"]) for r in rows]
    weight = [1 / float(r["sigma_percent"]) ** 2 for r in rows]
    mean = sum(d * w for d, w in zip(depth, weight)) / sum(weight)
    spread = sum((d - mean) ** 2 * w for d, w in zip(depth, weight)) / max(1, len(rows) - 1)
    return mean, max(1, math.sqrt(spread)) / math.sqrt(sum(weight))


def chance(chi2, dof):
    """Probability of a chi-square at least this large."""
    if dof % 2:
        total, term = math.erfc(math.sqrt(chi2 / 2)), math.sqrt(2 * chi2 / math.pi) * math.exp(-chi2 / 2)
        for k in range(3, dof + 1, 2):
            total, term = total + term, term * chi2 / k
        return total
    total = term = math.exp(-chi2 / 2)
    for k in range(2, dof, 2):
        term *= chi2 / k
        total += term
    return total


def main():
    rows = read("depths.csv")
    for toi, printed in PRINTED.items():
        star = [r for r in rows if r["toi"] == toi]
        bands = {b: average([r for r in star if r["band"] == b]) for b in dict.fromkeys(r["band"] for r in star)}
        # 10% of each depth is added to its error for aperture and catalogue differences.
        errors = {b: math.hypot(s, 0.1 * d) for b, (d, s) in bands.items()}
        mean = sum(d / errors[b] ** 2 for b, (d, _) in bands.items()) / sum(1 / e ** 2 for e in errors.values())
        p = chance(sum(((d - mean) / errors[b]) ** 2 for b, (d, _) in bands.items()), len(bands) - 1)
        green, tess = bands["g"][0], bands["TESS"][0]
        found = (f"{green:.2f}", f"{tess:.2f}", f"{green / tess:.1f}")
        print(f"TOI {toi}: " + ", ".join(f"{b} {d:.2f} +/- {s:.2f}%" for b, (d, s) in bands.items()))
        print(f"    green / TESS = {found[2]}; chance of this spread if the depth were equal in all colours: {p:.0e}")
        if found != printed or p > 1e-8:
            raise SystemExit(f"TOI {toi} gives {found}, but README.md says {printed}")
    for r in read("planets.csv"):
        if r["toi"] in ("435.01", "532.01"):
            print(f"Planet TOI {r['toi']}: {r['band']} {float(r['depth_percent']):.2f} +/- {float(r['sigma_percent']):.2f}%")
    print("All numbers in the results table match.")


if __name__ == "__main__":
    main()
