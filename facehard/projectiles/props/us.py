from facehard.projectiles.props.defaults import DEFAULT_1, DEFAULT_2, DEFAULT_3, DEFAULT_4, DEFAULT_7


#  Midvale Tough-Steel templates
MIDVALE_UNCAPPED = DEFAULT_3.evolve(
    critagl=5, plim=0.7, pdam=-1, bend=2, ltcase=0, braak=1, shatres=0,
    ald=0, bld=0, cld=0, aed=-1, bed=-1, ced=-1,
    description="MIDVALE TOUGH-STEEL AP SHOT/SHELL 1895-1910"
)

MIDVALE_SOFT_CAPPED = DEFAULT_4.evolve(
    critagl=5, plim=0.7, pdam=-1, bend=2, ltcase=0, braak=1, shatres=0,
    ald=0, bld=0, cld=0, aed=-1, bed=-1, ced=-1,
    description="MIDVALE TOUGH-STEEL SOFT-CAPPED APC SHOT/SHELL 1898-1910"
)

#  FH80SBM1.BAS: USPROJDATA
UPR_1 = DEFAULT_1.evolve(description="UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1900)")
UPR_2 = DEFAULT_2.evolve(description="SOFT-CAPPED CHILLED CAST IRON SHOT/SHELL")
UPR_3 = DEFAULT_3.evolve(description="UNCAPPED AP SHOT/SHELL (NON-MIDVALE 1890-1910 & MIDVALE 1890-1895)")
UPR_4 = DEFAULT_4.evolve(description="SOFT-CAPPED APC SHOT/SHELL (NON-MIDVALE 1896-1910)")
UPR_5 = MIDVALE_UNCAPPED
UPR_6 = MIDVALE_SOFT_CAPPED

UPR_7 = DEFAULT_1.evolve(
    plim=0.65, pdam=0.6, ltcase=2, critagl=0, braak=2, shatres=1, apcap=0, nsdamagl=15, cardonald=0, bend=0,
    ald=0.0004301, bld=1.845, cld=0.0027, aed=0.03322, bed=1.172, ced=0.02222,
    description="7/12/14\" RAILROAD GUN BASE-FUZED WWI BOMBARDMENT/WWII CLASS 'B' LARGE-FILLER HE SHELLS"
)

UPR_8 = DEFAULT_4.evolve(
    critagl=5, plim=0.89, pdam=-1, cardonald=2, bend=0, braak=1, shatres=0,
    ald=0, bld=0, cld=0, aed=-1, bed=-1, ced=-1, ltcase=0,
    description="SOFT-CAPPED NON-MIDVALE POST-1911 APC"
)

UPR_9 = UPR_8.evolve(
    plim=1.0, braak=0,
    description="SOFT-CAPPED MIDVALE UNBREAKABLE APC (1911 8\" MARK 11 & POST-1916 12-16\")"
)

UPR_10 = UPR_9.evolve(
    critagl=10, apcap=2, plim=0.94, cardonald=0,
    description="1921-35 A.C.D. APC (2-3% EX. D FILLER) ('MIDVALE ARMY 1921')"
)

UPR_11 = UPR_10.evolve(
    critagl=20, nsdamagl=20, cardonald=2,
    description="POST-1935 A.C.D. APC (1.4-2% EX. D FILLER)"
)

UPR_12 = DEFAULT_1.evolve(
    critagl=10, braak=0, shatres=1, apcap=0, nsdamagl=15, plim=0.85, ltcase=1, cardonald=2, bend=0, pdam=-1,
    ald=0, bld=0, cld=0, aed=-1, bed=-1, ced=-1,
    description="POST-WWI BASE-FUZED COMMON (4-5% Ex. D FILLER w/WINDSCREEN & W/O HOOD)"
)

UPR_13 = UPR_12.evolve(
    critagl=15, apcap=-1, plim=0.9, ltcase=0,
    description="POST-WWI BASE-FUZED 'SPECIAL' COMMON (3-4.4% EX. D FILLER W/HOOD & WINDSCREEN) (1930-45) (NOT 6\" MK 27 OR 8\" MK 15)"
)

UPR_14 = UPR_13.evolve(
    critagl=20, nsdamagl=20, plim=0.95, shatres=0, cardonald=0,
    description="6\" MK 27-1-6 BASE-FUZED 'SPECIAL' COMMON (2.1-2.4% EX. D FILLER W/HOOD) (1933)"
)

UPR_15 = UPR_13.evolve(
    apcap=2, cardonald=0,
    description="8\" MK 15-1 HARD-CAPPED BASE-FUZED 'SPECIAL' COMMON (4.4% EX. D FILLER) (1930)"
)

UPR_16 = UPR_11.evolve(
    critagl=15, nsdamagl=15, cardonald=0,
    description="3\" MK 29-1/30-1 (to 1944) AND 8\" MK 19-1-3 (to 1941) & A.C.D. MK 20-1 APC"
)

UPR_17 = UPR_16.evolve(
    critagl=20, plim=0.96,
    description="8\" MK 19-4-6 APC"
)

UPR_18 = UPR_11.evolve(
    plim=0.9, cardonald=0,
    description="6\" MK 35-1 & 16\" MK 8-1-5 (to 1944) APC"
)

UPR_19 = UPR_11.evolve(
    critagl=25, nsdamagl=25, cardonald=0,
    description="8\" MK 21-1-4, 14\" MK 16-1-6 (to 1944) & A.C.D. MK 20-1, AND 16\" MK 5-1-4 (to 1944) & MK 5-6 (ex-A.C.D. MK 12-1 w/MK 21 BDF) APC"
)

UPR_20 = UPR_11.evolve(
    critagl=30, nsdamagl=30, plim=1.0, cardonald=0,
    description="3\" MK 29-2/30-2, 6\" MK 35-9-11, 8\" MK 21-5, 12\" Mk 18-1, 14\" MK 16-7-11, AND 16\" MK 5-5 & MK 8-6-8 APC"
)
