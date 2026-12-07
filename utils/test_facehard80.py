import unittest
from unittest.mock import patch
import io
from facehard80 import FaceHard80

class TestFaceHard80(unittest.TestCase):
    def setUp(self):
        self.app = FaceHard80()

    def test_armor_info_gruson(self):
        self.app.TA = 20.0
        self.app.armor_info(1)  # Gruson
        self.assertEqual(self.app.ARMR, 0) # Wait, armor_info doesn't set self.ARMR, the run loop does.
        # Let's check the side effects on Q and UB
        self.assertAlmostEqual(self.app.Q, 0.617)
        self.assertEqual(self.app.CARTWL, 1)
        # TA=20.0 for Gruson -> face_calc sets UBCALC
        # face_calc: TA >= 33.07 -> 67; TA <= 15.75 -> 45
        # 45 + 22 * (20.0 - 15.75) / 17.32 = 45 + 22 * 4.25 / 17.32 = 45 + 5.398 = 50.398 -> 50
        self.assertEqual(self.app.UBCALC, 50)
        self.assertEqual(self.app.UB, 50)

    def test_armor_info_compound(self):
        self.app.armor_info(2)
        self.assertEqual(self.app.UB, 70)
        self.assertAlmostEqual(self.app.Q, 0.575)
        self.assertEqual(self.app.CMPND, 1)

    def test_armor_info_harvey_ni(self):
        self.app.TA = 10.0
        # qvelhthick for TA=10: -0.027917 * 10 + 1.2525 = 1.2525 - 0.27917 = 0.97333
        # qvelhthin for TA=10: (-0.035 * 10 + 1.28) * 0.97333 = (0.93) * 0.97333 = 0.90519
        # TA >= 8 -> qvelhmult = 0.97333
        # Q = 0.724 * 0.982 * (0.97333 ** (1/1.21)) = 0.710968 * 0.9778 = 0.6951
        self.app.armor_info(4)
        self.assertAlmostEqual(self.app.Q, 0.69518, places=4)
        
    def test_face_calc_terni(self):
        self.app.ARMR = 15
        self.app.TA = 8.0
        self.app.face_calc()
        # face = 3.1102 + (0.004682) * (8.0 - 6.2205) = 3.1102 + 0.004682 * 1.7795 = 3.1102 + 0.00833 = 3.11853
        # ubcalctmp = 100 * (1 - (3.11853 / 8.0)) = 100 * (1 - 0.3898) = 61.018 -> 61
        self.assertEqual(self.app.UBCALC, 61)

    def test_plug_calc_basic(self):
        self.app.TA = 10.0
        self.app.D = 10.0
        self.app.OB = 0.0
        self.app.OBRAD = 0.0
        self.app.EXRAD = 0.0
        self.app.SHAT = 0
        self.app.CART = 0
        self.app.plug_calc()
        # rndplugwt = 0.011 * 10 * (100 + 4.5*10*10 + 20.25*100) * 1.0
        # = 0.11 * (100 + 450 + 2025) = 0.11 * 2575 = 283.25
        self.assertAlmostEqual(self.app.NORMPLUGWT, 283.25)
        self.assertAlmostEqual(self.app.TOTPLUGWT, 283.25)

    @patch('builtins.input', side_effect=['12', '25', '3', '8', '15', '1700', '1615', '30', 'N'])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_run_loop(self, mock_stdout, mock_input):
        self.app.run()
        output = mock_stdout.getvalue()
        self.assertIn("FACE-HARDENED ARMOR PENETRATION PROGRAM", output)
        self.assertIn("Estimated Ballistic Limit (NBL)", output)

if __name__ == '__main__':
    unittest.main()
