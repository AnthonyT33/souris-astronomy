"""Fold the public TESS light curves of two stars on the dip times and measure the dip behind and in front.

Needs: python 3, numpy, astropy, requests, matplotlib. Downloads about 15 MB from MAST. Licence: MIT.
"""
import csv
import io

import matplotlib
import numpy as np
import requests
from astropy.io import fits

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# Dip times are the second agent's fits; "front" is Gaia DR4's phase of the other conjunction.
STARS = {
    "238067278": {"period": 10.28696, "behind": 2459891.0025, "front": 0.504, "length": 3.0 / 24, "sectors": (6, 7, 8, 33, 34, 35, 61, 62, 66, 69, 87, 88, 89, 93, 96)},
    "423568264": {"period": 2.913657, "behind": 2457938.206, "front": 0.4839, "length": 1.55 / 24, "sectors": (10, 37, 63, 90, 101)},
}
STEP = 10 / 1440


def sector(tic, s):
    z = tic.zfill(16)
    name = f"qlp/s{s:04d}/{z[:4]}/{z[4:8]}/{z[8:12]}/{z[12:]}/hlsp_qlp_tess_ffi_s{s:04d}-{z}_tess_v01_llc.fits"
    for url in (f"https://stpubdata.s3.us-east-1.amazonaws.com/mast/hlsp/{name}", f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/{name}"):
        r = requests.get(url, timeout=120)
        if r.ok and r.content[:6] == b"SIMPLE":
            break
    else:
        raise SystemExit(f"sector {s} of TIC {tic} could not be downloaded")
    d = fits.open(io.BytesIO(r.content))[1].data
    ok = (d["QUALITY"] == 0) & np.isfinite(d["SAP_FLUX"]) & np.isfinite(d["TIME"])
    t, f = np.asarray(d["TIME"][ok], float) + 2457000, np.asarray(d["SAP_FLUX"][ok], float)
    _, start = np.unique(np.floor(t / STEP), return_index=True)
    size = np.diff([*start, len(t)])
    return np.add.reduceat(t, start) / size, np.add.reduceat(f, start) / size / np.median(f)


def events(t, f, centre, period, length):
    """Each passage: time from the middle, flux, scatter."""
    x = (t - centre + period / 2) % period - period / 2
    n = np.round((t - centre - x) / period)
    out = []
    for k in np.unique(n):
        near = (n == k) & (abs(x) < 2.5 * length)
        side = near & (abs(x) > 0.62 * length)
        if min((side & (x < 0)).sum(), (side & (x > 0)).sum()) < 5 or (near & ~side).sum() < 2:
            continue
        rest = f[side] - np.polyval(np.polyfit(x[side], f[side], 2), x[side])
        out.append((x[near], f[near], 1.4826 * np.median(abs(rest))))
    return out


def depth(ev, length):
    """Flat dip of fixed length on a quadratic trend for each passage; depth and error in parts per thousand."""
    a = b = 0
    for x, y, sd in ev:
        q, _ = np.linalg.qr(np.vander(x / length, 3))
        m = (abs(x) < length / 2).astype(float)
        y, m = y - q @ (q.T @ y), m - q @ (q.T @ m)
        a, b = a + m @ m / sd**2, b - m @ y / sd**2
    return 1000 * b / a, 1000 / a**0.5


def star(tic, info, axes):
    period, behind, length = info["period"], info["behind"], info["length"]
    data = {s: sector(tic, s) for s in info["sectors"]}
    sides = {"behind": behind, "in front": behind + info["front"] * period}
    rows, everything = [], {side: [] for side in sides}
    for s, (t, f) in data.items():
        for side, centre in sides.items():
            ev = events(t, f, centre, period, length)
            everything[side] += ev
            if ev:
                rows.append((tic, s, side, len(ev), *np.round(depth(ev, length), 2)))
    noise = []
    for phase in np.arange(0.04, 0.965, 0.02):
        d, e = depth([v for t, f in data.values() for v in events(t, f, behind + phase * period, period, length)], length)
        noise.append(d / e)
    for side, ev in everything.items():
        rows.append((tic, "all", side, len(ev), *np.round(depth(ev, length), 2)))
    d, e = depth(everything["behind"], length)
    print(f"TIC {tic}: behind {rows[-2][4]} +/- {rows[-2][5]}, in front {rows[-1][4]} +/- {rows[-1][5]} parts per thousand")
    print(f"  strength behind {d / e:.1f}; at {len(noise)} other phases: spread {np.std(noise):.2f}, highest {max(noise):.1f}")
    for ax, (side, ev) in zip(axes, everything.items()):
        x = np.concatenate([v[0] for v in ev]) * 24
        y = np.concatenate([v[1] - np.polyval(np.polyfit(v[0][abs(v[0]) > 0.62 * length], v[1][abs(v[0]) > 0.62 * length], 2), v[0]) for v in ev]) * 1000
        w = np.concatenate([np.full(len(v[0]), 1 / v[2] ** 2) for v in ev]) / 1e6
        edge = np.linspace(-2.4, 2.4, 26) * length * 24
        i = np.digitize(x, edge)
        use = [j for j in range(1, len(edge)) if (i == j).sum() > 5]
        ax.axhline(0, color="#c3c2b7", lw=1)
        ax.errorbar([(edge[j - 1] + edge[j]) / 2 for j in use], [np.average(y[i == j], weights=w[i == j]) for j in use], [w[i == j].sum() ** -0.5 for j in use], fmt="o", ms=6, color="#2a78d6", lw=1.5)
        ax.set_title(f"TIC {tic}: companion {side}", loc="left", fontsize=11)
        ax.set_xlabel("Hours from the predicted middle")
        ax.set_ylim(-2.6, 1.1)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Change in brightness\n(parts per thousand)")
    return rows


def main():
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    rows = [r for row, (tic, info) in zip(axes, STARS.items()) for r in star(tic, info, row)]
    with open("depths.csv", "w", newline="") as h:
        csv.writer(h, lineterminator="\n").writerows([("tic", "sector", "companion", "passages", "depth_ppt", "error_ppt"), *rows])
    fig.tight_layout()
    fig.savefig("folded-dip.png", dpi=150)


if __name__ == "__main__":
    main()
