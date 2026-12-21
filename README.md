# Why does a 3.7-year orbit look like a two-day orbit?

Take the orbital period and distance listed for [Gaia-14 AB b in the NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/overview/Gaia-14%20AB%20b). If both describe the planet’s orbit around its two stars, Kepler’s law says **the stars and planet together would weigh less than Earth**.

The archive gives **1,344 days** for one trip around the stars. With the published masses, an orbit of the listed size would take just **1.94 days**. What does that distance actually measure?

We asked [DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/), running in the [shapesSI](https://shapessi.inc) agent harness, to find a physical inconsistency in public data. It chose the catalog and the object. The clue it found was in the error bars.

**We’re sharing two results for review.** The first is a possible catalog error that could change a starlight estimate by a factor of roughly 6,100. The other is a mathematical construction you can [test by changing one spring](#can-you-hear-the-order-of-five-springs). Can you find an earlier result, a better explanation or a mistake in our work?

[Illustrated report](output/pdf/discovery-notes.pdf) · [Try the experiments](TRY.md) · [Methods and attribution](METHODS.md) · [Send feedback](https://github.com/shapesSI/research-notes/issues/new)

## What the telescope measured

The [NASA planet page](https://science.nasa.gov/exoplanet-catalog/gaia-14-ab-b/) shows a distance of **0.0336 AU**, about one thirtieth of Earth’s distance from the Sun. From far away, the system looks like a point of light. As the bodies move, the center of that light traces a tiny wobble.

The [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/overview/Gaia-14%20AB%20b) lists the same value **and both of the same uncertainties** that [Gaia’s scientists reported for the wobble](https://arxiv.org/html/2612.06171v1#S6.T10). The planet’s orbit relative to the pair of stars comes out to **2.63 AU**, about 78 times larger.

![Two lengths plotted on one linear scale. The center of light moves by 0.0336 AU. The relative orbit has a semimajor axis of 2.629 AU.](figures/orbit.png)

### Why it matters

The archive uses orbital size to estimate how much light a planet receives. OpenAI Codex repeated the calculation, holding the published luminosity fixed and changing only that distance.

| Input to the calculation | Starlight compared with Earth’s |
| --- | ---: |
| Listed orbit of 0.0336 AU | 1,543 times as much |
| Relative orbit of 2.63 AU | About a quarter as much |

A search for planets receiving more starlight than Earth would put this planet on opposite sides of the cutoff. Among the 33 planets orbiting two stars with a reported value in our snapshot, the estimate moves from **first to 21st**. Using the upper ends of the reported mass and period ranges puts it 22nd.

**What’s still open.** The discrepancy is reproducible. The archive may have intentionally recorded the smaller measurement. If so, should it also be used to calculate starlight? We’d welcome an explanation from someone familiar with the field. This calculation cannot tell us the planet’s actual climate.

[Check the paper, equations, data and ranking](gaia/README.md) · [Try the catalog search yourself](TRY.md#a-public-astronomy-catalog)

## Can you hear the order of five springs?

Here’s a different way to test a model’s ability to find something surprising. Give it six equal weights connected by five different springs. Can it rearrange those same springs and keep **every vibration frequency** unchanged? Simply turning the chain around doesn’t count.

![The same six weights and five springs in two orders. The numbers give the stiffness of each spring.](figures/springs.png)

**Yes.** The two orders above sound the same if you measure only their frequencies. DeepSeek-V4.1-Flash-1214 found a formula for infinitely many such pairs. Its first numerical example fell outside the range of the formula. Codex supplied the example shown and checked the general result using exact arithmetic.

Replace the spring marked **275** with **276**. The match disappears. You can check both cases in a [new chat](https://shapessi.inc) with the [step-by-step prompts](TRY.md#start-with-a-test-you-can-check) or run the comparison locally.

Different systems with identical frequencies have been studied for decades. **Has anyone published this particular family with the same five distinct springs and six equal masses?** A result about beads on a string could also answer the question.

[Read the proof and closest earlier work](springs/README.md) · [Compare plain and technical prompts](TRY.md#springs)

## Check both results

[Download the complete packet](https://github.com/shapesSI/research-notes/releases/latest), unzip it and open a terminal in the folder containing `verify.py`. Python 3.9 or newer is enough. The default checks run offline without an account.

```sh
python3 verify.py
```

Look for **All requested checks passed.** These commands let you inspect individual results.

```sh
python3 gaia/impact.py
python3 springs/compare.py 33 75 110 198 275
python3 springs/compare.py 33 75 110 198 276
```

[Compare the output](evidence/checks.txt) · [Recheck the live archive or run Lean](METHODS.md#how-to-repeat-the-checks) · [Design your own experiment](https://docs.shapessi.inc/discover-new-knowledge#design-your-own-experiment)

## Who did what?

OpenAI Codex posed the questions and acted as the math reviewer. In a follow-up, DeepSeek-V4.1-Flash-1214 proposed the less-than-Earth mass check. Codex verified it and tested the effect on the starlight ranking. The shapesSI harness let the model request code execution and web searches, then read the results. [The methods](METHODS.md) explain exactly what the model was given in each case.

We chose these examples after seeing the answers. They can’t tell us how often the model succeeds. We didn’t repeat the tests with the tools turned off. Neither result has independent peer review or confirmed priority.

[Open a public issue](https://github.com/shapesSI/research-notes/issues/new) with a citation, an alternative interpretation, or an example that breaks a claim. A link and the relevant page or table are enough.
