# Neighbour stars listed in the wrong place on ExoFOP

ExoFOP is the public notebook where astronomers log follow-up of planet candidates. One of its tables lists neighbour stars seen close to each candidate's star, many of them from speckle imaging, a fast-camera method that gives very sharp pictures. We compared 2,108 speckle entries with the star positions in Gaia DR4.

**At least 65 entries, at 44 stars, put a real neighbour one full image width away from where it is.** The neighbour lies just outside the small camera image, and it shows up again at the opposite edge, like a figure leaving a video-game screen on the right and coming back on the left. The neighbours are real. Only their listed distance and direction are wrong, and both can be corrected.

## What we see

![Listed position against true position, in image widths](wrap.png)

**How to read the chart.** Each dot is one entry. Across is where Gaia says the neighbour is, measured along one direction from the star, in units of the camera image's width. Up is where ExoFOP lists it. Good entries sit on the solid line, and nearly all do (blue). The grey band is the area the camera image covers. Just outside the band the dots jump to the dashed lines, which are exactly one image width off (orange). If these were random mistakes, the orange dots would be scattered everywhere.

| Filter | Image width that fits (arcseconds) | Neighbours outside the image: wrong place / right place | Inside the image: wrong / right |
|---|---|---|---|
| 562 and 832 nm | 2.43 or 2.50 (562 nm); 2.54 or 2.67 (832 nm) | 54 / 2 | 0 / 647 |
| I band | 6.30 | 6 entries wrapped; 3 listed right | not counted apart |
| 832 nm, notes naming the NESSI camera | 4.67 | 2 entries wrapped | not counted apart |

- "Outside" and "inside" leave out neighbours within 0.05 arcseconds of the edge.
- The two right ones outside the image carry other filter labels than the rest. One looks like a different filter set, the other comes from a literature compilation.
- The two widths per filter probably mean two cameras. The table does not name the telescope, so that is our guess.
- Two camera widths match published ones: 400 pixels of 0.01575 arcseconds for SOAR (6.3) and 256 pixels of 0.0182 for NESSI (4.66).

## How sure is it?

| Statement | How sure |
|---|---|
| The pattern is real: neighbours beyond half the image width are listed one width off | Verified |
| The 65 entries in [wrapped-entries.csv](wrapped-entries.csv) belong to it | Verified as a group: two separately written programs agree on 59 of them, and the other 6 come from one program only. The cut that picked them was chosen after seeing the counts |
| The 13 entries in [opposite-side.csv](opposite-side.csv) are on the wrong side | Plausible: both programs find 11 of them, one finds the other 2 |
| The cause is image wrap-around in the processing | Plausible: the widths and the sharp edge fit, and the effect is known |

- "Verified" means that a second AI agent got a matching result from the raw tables without seeing our code. No human astronomer has checked this page.
- We noticed the pattern in stars with TESS planet candidates. Then we fixed the widths and tested it on other stars: 12 entries fitted, against 0 to 3 for false widths.
- The count depends on how strictly places must match: 45 to 71 entries, with 1 to 3 expected by chance.
- For 10 of the stars with wrapped entries, another ExoFOP entry already gives the right place.
- One example can be checked against a well-known double star. WASP-85 (TOI 5144) has its companion at 1.46 arcseconds, angle 99 degrees, in Gaia. Two entries from 2025 list it at 1.09 and 1.25 arcseconds, angles 260 and 262.

## How to correct an entry

1. Turn the listed separation and position angle into an east-west and a north-south offset.
2. Add or subtract one image width along one of the two directions.
3. Look for a star there, in Gaia or in an image with a wider view.

An entry can only be a wrap if the corrected place is more than half an image width from the star along that direction. In the list, the column `wrapped_axis` says which direction (EW or NS).

## A second, smaller list: neighbours on the opposite side

[opposite-side.csv](opposite-side.csv) has 13 entries, at 13 stars, where the distance fits Gaia but the direction is turned by half a circle. This is a known limit of speckle imaging: some methods cannot tell one side from the other. Many entries on ExoFOP say so in a note. These 13 have no such note, and their neighbour is clearly fainter than the star, so mixing up the two stars is not an explanation. For five of these stars, other ExoFOP entries give the right side.

## What was known before

- The makers of the SOAR speckle program described the effect in 2018: a companion can appear "in the wrong place due to aliasing" when the image is too small ([arXiv:1801.04772](https://arxiv.org/abs/1801.04772)). They use a wider image for wide pairs.
- The half-circle doubt is described in the SOAR TESS survey ([arXiv:1908.10871](https://arxiv.org/abs/1908.10871)).
- We found no list of affected ExoFOP entries, by web and GitHub search on 2027-01-02. If you know of one, please open an issue.

## Limits

- Neighbours that Gaia does not have cannot be judged. 525 entries have no Gaia match, and 34 of these could be wraps that we cannot settle.
- Another 18 entries fit a wrap and a turn by half a circle together. They are weaker and are not in the list.
- This says nothing about whether any planet candidate is real. Light from a neighbour enters the TESS image just the same at either place. The place matters when someone checks which star dims, or whether two pictures show the same neighbour.
- The ExoFOP table was downloaded on 2027-01-02. Entries may have been corrected since.

## Data and credits

- ExoFOP ([exofop.ipac.caltech.edu](https://exofop.ipac.caltech.edu/tess/)), run by NASA's Exoplanet Science Institute at Caltech. The entries are the work of the observers who shared them there.
- Gaia DR4 (ESA/Gaia/DPAC), CC BY-NC 3.0 IGO. Star numbers from the TESS Input Catalog at MAST.
- Each row has the ExoFOP tag number where there is one, so the original entry can be found.
