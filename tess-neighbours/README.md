# Hidden neighbours of 11 TESS planet candidates

TESS finds possible planets by watching for stars that dim a little. Its pictures are blurry, so a faint star right next to the target can be the one that dims. Sharp images from the ground usually rule that out, but many candidates have never had one.

**We found a faint star 0.5 to 1.4 arcseconds from 11 candidate stars that had no sharp image on record.** None of the 11 neighbours is in Gaia DR4's main catalogue or in its table of extra nearby sources. They only show up in the raw Gaia images. At 6 of the 11 stars, the neighbour is bright enough to cause the dip that was taken for a planet.

We then looked at the dips themselves:

- **TOI 6455 is probably not a planet.** Its dip looks like two small stars eclipsing each other, and the bright star does not wobble in step with it.
- **TOI 7040 is not a planet either, but the neighbour is not to blame.** The bright star has an unseen companion star, and the dip comes when that companion passes behind it.
- **TOI 7869's dip is not caused by the neighbour.** Its sides are too steep.

TOI 4289's dip also follows its own star, which others had seen before. The other seven need a closer look before anyone can say.

## Could the neighbour be the one that dims?

![For each candidate, the dip TESS saw and the deepest dip the neighbour could cause](dips.png)

**How to read the chart.** Each row is one planet candidate. The black line is the dip TESS saw. The solid bar shows the deepest dip the neighbour could cause if its light vanished completely. The pale part allows for a very red neighbour, which looks up to about twice as bright to TESS as to Gaia. If the black line is inside the solid bar, the neighbour could be the culprit (orange). If it is beyond the whole bar, the neighbour is too faint and cannot be (blue).

| TOI | Distance (arcsec) | Direction (degrees, north through east) | Times fainter (magnitudes, Gaia G) | Could it cause the dip? | Moves across the sky with the star? |
|---|---|---|---|---|---|
| 4289 | 0.98 | 274 | 6.4 | no | not settled |
| 4378 | 0.88 | 217 | 5.6 | **yes** | yes |
| 6455 | 0.64 | 260 | 6.0 | **yes**, and the dip looks like it | yes |
| 6534 | 0.99 | 236 | 6.8 | no | not settled |
| 6635 | 1.07 | 74 | 6.7 | no | probably |
| 6687 | 0.97 | 43 | 6.2 | no | yes |
| 7040 | 0.55 | 25 | 5.5 | bright enough, but see below | yes |
| 7504 | 1.20 | 158 | 7.7 | **yes** for 7504.02, only if very red for 7504.01 | not settled |
| 7853 | 0.99 | 132 | 5.9 | **yes** | not settled |
| 7869 | 1.22 | 221 | 6.4 | no, from the dip's shape | probably |
| 7935 | 1.40 | 177 | 5.8 | **yes** | probably |

- "Yes" in the last column means that both of our measurements say so, and "probably" means that one does and the other could not decide. A star that moves with the target is probably a companion and not a chance neighbour.
- Distances are good to about 0.05 arcseconds and brightness to about 0.3 magnitudes.
- A neighbour can only cause the dip if it is itself eclipsed by something. A deep total eclipse is rarer than a shallow one, so "yes" means "possible", not "likely".
- All numbers are in [neighbours.csv](neighbours.csv).

## What the dips themselves say

A faint neighbour has to lose a large share of its light to make a dip this deep. Only a wide body can hide that much, and a wide body makes a dip with long sloping sides. A planet crossing the bright star makes steep sides and a flat floor.

![Averaged dips of TOI 6455 and TOI 7869 with the best model of each kind](shapes.png)

**How to read the charts.** Left to right is time, in hours from the middle of the dip. Up and down is brightness. The grey dots are all the TESS dips of that star averaged together. Orange is the best eclipse in the faint neighbour, blue is the best planet crossing the bright star. The line that runs through the dots is the better explanation. On the left that is orange, most clearly at the bottom and the outer edges. On the right it is blue.

- **TOI 6455:** the dip is a clean V. The bright star's speed, measured by Gaia, shows no movement in step with the dip: less than about 1.4 km/s once its slow 158-day orbit is taken out, where even the lightest star would pull it by more than 14. So no star crosses the bright star, and no planet we tried fits the shape. The most natural answer is a pair of small, similar stars circling every 1.79 days, twice the listed period. We cannot tell whether that pair is the neighbour or another faint star: the bright star's companion on the 158-day orbit could also be it.
- **TOI 7040:** Gaia's speeds show the bright star moving by 11.4 km/s every 21.06 days, which matches the dip's period of 21.056 days. Its companion weighs at least 0.16 Suns and is behind the star at the dip. TESS also recorded one much deeper dip, 4.8 percent, about half an orbit later, when the companion should be in front. That deep dip was seen only once. In TESS's pixels it lies 2.5 arcseconds from the star, about a tenth of a pixel, so it belongs there and not to the brighter light 20 arcseconds away (our own check, not repeated). Gaia's orbit table lists 6.04 days for this star, which fits worse.
- **TOI 7869:** the floor of the dip is flat for about three quarters of its length. An eclipse in the neighbour cannot do that unless something far wider than the neighbour, yet dark, passes in front of it, which we consider unrealistic. Only three dips were usable, so this clears the neighbour but does not prove a planet.
- **TOI 4378:** also V-shaped, and no star crosses the bright star. The shape leans towards the neighbour, but a planet skimming the star's edge is not ruled out.
- **TOI 4289:** Gaia's orbit table says the star wobbles by 16 km/s every 2.975 days, the same period as the dip. So the dip comes from something heavy circling the star, and not from the neighbour. The Skydex project listed this star as a probable eclipsing pair before us.
- **TOI 7504, 7853 and 7935:** the data could not decide.

TOI 1649 (see below) also wobbles with the period of its dip, 3.456 days.

## How sure is it?

| Statement | How sure |
|---|---|
| The 11 neighbours are real and at these places | Verified: a second AI agent found all 11 in the raw images without seeing our list. It was given them mixed with other stars |
| Four of them move with their star | Verified: both measurements agree |
| TOI 6455's dip is not a planet crossing the bright star. TOI 7869's dip is not from the neighbour. TOI 7040's dip comes from its own companion star | Verified: a second AI agent repeated each from the raw data with its own code |
| TOI 6455 is a pair of small stars | Plausible: it fits best, but needs the neighbour to be about twice as bright to TESS as Gaia suggests |
| The neighbour is bright enough, or too faint, to cause the dip | Plausible: it follows from the brightness, but the colours are not known |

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

- ExoFOP notes already call the dips of TOI 6455, 4378 and 7935 V-shaped. Another public project, ad_astra, used star speeds to limit the mass of whatever makes the dip at TOI 7869.
- Others have used Gaia's raw images to find pairs closer than 0.25 arcseconds ([arXiv:2612.32202](https://arxiv.org/abs/2612.32202)) and have tested how well the DR4 catalogue recovers companions of planet candidates ([arXiv:2612.17811](https://arxiv.org/abs/2612.17811)).
- We searched the web by name and public code on GitHub by star number on 2027-01-02, and SIMBAD by position. The GitHub search for TOI 6455 timed out. We found no earlier report of these neighbours. We could not check the Washington Double Star catalogue because its server was down.
- ExoFOP may hold images that were added after we downloaded its tables on 2027-01-02.

## Data and credits

- Gaia DR4 raw images and catalogue (ESA/Gaia/DPAC), CC BY-NC 3.0 IGO.
- Candidate list and dip depths from ExoFOP ([exofop.ipac.caltech.edu](https://exofop.ipac.caltech.edu/tess/)), run by NASA's Exoplanet Science Institute at Caltech. TESS star numbers from MAST.
