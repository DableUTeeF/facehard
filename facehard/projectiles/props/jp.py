from facehard.projectiles.props.defaults import (
    DEFAULT_1, DEFAULT_3, DEFAULT_4
)
from facehard.projectiles.props.br import BPR_6, BPR_9
from facehard.projectiles.props.ger import GPR_12


#  FH80SBM1.BAS: JAPPROJDATA
#  Nation 6 mapping matches oldproj.py templates:

JPR_1 = DEFAULT_1.evolve(
    description='PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)'
)

JPR_2 = DEFAULT_3.evolve(
    description='UNCAPPED STEEL AP SHOT/SHELL 0-6% BLACK-POWDER/HE FILLER (1890-1905)'
)

JPR_3 = DEFAULT_4.evolve(
    description='SOFT-CAPPED APC SHOT/SHELL 1895-1910'
)

JPR_4 = DEFAULT_1.evolve(
    plim=0.728, pdam=0.5, ltcase=2, braak=2, shatres=1, apcap=0, nsdamagl=15,
    ald=0.0004301, bld=1.845, cld=0.0027, aed=0.03322, bed=1.172, ced=0.02222,
    caphd=1,
    description='TYPE 03 & 4th YEAR (1915) BASE-FUZED COMMON (6-7% HE FILLER)'
)

JPR_5 = JPR_4.evolve(
    apcap=1,
    description='TYPE 12 (1923) BASE-FUZED COMMON (w/WINDSCREEN & SOFT AP CAP)'
)

JPR_6 = BPR_6.evolve(
    caphd=1,
    description='ORIGINAL 12" & 14" KANPON (1910) APC'
)

JPR_7 = BPR_9.evolve(
    plim=1.02, pdam=1.01, shatres=0, apcap=2, critagl=15, nsdamagl=20,
    ald=0.0081984, bld=1.119507, cld=0.005032, aed=0.03322, bed=1.172, ced=0.02222,
    braak=1, caphd=2,
    description='AVE. 6" & 14" KANPON (1910) APC'
)

JPR_8 = JPR_7.evolve(
    description='TYPE 88 (1928) 8" APC (W/O CAP HEAD)'
)

JPR_9 = JPR_8.evolve(
    plim=0.945, pdam=0.85, shatres=0, critagl=0, nsdamagl=15,
    ald=0.00336, bld=1.418, cld=0.0091701, aed=0.00104, bed=1.773, ced=0.00823,
    description='TYPE 91 (1931) 6.1-18.1" APC'
)

JPR_10 = GPR_12.evolve(
    plim=0.945, pdam=0.945, ltcase=1, nsdamagl=20, caphd=2,
    shatres=1, critagl=15, ald=0.00336, bld=1.418, cld=0.0091701, aed=-1, bed=-1, ced=-1,
    description='TYPE 1 (1941) 18.1" APC'
)
