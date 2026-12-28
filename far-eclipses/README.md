# TESS dips on the far side of the orbit

A planet candidate's dip should happen when the companion passes **in front of** its star. For some TESS candidates, the orbit measured by Gaia says the companion is **behind** the star at that moment. The dip is then more likely the companion being hidden, which means it gives off light of its own and is probably a star or a white dwarf.

**We were not first.** This was already known:
- [arXiv:1307.2003](https://arxiv.org/abs/1307.2003) (2013) described binaries that show only this kind of eclipse as false planets in transit surveys.
- [arXiv:2310.12380](https://arxiv.org/abs/2310.12380) (2023) noticed it when comparing Gaia orbits with TESS and K2 candidates.
- [gaia-orbit-transits](https://github.com/munimtechnologies/gaia-orbit-transits) reported it with Gaia DR4 on 16 December 2026, 11 days before our run. That project is also AI-made.

What we add is a test on new stars with rules fixed beforehand, a chance level, a comparison with gaia-orbit-transits, and a candidate list.

## Method

For each star we took the spectroscopic orbit published in Gaia DR4 whose period is within 1% of the listed one. From it we worked out when the companion is in front ("near") and behind ("far"), with errors, and asked which one the listed dip falls on. A match means within 0.05 of a period, or 3 times the error if that is larger. Stars whose window would be wider than 0.10 were left out. The rules are in [`far_eclipse.py`](far_eclipse.py).

## Results

| Test | Result | Chance level |
|---|---|---|
| Control: 83 stars whose Gaia velocities already put the companion in front | 81 match near, 0 match far | |
| 137 new Kepler and TESS stars, not used to find the pattern | 34 do not match near; 32 of those match far | 4.4 of the 34 |
| Orbit shape, for far matches in the exploratory stars | 33 of 36 orbits bring the two bodies closer at the far eclipse | 18 of 36 |
| Comparison with gaia-orbit-transits | Same answer for all 65 stars where both are clear (33 near, 32 far) | see limits |

Of the 32 new far matches, 26 were already catalogued as false positives.

## Candidates

[`candidates.csv`](candidates.csv) lists 37 live TESS candidates whose listed dip falls on the far conjunction. About 5 would be expected by chance. `offset_far` and `offset_near` are fractions of a period, and `chance_match` is the chance that a random time would match. Read the `note` column: TOI 5269.01 is not a clean match.

## Limits

- Each star is unverified. We did not test what any companion is.
- "Far" is a predicted time. We do not claim that the near eclipse is missing: a catalogue may simply list the deeper of two.
- The test rules out random timing only. The stars were chosen because the Gaia and listed periods agree, so these numbers are not a rate for all TESS candidates.
- The orbit-shape stars were picked after their far match was seen. Only the shape was new.
- The comparison is not independent evidence. Both projects use Gaia's velocities and the same TESS dip times, so a wrong period or a blended star would mislead both. Of the other 22 stars in their table, 16 have no usable orbit here and 6 are not in our sample.
- The `in_arxiv_2310_12380` column was not checked by a second agent.

**What would prove a candidate wrong:** a dip at the near time with the depth of the listed one, a corrected period or dip time, or proof that the dip comes from a neighbouring star.

## Run it yourself

```
python3 reproduce.py
```

It needs only Python 3 and takes a few seconds. It recomputes every number in the results table from `data/`, stops if one differs, and rewrites `candidates.csv`.

## Data

| File | Contents | Source and terms |
|---|---|---|
| `data/orbits.csv` | Spectroscopic orbits for our stars | Gaia DR4 table `nss_two_body_orbit`, [Gaia data licence](https://www.cosmos.esa.int/web/gaia-users/license), CC BY-NC 3.0 IGO |
| `data/signals.csv` | Listed dip times and periods, and the set each star was in | NASA Exoplanet Archive (Kepler) and the ExoFOP TOI table (TESS) |
| `data/gaia_orbit_transits_toi_astro_amp.csv` | Their results at commit b907350, unchanged | gaia-orbit-transits, CC BY 4.0 |
| `data/listed_in_2310_12380.csv` | Stars in that paper's tables | arXiv:2310.12380 |

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program. It has also made use of the Exoplanet Follow-up Observation Program (ExoFOP) website, operated by the same institute under the same programme.
