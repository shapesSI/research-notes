"""Check the units, cohort selection and live-comparison failure path offline."""
import unittest
from io import BytesIO
from unittest.mock import patch

import impact


class Impact(unittest.TestCase):
    def test_earth_units(self):
        self.assertEqual(impact.relative_au(365.25, 1), 1)
        self.assertEqual(impact.period_days(1, 1), 365.25)
        for days, mass in [(1344, 1.3414), (2, 0.5), (730.5, 2)]:
            self.assertAlmostEqual(impact.period_days(impact.relative_au(days, mass), mass), days)

            self.assertAlmostEqual(impact.required_mass_solar(impact.relative_au(days, mass), days), mass)

    def test_center_of_light(self):
        self.assertEqual(impact.photocenter_au(2, 0.25, 0), 0.5)
        self.assertEqual(impact.photocenter_au(2, 0.5, 1), 0)
        self.assertEqual(impact.photocenter_au(2, 0.25, 1), 0.5)

    def test_keep_zero_exclude_missing_and_count_ties(self):
        rows = [dict(pl_name=name, cb_flag="1", pl_insol=value)
                for name, value in [("a", "0.0000"), ("b", ""), ("c", "1")]]
        self.assertEqual(impact.fluxes(rows), {"a": 0, "c": 1})
        self.assertEqual(impact.descending_rank(3, [4, 3, 3, 2]), 2)

    def test_reject_duplicate_or_invalid_rows(self):
        row = dict(pl_name="a", cb_flag="1", pl_insol="1.0")
        for bad in [[row, row], [dict(row, cb_flag="0")], [dict(row, pl_insol="-1")],
                    [dict(row, pl_insol="nan")], [dict(row, pl_insol="inf")]]:
            with self.assertRaises(ValueError):
                impact.fluxes(bad)

    def test_changed_live_value_does_not_pass(self):
        raw = (impact.ROOT / "circumbinary.csv").read_bytes()
        changed = raw.replace(b"1542.6534", b"0.2521")
        with patch.object(impact, "urlopen", return_value=BytesIO(changed)):
            with self.assertRaisesRegex(ValueError, "differs"):
                impact.read_rows("circumbinary.csv", impact.COHORT, True)


if __name__ == "__main__":
    unittest.main()
