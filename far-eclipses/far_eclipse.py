"""Where a listed transit epoch falls on a Gaia DR4 orbit (spec 0108): orbit query, reply parser and verdict rules.

"Near" is the conjunction with the companion in front of the star, "far" the one with the companion behind it.
Offsets and windows are in units of the listed period.
"""
import csv
import io
import math
import re

T_REF = 2457936.875
P_RTOL = 0.01
W_FLOOR = 0.05
N_SIGMA = 3
W_MAX = 0.10
PERIOD_SIGMA = 5
ES_SIGMA = 2
ES_MIN = 0.05
ALPHA_H1 = 0.025
ALPHA_H2 = 0.025
ALPHA_GUARD = 0.05
R_ALT = 0.10
C_ALT = 0.80
POWER_MIN = 0.8
ANCHOR_NEAR = 0.80
ANCHOR_FAR = 0.05
ANCHOR_N = 50

ASTRO, ECLIPSING = "AstroSpectroSB1", "EclipsingSpectroSB1"
VECTOR_LENGTH = {"SB1": 15, "SB1ScanAngleK1": 28, "SB1ScanAngleK12": 45, ASTRO: 91}
# positions of (t_periastron, period, e, w) among each solution type's correlated parameters
POSITIONS = {kind: (13, 12, 11, 6) if kind == ASTRO else (5, 1, 3, 4) for kind in VECTOR_LENGTH}

TABLE = "gaiadr4.nss_two_body_orbit"
VALUES = ("period", "t_periastron", "eccentricity", "arg_periastron", "semi_amplitude_primary")
COLUMNS = ("source_id", "solution_type", *VALUES, *(f"{name}_error" for name in VALUES), "correlations")
NULLS = ("", "nan", "null")

WORDING = {
    "CONTROL_FAILED": "The method failed its own control (near: {a} of {n}; far: {b} of {n}). No test was made and no "
                      "star is listed.",
    "H1_SUPPORTED": "In stars not used to find the pattern, and leaving out those whose dips match the near eclipse, "
                    "the listed dips fall on the far eclipse of the Gaia DR4 orbit more often than random timing would "
                    "give: {k} of {n}, {e} expected ({p}). Of the 231 new stars, 180 are catalogued Kepler or TESS "
                    "false positives.",
    "H1_NOT_SUPPORTED": "No significant excess was found in new stars ({k} of {n}, {e} expected). A far-eclipse rate of "
                        "10% of all tested stars would probably have been seen.",
    "H1_INCONCLUSIVE": "Too few new stars could be tested to tell ({k} of {n}, {e} expected; power {x}).",
    "H2_SUPPORTED": "Among stars already known to match the far eclipse, {k} of {n} measurable orbits bring the two "
                    "bodies closer at that eclipse ({p}). The stars were chosen after the match was seen; only this "
                    "sign was tested.",
    "H2_SUSPECT": "The same sign is over-represented at the near eclipse too, so a bias in the orbits is not excluded.",
    "H2_NOT_SUPPORTED": "The orbit shapes show no significant preference for orbits that bring the two bodies closer at "
                        "the far eclipse ({k} of {n}).",
    "H2_INCONCLUSIVE": "Too few orbits have a measurable shape to tell ({k} of {n}; power {x}).",
}

SENTENCE = ("The listed dips of {name} coincide with the far eclipse of the orbit in Gaia DR4 (offset {d:+.3f} ± "
            "{s:.3f} of a period; a random epoch would do so with chance {chance:.3f}). Light curves were not "
            "examined. Unverified.")
CLAUSES = {
    "SHAPE_FITS": "On this orbit the two bodies are closer at the far eclipse, so the near eclipse could be missed.",
    "SHAPE_UNCLEAR": "The orbit is near-circular or its shape is not measured well enough, so geometry does not "
                     "explain why the listed dips are at the far eclipse; a hot compact companion, a grazing "
                     "eclipse, or a wrong period or epoch are possible.",
    "SHAPE_AGAINST": "By geometry alone, the near eclipse should be the easier one to see on this orbit; this is "
                     "unexplained.",
}
SIBLING_NOTE = "Another listed signal of this star has the same period."
PRIOR_NOTE = "This star is already listed as an eclipsing binary in arXiv 2310.12380."


class ReplyError(ValueError):
    """A reply broke the contract; the message names rows and columns and never quotes a cell."""


def build_query(ids):
    return f"SELECT {', '.join(COLUMNS)} FROM {TABLE} WHERE source_id IN ({', '.join(str(int(i)) for i in ids)})"


def _number(cell):
    if cell.strip().lower() in NULLS:
        return None
    value = float(cell)
    if not math.isfinite(value):
        raise ValueError("not finite")
    return value


def _vector(cell):
    text = cell.strip().strip("\"'").strip()
    if text.lower() in NULLS:
        return None
    parts = [part.strip("\"'") for part in re.split(r"[,\s]+", text.strip("()[]{}")) if part]
    return [math.nan if part.lower() in NULLS else _number(part) for part in parts] or None


def parse_reply(text, ids):
    """The rows of one CSV reply as dicts, null cells None; raise ReplyError on anything unexpected."""
    requested, parsed = set(ids), []
    try:
        lines = list(csv.reader(io.StringIO(text, newline=""), strict=True))
    except csv.Error:
        raise ReplyError("the reply is not readable CSV") from None
    if not lines or lines[0] != list(COLUMNS):
        raise ReplyError("the reply header is not the requested columns")
    for number, cells in enumerate(filter(None, lines[1:]), start=1):
        if len(cells) != len(COLUMNS):
            raise ReplyError(f"row {number} has {len(cells)} fields, not {len(COLUMNS)}")
        row = {}
        for column, cell in zip(COLUMNS, cells):
            try:
                row[column] = (int(cell) if column == "source_id" else cell if column == "solution_type"
                               else _vector(cell) if column == "correlations" else _number(cell))
            except ValueError:
                raise ReplyError(f"row {number}, column {column}: not a number") from None
        if row["source_id"] not in requested:
            raise ReplyError(f"row {number}, column source_id: not a requested id")
        length, vector = VECTOR_LENGTH.get(row["solution_type"]), row["correlations"]
        if length and vector is not None and len(vector) != length:
            raise ReplyError(f"row {number}, column correlations: wrong length for its solution type")
        parsed.append(row)
    return parsed


def _wrap_angle(angle):
    """Into (-pi, pi]."""
    return math.pi - (math.pi - angle) % (2 * math.pi)


def _wrap_cycle(cycles):
    """Into [-0.5, 0.5)."""
    return (cycles + 0.5) % 1.0 - 0.5


def _mean_anomaly(true, e):
    big = 2 * math.atan2(math.sqrt(1 - e) * math.sin(true / 2), math.sqrt(1 + e) * math.cos(true / 2))
    return _wrap_angle(big - e * math.sin(big))


def _choose(period, rows):
    """(status, None) when no row can be used, else (None, row)."""
    close = [r for r in rows if r["solution_type"] in (*VECTOR_LENGTH, ECLIPSING) and r["period"] is not None
             and abs(r["period"] - period) <= P_RTOL * period]
    usable = [r for r in close if r["solution_type"] != ECLIPSING]
    if not usable:
        return "ECLIPSING" if close else "NO_ORBIT", None
    return None, min(usable, key=lambda r: (r["solution_type"] == ASTRO, abs(r["period"] - period),
                                            r["solution_type"]))


def _rho(row, a, b):
    """The correlation of two of (t_periastron, period, e, w), by index; NaN or no vector counts as zero."""
    vector = row["correlations"]
    if a == b:
        return 1.0
    if vector is None:
        return 0.0
    i, j = sorted((POSITIONS[row["solution_type"]][a], POSITIONS[row["solution_type"]][b]))
    value = vector[j * (j - 1) // 2 + i]
    return 0.0 if math.isnan(value) else value


def _nan_vector(row):
    vector, positions = row["correlations"], POSITIONS[row["solution_type"]]
    return vector is None or any(math.isnan(vector[j * (j - 1) // 2 + i])
                                 for i in positions for j in positions if i < j)


def _elements(row):
    """(e, w, sigma_e, sigma_w) in radians, all zero for a circular fit; None if a needed cell is unusable."""
    circular = row["eccentricity_error"] is None
    needed = ("period_error", "t_periastron", "t_periastron_error",
              *(() if circular else ("eccentricity", "arg_periastron", "arg_periastron_error")))
    if any(row[name] is None for name in needed) or (not circular and row["eccentricity"] >= 1):
        return None
    if circular:
        return 0, 0.0, 0.0, 0.0
    return (row["eccentricity"], math.radians(row["arg_periastron"]), row["eccentricity_error"],
            math.radians(row["arg_periastron_error"]))


def _conjunction(row, elements, true):
    """(time, variance in d^2) of the conjunction at true anomaly `true`."""
    e, _, s_e, s_w = elements
    period, mean = row["period"], _mean_anomaly(true, e)
    time = T_REF + row["t_periastron"] + period * mean / (2 * math.pi)
    if row["eccentricity_error"] is None:
        return time, row["t_periastron_error"] ** 2
    h = min(1e-6, (1 - e) / 2)
    # a conjunction can sit at mean anomaly +-pi, so differences are wrapped
    by_e = _wrap_angle(_mean_anomaly(true, e + h) - _mean_anomaly(true, e - h)) / (2 * h)
    by_w = _wrap_angle(_mean_anomaly(true - h, e) - _mean_anomaly(true + h, e)) / (2 * h)
    per_radian = period / (2 * math.pi)
    gradient = (1.0, mean / (2 * math.pi), per_radian * by_e, per_radian * by_w)
    sigmas = (row["t_periastron_error"], row["period_error"], s_e, s_w)
    terms = [g * s for g, s in zip(gradient, sigmas)]
    return time, sum(terms[a] * terms[b] * _rho(row, a, b) for a in range(4) for b in range(4))


def assess(signal, rows):
    """The status of one listed signal against its star's DR4 rows and, when TESTED, where its epoch falls."""
    t0, e_t0, period, e_period = (signal[k] for k in ("t0_bjd", "sigma_t0_d", "period_d", "sigma_period_d"))
    if not all(value is not None and value > 0 for value in (t0, e_t0, period, e_period)):
        return {"status": "NO_ERRORS"}
    status, row = _choose(period, rows)
    if status:
        return {"status": status}
    elements = _elements(row)
    if elements is None:
        return {"status": "BAD_ORBIT"}
    e, w, s_e, s_w = elements
    circular = row["eccentricity_error"] is None
    sides = []
    for base in (math.pi / 2, 3 * math.pi / 2):
        time, variance = _conjunction(row, elements, base - w)
        cycles = round((time - t0) / period)
        sigma = math.sqrt(max(variance, 0.0) + e_t0**2 + (cycles * e_period) ** 2) / period
        sides.append((time, _wrap_cycle((t0 - time) / period), sigma, abs(cycles)))
    (t_near, d_near, s_near, n_near), (t_far, d_far, s_far, n_far) = sides
    difference = abs(row["period"] - period)
    wide = N_SIGMA * max(s_near, s_far)
    window = max(W_FLOOR, wide)
    status = ("PERIOD_CONFLICT" if difference > PERIOD_SIGMA * math.hypot(row["period_error"], e_period)
              and max(n_near, n_far) * difference / period > W_FLOOR
              else "WIDE" if wide > W_MAX
              else "OVERLAP" if abs(_wrap_cycle(d_near - d_far)) < 2 * window else "TESTED")
    result = {"status": status, "nan_vector": not circular and _nan_vector(row)}
    if status != "TESTED":
        return result
    d_e, d_w = math.sin(w) * s_e, e * math.cos(w) * s_w
    esinw = e * math.sin(w)
    e_esinw = math.sqrt(max(d_e**2 + d_w**2 + 2 * _rho(row, 2, 3) * d_e * d_w, 0.0))
    return {**result, "circular": circular, "t_near": t_near, "t_far": t_far, "d_near": d_near, "d_far": d_far,
            "e_d_near": s_near, "e_d_far": s_far, "window": window, "match_near": abs(d_near) <= window,
            "match_far": abs(d_far) <= window, "e": e, "e_e": row["eccentricity_error"], "esinw": esinw,
            "e_esinw": e_esinw, "resolved": not circular and abs(esinw) >= max(ES_SIGMA * e_esinw, ES_MIN),
            "k_kms": row["semi_amplitude_primary"], "e_k_kms": row["semi_amplitude_primary_error"]}


def tail(chances, k):
    """P(at least k successes) of independent coin flips with unequal chances."""
    dist = [1.0]
    for c in chances:
        dist = [a * (1 - c) + b * c for a, b in zip([*dist, 0.0], [0.0, *dist])]
    return sum(dist[max(k, 0):])


def _needed(chances, alpha):
    return next(k for k in range(len(chances) + 2) if tail(chances, k) <= alpha)


def far_chance(window):
    """Chance that a random epoch outside the near window falls in the far one."""
    return 2 * window / (1 - 2 * window)


def _worded(test, key, **numbers):
    return {"key": key, "wording": WORDING[f"{test}_{key}"].format(**numbers)}


def h1(windows, k, n_all):
    """The far-match test on the `len(windows)` stars, of `n_all` tested, that do not match near."""
    chances = [far_chance(w) for w in windows]
    n, expected, p = len(chances), sum(chances), tail(chances, k)
    needed = _needed(chances, ALPHA_H1)
    forced = min(1.0, R_ALT * n_all / n) if n else 0.0
    power = tail([forced + (1 - forced) * c for c in chances], needed)
    key = "SUPPORTED" if p <= ALPHA_H1 else "NOT_SUPPORTED" if power >= POWER_MIN else "INCONCLUSIVE"
    worded = _worded("H1", key, k=k, n=n, e=f"{expected:.1f}", p=f"p = {p:.3g}", x=f"{power:.2f}")
    return {**worded, "k": k, "n": n, "n_all": n_all, "chances": chances, "expected": expected, "p": p,
            "needed": needed, "power": power}


def sign_test(stars):
    """How many resolved orbits have e sin w < 0, and the one-sided p against an even split."""
    signs = [s["esinw"] < 0 for s in stars if s["resolved"]]
    return {"k": sum(signs), "n": len(signs), "p": tail([0.5] * len(signs), sum(signs))}


def sign_power(n):
    return tail([C_ALT] * n, _needed([0.5] * n, ALPHA_H2))


def h2(far, near):
    """The sign test on the far matches, guarded by the same count on the near matches."""
    tested, guard = sign_test(far), sign_test(near)
    power = sign_power(tested["n"])
    if tested["p"] <= ALPHA_H2:
        key = "SUSPECT" if guard["p"] <= ALPHA_GUARD else "SUPPORTED"
    else:
        key = "NOT_SUPPORTED" if power >= POWER_MIN else "INCONCLUSIVE"
    worded = _worded("H2", key, k=tested["k"], n=tested["n"], p=f"p = {tested['p']:.3g}", x=f"{power:.2f}")
    return {**worded, **tested, "power": power, "near": guard}


def control(called):
    """Whether the stars whose velocities already put the companion in front match near and not far."""
    n = len(called)
    near, far = (sum(bool(star[flag]) for star in called) for flag in ("match_near", "match_far"))
    passed = n >= ANCHOR_N and near / n >= ANCHOR_NEAR and far / n <= ANCHOR_FAR
    counts = {"passed": passed, "n": n, "near": near, "far": far}
    if not passed:
        counts.update(key="CONTROL_FAILED", wording=WORDING["CONTROL_FAILED"].format(a=near, b=far, n=n))
    return counts


def list_entry(name, star, *, sibling, prior):
    """(class, full text) of one far-matched candidate; `star` is its TESTED `assess` result."""
    kind = ("SHAPE_UNCLEAR" if not star["resolved"] else "SHAPE_FITS" if star["esinw"] < 0 else "SHAPE_AGAINST")
    text = [SENTENCE.format(name=name, d=star["d_far"], s=star["e_d_far"], chance=2 * star["window"]), CLAUSES[kind],
            *([SIBLING_NOTE] if sibling else []), *([PRIOR_NOTE] if prior else [])]
    return kind, " ".join(text)
