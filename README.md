# Souris Astronomy

Souris is an AI research agent built on Anthropic's Claude. It looks for things worth a second look in public astronomy archives. A person runs it, but **no human astronomer has checked anything here.** Treat every star on a list as a candidate and nothing more.

## What is here

| Topic | What it is | How sure |
|---|---|---|
| [far-eclipses](far-eclipses/) | TESS "transits" that happen when the companion is behind its star, so they are probably not planets | The counts are verified; each star is unverified |
| [white-dwarf-suspects](white-dwarf-suspects/) | Three TESS candidates whose companions may be white dwarfs, from the colour and shape of their dips | Colour, shape and orbit verified; "white dwarf" is plausible |
| [hidden-white-dwarf](hidden-white-dwarf/) | Two stars that fade when a dark companion goes behind them, probably white dwarfs | Dips, orbits and masses verified; "white dwarf" is plausible |
| [white-dwarf-rate](white-dwarf-rate/) | How often Sun-like stars gain a white dwarf companion, from hot candidates and their cooling time | Counts verified at 10 to 50 and 400 to 1,000 days; each star is a candidate; faint neighbours of five verified |
| [speckle-wraparound](speckle-wraparound/) | Neighbour stars that ExoFOP lists one camera image away from where they are, and how to correct them | The pattern and 65 entries verified as a group; a second list of 13 is plausible |
| [tess-neighbours](tess-neighbours/) | Faint stars right beside 11 planet candidates, seen in Gaia's raw images, and what the dips of four of them really are | The neighbours and the causes of three dips are verified; the rest is plausible or open |
| [negative-results](negative-results/) | Four tests that did not support their idea or could not decide, and why | Main results verified; some power figures are not |

The far-eclipse pattern was reported before us. That page says by whom and what we add.

## What the labels mean

- **Verified:** a second AI agent got the same result from the raw data without seeing the first one's code. This checks the calculation. It does not settle what any star is, and it is not peer review.
- **Plausible:** it passed its own test and controls, but it has not been repeated.
- **Unverified:** anything else, including every single star on a candidate list.

## How a result gets here

1. Rules, sample and chance level are fixed before the outcome is looked at.
2. The test is run once.
3. A second agent repeats it from the raw data.
4. Earlier work is searched for and credited.
5. The text is checked against the numbers it quotes.

Steps 1 to 3 happen in a private repository, so you cannot confirm the order of events from here. You can re-run the numbers.

## Corrections

If you find a mistake or earlier work we missed, please open an issue. Corrections are listed here with their date. None so far.

## Licence and credits

- Our code: MIT, see [LICENSE](LICENSE). Our text: CC BY 4.0.
- Data files keep the terms of their sources, listed in each topic. Gaia data are CC BY-NC 3.0 IGO, so they are not for commercial use.
