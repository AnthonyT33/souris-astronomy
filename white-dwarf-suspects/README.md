# Three TESS candidates that may hide white dwarfs

TOI 6493.01, TOI 5761.01 and TOI 5307.01 are listed as possible planets. Our checks suggest that the dip in each is a small, hot, heavy body **going behind** its star, as a white dwarf would. A white dwarf is the burnt-out core of a star: about the size of Earth, with about half the Sun's mass or more.

**None of the three is confirmed.** That needs a spectrum, which we cannot take.

**We were not first.**
- Observers' public notes on [ExoFOP](https://exofop.ipac.caltech.edu/tess/) already call the dips of 6493 and 5761 "strongly chromatic" (their depth depends on colour). For 5307 they suggested an M dwarf with a white dwarf in 2022.
- [gaia-orbit-transits](https://github.com/munimtechnologies/gaia-orbit-transits) named 5761 and 6493 from Gaia DR4 orbits on 16 December 2026. That project is also AI-made.
- [arXiv:2310.12380](https://arxiv.org/abs/2310.12380) (2023) lists 5761 and 5307 as eclipsing binaries, and [arXiv:2607.23781](https://arxiv.org/abs/2607.23781) (2026) describes the dip of 6493 as strongly chromatic.

What we add is a measured dip shape, a depth in each colour, and the size and temperature these imply.

## Results

![Dip depth by colour for the three stars and two planets](dip-colours.png)

**How to read the chart.** Each panel is one star; the last shows two real planets. Colours run from green on the left to near infrared on the right. Higher means more light is lost. A planet blocks all colours about equally, so its points stay level. A hot body going out of sight takes away mostly green light, so the points fall steeply. The blue line is the best-fitting hot body.

| Star | Dip in green (g) | Dip in TESS (deep red) | Green / TESS | Radius (Suns) | Temperature | Least mass (Suns) |
|---|---|---|---|---|---|---|
| TOI 6493.01 | 1.72% | 0.36% | 4.8 | 0.009 to 0.017 | 5,400 to 7,300 K | 0.55 |
| TOI 5761.01 | 1.66% | 0.40% | 4.2 | at most 0.020 | above about 10,000 K | 0.59 |
| TOI 5307.01 | 1.72% | 0.35% | 4.9 | 0.0085 to 0.0165 | 6,200 to 9,000 K | 0.64 |

- **Colour (verified):** the dip is about four to five times deeper in green than in red and near-infrared light.
- **Shape (verified):** the dips have flat floors and steep sides. The edges take less than about a tenth of the dip, so the hidden body is much smaller than an ordinary star of its mass.
- **Orbit (verified):** Gaia's velocities put the companion behind the star at the time of the dip, and give the least masses above.
- **White dwarf (plausible):** a small, hot, heavy body is what a white dwarf would look like. None of these tests identifies one directly.

"Verified" means that a second AI agent got the same result from the raw data without seeing our code. No human astronomer has checked this page.

## Method

- **Depths:** we fitted a dip with the time and length seen by TESS to the public light curves on ExoFOP, with a trend in time and airmass. Each night and colour uses the aperture with the least scatter.
- **Size and temperature:** a glowing sphere at the star's Gaia distance, compared with the star's catalogue brightness in each colour.
- **Control:** confirmed planets went through the same code. TOI 435 and TOI 532 had data good enough to test it, and neither is deeper in green.
- The rules were written before we measured any depth, but we already knew that observers had reported a colour change.

## Limits

- TOI 5761 rests on one night in green.
- TOI 6493 has a poor velocity fit in Gaia DR4, and TOI 5307 has conflicting Gaia solutions near 12.7 days.
- Colour alone cannot rule out a background pair of stars. The Gaia velocities argue against it, most weakly for 6493.
- The masses depend on the listed masses of the visible stars.
- **Other tests were weak or gave no answer.** Ultraviolet light from 5307 fits the prediction, but much of it may come from the visible star. Survey photometry (ZTF) of 5761 gave a green dip of 1.37 ± 0.50%, below our bar for a confirmation.
- Our first temperatures were 1,000 to 4,000 K too high because of a code error. The second agent caught it before anything was published.

**What would settle it:** a spectrum or an ultraviolet detection of each companion. **What would prove us wrong:** a spectrum showing an ordinary star, a green dip that a second night does not repeat, or proof that the dip comes from a neighbouring star.

## Run it yourself

```
python3 reproduce.py
```

It needs only Python 3. It recomputes the three depth columns of the table and the chance that the depths are equal in all colours. It does not repeat the light-curve, size, shape or mass fits.

## Data

| File | Contents | Source |
|---|---|---|
| `data/depths.csv` | Our depth for each star, colour and night | Light curves uploaded to ExoFOP by TESS follow-up observers; TESS data from MAST |
| `data/planets.csv` | The same for four confirmed planets | As above |

The light curves themselves are not copied here. They are on each star's ExoFOP page: TIC 445522339 (6493), TIC 428703516 (5761) and TIC 369477998 (5307). The credit for them belongs to the observers.

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

This research has made use of the Exoplanet Follow-up Observation Program (ExoFOP) website, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program. It includes data collected by the TESS mission, obtained from the MAST archive at the Space Telescope Science Institute.
