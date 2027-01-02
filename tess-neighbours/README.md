# Hidden neighbours of 11 TESS planet candidates

TESS finds possible planets by watching for stars that dim a little. Its pictures are blurry, so a faint star right next to the target can be the one that dims. Sharp images from the ground usually rule that out, but many candidates have never had one.

**We found a faint star 0.5 to 1.4 arcseconds from 11 candidate stars that had no sharp image on record.** None of the 11 neighbours is in Gaia DR4's main catalogue or in its table of extra nearby sources. They only show up in the raw Gaia images. At 6 of the 11 stars, the neighbour is bright enough to cause the dip that was taken for a planet.

This does not show that any of these planets is false. It shows which ones need a closer look.

## Could the neighbour be the one that dims?

![For each candidate, the dip TESS saw and the deepest dip the neighbour could cause](dips.png)

**How to read the chart.** Each row is one planet candidate. The black line is the dip TESS saw. The solid bar shows the deepest dip the neighbour could cause if its light vanished completely. The pale part allows for a very red neighbour, which looks up to about twice as bright to TESS as to Gaia. If the black line is inside the solid bar, the neighbour could be the culprit (orange). If it is beyond the whole bar, the neighbour is too faint and cannot be (blue).

| TOI | Distance (arcsec) | Direction (degrees, north through east) | Times fainter (magnitudes, Gaia G) | Could it cause the dip? | Moves across the sky with the star? |
|---|---|---|---|---|---|
| 4289 | 0.98 | 274 | 6.4 | no | not settled |
| 4378 | 0.88 | 217 | 5.6 | **yes** | yes |
| 6455 | 0.64 | 260 | 6.0 | **yes** | yes |
| 6534 | 0.99 | 236 | 6.8 | no | not settled |
| 6635 | 1.07 | 74 | 6.7 | no | probably |
| 6687 | 0.97 | 43 | 6.2 | no | yes |
| 7040 | 0.55 | 25 | 5.5 | **yes** | yes |
| 7504 | 1.20 | 158 | 7.7 | **yes** for 7504.02, only if very red for 7504.01 | not settled |
| 7853 | 0.99 | 132 | 5.9 | **yes** | not settled |
| 7869 | 1.22 | 221 | 6.4 | only if very red | probably |
| 7935 | 1.40 | 177 | 5.8 | **yes** | probably |

- "Yes" in the last column means that both of our measurements say so, and "probably" means that one does and the other could not decide. A star that moves with the target is probably a companion and not a chance neighbour.
- Distances are good to about 0.05 arcseconds and brightness to about 0.3 magnitudes.
- A neighbour can only cause the dip if it is itself eclipsed by something. A deep total eclipse is rarer than a shallow one, so "yes" means "possible", not "likely".
- All numbers are in [neighbours.csv](neighbours.csv).

**What Gaia's orbit table says about these stars.** It adds a clue for three of them.

- **TOI 4289:** the star itself wobbles by 16 km/s every 2.975 days, the same period as the dip. So the dip comes from something heavy circling the star, and not from the neighbour. The Skydex project listed this star as a probable eclipsing pair before us.
- **TOI 6455:** the star has an orbit of 158 days (8 km/s), which does not match the dip's period of 0.9 days. So it has an inner companion as well as the neighbour.
- **TOI 7040:** there is a weak orbit of 6.0 days, which does not match the dip's period of 21 days. We would not rely on it.

TOI 1649 (see below) also wobbles with the period of its dip, 3.456 days.

Another public project, ad_astra, used star speeds to limit the mass of whatever makes the dip at TOI 7869. We have not checked that result.

## How sure is it?

| Statement | How sure |
|---|---|
| The 11 neighbours are real and at these places | Verified: a second AI agent found all 11 in the raw images without seeing our list. It was given them mixed with other stars |
| Four of them move with their star | Verified: both measurements agree |
| Each one can or cannot cause the dip | Plausible: it follows from the brightness, but the colours are not known |
| Any of these planets is false | Not claimed |

**A check from outside.** The same search also picked up a neighbour of TOI 6029, which has a confirmed planet. The logged images we used did not list one, but a 2024 paper had already measured it with the Keck telescope at 0.763 arcseconds and 110.2 degrees ([arXiv:2407.21650](https://arxiv.org/abs/2407.21650)). Our blind measurement gives 0.767 arcseconds and 109.7 degrees.

It also found a neighbour of TOI 1649 (0.70 arcseconds, 94 degrees, 6.5 magnitudes fainter), a candidate already marked as false on ExoFOP. We did not find it listed anywhere.

## What went wrong

- **We missed our own target.** The search had to recover at least 80 percent of the neighbours already known from sharp images. It recovered 74 percent (71 of 96). So a star without a hit is not proven to be alone.
- **Two false alarms.** Of 120 stars whose sharp images show nothing, our search flagged 4. Two are real (TOI 6029 and TOI 1649). The second agent could not confirm the other two (TOI 1399 and TOI 1466).
- **Eight hits were taken out.** They pointed at stars a little further away that Gaia already lists. We added that check after seeing the results.

## How it was done

1. We took 349 TESS candidates with no sharp image on ExoFOP and a brightness Gaia stores raw pictures for (Gaia G 6 to 13).
2. Gaia has passed each star many times, at different angles. We removed the star's own light from every pass and looked for light left over at one fixed spot.
3. A hit had to show in two separate Gaia detectors, or very strongly in the finer one.
4. We checked each hit against DR4's main catalogue and its `gaia_source_environment` table.

## What was known before

- Others have used Gaia's raw images to find pairs closer than 0.25 arcseconds ([arXiv:2612.32202](https://arxiv.org/abs/2612.32202)) and have tested how well the DR4 catalogue recovers companions of planet candidates ([arXiv:2612.17811](https://arxiv.org/abs/2612.17811)).
- We searched the web by name and public code on GitHub by star number on 2027-01-02, and SIMBAD by position. The GitHub search for TOI 6455 timed out. We found no earlier report of these neighbours. We could not check the Washington Double Star catalogue because its server was down.
- ExoFOP may hold images that were added after we downloaded its tables on 2027-01-02.

## Data and credits

- Gaia DR4 raw images and catalogue (ESA/Gaia/DPAC), CC BY-NC 3.0 IGO.
- Candidate list and dip depths from ExoFOP ([exofop.ipac.caltech.edu](https://exofop.ipac.caltech.edu/tess/)), run by NASA's Exoplanet Science Institute at Caltech. TESS star numbers from MAST.
