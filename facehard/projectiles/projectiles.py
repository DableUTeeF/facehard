from ..types import Projectile
from ..constants import Nation
from .props import ger, it, us, br, jp, fr, get_proj_data as _get_proj_data


class Temporary:
    class GR:
        _15_IN_47_GERMAN = Projectile(
            ger.GPR_15,
            name='15"/47 gun',
            nation=Nation.GERMANY,
            diameter=15.0,
            weight_total=1764.0,
            weight_body=1552.0,
        )
        _11_1_IN_54_GERMAN = Projectile(
            ger.GPR_14,
            name='11.1"/54 gun',
            nation=Nation.GERMANY,
            diameter=11.1,
            weight_total=727.0,
            weight_body=640.0,
        )
        _11_1_IN_52_GERMAN = Projectile(
            ger.GPR_12,
            name='11.1"/52 gun',
            nation=Nation.GERMANY,
            diameter=11.1,
            weight_total=661.0,
            weight_body=583.0,
        )
        _16_IN_52_GERMAN = Projectile(
            ger.GPR_16,
            name='16"/52 gun',
            nation=Nation.GERMANY,
            diameter=16.0,
            weight_total=2271.0,
            weight_body=1998.0,
        )
        _5_9_IN_55_GERMAN = Projectile(
            ger.GPR_11,
            name='5.9"/55 gun',
            nation=Nation.GERMANY,
            diameter=5.9,
            weight_total=99.8,
            weight_body=87.0,
        )
        _5_9_IN_60_GERMAN = Projectile(
            ger.GPR_11,
            name='5.9"/60 gun',
            nation=Nation.GERMANY,
            diameter=5.9,
            weight_total=100.3,
            weight_body=88.0,
        )
        _8_IN_60_GERMAN = Projectile(
            ger.GPR_13,
            name='8"/60 gun',
            nation=Nation.GERMANY,
            diameter=8.0,
            weight_total=269.0,
            weight_body=237.0,
        )

    class FR:
        _12_IN_45_FRENCH = Projectile(
            fr.FPR_1,
            name='12"/45 gun',
            nation=Nation.FRANCE,
            diameter=12.0,
            weight_total=952.0,
            weight_body=838.0,
        )
        _13_IN_50_FRENCH = Projectile(
            fr.FPR_7,
            name='13"/50 gun',
            nation=Nation.FRANCE,
            diameter=13.0,
            weight_total=1235.0,
            weight_body=1087.0,
        )
        _13_4_IN_50_FRENCH = Projectile(
            fr.FPR_4,
            name='13.4"/50 gun',
            nation=Nation.FRANCE,
            diameter=13.4,
            weight_total=1268.0,
            weight_body=1116.0,
        )
        _15_IN_45_FRENCH = Projectile(
            fr.FPR_8,
            name='15"/45 gun, French shell',
            nation=Nation.FRANCE,
            diameter=15.0,
            weight_total=1949.0,
            weight_body=1715.0,
        )
        _15_IN_45_FRENCH_DUNKERQUE = Projectile(
            fr.FPR_8,
            name='15"/45 gun, French shell, Dunkerque powder bags',
            nation=Nation.FRANCE,
            diameter=15.0,
            weight_total=1949.0,
            weight_body=1715.0,
        )
        _15_IN_45_US_FOR_RICHELIEU = Projectile(
            fr.FPR_9,
            name='15"/45 gun, US shell and powder (1943)',
            nation=Nation.FRANCE,
            diameter=15.0,
            weight_total=1949.0,
            weight_body=1715.0,
        )

    class BR:
        _14_IN_45_BRITISH = Projectile(
            br.BPR_16,
            name='14"/45 gun, Mk 1B',
            nation=Nation.BRITAIN,
            diameter=14.0,
            weight_total=1590.0,
            weight_body=1399.0,
        )
        _15_IN_42_BRITISH_MK13A = Projectile(
            br.BPR_16,
            name='15"/42 gun, Mk 13A',
            nation=Nation.BRITAIN,
            diameter=15.0,
            weight_total=1920.0,
            weight_body=1690.0,
        )
        _15_IN_42_BRITISH_CARDONALD = Projectile(
            br.BPR_17,
            name='15"/42 gun, Mk 17B Cardonald',
            nation=Nation.BRITAIN,
            diameter=15.0,
            weight_total=1938.0,
            weight_body=1705.0,
        )
        _15_IN_42_BRITISH_NON_CARDONALD = Projectile(
            br.BPR_16,
            name='15"/42 gun, Mk 17B Non-Cardonald',
            nation=Nation.BRITAIN,
            diameter=15.0,
            weight_total=1938.0,
            weight_body=1705.0,
        )
        _15_IN_42_BRITISH_GREENBOY = Projectile(
            br.BPR_9,
            name='15"/42 gun, Mk 3A Greenboy',
            nation=Nation.BRITAIN,
            diameter=15.0,
            weight_total=1910.0,
            weight_body=1680.0,
        )
        _15_IN_42_BRITISH_BLUEBAND = Projectile(
            br.BPR_10,
            name='15"/42 gun, Mk 5A Blue Band',
            nation=Nation.BRITAIN,
            diameter=15.0,
            weight_total=1917.0,
            weight_body=1687.0,
        )
        _16_IN_45_BRITISH_MK1B = Projectile(
            br.BPR_15,
            name='16"/45 gun, Mk 1B',
            nation=Nation.BRITAIN,
            diameter=16.0,
            weight_total=2048.0,
            weight_body=1802.0,
        )
        _16_IN_45_BRITISH_MK2B = Projectile(
            br.BPR_16,
            name='16/45 gun, Mk 2B',
            nation=Nation.BRITAIN,
            diameter=16.0,
            weight_total=2375.0,
            weight_body=2090.0,
        )
        _4_5_IN_45_BRITISH_SAP = Projectile(
            br.BPR_11,
            name='4.5"/45 gun, SAP',
            nation=Nation.BRITAIN,
            diameter=4.5,
            weight_total=58.25,
            weight_body=51.0,
        )
        _4_7_IN_45_BRITISH_SAP = Projectile(
            br.BPR_11,
            name='4.7"/45 gun, SAP',
            nation=Nation.BRITAIN,
            diameter=4.7,
            weight_total=50.0,
            weight_body=44.0,
        )
        _5_25_IN_50_BRITISH_SAP = Projectile(
            br.BPR_11,
            name='5.25"/50 gun, SAP',
            nation=Nation.BRITAIN,
            diameter=5.25,
            weight_total=80.0,
            weight_body=70.4,
        )
        _5_5_IN_50_BRITISH_CPC = Projectile(
            br.BPR_4,
            name='5.5"/50 gun, CPC',
            nation=Nation.BRITAIN,
            diameter=5.5,
            weight_total=82.0,
            weight_body=72.0,
        )
        _6_IN_50_BRITISH_CPBC = Projectile(
            br.BPR_3,
            name='6"/50 gun, CPBC',
            nation=Nation.BRITAIN,
            diameter=6.0,
            weight_total=112.0,
            weight_body=98.5,
        )
        _8_IN_50_BRITISH_SAPC = Projectile(
            br.BPR_12,
            name='8"/50 gun, Mk 1B SAPC',
            nation=Nation.BRITAIN,
            diameter=8.0,
            weight_total=256.0,
            weight_body=224.0,
        )
        _9_2_IN_47_BRITISH = Projectile(
            br.BPR_14,
            name='9.2"/47 gun, Mk 12B (1935-50)',
            nation=Nation.BRITAIN,
            diameter=9.2,
            weight_total=380.0,
            weight_body=326.8,
        )

    class IT:
        _12_6_IN_44_ITALIAN = Projectile(
            it.IPR_12,
            name='12.6"/44 gun',
            nation=Nation.ITALY,
            diameter=12.6,
            weight_total=1157.0,
            weight_body=1018.0,
        )
        _15_IN_50_ITALIAN = Projectile(
            it.IPR_12,
            name='15"/50 gun',
            nation=Nation.ITALY,
            diameter=15.0,
            weight_total=1951.0,
            weight_body=1717.0,
        )

    class JP:
        _14_IN_45_JAPANESE = Projectile(
            jp.JPR_8,
            name='14"/45 gun, Type 91 AP (1931-45)',
            nation=Nation.JAPAN,
            diameter=14.0,
            weight_total=1485.0,
            weight_body=1250.6,
        )
        _16_1_IN_45_JAPANESE = Projectile(
            jp.JPR_9,
            name='16.1"/45 gun, Type 91 AP (1931-45)',
            nation=Nation.JAPAN,
            diameter=16.1,
            weight_total=2249.0,
            weight_body=1894.3,
        )
        _18_1_IN_45_JAPANESE = Projectile(
            jp.JPR_9,
            name='18.1"/45 gun, Type 91 AP (1937-45)',
            nation=Nation.JAPAN,
            diameter=18.1,
            weight_total=3219.0,
            weight_body=2624.3,
        )
        _4_7_IN_45_JAPANESE_COMMON = Projectile(
            jp.JPR_10,
            name='4.7"/45 gun, Mark 1 common (1920-45)',
            nation=Nation.JAPAN,
            diameter=4.7,
            weight_total=44.8,
            weight_body=42.6,
        )
        _5_5_IN_50_JAPANESE_COMMON = Projectile(
            jp.JPR_10,
            name='5.5"/50 gun, Mark 1 mod 1 common (1915-45)',
            nation=Nation.JAPAN,
            diameter=5.5,
            weight_total=84.9,
            weight_body=80.7,
        )
        _6_IN_50_JAPANESE_COMMON = Projectile(
            jp.JPR_10,
            name='6"/50 firing the 04 common (1905-45)',
            nation=Nation.JAPAN,
            diameter=6.0,
            weight_total=100.0,
            weight_body=95.0,
        )
        _6_1_IN_60_JAPANESE = Projectile(
            jp.JPR_9,
            name='6.1"/60 gun, Type 91 AP (1931-45)',
            nation=Nation.JAPAN,
            diameter=6.1,
            weight_total=123.0,
            weight_body=116.9,
        )
        _8_IN_50_JAPANESE = Projectile(
            jp.JPR_8,
            name='8"/50 gun, Type 91 AP (1936-45)',
            nation=Nation.JAPAN,
            diameter=8.0,
            weight_total=277.0,
            weight_body=263.2,
        )

    class US:
        _12_IN_50_US_MIDVALE = Projectile(
            us.UPR_9,
            name='12"/50 gun, Mk 15 Mod 6 (Midvale Unbreakable, 1916-45)',
            nation=Nation.US,
            diameter=12.0,
            weight_total=870.0,
            weight_body=810.8,
        )
        _12_IN_50_US_MK18 = Projectile(
            us.UPR_20,
            name='12"/50 gun, Mk 18-1 (1944-47, Alaska class)',
            nation=Nation.US,
            diameter=12.0,
            weight_total=1140.0,
            weight_body=1002.1,
        )
        _14_IN_45_US_MK16_EARLY = Projectile(
            us.UPR_19,
            name='14"/45 gun, Mk 16 1-6 (1937-44)',
            nation=Nation.US,
            diameter=14.0,
            weight_total=1500.0,
            weight_body=1326.0,
        )
        _14_IN_45_US_MK16_LATE = Projectile(
            us.UPR_20,
            name='14"/45 gun, Mk 16 7-11 (1944-46)',
            nation=Nation.US,
            diameter=14.0,
            weight_total=1500.0,
            weight_body=1247.6,
        )
        _14_IN_45_US_MK20 = Projectile(
            us.UPR_19,
            name='14"/45 gun, Mk 20-1 (1943-45, New York class)',
            nation=Nation.US,
            diameter=14.0,
            weight_total=1500.0,
            weight_body=1315.5,
        )
        _14_IN_50_US_MK16_EARLY = Projectile(
            us.UPR_19,
            name='14"/50 gun, Mk 16 1-6 (1937-44)',
            nation=Nation.US,
            diameter=14.0,
            weight_total=1500.0,
            weight_body=1326.0,
        )
        _14_IN_50_US_MK16_LATE = Projectile(
            us.UPR_20,
            name='14"/50 gun, Mk 16 7-11 (1944-46)',
            nation=Nation.US,
            diameter=14.0,
            weight_total=1500.0,
            weight_body=1247.6,
        )
        _16_IN_45_US_MK5_EARLY = Projectile(
            us.UPR_19,
            name='16"/45 gun, Mk 5 1-4 (1939-44)',
            nation=Nation.US,
            diameter=16.0,
            weight_total=2240.0,
            weight_body=1969.2,
        )
        _16_IN_45_US_MK5_LATE = Projectile(
            us.UPR_20,
            name='16"/45 gun, Mk 5 5-5 (1945-46)',
            nation=Nation.US,
            diameter=16.0,
            weight_total=2700.0,
            weight_body=2386.6,
        )
        _16_IN_45_US_MK8_EARLY = Projectile(
            us.UPR_18,
            name='16"/45 gun, Mk 8 1-5 (1939-44)',
            nation=Nation.US,
            diameter=16.0,
            weight_total=2700.0,
            weight_body=2386.6,
        )
        _16_IN_45_US_MK8_LATE = Projectile(
            us.UPR_20,
            name='16"/45 gun, Mk 8 6-8 (1945-47)',
            nation=Nation.US,
            diameter=16.0,
            weight_total=2700.0,
            weight_body=2352.5,
        )
        _16_IN_50_US_MK8_EARLY = Projectile(
            us.UPR_18,
            name='16"/50 gun, Mk 8 1-5 (1943-44)',
            nation=Nation.US,
            diameter=16.0,
            weight_total=2700.0,
            weight_body=2386.6,
        )
        _16_IN_50_US_MK8_LATE = Projectile(
            us.UPR_20,
            name='16"/50 gun, Mk 8 6-8 (1945-92)',
            nation=Nation.US,
            diameter=16.0,
            weight_total=2700.0,
            weight_body=2352.5,
        )
        _5_IN_38_US_SPECIAL_COMMON = Projectile(
            us.UPR_13,
            name='5"/38 gun, MK38 base-fuzed special common projectile (1940-60)',
            nation=Nation.US,
            diameter=5.0,
            weight_total=55.18,
            weight_body=47.45,
        )
        _5_IN_51_US_COMMON = Projectile(
            us.UPR_12,
            name='5"/51 gun, Mk 15 base-fuzed common projectile (1905 to 1950)',
            nation=Nation.US,
            diameter=5.0,
            weight_total=50.0,
            weight_body=47.5,
        )
        _6_IN_47_US_MK35_EARLY = Projectile(
            us.UPR_18,
            name='6"/47 gun, Mk 35 1-8 (1941-43)',
            nation=Nation.US,
            diameter=6.0,
            weight_total=130.0,
            weight_body=106.9,
        )
        _6_IN_47_US_MK35_LATE = Projectile(
            us.UPR_20,
            name='6"/47 gun, Mk 35 9-11 (1943-80)',
            nation=Nation.US,
            diameter=6.0,
            weight_total=130.0,
            weight_body=100.2,
        )
        _6_IN_53_US_SPECIAL_COMMON = Projectile(
            us.UPR_14,
            name='6"/53 gun, Mk 27 1-6 hooded base-fuzed Special Common (1933-45)',
            nation=Nation.US,
            diameter=6.0,
            weight_total=105.0,
            weight_body=92.8,
        )
        _8_IN_55_US_SPECIAL_COMMON = Projectile(
            us.UPR_15,
            name='8"/55 gun, Mk 15 Hard-Nose Special Common (1930-45)',
            nation=Nation.US,
            diameter=8.0,
            weight_total=260.0,
            weight_body=221.5,
        )
        _8_IN_55_US_MK19_EARLY = Projectile(
            us.UPR_16,
            name='8"/55 gun, Mk 19 1-3 (1938-45)',
            nation=Nation.US,
            diameter=8.0,
            weight_total=260.0,
            weight_body=216.3,
        )
        _8_IN_55_US_MK19_LATE = Projectile(
            us.UPR_17,
            name='8"/55 gun, Mk 19 4-6 (1940-45)',
            nation=Nation.US,
            diameter=8.0,
            weight_total=260.0,
            weight_body=203.1,
        )
        _8_IN_55_US_MK21_EARLY = Projectile(
            us.UPR_19,
            name='8"/55 gun, Mk 21 1-4 (1941-44)',
            nation=Nation.US,
            diameter=8.0,
            weight_total=335.0,
            weight_body=268.4,
        )
        _8_IN_55_US_MK21_LATE = Projectile(
            us.UPR_20,
            name='8"/55 gun, Mk 21-5 (1944-72)',
            nation=Nation.US,
            diameter=8.0,
            weight_total=335.0,
            weight_body=271.9,
        )


def get_proj_data(nation, proj_id):
    return _get_proj_data(nation, proj_id)
