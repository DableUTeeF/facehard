from ..types import Projectile
from ..constants import Nation
from .props import ger, it, us, br, jp, fr, get_proj_data as _get_proj_data


class Temporary:
    class GR:
        _15_IN_47_GERMAN = Projectile(
            ger.GPR_15,
            name='15"/47 gun',
            introduction_year=1,
            nation=Nation.GERMANY,
        )
        _11_1_IN_54_GERMAN = Projectile(
            ger.GPR_14,
            name='11.1"/54 gun',
            introduction_year=1,
            nation=Nation.GERMANY,
        )
        _11_1_IN_52_GERMAN = Projectile(
            ger.GPR_12,
            name='11.1"/52 gun',
            introduction_year=1,
            nation=Nation.GERMANY,
        )
        _16_IN_52_GERMAN = Projectile(
            ger.GPR_16,
            name='16"/52 gun',
            introduction_year=1,
            nation=Nation.GERMANY,
        )
        _5_9_IN_55_GERMAN = Projectile(
            ger.GPR_11,
            name='5.9"/55 gun',
            introduction_year=1,
            nation=Nation.GERMANY,
        )
        _5_9_IN_60_GERMAN = Projectile(
            ger.GPR_11,
            name='5.9"/60 gun',
            introduction_year=1,
            nation=Nation.GERMANY,
        )
        _8_IN_60_GERMAN = Projectile(
            ger.GPR_13,
            name='8"/60 gun',
            introduction_year=1,
            nation=Nation.GERMANY,
        )

    class FR:
        _12_IN_45_FRENCH = Projectile(
            fr.FPR_1,
            name='12"/45 gun',
            introduction_year=1,
            nation=Nation.FRANCE,
        )
        _13_IN_50_FRENCH = Projectile(
            fr.FPR_7,
            name='13"/50 gun',
            introduction_year=1,
            nation=Nation.FRANCE,
        )
        _13_4_IN_50_FRENCH = Projectile(
            fr.FPR_4,
            name='13.4"/50 gun',
            introduction_year=1,
            nation=Nation.FRANCE,
        )
        _15_IN_45_FRENCH = Projectile(
            fr.FPR_8,
            name='15"/45 gun, French shell',
            introduction_year=1,
            nation=Nation.FRANCE,
        )
        _15_IN_45_FRENCH_DUNKERQUE = Projectile(
            fr.FPR_8,
            name='15"/45 gun, French shell, Dunkerque powder bags',
            introduction_year=1,
            nation=Nation.FRANCE,
        )
        _15_IN_45_US_FOR_RICHELIEU = Projectile(
            fr.FPR_9,
            name='15"/45 gun, US shell and powder (1943)',
            introduction_year=1,
            nation=Nation.FRANCE,
        )

    class BR:
        _14_IN_45_BRITISH = Projectile(
            br.BPR_16,
            name='14"/45 gun, Mk 1B',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _15_IN_42_BRITISH_MK13A = Projectile(
            br.BPR_16,
            name='15"/42 gun, Mk 13A',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _15_IN_42_BRITISH_CARDONALD = Projectile(
            br.BPR_17,
            name='15"/42 gun, Mk 17B Cardonald',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _15_IN_42_BRITISH_NON_CARDONALD = Projectile(
            br.BPR_16,
            name='15"/42 gun, Mk 17B Non-Cardonald',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _15_IN_42_BRITISH_GREENBOY = Projectile(
            br.BPR_13,
            name='15"/42 gun, Mk 3A Greenboy',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _15_IN_42_BRITISH_BLUEBAND = Projectile(
            br.BPR_10,
            name='15"/42 gun, Mk 5A Blue Band',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _16_IN_45_BRITISH_MK1B = Projectile(
            br.BPR_16,
            name='16"/45 gun, Mk 1B',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _16_IN_45_BRITISH_MK2B = Projectile(
            br.BPR_16,
            name='16/45 gun, Mk 2B',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _4_5_IN_45_BRITISH_SAP = Projectile(
            br.BPR_11,
            name='4.5"/45 gun, SAP',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _4_7_IN_45_BRITISH_SAP = Projectile(
            br.BPR_11,
            name='4.7"/45 gun, SAP',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _5_25_IN_50_BRITISH_SAP = Projectile(
            br.BPR_11,
            name='5.25"/50 gun, SAP',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _5_5_IN_50_BRITISH_CPC = Projectile(
            br.BPR_4,
            name='5.5"/50 gun, CPC',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _6_IN_50_BRITISH_CPBC = Projectile(
            br.BPR_3,
            name='6"/50 gun, CPBC',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _8_IN_50_BRITISH_SAPC = Projectile(
            br.BPR_12,
            name='8"/50 gun, Mk 1B SAPC',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )
        _9_2_IN_47_BRITISH = Projectile(
            br.BPR_14,
            name='9.2"/47 gun, Mk 12B (1935-50)',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )

    class IT:
        _12_6_IN_44_ITALIAN = Projectile(
            it.IPR_12,
            name='12.6"/44 gun',
            introduction_year=1,
            nation=Nation.ITALY,
        )
        _15_IN_50_ITALIAN = Projectile(
            it.IPR_12,
            name='15"/50 gun',
            introduction_year=1,
            nation=Nation.ITALY,
        )

    class JP:
        _14_IN_45_JAPANESE = Projectile(
            jp.JPR_8,
            name='14"/45 gun, Type 91 AP (1931-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )
        _16_1_IN_45_JAPANESE = Projectile(
            jp.JPR_9,
            name='16.1"/45 gun, Type 91 AP (1931-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )
        _18_1_IN_45_JAPANESE = Projectile(
            jp.JPR_9,
            name='18.1"/45 gun, Type 91 AP (1937-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )
        _4_7_IN_45_JAPANESE_COMMON = Projectile(
            jp.JPR_10,
            name='4.7"/45 gun, Mark 1 common (1920-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )
        _5_5_IN_50_JAPANESE_COMMON = Projectile(
            jp.JPR_10,
            name='5.5"/50 gun, Mark 1 mod 1 common (1915-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )
        _6_IN_50_JAPANESE_COMMON = Projectile(
            jp.JPR_10,
            name='6"/50 firing the 04 common (1905-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )
        _6_1_IN_60_JAPANESE = Projectile(
            jp.JPR_9,
            name='6.1"/60 gun, Type 91 AP (1931-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )
        _8_IN_50_JAPANESE = Projectile(
            jp.JPR_8,
            name='8"/50 gun, Type 91 AP (1936-45)',
            introduction_year=1,
            nation=Nation.JAPAN,
        )

    class US:
        _12_IN_50_US_MIDVALE = Projectile(
            us.UPR_9,
            name='12"/50 gun, Mk 15 Mod 6 (Midvale Unbreakable, 1916-45)',
            introduction_year=1916,
            nation=Nation.US,
        )
        _12_IN_50_US_MK18 = Projectile(
            us.UPR_20,
            name='12"/50 gun, Mk 18-1 (1944-47, Alaska class)',
            introduction_year=1944,
            nation=Nation.US,
        )
        _14_IN_45_US_MK16_EARLY = Projectile(
            us.UPR_19,
            name='14"/45 gun, Mk 16 1-6 (1937-44)',
            introduction_year=1937,
            nation=Nation.US,
        )
        _14_IN_45_US_MK16_LATE = Projectile(
            us.UPR_20,
            name='14"/45 gun, Mk 16 7-11 (1944-46)',
            introduction_year=1944,
            nation=Nation.US,
        )
        _14_IN_45_US_MK20 = Projectile(
            us.UPR_19,
            name='14"/45 gun, Mk 20-1 (1943-45, New York class)',
            introduction_year=1943,
            nation=Nation.US,
        )
        _14_IN_50_US_MK16_EARLY = Projectile(
            us.UPR_19,
            name='14"/50 gun, Mk 16 1-6 (1937-44)',
            introduction_year=1937,
            nation=Nation.US,
        )
        _14_IN_50_US_MK16_LATE = Projectile(
            us.UPR_20,
            name='14"/50 gun, Mk 16 7-11 (1944-46)',
            introduction_year=1944,
            nation=Nation.US,
        )
        _16_IN_45_US_MK5_EARLY = Projectile(
            us.UPR_19,
            name='16"/45 gun, Mk 5 1-4 (1939-44)',
            introduction_year=1939,
            nation=Nation.US,
        )
        _16_IN_45_US_MK5_LATE = Projectile(
            us.UPR_20,
            name='16"/45 gun, Mk 5 5-5 (1945-46)',
            introduction_year=1945,
            nation=Nation.US,
        )
        _16_IN_45_US_MK8_EARLY = Projectile(
            us.UPR_18,
            name='16"/45 gun, Mk 8 1-5 (1939-44)',
            introduction_year=1939,
            nation=Nation.US,
        )
        _16_IN_45_US_MK8_LATE = Projectile(
            us.UPR_20,
            name='16"/45 gun, Mk 8 6-8 (1945-47)',
            introduction_year=1945,
            nation=Nation.US,
        )
        _16_IN_50_US_MK8_EARLY = Projectile(
            us.UPR_18,
            name='16"/50 gun, Mk 8 1-5 (1943-44)',
            introduction_year=1943,
            nation=Nation.US,
        )
        _16_IN_50_US_MK8_LATE = Projectile(
            us.UPR_20,
            name='16"/50 gun, Mk 8 6-8 (1945-92)',
            introduction_year=1945,
            nation=Nation.US,
        )
        _5_IN_38_US_SPECIAL_COMMON = Projectile(
            us.UPR_13,
            name='5"/38 gun, MK38 base-fuzed special common projectile (1940-60)',
            introduction_year=1940,
            nation=Nation.US,
        )
        _5_IN_51_US_COMMON = Projectile(
            us.UPR_12,
            name='5"/51 gun, Mk 15 base-fuzed common projectile (1905 to 1950)',
            introduction_year=1905,
            nation=Nation.US,
        )
        _6_IN_47_US_MK35_EARLY = Projectile(
            us.UPR_18,
            name='6"/47 gun, Mk 35 1-8 (1941-43)',
            introduction_year=1941,
            nation=Nation.US,
        )
        _6_IN_47_US_MK35_LATE = Projectile(
            us.UPR_20,
            name='6"/47 gun, Mk 35 9-11 (1943-80)',
            introduction_year=1943,
            nation=Nation.US,
        )
        _6_IN_53_US_SPECIAL_COMMON = Projectile(
            us.UPR_14,
            name='6"/53 gun, Mk 27 1-6 hooded base-fuzed Special Common (1933-45)',
            introduction_year=1933,
            nation=Nation.US,
        )
        _8_IN_55_US_SPECIAL_COMMON = Projectile(
            us.UPR_15,
            name='8"/55 gun, Mk 15 Hard-Nose Special Common (1930-45)',
            introduction_year=1930,
            nation=Nation.US,
        )
        _8_IN_55_US_MK19_EARLY = Projectile(
            us.UPR_16,
            name='8"/55 gun, Mk 19 1-3 (1938-45)',
            introduction_year=1938,
            nation=Nation.US,
        )
        _8_IN_55_US_MK19_LATE = Projectile(
            us.UPR_17,
            name='8"/55 gun, Mk 19 4-6 (1940-45)',
            introduction_year=1940,
            nation=Nation.US,
        )
        _8_IN_55_US_MK21_EARLY = Projectile(
            us.UPR_19,
            name='8"/55 gun, Mk 21 1-4 (1941-44)',
            introduction_year=1941,
            nation=Nation.US,
        )
        _8_IN_55_US_MK21_LATE = Projectile(
            us.UPR_20,
            name='8"/55 gun, Mk 21-5 (1944-72)',
            introduction_year=1944,
            nation=Nation.US,
        )


def get_proj_data(nation, proj_id):
    return _get_proj_data(nation, proj_id)
