use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_6, DEFAULT_7};
use crate::projectile::props::br::{BPR_3, BPR_4, BPR_6, BPR_7, BPR_8, BPR_9};

//  FH80SBM1.BAS: ITPROJDATA
pub const IPR_1: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)",
    ..DEFAULT_1
};

pub const IPR_2: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "UNCAPPED STEEL AP SHOT/SHELL (1890-1910)",
    ..DEFAULT_3
};

pub const IPR_3: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "SOFT-CAPPED APC SHOT/SHELL (1896-1910)",
    ..DEFAULT_4
};

pub const IPR_4: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "AVE. BRITISH-TYPE UNCAPPED CP (LIGHT-CASE) (1900-23)",
    ..BPR_3
};

pub const IPR_5: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "AVE. BRITISH-TYPE CPC (LIGHT-CASE) (1912-23)",
    ..BPR_4
};

pub const IPR_6: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "AVE. BRITISH-TYPE IMPROVED 6-12\" CAST-STEEL APC (1912-23)",
    ..BPR_6
};

pub const IPR_7: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "AVE. BRITISH-TYPE IMPROVED 15\" FORGED-STEEL APC FOR PROPOSED 1914 BB",
    ..BPR_7
};

pub const IPR_8: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "AVE. BRITISH-12\"-MARK-7A-TYPE POST-JUTLAND APC (1923-30)",
    ..BPR_8
};

pub const IPR_9: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "AVE. BRITISH-15\"-MARK 5A-TYPE POST-JUTLAND APC FOR PROPOSED 1914 BB",
    ..BPR_9
};

pub const IPR_10: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "ITALIAN POST-1930 UNCAPPED COMMON (SAP) (EST. USING KRUPP 20.3CM SPGR.M.BDZ. W/'GRUNDRING')",
    ..DEFAULT_5
};

pub const IPR_11: ProjectileProps = ProjectileProps {
    nation: "Italy",
    description: "ITALIAN POST-1930 HARD-CAPPED COMMON (SAPC) (EST. USING KRUPP 38CM SPGR.M.BDZ.U.K.)",
    ..DEFAULT_6
};

pub const IPR_12: ProjectileProps = ProjectileProps {
    ald: 0.0081984,
    bld: 1.119507,
    cld: 0.005032,
    critagl: 25.0,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    nation: "Italy",
    description: "ITALIAN POST-1930 15-38CM APC (EST. BASED ON BRITISH 15\" MK 5A IMPROVMENTS)",
    ..IPR_9
};
