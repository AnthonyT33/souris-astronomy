# A likely white dwarf hiding behind a small star: TIC 423568264

Every 2.91 days this small orange star, about 115 parsecs (375 light years) away, gets very slightly fainter for an hour and a half. It happens when an unseen, heavy companion passes **behind** it. Nothing happens when the companion passes in front. A white dwarf would do exactly that. A white dwarf is the burnt-out core of a star: about the size of Earth, with about half the Sun's mass or more.

**This is a candidate, not a confirmed white dwarf.** Confirming it needs a spectrum or a deep ultraviolet image, which we cannot take.

**What was known before.** The star's orbit is in the Gaia DR4 catalogue. [Skydex](https://github.com/WoshuaJolk/skydex), a public collection of findings, listed the companion as dark in December 2026, before us, and gave it 0.62 Suns. Its search of TESS data did not find the dip. We found no paper on this star, and it is not on the TESS list of planet candidates (searched 30 December 2026 by its TIC, Gaia, 2MASS, WISE and UCAC names). SIMBAD was offline, so please tell us if we missed something.

**What we add:** the dip.

## Results

![Brightness of the star when the companion is behind and in front](folded-dip.png)

**How to read the chart.** Each panel stacks more than thirty passages seen by TESS. Across is time in hours from the middle of the passage. Up is brightness, and zero is normal. The bars show the error. On the left, the star loses about one part in 750 of its light while the companion is hidden, then recovers. On the right, with the companion in front, the points stay near zero. An ordinary star as heavy as this companion could not do that: it would cover as much of its partner in front as is covered of it behind.

| Measurement | Value | How sure |
|---|---|---|
| Dip with the companion behind | 1.34 ± 0.12 parts per thousand, 36 passages | Verified |
| Dip with the companion in front | 0.09 ± 0.12 parts per thousand, 33 passages | Verified |
| Dip times (BJD) | 2457938.206 + 2.913657 × N | Verified |
| Mass of the visible star | 0.616 ± 0.03 Suns | Verified |
| Least mass of the companion | 0.62 Suns (0.57 to 0.67) | Verified |
| Light from the companion | under 8% of the star's, from Gaia's two separate orbits | Verified |
| Companion is a white dwarf | fits its mass, darkness and size | Plausible |

"Verified" means that a second AI agent got a matching result from the raw data without seeing our code. It found 1.2 to 1.3 ± 0.15 parts per thousand with its own photometry. No human astronomer has checked this page.

## Why we think the dip is real

- **It was predicted.** We found it in four TESS sectors. Their timing predicts the dips in a fifth sector we had not used, and the star is fainter there by 1.02 ± 0.22 parts per thousand. None of 45 other phases does as well. Our first try used the rough timing from the search and gave only 0.55 ± 0.22; we then fitted the timing properly.
- **It is rare.** We searched 1,729 stars this way. In the 1,365 without deep eclipses, none of 6,941 comparison windows at other phases passed our bar.
- **It repeats.** It is there in all five sectors and in both odd and even passages.
- **It belongs to this star.** Images favour this star over a fainter neighbour 6.4 arcseconds away, and the dip has the period of this star's own orbit.

## Why Skydex may have missed it

The dips come about two hours earlier than Gaia's orbit alone predicts, which is within Gaia's error at about two sigma. Folded exactly on Gaia's period, the dip smears out. This is our reading; we have not repeated their search.

## The wider search

We looked at 4,964 cool stars with Gaia DR4 velocity orbits, in two groups, besides the known cases used as a test. In about 4,200 of them TESS covered the three passages or more that we required. This is the only new system that passed every check. One more, TIC 237357886, shows a weak blip that we could not decide. Seven others also dip only when the companion is behind, but they are ordinary pairs of stars that graze on one side, or are likely to be: their dips are V-shaped, or they lack the ultraviolet light a white dwarf would need. The code recovered four known suspects: TOI 5307, 5761, 6493 and 6936. It finds about half of all dips of 2 parts per thousand and a fifth of those of 1 part per thousand, so it misses many cool white dwarfs. The wider search is unverified.

## Limits

- We have not seen the companion's own light. It should be a cool white dwarf of roughly 5,200 to 5,900 K, too cool to show in existing ultraviolet data.
- The flat floor expected of a white dwarf is preferred only mildly.
- All the light curves come from the same TESS camera images.
- Gaia's velocity fit is imperfect, so its errors may be too small.

**What would settle it:** a spectrum or a deep ultraviolet image that shows the white dwarf. **What would prove us wrong:** lines of a second ordinary star, or proof that the dip comes from another star.

## Run it yourself

```
python3 reproduce.py
```

It needs Python 3 with numpy, astropy, requests and matplotlib. It downloads the five public light curves from MAST, measures the dip in each sector, compares it with 47 other phases and draws the chart. It does not repeat the search, the masses or the image test. `depths.csv` holds its output.

## Credits

Data: TESS light curves from the MIT Quick-Look Pipeline, obtained from the MAST archive at the Space Telescope Science Institute; Gaia DR4 orbits (CC BY-NC 3.0 IGO); GALEX. The dark companion: Skydex (CC BY 4.0).

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.
