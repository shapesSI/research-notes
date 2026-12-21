# Which orbit does 0.0336 AU describe?

**A catalog discrepancy for review.** For Gaia-14 AB b, two NASA Exoplanet Archive tables list an orbital semimajor axis of 0.0336 astronomical units (AU). The number and both uncertainties exactly match the Gaia paper’s value for the motion of the system’s **center of light**. The separation orbit inferred from the published masses and period has a semimajor axis of about **2.63 AU**.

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

As a sensitivity test, use the low primary mass alone (0.920 solar masses) and the shorter period (1,302 days). Even that gives 2.27 AU, well above 0.0370 AU, the upper quoted endpoint of the smaller measurement.

**Scope.** We combined marginal medians and did not refit the observations. The factor of 78.2 compares two physical quantities. It is not an uncertainty estimate or an instruction to overwrite the archive. The calculated value is a scale check. A definitive interpretation of the catalog field and its provenance requires confirmation from the archive team.

## Reproduce the comparison

[The snapshot](archive.csv) contains just the fields used, retrieved December 20, 2026 UTC. Run `python3 gaia/check.py` offline, or `python3 gaia/check.py --live` to repeat two read-only [TAP](https://exoplanetarchive.ipac.caltech.edu/docs/TAP/usingTAP.html) queries. If the data change, retain the date of each result.

```sql
SELECT pl_name, pl_orbper, pl_orbpererr1, pl_orbpererr2,
       pl_orbsmax, pl_orbsmaxerr1, pl_orbsmaxerr2
FROM ps
WHERE pl_name = 'Gaia-14 AB b' AND default_flag = 1
```

For the composite row replace `ps` with `pscomppars` and remove the default-flag condition. [The first formal check](Row.lean) tests the arithmetic using the reported stellar mass. [The second](Orbit.lean) checks a conservative inequality and brackets the relative orbit. Lean verifies integer comparisons under specified inputs and unit conventions. It cannot determine what a catalog field was intended to mean.

DeepSeek-V4.1-Flash-1214 chose the object, flagged the mismatch and checked the first inequality. OpenAI Codex checked the mapping against the paper and archive tables and added the second formal calculation. We welcome a source explaining the field choice.

**Acknowledgment.** This work used the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html), operated by the California Institute of Technology for NASA under the Exoplanet Exploration Program, and the [Gaia Collaboration’s analysis](https://arxiv.org/abs/2612.06171).

[Methods](../METHODS.md) · [Try it](../TRY.md) · [All results](../README.md)
