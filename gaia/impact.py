"""Test the effect of one orbit field on catalog flux and rank (Python 3.9+)."""
import argparse
import csv
from io import StringIO
from math import isclose, isfinite, sqrt
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
NAME = "Gaia-14 AB b"
SOURCE = ("select pl_name,cb_flag,pl_orbper,pl_orbpererr1,pl_orbpererr2,"
          "pl_orbsmax,pl_orbsmaxerr1,pl_orbsmaxerr2,st_mass,st_lum,pl_insol,"
          "pl_insol_reflink,pl_orbsmax_reflink,st_lum_reflink from pscomppars "
          "where pl_name='Gaia-14 AB b'")
COHORT = "select pl_name,cb_flag,pl_insol from pscomppars where cb_flag=1 order by pl_name"


def read_rows(filename, sql, live):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if live:
        print(sql)
        url = TAP + "?" + urlencode({"query": sql, "format": "csv"})
        with urlopen(url, timeout=35) as response:
            current = list(csv.DictReader(StringIO(response.read().decode("utf-8-sig"))))
        if current != rows:
            raise ValueError(f"Live export differs from {filename}. Inspect before reusing these results.")
    return rows


def fluxes(rows):
    """Use every reported value, including displayed zeros. Omit only empty fields."""
    values = {}
    seen = set()
    for row in rows:
        name = row["pl_name"]
        if row["cb_flag"] != "1" or not name or name in seen:
            raise ValueError("Expected distinct circumbinary records")
        seen.add(name)
        if row["pl_insol"].strip():
            value = float(row["pl_insol"])
            if value < 0 or not isfinite(value):
                raise ValueError(f"Invalid flux for {name}")
            values[name] = value
    return values


def relative_au(period_days, mass_solar):
    return (mass_solar * (period_days / 365.25) ** 2) ** (1 / 3)


def period_days(axis_au, mass_solar):
    return 365.25 * sqrt(axis_au ** 3 / mass_solar)


def required_mass_solar(axis_au, period_days):
    return axis_au ** 3 / (period_days / 365.25) ** 2


def photocenter_au(relative, mass_fraction, light_ratio):
    return relative * abs(mass_fraction - light_ratio / (1 + light_ratio))


def descending_rank(value, others):
    return 1 + sum(other > value for other in others)


def check(live=False):
    row, = read_rows("composite.csv", SOURCE, live)
    rows = read_rows("circumbinary.csv", COHORT, live)
    values = fluxes(rows)
    if (row["pl_name"] != NAME or row["cb_flag"] != "1" or
            "CALCULATED_VALUE" not in row["pl_insol_reflink"] or
            "GAIA_COLLABORATION" not in row["pl_orbsmax_reflink"]):
        raise ValueError("Unexpected target or provenance")
    axis = float(row["pl_orbsmax"])
    period = float(row["pl_orbper"])
    lum = 10 ** float(row["st_lum"])
    listed = float(row["pl_insol"])
    if (axis, period, float(row["st_mass"])) != (0.0336, 1344, 0.987):
        raise ValueError("Recheck the archive values against Gaia Table 10 and section 6.4")
    if values.pop(NAME) != listed or len(rows) != 54 or len(values) != 32:
        raise ValueError("The two extracts must agree on the target and sample size")

    # Gaia section 6.4 and Table 10. Use the sum of all three masses for the outer orbit.
    mass = 0.987 + 0.335 + 0.0194
    relative = relative_au(period, mass)
    implied = period_days(axis, mass)
    if not (1.94 < implied < 1.95 and 2.6286 < relative < 2.6287):
        raise ArithmeticError("Unexpected orbital scale")
    # JPL heliocentric GM converted to km^3/s^2, divided by geocentric GM.
    # https://ssd.jpl.nasa.gov/astro_par.html
    solar_in_earths = 1.32712440041279419e11 / 398600.435507
    required = required_mass_solar(axis, period) * solar_in_earths
    # Use the Gaia Table 10 outer flux ratio. This is a fitted quantity.
    photocenter = photocenter_au(relative, 0.0194 / mass, 0.0015)
    if not (0.932 < required < 0.934 and 0.03407 < photocenter < 0.03409
            and axis + float(row["pl_orbsmaxerr2"]) < photocenter < axis + float(row["pl_orbsmaxerr1"])):
        raise ArithmeticError("Check the mass and center of light")
    print(f"Required total mass at {axis} AU and {period:g} days: {required:.4f} Earth masses")
    print(f"Center of light from the mass and light fractions: {photocenter:.6f} AU")
    # The exported log10 luminosity has five decimal places. The stored flux is rounded too.
    recalculated = lum / axis ** 2
    alternative = lum / relative ** 2
    factor = (relative / axis) ** 2
    if not (isclose(listed, recalculated, rel_tol=2e-5)
            and isclose(recalculated / alternative, factor)
            and 6100 < factor < 6200):
        raise ArithmeticError("Flux or scaling check failed")
    before = descending_rank(listed, values.values())
    after = descending_rank(alternative, values.values())
    if (before, after) != (1, 21):
        raise ArithmeticError("Recheck the ranking")
    print(f"Period if {axis} AU were the relative orbit: {implied:.4f} days vs {period:g} listed")
    print(f"Flux in Earth units: stored {listed:.4f}, from displayed inputs {recalculated:.4f}")
    print(f"Holding luminosity fixed: {alternative:.6f} Earth units, {factor:.1f} times lower")
    print(f"Rank: {before} -> {after} among {len(values)+1} reported values in {len(rows)} records")
    # Move all quoted inputs to the same side. This is not a posterior interval.
    for days, total, expected in [(1302, 0.920 + 0.321 + 0.0171, 21), (1411, 1.058 + 0.350 + 0.0232, 22)]:
        a = relative_au(days, total)
        flux = lum / a ** 2
        rank = descending_rank(flux, values.values())
        if rank != expected:
            raise ArithmeticError("Unexpected sensitivity ranking")
        print(f"Sensitivity at {days} d, {total:.4f} solar masses: {a:.4f} AU, flux {flux:.4f}, rank {rank}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="compare both saved CSV files with NASA/IPAC")
    check(parser.parse_args().live)
