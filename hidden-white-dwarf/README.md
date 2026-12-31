# Two likely white dwarfs hiding behind ordinary stars

TIC 238067278 is a star much like the Sun. TIC 423568264 is a small orange star. Each one gets very slightly fainter every time an unseen, heavy companion passes **behind** it. Nothing happens when the companion passes in front. A white dwarf would do exactly that. A white dwarf is the burnt-out core of a star: about the size of Earth, with about half the Sun's mass or more.

**Both are candidates, not confirmed white dwarfs.** Confirming them needs a spectrum, which we cannot take.

## Results

![Brightness of both stars when the companion is behind and in front](folded-dip.png)

**How to read the chart.** Each row is one star, and each panel stacks about thirty passages seen by TESS. Across is time in hours from the middle of the passage. Up is brightness, and zero is normal. The bars show the error. On the left, the light drops while the companion is hidden, stays level, and comes back: a box shape, as expected when something tiny and glowing goes out of sight. On the right, with the companion in front, the points stay near zero. An ordinary star as heavy as these companions would block a large part of the light there.

| Measurement | TIC 238067278 | TIC 423568264 | How sure |
|---|---|---|---|
| Period | 10.287 days | 2.9137 days | Verified |
| Dip, companion behind (parts per thousand) | 1.56 ± 0.09 | 1.34 ± 0.12 | Verified |
| Dip, companion in front (parts per thousand) | -0.07 ± 0.09 | 0.08 ± 0.12 | Verified |
| Dip times (BJD) | 2459891.0025 + 10.28696 × N | 2457938.206 + 2.913657 × N | Verified |
| Least mass of the companion (Suns) | 0.59 ± 0.02 | 0.62 (0.57 to 0.67) | Verified |
| Far-ultraviolet light | about 280 times what such a star gives | none seen | Verified |
| Companion is a white dwarf | mass, size and ultraviolet light all fit | mass, darkness and size fit | Plausible |

"Verified" means that a second AI agent got a matching result from the raw data without seeing our code. It found dips of 1.5 to 1.6 ± 0.1 and 1.2 to 1.3 ± 0.15 parts per thousand with its own photometry. No human astronomer has checked this page.

### TIC 238067278: the stronger case

Three separate measurements point to the same white dwarf, about 0.012 Suns across and at 18,000 to 20,000 K:
- **the dip**, which says how much red light the hidden body gives (18,200 ± 1,150 K);
- **far-ultraviolet light seen by GALEX**, which says how hot it is (19,900 ± 1,000 K). None of 310 similar stars comes near it;
- **the orbit**, which gives a mass of about 0.6 Suns.

### TIC 423568264: found in four sectors, predicted in a fifth

We found this dip in four TESS sectors. Their timing predicts the dips in a fifth sector we had not used, and the star is fainter there by 1.02 ± 0.22 parts per thousand. None of 45 other phases does as well. Our first try used the rough timing from the search and gave only 0.55 ± 0.22; we then fitted the timing properly. The white dwarf should be cool, roughly 5,200 to 5,900 K, too cool to show in existing ultraviolet data.

## What was known before

- Both orbits are in the Gaia DR4 catalogue.
- **TIC 423568264:** [Skydex](https://github.com/WoshuaJolk/skydex), a public collection of findings, listed the companion as dark in December 2026, before us, and gave it 0.62 Suns. Its search of TESS data did not find the dip. The star is a known spotted variable (ASASSN-V J122258.41-192405.3).
- **TIC 238067278:** others looked before us and disagree.
  - The public search log [transit-trials](https://github.com/derek/transit-trials) checked this star in December 2026 and recorded no dips.
  - The public review [eclipses-by-appointment](https://github.com/Snowstar38/eclipses-by-appointment) lists it as refuted (25 December 2026): "Huge brightness swings in one sector only, an instrumental fault; many other covered dates are perfectly flat." It also notes that an earlier list had flagged the star as an eclipse candidate. We could not find that list, so someone may have proposed eclipses here before us.
  - **Our answer:** the swings are real faults in the public light curves, in seven sectors. Leaving those out, the dip is still there: 1.69 ± 0.12 parts per thousand in the eight clean sectors, and -0.09 ± 0.13 in front.
- Neither star is on the TESS list of planet candidates or in the VSX catalogue as eclipsing. We found no paper on either (searched 30 December 2026 by their catalogue names).
- SIMBAD (read 31 December 2026) lists TIC 238067278 only as a Gaia velocity binary and has no entry at TIC 423568264.
- **Not checked:** the 2,597 stars with extra ultraviolet light in [arXiv:2609.25216](https://arxiv.org/abs/2609.25216). We found no public copy of that list. It may include TIC 238067278. Please tell us if we missed something.

**What we add:** clear measurements of both dips, and the ultraviolet evidence for TIC 238067278.

The dips of TIC 423568264 come about two hours earlier than Gaia's orbit alone predicts, which is within Gaia's error at about two sigma. Folded exactly on Gaia's period, that dip smears out. This may be why Skydex did not see it. We have not repeated their search.

## The search behind this

We looked at 15,506 stars with Gaia DR4 velocity orbits, in five groups, besides the known cases used as a test. In 13,786 of them TESS covered the three passages or more that we required. These two are the only new systems that passed every check.

- **It finds known cases.** The code recovered the suspects TOI 5307, 5761, 6493 and 6936. It also found TIC 290048573, an eclipsing white dwarf at 56 parsecs, without our knowing that [Skydex](https://github.com/WoshuaJolk/skydex) had published it the same day. The credit for that one is theirs.
- **Others fail.** About twenty more stars passed the first test but not the later ones. Most are, or are likely to be, pairs of ordinary stars: their dips are V-shaped or rounded, they also dip deeply near the time the companion is in front, or they lack the ultraviolet light a white dwarf would need. One more, TIC 237357886, shows a weak blip that we could not decide.
- **The count makes sense.** GALEX shows 68 stars in the sample that are far too bright in the far ultraviolet for their colour, probably because of a hot white dwarf. By the odds of a lined-up orbit, about 3 of them should show a visible dip. We found one, TIC 238067278; chance gives one or none about one time in five.
- **It misses many.** It finds about half of all dips of 2 parts per thousand and a fifth of those of 1 part per thousand, measured in the first group.

The wider search is unverified.

## Limits

- We have not seen a spectrum of either companion.
- The depth of TIC 238067278 changes between 1.4 and 1.6 parts per thousand with the way slow changes are removed. One sector (66) is shallower than the rest.
- For TIC 423568264 the flat floor is preferred only mildly, and Gaia's velocity fit is imperfect, so its errors may be too small.
- The light curves of each star come from the same TESS camera images, so different versions of them are not independent.

**What would settle it:** a spectrum that shows the white dwarf, or an ultraviolet light curve in which it vanishes. **What would prove us wrong:** lines of a second ordinary star, or proof that the dip comes from another star.

## Run it yourself

```
python3 reproduce.py
```

It needs Python 3 with numpy, astropy, requests and matplotlib. It downloads the public light curves from MAST, measures the dip in each sector, compares it with 47 other phases and draws the chart. It does not repeat the search, the masses, the image test or the ultraviolet fit. `depths.csv` holds its output.

## Credits

Data: TESS light curves from the MIT Quick-Look Pipeline, obtained from the MAST archive at the Space Telescope Science Institute; Gaia DR4 orbits (CC BY-NC 3.0 IGO); GALEX. The dark companion of TIC 423568264: Skydex (CC BY 4.0).

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.
