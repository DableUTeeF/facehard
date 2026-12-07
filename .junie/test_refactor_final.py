import unittest
from facehard.projectiles.props.projectiles import get_proj_data

class TestProjectileRefactor(unittest.TestCase):

    def test_fr_fpr8(self):
        #  French 38cm 1940 APC (FPR8)
        data = get_proj_data(4, 8)
        self.assertEqual(data['ald'], 0.00336)
        self.assertEqual(data['bld'], 1.418)
        self.assertEqual(data['cld'], 0.0091701)
        self.assertEqual(data['plim'], 1.0)
        self.assertEqual(data['nsdamagl'], 20.0)
        self.assertEqual(data['apcap'], 2)

    def test_us_upr20(self):
        #  US Late-war APC (UPR20)
        data = get_proj_data(1, 20)
        self.assertEqual(data['plim'], 1.0)
        self.assertEqual(data['critagl'], 30.0)
        self.assertEqual(data['nsdamagl'], 30.0)
        self.assertEqual(data['apcap'], 2)

    def test_jp_jpr9(self):
        #  Japanese Type 91 (JPR9)
        data = get_proj_data(6, 9)
        self.assertEqual(data['plim'], 0.945)
        self.assertEqual(data['nsdamagl'], 20.0)
        self.assertEqual(data['apcap'], 1)  #  JPR_9 inherits from DEFAULT_4 which has apcap=1
        self.assertEqual(data['cardonald'], 2)

    def test_ger_gpr15(self):
        #  German 38cm PSGR (GPR15)
        data = get_proj_data(3, 15)
        self.assertEqual(data['ald'], 0.00006891)  #  Corrected constant
        self.assertEqual(data['plim'], 0.988)      #  Corrected from GPR_15
        self.assertEqual(data['nsdamagl'], 25.0)   #  Corrected from _LATE_BASE

if __name__ == '__main__':
    unittest.main()
