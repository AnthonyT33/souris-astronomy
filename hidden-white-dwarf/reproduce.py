"""Fold the public TESS light curves of TIC 423568264 on the dip times and measure the dip behind and in front.

Needs: python 3, numpy, astropy, requests, matplotlib. Downloads about 3 MB from MAST. Licence: MIT.
"""
import csv
import io

import matplotlib
import numpy as np
import requests
from astropy.io import fits

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

TIC = "0000000423568264"
PERIOD, BEHIND = 2.913657, 2457938.206  # days, BJD: second agent's fit to all five sectors
FRONT = BEHIND - 2.913748 / 2 - 0.047  # Gaia DR4: companion in front 1.504 days before it is behind
LENGTH = 1.55 / 24
STEP = 10 / 1440


def sector(s):
    name = f"qlp/s{s:04d}/{TIC[:4]}/{TIC[4:8]}/{TIC[8:12]}/{TIC[12:]}/hlsp_qlp_tess_ffi_s{s:04d}-{TIC}_tess_v01_llc.fits"
    for url in (f"https://stpubdata.s3.us-east-1.amazonaws.com/mast/hlsp/{name}", f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/{name}"):
        r = requests.get(url, timeout=120)
        if r.ok and r.content[:6] == b"SIMPLE":
            break
    else:
        raise SystemExit(f"sector {s} could not be downloaded")
    d = fits.open(io.BytesIO(r.content))[1].data
    ok = (d["QUALITY"] == 0) & np.isfinite(d["SAP_FLUX"]) & np.isfinite(d["TIME"])
    t, f = np.asarray(d["TIME"][ok], float) + 2457000, np.asarray(d["SAP_FLUX"][ok], float)
    _, start = np.unique(np.floor(t / STEP), return_index=True)
    size = np.diff([*start, len(t)])
    return np.add.reduceat(t, start) / size, np.add.reduceat(f, start) / size / np.median(f)


def events(t, f, centre, period=PERIOD):
    """Each passage: time from the middle, flux, scatter."""
    x = (t - centre + period / 2) % period - period / 2
    n = np.round((t - centre - x) / period)
    out = []
    for k in np.unique(n):
        near = (n == k) & (abs(x) < 2.5 * LENGTH)
        side = near & (abs(x) > 0.62 * LENGTH)
        if min((side & (x < 0)).sum(), (side & (x > 0)).sum()) < 5 or (near & ~side).sum() < 2:
            continue
        rest = f[side] - np.polyval(np.polyfit(x[side], f[side], 2), x[side])
        out.append((x[near], f[near], 1.4826 * np.median(abs(rest))))
    return out


def depth(ev):
    """Flat dip of fixed length on a quadratic trend for each passage; depth and error in parts per thousand."""
    a = b = 0
    for x, y, sd in ev:
        q, _ = np.linalg.qr(np.vander(x / LENGTH, 3))
        m = (abs(x) < LENGTH / 2).astype(float)
        y, m = y - q @ (q.T @ y), m - q @ (q.T @ m)
        a, b = a + m @ m / sd**2, b - m @ y / sd**2
    return 1000 * b / a, 1000 / a**0.5


def main():
    data = {s: sector(s) for s in (10, 37, 63, 90, 101)}
    rows, everything = [], {"behind": [], "in front": []}
    for s, (t, f) in data.items():
        for side, centre in (("behind", BEHIND), ("in front", FRONT)):
            ev = events(t, f, centre)
            everything[side] += ev
            rows.append((s, side, len(ev), *np.round(depth(ev), 2)))
    noise = []
    for phase in np.arange(0.04, 0.965, 0.02):
        d, e = depth([v for t, f in data.values() for v in events(t, f, BEHIND + phase * PERIOD)])
        noise.append(d / e)
    for side, ev in everything.items():
        rows.append(("all", side, len(ev), *np.round(depth(ev), 2)))
    for r in rows:
        print(*r)
    d, e = depth(everything["behind"])
    print(f"strength behind {d / e:.1f}; at {len(noise)} other phases: spread {np.std(noise):.2f}, highest {max(noise):.1f}")
    with open("depths.csv", "w", newline="") as h:
        csv.writer(h, lineterminator="\n").writerows([("sector", "companion", "passages", "depth_ppt", "error_ppt"), *rows])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
    for ax, (side, ev), title in zip(axes, everything.items(), ("Companion behind the star", "Companion in front of the star")):
        x = np.concatenate([v[0] for v in ev]) * 24
        y = np.concatenate([v[1] - np.polyval(np.polyfit(v[0][abs(v[0]) > 0.62 * LENGTH], v[1][abs(v[0]) > 0.62 * LENGTH], 2), v[0]) for v in ev]) * 1000
        w = np.concatenate([np.full(len(v[0]), 1 / v[2] ** 2) for v in ev]) / 1e6
        edge = np.arange(-3.75, 3.76, 0.3)
        i = np.digitize(x, edge)
        use = [j for j in range(1, len(edge)) if (i == j).sum() > 5]
        mid = [(edge[j - 1] + edge[j]) / 2 for j in use]
        ax.axhline(0, color="#c3c2b7", lw=1)
        ax.errorbar(mid, [np.average(y[i == j], weights=w[i == j]) for j in use], [w[i == j].sum() ** -0.5 for j in use], fmt="o", ms=6, color="#2a78d6", lw=1.5)
        ax.set_title(title, loc="left", fontsize=12)
        ax.set_xlabel("Hours from the predicted middle")
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(labelleft=True)
    axes[0].set_ylabel("Change in brightness (parts per thousand)")
    fig.tight_layout()
    fig.savefig("folded-dip.png", dpi=150)


if __name__ == "__main__":
    main()
