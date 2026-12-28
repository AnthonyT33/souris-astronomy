"""Recompute the far-eclipse result from the files in data/ and write candidates.csv. Python 3 standard library only."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

import far_eclipse as rules

HERE = Path(__file__).resolve().parent
EPHEMERIS = ("t0_bjd", "sigma_t0_d", "period_d", "sigma_period_d")
NOTES = {
    "948.01": "offset is 2.8 to 4.9 times its error",
    "1115.01": "offset is 2.8 to 4.9 times its error",
    "1149.01": "offset is 2.8 to 4.9 times its error",
    "2272.01": "offset is 2.8 to 4.9 times its error; may be stellar variability",
    "5269.01": "wide window; Gaia and TESS periods drift apart by 0.145 +/- 0.042 of a cycle, so not a clean match",
    "5307.01": "wide window",
    "5521.01": "ExoFOP notes a possible second dip near phase 0.7, close to the predicted near eclipse",
    "6598.01": "wide window",
    "7541.01": "wide window",
}


def read(name):
    with open(HERE / "data" / name, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def load():
    """Every listed signal with its verdict against the star's Gaia DR4 orbits."""
    signals = read("signals.csv")
    text = (HERE / "data" / "orbits.csv").read_text(encoding="utf-8")
    orbits = defaultdict(list)
    for row in rules.parse_reply(text, {int(s["source_id"]) for s in signals}):
        orbits[row["source_id"]].append(row)
    for s in signals:
        s["source_id"] = int(s["source_id"])
        s.update({key: float(s[key]) if s[key] else None for key in EPHEMERIS})
        s.update(rules.assess(s, orbits[s["source_id"]]))
    return signals


def check(name, got, expected):
    print(f"{'ok  ' if got == expected else 'FAIL'} {name}: {got}")
    if got != expected:
        raise SystemExit(f"{name}: expected {expected}")


def main():
    signals = load()
    tested = [s for s in signals if s["status"] == "TESTED"]
    new = [s for s in tested if s["set"] == "held_out"]
    old = [s for s in tested if s["set"] == "exploratory"]

    control = rules.control([s for s in old if s["control"] == "True"])
    check("control stars (tested, near, far)", (control["n"], control["near"], control["far"]), (83, 81, 0))

    off = [s for s in new if not s["match_near"]]
    matched = [s for s in off if s["match_far"]]
    h1 = rules.h1([s["window"] for s in off], len(matched), len(new))
    check("new stars (tested, not near, far)", (len(new), len(off), len(matched)), (137, 34, 32))
    check("far matches expected by chance", round(h1["expected"], 1), 4.4)
    check("already catalogued false positives", sum(s["disposition"] in ("FP", "FALSE POSITIVE") for s in matched), 26)
    print(f"     p = {h1['p']:.3g}")

    h2 = rules.h2([s for s in old if s["match_far"]], [s for s in old if s["match_near"]])
    check("orbit shape at far, then at near", (h2["k"], h2["n"], h2["near"]["k"], h2["near"]["n"]), (33, 36, 10, 34))

    other = {r["toi"]: r for r in read("gaia_orbit_transits_toi_astro_amp.csv")}
    table = Counter()
    for s in tested:
        if s["catalogue"] == "toi" and s["signal_id"] in other and (s["match_near"] or s["match_far"]):
            k = float(other[s["signal_id"]]["K_sig"])
            table["near" if s["match_near"] else "far", "near" if k >= 3 else "far" if k <= -3 else "unclear"] += 1
    check("comparison (this method, gaia-orbit-transits)", dict(sorted(table.items())),
          {("far", "far"): 32, ("near", "near"): 33, ("near", "unclear"): 1})

    prior = {int(r["source_id"]) for r in read("listed_in_2310_12380.csv")}
    prior_tois = {int(r["toi"]) for r in read("listed_in_2310_12380.csv")}
    live = [s for s in tested if s["catalogue"] == "toi" and s["disposition"] in ("PC", "APC") and s["match_far"]]
    check("live TESS candidates at the far conjunction", len(live), 37)
    with open(HERE / "candidates.csv", "w", newline="", encoding="utf-8") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(["toi", "gaia_dr3_source_id", "period_d", "offset_far", "offset_far_error", "offset_near",
                      "eccentricity", "eccentricity_error", "chance_match", "in_gaia_orbit_transits",
                      "in_arxiv_2310_12380", "level", "note"])
        for s in sorted(live, key=lambda s: float(s["signal_id"])):
            known = s["source_id"] in prior or int(float(s["signal_id"])) in prior_tois
            out.writerow([s["signal_id"], s["source_id"], f"{s['period_d']:.6f}", f"{s['d_far']:+.4f}",
                          f"{s['e_d_far']:.4f}", f"{s['d_near']:+.4f}", f"{s['e']:.3f}",
                          "" if s["e_e"] is None else f"{s['e_e']:.3f}", f"{2 * s['window']:.3f}",
                          "yes" if s["signal_id"] in other else "no", "yes" if known else "no", "unverified",
                          NOTES.get(s["signal_id"], "")])
    print("wrote candidates.csv")


if __name__ == "__main__":
    main()
