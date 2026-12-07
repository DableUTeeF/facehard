from enum import IntEnum
from .types import Projectile

class Armor:
    GRUSON = 1
    COMPOUND = 2
    HARVEY_MS = 3
    HARVEY_NI = 4
    KCAA1892 = 5
    KCAA1894 = 6
    KCAA1906 = 7
    KCAA1911 = 8
    KCNA1 = 9
    KCNA2 = 10
    AHKC = 11
    BRWWIKC = 12
    BR1922KC = 13
    CA = 14
    TERNI = 15
    VH = 16
    MNC = 17
    BTC = 18
    WWICLA = 19
    WWIICLA = 20
    WWIICLA2 = 21
    AVE1898 = 22
    AVE1911 = 23
    AVE1922 = 24
    AVE1930 = 25

    class Britain(IntEnum):
        COMPOUND = 2
        BRWWIKC = 12
        BR1922KC = 13
        CA = 14
        BTC = 18
        VH = 16
        TERNI = 15

    class Germany(IntEnum):
        GRUSON = 1
        KCAA1892 = 5
        KCAA1894 = 6
        KCAA1906 = 7
        KCAA1911 = 8
        KC_NA_1936 = 10  # KCNA2
        VH = 16
        CA = 14
        TERNI = 15

    class US(IntEnum):
        HARVEY_MS = 3
        HARVEY_NI = 4
        CA = 14
        WWICLA = 19
        WWIICLA = 20
        WWIICLA2 = 21
        VH = 16
        TERNI = 15

    class Japan(IntEnum):
        VH = 16
        CA = 14
        TERNI = 15

    class Italy(IntEnum):
        TERNI = 15
        CA = 14
        VH = 16

    class France(IntEnum):
        CA = 14
        VH = 16
        TERNI = 15

    class AustroHungary(IntEnum):
        AHKC = 11


class Nation(IntEnum):
    US = 1
    BRITAIN = 2
    GERMANY = 3
    FRANCE = 4
    ITALY = 5
    JAPAN = 6
    AUSTRO_HUNGARY = 7
    RUSSIA = 8


class Projectiles:
    class Temporary:
        class GR:
            _15_IN_47_GERMAN = Projectile(15, name='15"/47 gun', introduction_year=1, nation=Nation.GERMANY)
            _11_1_IN_54_GERMAN = Projectile(14, name='11.1"/54 gun', introduction_year=1, nation=Nation.GERMANY)
            _11_1_IN_52_GERMAN = Projectile(12, name='11.1"/52 gun', introduction_year=1, nation=Nation.GERMANY)
            _16_IN_52_GERMAN = Projectile(16, name='16"/52 gun', introduction_year=1, nation=Nation.GERMANY)
            _5_9_IN_55_GERMAN = Projectile(11, name='5.9"/55 gun', introduction_year=1, nation=Nation.GERMANY)
            _5_9_IN_60_GERMAN = Projectile(11, name='5.9"/60 gun', introduction_year=1, nation=Nation.GERMANY)
            _8_IN_60_GERMAN = Projectile(13, name='8"/60 gun', introduction_year=1, nation=Nation.GERMANY)

        class FR:
            _12_IN_45_FRENCH = Projectile(1, name='12"/45 gun', introduction_year=1, nation=Nation.FRANCE)
            _13_IN_50_FRENCH = Projectile(7, name='13"/50 gun', introduction_year=1, nation=Nation.FRANCE)
            _13_4_IN_50_FRENCH = Projectile(4, name='13.4"/50 gun', introduction_year=1, nation=Nation.FRANCE)
            _15_IN_45_FRENCH = Projectile(8, name='15"/45 gun, French shell', introduction_year=1, nation=Nation.FRANCE)
            _15_IN_45_FRENCH_DUNKERQUE = Projectile(8, name='15"/45 gun, French shell, Dunkerque powder bags', introduction_year=1, nation=Nation.FRANCE)
            _15_IN_45_US_FOR_RICHELIEU = Projectile(9, name='15"/45 gun, US shell and powder (1943)', introduction_year=1, nation=Nation.FRANCE)

        class BR:
            _14_IN_45_BRITISH = Projectile(7, name='14"/45 gun, Mk 1B', introduction_year=1, nation=Nation.BRITAIN)
            _15_IN_42_BRITISH_MK13A = Projectile(7, name='15"/42 gun, Mk 13A', introduction_year=1, nation=Nation.BRITAIN)
            _15_IN_42_BRITISH_CARDONALD = Projectile(17, name='15"/42 gun, Mk 17B Cardonald', introduction_year=1, nation=Nation.BRITAIN)
            _15_IN_42_BRITISH_NON_CARDONALD = Projectile(16, name='15"/42 gun, Mk 17B Non-Cardonald', introduction_year=1, nation=Nation.BRITAIN)
            _15_IN_42_BRITISH_GREENBOY = Projectile(13, name='15"/42 gun, Mk 3A Greenboy', introduction_year=1, nation=Nation.BRITAIN)
            _15_IN_42_BRITISH_BLUEBAND = Projectile(10, name='15"/42 gun, Mk 5A Blue Band', introduction_year=1, nation=Nation.BRITAIN)
            _16_IN_45_BRITISH_MK1B = Projectile(7, name='16"/45 gun, Mk 1B', introduction_year=1, nation=Nation.BRITAIN)
            _16_IN_45_BRITISH_MK2B = Projectile(9, name='16/45 gun, Mk 2B', introduction_year=1, nation=Nation.BRITAIN)
            _4_5_IN_45_BRITISH_SAP = Projectile(11, name='4.5"/45 gun, SAP', introduction_year=1, nation=Nation.BRITAIN)
            _4_7_IN_45_BRITISH_SAP = Projectile(11, name='4.7"/45 gun, SAP', introduction_year=1, nation=Nation.BRITAIN)
            _5_25_IN_50_BRITISH_SAP = Projectile(11, name='5.25"/50 gun, SAP', introduction_year=1, nation=Nation.BRITAIN)
            _5_5_IN_50_BRITISH_CPC = Projectile(4, name='5.5"/50 gun, CPC', introduction_year=1, nation=Nation.BRITAIN)
            _6_IN_50_BRITISH_CPBC = Projectile(3, name='6"/50 gun, CPBC', introduction_year=1, nation=Nation.BRITAIN)
            _8_IN_50_BRITISH_SAPC = Projectile(12, name='8"/50 gun, Mk 1B SAPC', introduction_year=1, nation=Nation.BRITAIN)
            _9_2_IN_47_BRITISH = Projectile(14, name='9.2"/47 gun, Mk 12B (1935-50)', introduction_year=1, nation=Nation.BRITAIN)

        class IT:
            _12_6_IN_44_ITALIAN = Projectile(12, name='12.6"/44 gun', introduction_year=1, nation=Nation.ITALY)
            _15_IN_50_ITALIAN = Projectile(12, name='15"/50 gun', introduction_year=1, nation=Nation.ITALY)

        class JP:
            _14_IN_45_JAPANESE = Projectile(8, name='14"/45 gun, Type 91 AP (1931-45)', introduction_year=1, nation=Nation.JAPAN)
            _16_1_IN_45_JAPANESE = Projectile(9, name='16.1"/45 gun, Type 91 AP (1931-45)', introduction_year=1, nation=Nation.JAPAN)
            _18_1_IN_45_JAPANESE = Projectile(9, name='18.1"/45 gun, Type 91 AP (1937-45)', introduction_year=1, nation=Nation.JAPAN)
            _4_7_IN_45_JAPANESE_COMMON = Projectile(10, name='4.7"/45 gun, Mark 1 common (1920-45)', introduction_year=1, nation=Nation.JAPAN)
            _5_5_IN_50_JAPANESE_COMMON = Projectile(10, name='5.5"/50 gun, Mark 1 mod 1 common (1915-45)', introduction_year=1, nation=Nation.JAPAN)
            _6_IN_50_JAPANESE_COMMON = Projectile(10, name='6"/50 firing the 04 common (1905-45)', introduction_year=1, nation=Nation.JAPAN)
            _6_1_IN_60_JAPANESE = Projectile(9, name='6.1"/60 gun, Type 91 AP (1931-45)', introduction_year=1, nation=Nation.JAPAN)
            _8_IN_50_JAPANESE = Projectile(8, name='8"/50 gun, Type 91 AP (1936-45)', introduction_year=1, nation=Nation.JAPAN)

        class US:
            _12_IN_50_US_MIDVALE = Projectile(9, name='12"/50 gun, Mk 15 Mod 6 (Midvale Unbreakable, 1916-45)', introduction_year=1916, nation=Nation.US)
            _12_IN_50_US_MK18 = Projectile(20, name='12"/50 gun, Mk 18-1 (1944-47, Alaska class)', introduction_year=1944, nation=Nation.US)
            _14_IN_45_US_MK16_EARLY = Projectile(19, name='14"/45 gun, Mk 16 1-6 (1937-44)', introduction_year=1937, nation=Nation.US)
            _14_IN_45_US_MK16_LATE = Projectile(20, name='14"/45 gun, Mk 16 7-11 (1944-46)', introduction_year=1944, nation=Nation.US)
            _14_IN_45_US_MK20 = Projectile(19, name='14"/45 gun, Mk 20-1 (1943-45, New York class)', introduction_year=1943, nation=Nation.US)
            _14_IN_50_US_MK16_EARLY = Projectile(19, name='14"/50 gun, Mk 16 1-6 (1937-44)', introduction_year=1937, nation=Nation.US)
            _14_IN_50_US_MK16_LATE = Projectile(20, name='14"/50 gun, Mk 16 7-11 (1944-46)', introduction_year=1944, nation=Nation.US)
            _16_IN_45_US_MK5_EARLY = Projectile(19, name='16"/45 gun, Mk 5 1-4 (1939-44)', introduction_year=1939, nation=Nation.US)
            _16_IN_45_US_MK5_LATE = Projectile(20, name='16"/45 gun, Mk 5 5-5 (1945-46)', introduction_year=1945, nation=Nation.US)
            _16_IN_45_US_MK8_EARLY = Projectile(18, name='16"/45 gun, Mk 8 1-5 (1939-44)', introduction_year=1939, nation=Nation.US)
            _16_IN_45_US_MK8_LATE = Projectile(20, name='16"/45 gun, Mk 8 6-8 (1945-47)', introduction_year=1945, nation=Nation.US)
            _16_IN_50_US_MK8_EARLY = Projectile(18, name='16"/50 gun, Mk 8 1-5 (1943-44)', introduction_year=1943, nation=Nation.US)
            _16_IN_50_US_MK8_LATE = Projectile(20, name='16"/50 gun, Mk 8 6-8 (1945-92)', introduction_year=1945, nation=Nation.US)
            _5_IN_38_US_SPECIAL_COMMON = Projectile(13, name='5"/38 gun, MK38 base-fuzed special common projectile (1940-60)', introduction_year=1940, nation=Nation.US)
            _5_IN_51_US_COMMON = Projectile(12, name='5"/51 gun, Mk 15 base-fuzed common projectile (1905 to 1950)', introduction_year=1905, nation=Nation.US)
            _6_IN_47_US_MK35_EARLY = Projectile(18, name='6"/47 gun, Mk 35 1-8 (1941-43)', introduction_year=1941, nation=Nation.US)
            _6_IN_47_US_MK35_LATE = Projectile(20, name='6"/47 gun, Mk 35 9-11 (1943-80)', introduction_year=1943, nation=Nation.US)
            _6_IN_53_US_SPECIAL_COMMON = Projectile(14, name='6"/53 gun, Mk 27 1-6 hooded base-fuzed Special Common (1933-45)', introduction_year=1933, nation=Nation.US)
            _8_IN_55_US_SPECIAL_COMMON = Projectile(15, name='8"/55 gun, Mk 15 Hard-Nose Special Common (1930-45)', introduction_year=1930, nation=Nation.US)
            _8_IN_55_US_MK19_EARLY = Projectile(16, name='8"/55 gun, Mk 19 1-3 (1938-45)', introduction_year=1938, nation=Nation.US)
            _8_IN_55_US_MK19_LATE = Projectile(17, name='8"/55 gun, Mk 19 4-6 (1940-45)', introduction_year=1940, nation=Nation.US)
            _8_IN_55_US_MK21_EARLY = Projectile(19, name='8"/55 gun, Mk 21 1-4 (1941-44)', introduction_year=1941, nation=Nation.US)
            _8_IN_55_US_MK21_LATE = Projectile(20, name='8"/55 gun, Mk 21-5 (1944-72)', introduction_year=1944, nation=Nation.US)

    class US:
        UNCAPPED_CHILLED_CAST_IRON = Projectile(1, name="UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS", introduction_year=1860, nation=Nation.US)
        SOFT_CAPPED_CHILLED_CAST_IRON = Projectile(2, name="SOFT-CAPPED CHILLED CAST IRON SHOT/SHELL", introduction_year=1, nation=Nation.US)
        UNCAPPED_AP = Projectile(3, name="UNCAPPED AP SHOT/SHELL (NON-MIDVALE 1890-1910 & MIDVALE 1890-1895)", introduction_year=1890, nation=Nation.US)
        SOFT_CAPPED_APC_NON_MIDVALE = Projectile(4, name="SOFT-CAPPED APC SHOT/SHELL (NON-MIDVALE 1896-1910)", introduction_year=1896, nation=Nation.US)
        MIDVALE_TOUGH_STEEL_AP = Projectile(5, name="MIDVALE TOUGH-STEEL AP SHOT/SHELL 1895-1910", introduction_year=1895, nation=Nation.US)
        MIDVALE_TOUGH_STEEL_SOFT_CAPPED_APC = Projectile(6, name="MIDVALE TOUGH-STEEL SOFT-CAPPED APC SHOT/SHELL 1898-1910", introduction_year=1898, nation=Nation.US)
        RAILROAD_GUN_HE = Projectile(7, name="7/12/14\" RAILROAD GUN BASE-FUZED WWI BOMBARDMENT/WWII CLASS 'B' LARGE-FILLER HE SHELLS", introduction_year=1, nation=Nation.US)
        SOFT_CAPPED_NON_MIDVALE_POST_1911_APC = Projectile(8, name="SOFT-CAPPED NON-MIDVALE POST-1911 APC", introduction_year=1911, nation=Nation.US)
        MIDVALE_UNBREAKABLE_APC = Projectile(9, name="SOFT-CAPPED MIDVALE UNBREAKABLE APC (1911 8\" MARK 11 & POST-1916 12-16\")", introduction_year=1911, nation=Nation.US)
        ACD_APC_1921_35 = Projectile(10, name="1921-35 A.C.D. APC (2-3% EX. D FILLER) ('MIDVALE ARMY 1921')", introduction_year=1921, nation=Nation.US)
        POST_1935_ACD_APC = Projectile(11, name="POST-1935 A.C.D. APC (1.4-2% EX. D FILLER)", introduction_year=1935, nation=Nation.US)
        POST_WWI_BASE_FUZED_COMMON = Projectile(12, name="POST-WWI BASE-FUZED COMMON (4-5% Ex. D FILLER w/WINDSCREEN & W/O HOOD)", introduction_year=1918, nation=Nation.US)
        POST_WWI_BASE_FUZED_SPECIAL_COMMON = Projectile(13, name="POST-WWI BASE-FUZED 'SPECIAL' COMMON (3-4.4% EX. D FILLER W/HOOD & WINDSCREEN)", introduction_year=1930, nation=Nation.US)
        _6IN_MK27_SPECIAL_COMMON = Projectile(14, name="6\" MK 27-1-6 BASE-FUZED 'SPECIAL' COMMON (2.1-2.4% EX. D FILLER W/HOOD)", introduction_year=1933, nation=Nation.US)
        _8IN_MK15_1_HARD_CAPPED_SPECIAL_COMMON = Projectile(15, name="8\" MK 15-1 HARD-CAPPED BASE-FUZED 'SPECIAL' COMMON (4.4% EX. D FILLER)", introduction_year=1930, nation=Nation.US)
        _3IN_MK29_8IN_MK19_ACD_MK20_APC = Projectile(16, name="3\" MK 29-1/30-1 (to 1944) AND 8\" MK 19-1-3 (to 1941) & A.C.D. MK 20-1 APC", introduction_year=1, nation=Nation.US)
        _8IN_MK19_4_6_APC = Projectile(17, name="8\" MK 19-4-6 APC", introduction_year=1940, nation=Nation.US)
        _6IN_MK35_16IN_MK8_APC = Projectile(18, name="6\" MK 35-1 & 16\" MK 8-1-5 (to 1944) APC", introduction_year=1, nation=Nation.US)
        _8IN_MK21_14IN_MK16_16IN_MK5_APC = Projectile(19, name="8\" MK 21-1-4, 14\" MK 16-1-6 (to 1944) & A.C.D. MK 20-1, AND 16\" MK 5-1-4 (to 1944) & MK 5-6 (ex-A.C.D. MK 12-1 w/MK 21 BDF) APC", introduction_year=1, nation=Nation.US)
        _3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC = Projectile(20, name="3\" MK 29-2/30-2, 6\" MK 35-9-11, 8\" MK 21-5, 12\" Mk 18-1, 14\" MK 16-7-11, AND 16\" MK 5-5 & MK 8-6-8 APC", introduction_year=1, nation=Nation.US)

        # user's temp code. though this is a lot less painful to use if you ask me
        _12IN_MK18_APC = Projectile(20, name="3\" MK 29-2/30-2, 6\" MK 35-9-11, 8\" MK 21-5, 12\" Mk 18-1, 14\" MK 16-7-11, AND 16\" MK 5-5 & MK 8-6-8 APC", introduction_year=1, nation=Nation.US)
        _14IN_MK16_APC = Projectile(20, name="3\" MK 29-2/30-2, 6\" MK 35-9-11, 8\" MK 21-5, 12\" Mk 18-1, 14\" MK 16-7-11, AND 16\" MK 5-5 & MK 8-6-8 APC", introduction_year=1, nation=Nation.US)
        _16IN_MK5_8_APC = Projectile(20, name="3\" MK 29-2/30-2, 6\" MK 35-9-11, 8\" MK 21-5, 12\" Mk 18-1, 14\" MK 16-7-11, AND 16\" MK 5-5 & MK 8-6-8 APC", introduction_year=1, nation=Nation.US)

    class Britain(IntEnum):
        PALLISER_CHILLED_CAST_IRON = 1
        UNCAPPED_STEEL_AP = 2
        CP = 3
        CPC = 4
        ORIGINAL_6_12IN_APC = 5
        AVE_6_13_5IN_LT_CAST_STEEL_APC = 6
        _13_5IN_HY_14_15IN_FORGED_STEEL_APC = 7
        _12IN_MK7A_APC = 8
        _13_5IN_HVY_14_15IN_MK5A_APC = 9
        _15IN_MK5A_BLUE_BAND_APC = 10
        POST_WWI_CPBC_SAP_WITH_HOOD = 11
        _8IN_SAPC = 12
        _9_2IN_GREEN_BOY_1919_1935 = 13
        _9_2IN_COAST_DEFENSE_1935_1950 = 14
        _13_5IN_MK1A_APC = 15
        _15IN_MK1A_APC = 16
        _15IN_CARDONALD = 17

    class Germany(IntEnum):
        GRUSON_CHILLED_CAST_IRON = 1
        KRUPP_AP_TO_1902 = 2
        COMMON_TO_1929 = 3
        CAPPED_COMMON = 4
        _15_28_3CM_PSGR_L_2_6 = 5
        _15_30_5CM_PSGR_L_2_9 = 6
        _17_CM_PSGR_L_3 = 7
        _28_3_30_5_38CM_PSGR_MK_1911_1918 = 8
        COMMON_WITH_HOOD_POST_1929 = 9
        _38_40_6CM_CAPPED_COMMON = 10
        _15CM_PSGR_MK_L_3_7 = 11
        _28_3CM_PSGR_MK_L_3_7 = 12
        _20_3_30_5CM_PSGR = 13
        _28_3CM_PSGR = 14
        _38CM_PSGR = 15
        _40_6CM_PSGR = 16
        _38_40_6CM_COAST = 17
        _53CM_GERAT_36 = 18

    class France(IntEnum):
        UNCAPPED_CHILLED_CAST_IRON = 1
        SOFT_CAPPED_CHILLED_CAST_IRON = 2
        UNCAPPED_STEEL_AP = 3
        SOFT_CAPPED_SAPC_1900_1909 = 4
        HARD_CAPPED_SAPC_1909_45 = 5
        _33CM_SAPC = 7
        _38CM_1940_APC = 8
        _38CM_CRUCIBLE_STEEL_APC = 9

    class Italy(IntEnum):
        UNCAPPED_CHILLED_CAST_IRON = 1
        SOFT_CAPPED_CHILLED_CAST_IRON = 2
        UNCAPPED_STEEL_AP = 3
        SOFT_CAPPED_APC_TO_1909 = 4
        HARD_CAPPED_APC_1909_1921 = 5
        HARD_CAPPED_APC_1921_1930 = 6
        POST_1930_15_38CM_APC = 12

    class Japan(IntEnum):
        UNCAPPED_CHILLED_CAST_IRON = 1
        SOFT_CAPPED_CHILLED_CAST_IRON = 2
        UNCAPPED_STEEL_AP = 3
        BRITISH_TYPE_CP = 4
        BRITISH_TYPE_CPC = 5
        _14IN_BRITISH_PRE_JUTLAND_APC = 6
        _14IN_FORGED_STEEL_APC = 7
        _14IN_POST_JUTLAND_APC = 8
        _16IN_FORGED_STEEL_APC = 9
        UNCAPPED_TYPE_91_AP_SAP = 10
        CAPPED_TYPE_91_AP_SAP = 11
        CAPPED_TYPE_1_AP_SAP = 12

    class AustroHungary(IntEnum):
        GRUSON_CHILLED_CAST_IRON = 1
        SOFT_CAPPED_CHILLED_CAST_IRON = 2
        UNCAPPED_STEEL_AP = 3
        SKODA_UNCAPPED_AP = 4
        SKODA_BRITISH_TYPE_CP = 5
        SKODA_BRITISH_TYPE_CPC = 6
        SKODA_TOUGH_CAPPED_CPC = 7
        SKODA_WWI_TOUGH_CAPPED_APC = 8

    class Russia(IntEnum):
        UNCAPPED_CHILLED_CAST_IRON = 1
        SOFT_CAPPED_CHILLED_CAST_IRON = 2
        UNCAPPED_STEEL_AP = 3
        OBUTCHOV_UNCAPPED_AP = 4
        OBUTCHOV_SOFT_CAPPED_APC = 5
        POST_1911_CAPPED_AP_SHOT = 6
        POST_1911_CAPPED_AP_SHELL = 7
        POST_1911_HE_WITH_HOOD = 8
        POST_1915_CAPPED_AP_SHOT_SHELL = 9


class LimitType:
    VLMT = 'vlmt'
    VEBL = 'vebl'


#  Obliquity Multipliers (M and MS tables from FH80MAIN.BAS lines 100-101)
M = [1.0, 1.045, 1.09, 1.135, 1.18, 1.235, 1.31, 1.4, 1.53, 1.695, 1.9, 2.3, 3.2, 4.9, 8.0, 15.0]

MS = [
    1.0, 1.002, 1.0078, 1.0176, 1.0314, 1.0495, 1.0722, 1.0994,
    1.1317, 1.1672, 1.2018, 1.2377, 1.2782, 1.3236, 1.3715, 1.429,
    1.51, 1.6036
]


#  Conversions and Constants
RAD = 57.29578
DEG_TO_RAD = 1.0 / RAD


#  FH80SBM1.BAS: SUB INITVALHDR
VXP = 1.0 / 1.21  #  0.8264463
VDFHARVEY = 0.13
VDFSTDWW1 = 0.1256839
VDFSTDWW2 = 0.09
VDFBRK = 0.02

