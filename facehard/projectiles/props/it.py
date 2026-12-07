from facehard.projectiles.props.defaults import (
    DEFAULT_1, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_6, DEFAULT_7
)
from facehard.projectiles.props.br import (
    BPR_3, BPR_4, BPR_6, BPR_7, BPR_8, BPR_9
)


#  FH80SBM1.BAS: ITPROJDATA
IPR_1 = DEFAULT_1.evolve(
    description="PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)"
)

IPR_2 = DEFAULT_3.evolve(
    description="UNCAPPED STEEL AP SHOT/SHELL (1890-1910)"
)

IPR_3 = DEFAULT_4.evolve(
    description="SOFT-CAPPED APC SHOT/SHELL (1896-1910)"
)

IPR_4 = BPR_3.evolve(
    description="AVE. BRITISH-TYPE UNCAPPED CP (LIGHT-CASE) (1900-23)"
)

IPR_5 = BPR_4.evolve(
    description="AVE. BRITISH-TYPE CPC (LIGHT-CASE) (1912-23)"
)

IPR_6 = BPR_6.evolve(
    description="AVE. BRITISH-TYPE IMPROVED 6-12\" CAST-STEEL APC (1912-23)"
)

IPR_7 = BPR_7.evolve(
    description="AVE. BRITISH-TYPE IMPROVED 15\" FORGED-STEEL APC FOR PROPOSED 1914 BB"
)

IPR_8 = BPR_8.evolve(
    description="AVE. BRITISH-12\"-MARK-7A-TYPE POST-JUTLAND APC (1923-30)"
)

IPR_9 = BPR_9.evolve(
    description="AVE. BRITISH-15\"-MARK 5A-TYPE POST-JUTLAND APC FOR PROPOSED 1914 BB"
)

IPR_10 = DEFAULT_5.evolve(
    description="ITALIAN POST-1930 UNCAPPED COMMON (SAP) (EST. USING KRUPP 20.3CM SPGR.M.BDZ. W/'GRUNDRING')"
)

IPR_11 = DEFAULT_6.evolve(
    description="ITALIAN POST-1930 HARD-CAPPED COMMON (SAPC) (EST. USING KRUPP 38CM SPGR.M.BDZ.U.K.)"
)

IPR_12 = IPR_9.evolve(
    ald=0.0081984, bld=1.119507, cld=0.005032,
    critagl=25, aed=-1, bed=-1, ced=-1,
    description="ITALIAN POST-1930 15-38CM APC (EST. BASED ON BRITISH 15\" MK 5A IMPROVMENTS)"
)
