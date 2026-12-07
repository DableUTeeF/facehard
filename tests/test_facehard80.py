import unittest
import pandas as pd
import math
import os
from facehard.calculations import face_calc, armor_info, plug_calc, threshold_calc
from facehard.constants import M, MS

class TestFaceHardExcelGroundTruth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.excel_path = "FacehardExcel v0.7.xlsx"
        if not os.path.exists(cls.excel_path):
            raise FileNotFoundError(f"Excel ground truth file not found: {cls.excel_path}")
        cls.xl = pd.ExcelFile(cls.excel_path)

    def test_obmult_ground_truth(self):
        """Verify M and MS tables against OBMULT sheet"""
        df = self.xl.parse('OBMULT', header=None)
        # Row 1 is header, data starts from Row 2 (index 2)
        # M is in column 2, MS in column 5
        
        # Check M
        excel_m = []
        for i in range(2, 18):  # Rows 2 to 17
            val = df.iloc[i, 2]
            if pd.notna(val):
                excel_m.append(float(val))
        
        self.assertEqual(M, excel_m, "M table mismatch with Excel")

        # Check MS
        excel_ms = []
        for i in range(2, 20):  # Rows 2 to 19
            val = df.iloc[i, 5]
            if pd.notna(val):
                excel_ms.append(float(val))
        
        self.assertEqual(MS, excel_ms, "MS table mismatch with Excel")

    def test_face_calc_ground_truth(self):
        """Verify face_calc logic against FACECALC sheet examples"""
        # We'll test some edge cases and intermediate values
        # FACECALC logic:
        # Gruson (ARMR=1): TA<=15.75 -> 45, TA>=33.07 -> 67, else 45+22*(TA-15.75)/17.32
        self.assertEqual(face_calc(1, 10.0), 45)
        self.assertEqual(face_calc(1, 40.0), 67)
        # Row 6 in FACECALC scan shows Row  6: {4: 'UB (calc)', 6: '=IF(OR(ARMR=3,ARMR=4),INT(100*(1-(1.25/TA))),IF(ARMR=1,IF(TA<=15.75,45,IF(TA>=33.07,67,INT(45+22*(TA-15.75)/17.32))),65))'}
        expected_val = int(45 + 22 * (20.0 - 15.75) / 17.32)
        self.assertEqual(face_calc(1, 20.0), expected_val)

        # Harvey (ARMR=3): INT(100*(1-(1.25/TA)))
        self.assertEqual(face_calc(3, 10.0), int(100 * (1 - 1.25/10.0)))

    def test_armor_info_q_factors(self):
        """Verify Q factors against 'generic tables' or known constants"""
        # Gruson: 0.617
        self.assertEqual(armor_info(1, 10.0)['q'], 0.617)
        # Compound: 0.575
        self.assertEqual(armor_info(2, 10.0)['q'], 0.575)
        # KCNA1 (9): 0.9
        self.assertEqual(armor_info(9, 10.0)['q'], 0.9)
        # Terni (15): 0.98
        self.assertEqual(armor_info(15, 10.0)['q'], 0.98)

    def test_plug_calc_basic(self):
        """Verify plug_calc formula parity with PLUGCALC"""
        # Formula: 0.011 * ta * (ta^2 + 4.5 * d * ta + 20.25 * d^2) * plugmult
        ta = 10.0
        d = 12.0
        plugmult = 1.0
        expected_norm = 0.011 * ta * (ta**2 + 4.5 * d * ta + 20.25 * d**2) * plugmult
        
        norm, delta, tot = plug_calc(shat=0, cart=0, ta=ta, d=d, obrad=0, 
                                     vs=1000, vlmt=2000, vlshat=2500, vltru=2200, 
                                     tpcal=10, thin=12, truthin=8)
        self.assertAlmostEqual(norm, expected_norm, places=4)

if __name__ == "__main__":
    unittest.main()
