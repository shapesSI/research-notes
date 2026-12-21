# Gaia-14 AB b and the two-day orbit test

[NASA’s planet page](https://science.nasa.gov/exoplanet-catalog/gaia-14-ab-b/) gives this planet a **3.7-year orbit**. Treat the distance on the same page as the size of that orbit, use the published masses, and a full trip would take **1.94 days**. The period and the size describe different motions.

**Try the reverse calculation.** Assume instead that the listed size and period describe the same relative orbit. Kepler’s law then tells you the total mass of the system in solar masses.

$$
M \simeq \frac{0.0336^3}{(1344/365.25)^2} = 2.802 \times 10^{-6}.
$$

Using the ratio of [JPL’s Sun and Earth gravitational parameters](https://ssd.jpl.nasa.gov/astro_par.html), that is **0.933 Earth masses for two stars and a planet together**. The primary star alone is almost as massive as the Sun. This rules out one interpretation of the catalog numbers without assuming either star’s brightness.

## The clue in the error bars

Two NASA Exoplanet Archive tables list an orbital semimajor axis of 0.0336 astronomical units (AU). The number and both uncertainties exactly match the Gaia paper’s value for the motion of the system’s **center of light**. The separation orbit inferred from the published masses and period has a semimajor axis of about **2.63 AU**.

When a relatively faint companion goes around a much brighter pair of stars, the combined image wobbles a little. Its brightness-weighted position traces a smaller orbit than the companion’s separation from the pair. Both quantities are lengths and can appear in a table in the same units.

![The archive value is 0.0336 AU. The relative orbit estimate is 2.629 AU on the same linear scale.](../figures/orbit.png)

## Compare the records

| Source | Period in days | Semimajor axis in AU |
| --- | ---: | ---: |
| [Archive default planetary system row](https://exoplanetarchive.ipac.caltech.edu/overview/Gaia-14%20AB%20b) | 1,344 (+67, −42) | 0.0336 (+0.0034, −0.0024) |
| [Archive composite row](archive.csv) | 1,344 (+67, −42) | 0.0336 (+0.0034, −0.0024) |
| [Gaia Collaboration, Table 10](https://arxiv.org/html/2612.06171v1#S6.T10), outer photocenter | 1,344 (+67, −42) | 0.0336 (+0.0034, −0.0024) |

The [archive field definitions](https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html) describe `pl_orbsmax` as the orbit semimajor axis, with special cases for microlensing and direct imaging. [NASA Science](https://science.nasa.gov/exoplanet-catalog/gaia-14-ab-b/) also displayed 0.0336 AU as a distance from the star at the time of review. These displays can draw on the same underlying record.

## Independent physical check

From [§6.4 and Table 10](https://arxiv.org/html/2612.06171v1#S6.SS4), take masses $0.987$, $0.335$ and $0.0194$ in solar units. The first two form the inner pair. Treat the outer orbit in the relative coordinates of the Gaia fit, using days, Julian years, solar masses and AU. The normalized form of Kepler’s third law gives

$$
a_{\mathrm{rel}}\simeq\left[(0.987+0.335+0.0194)(1344/365.25)^2\right]^{1/3}=2.628606\ \mathrm{AU}.
$$

Multiply by the outer companion's fraction of the total mass to obtain the reflex motion of the inner pair, about 0.0380 AU. The fitted photocenter factor of 0.894 then gives about 0.0340 AU, consistent with the reported 0.0336 AU. [The Gaia fit definitions](https://arxiv.org/html/2612.06171v1#S5.SS4) explain the distinct quantities.

A second way to recover the wobble uses the outer companion’s fraction of the mass and its fraction of the light. Table 10 gives a flux ratio $f=0.0015$. The fraction of the total light is $f/(1+f)$. Multiply the relative orbit by the absolute difference between the two fractions.

$$
a_{\mathrm{phot}} \simeq 2.628606 \left|\frac{0.0194}{1.3414} - \frac{0.0015}{1.0015}\right| = 0.03408\ \mathrm{AU}.
$$

Both estimates are inside the published interval from 0.0312 to 0.0370 AU. They use quantities derived from the same fit, so this checks the interpretation without providing a second observation.

As a sensitivity test, use the low primary mass alone (0.920 solar masses) and the shorter period (1,302 days). Even that gives 2.27 AU, well above 0.0370 AU, the upper quoted endpoint of the smaller measurement.

The same law works in reverse. With $P$ in years, the mass $M$ in solar units and $a$ in AU, $P=\sqrt{a^3/M}$. Plugging in 0.0336 and 1.3414 gives 1.9423 days. That number is a **consistency test**. The observed period remains 1,344 days.

**Scope.** We combined marginal medians and did not refit the observations. The factor of 78.2 compares two physical quantities. It is not an uncertainty estimate or an instruction to overwrite the archive. The calculated value is a scale check. A definitive interpretation of the catalog field and its provenance requires confirmation from the archive team.

## What changes downstream?

The Archive marks the composite starlight field, `pl_insol`, as **calculated**. Its [documented formula](https://exoplanetarchive.ipac.caltech.edu/docs/pscp_calc.html) divides stellar luminosity in solar units by the square of the semimajor axis in AU. We kept the [published luminosity](composite.csv) fixed at $10^{0.24095}$ solar luminosities and changed only the orbital scale.

| Calculation | Orbit size (AU) | Starlight relative to Earth |
| --- | ---: | ---: |
| Archive’s stored value | 0.0336 | 1,542.6534 |
| Recalculated from the displayed inputs | 0.0336 | 1,542.6644 |
| Same formula using the relative orbit | 2.6286 | 0.2521 |

The displayed inputs reproduce the stored flux within 0.001%. Rounding at the displayed precision can account for the small residual. The change in orbital scale alone gives a factor of **6,120**. A filter for planets receiving more light than Earth would include this object under the first value and exclude it under the last.

We also checked the ranking against the [December 21, 2026 UTC snapshot](circumbinary.csv). Of 54 composite records flagged as circumbinary, 33 have a starlight value. We kept displayed zeros, omitted blanks and counted how many values exceed the target. The archive value ranks **first**. Replacing just that value puts it **21st**. Moving the three masses and period together to their quoted low or high endpoints gives ranks 21 and 22. These two scenarios illustrate sensitivity. They do not define a confidence interval.

**What this does not measure.** The planet follows an eccentric orbit around two stars. Actual illumination depends on both stars and changes over the orbit. The calculation above isolates the effect of one catalog field. It cannot establish a surface temperature or habitability.

**What would resolve this?** The strongest alternative is that the archive intentionally reports the measured photocenter orbit for this astrometric solution. If so, is that same scale meant to enter the planet’s starlight calculation? We welcome a field mapping, a source documenting the convention, or a calculation that explains the stored value another way.

## Reproduce the comparison

[The snapshot](archive.csv) contains just the fields used, retrieved December 20, 2026 UTC. Run `python3 gaia/check.py` offline, or `python3 gaia/check.py --live` to repeat two read-only [TAP](https://exoplanetarchive.ipac.caltech.edu/docs/TAP/usingTAP.html) queries. If the data change, retain the date of each result.

```sql
SELECT pl_name, pl_orbper, pl_orbpererr1, pl_orbpererr2,
       pl_orbsmax, pl_orbsmaxerr1, pl_orbsmaxerr2
FROM ps
WHERE pl_name = 'Gaia-14 AB b' AND default_flag = 1
```

For the composite row replace `ps` with `pscomppars` and remove the default-flag condition.

Run `python3 gaia/impact.py` for the inverse period, starlight and rank. Adding `--live` compares [both saved extracts](impact.py) with the current tables and stops on a change. The script prints the complete queries. The comparison sample comes from

```sql
SELECT pl_name, cb_flag, pl_insol
FROM pscomppars
WHERE cb_flag = 1
ORDER BY pl_name
```

[The first formal check](Row.lean) tests the arithmetic using the reported stellar mass. [The second](Orbit.lean) checks a conservative inequality and brackets the relative orbit. Lean verifies integer comparisons under specified inputs and unit conventions. It cannot determine what a catalog field was intended to mean.

DeepSeek-V4.1-Flash-1214 chose the object, flagged the mismatch and checked the first inequality. Asked to challenge the interpretation, it proposed the inverse mass test and reconstructed the wobble from the flux ratio. OpenAI Codex verified these calculations, compared the paper with both tables, added the second formal check and calculated the effect on starlight and rank. We welcome a source explaining the field choice.

**Acknowledgment.** This work used the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html), operated by the California Institute of Technology for NASA under the Exoplanet Exploration Program, and the [Gaia Collaboration’s analysis](https://arxiv.org/abs/2612.06171).

[Methods](../METHODS.md) · [Try it](../TRY.md) · [All results](../README.md)
