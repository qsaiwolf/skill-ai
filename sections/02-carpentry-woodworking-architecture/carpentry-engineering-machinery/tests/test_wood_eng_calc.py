import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import wood_eng_calc as wec


class TestWoodEngCalc(unittest.TestCase):
    def test_beam_udl_white_oak(self):
        r = wec.calc_beam("white_oak", 25, 19, 900, 40, "udl")
        self.assertIn("deflection_mm", r)
        self.assertGreater(r["I_mm4"], 14000)

    def test_movement_flat_vs_quarter(self):
        flat = wec.calc_movement("white_oak", 600, 4.0, "flat")
        qtr = wec.calc_movement("white_oak", 600, 4.0, "quarter")
        self.assertGreater(flat["expected_movement_mm"], qtr["expected_movement_mm"])

    def test_board_feet(self):
        r = wec.calc_board_feet(1.0, 12.0, 12.0, qty=2, waste_pct=10.0)
        self.assertEqual(r["net_board_feet"], 2.0)
        self.assertEqual(r["gross_board_feet_with_waste"], 2.2)

    def test_cutlist_nesting(self):
        r = wec.nest_1d_cutlist(2400, [1000, 1000, 900, 900], kerf_mm=3.2)
        self.assertEqual(r["boards_required"], 2)

    def test_cnc_chipload(self):
        r = wec.calc_cnc(18000, 2, 4500, 6.35)
        self.assertEqual(r["chipload_mm_per_tooth"], 0.125)


if __name__ == "__main__":
    unittest.main()
