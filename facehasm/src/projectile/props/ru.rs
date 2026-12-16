use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_6, DEFAULT_7};

//  FH80SBM1.BAS: RUPROJDATA
pub const RPR_1: ProjectileProps = ProjectileProps {
    nation: "Russia",
    description: "PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)",
    ..DEFAULT_1
};

pub const RPR_2: ProjectileProps = ProjectileProps {
    nation: "Russia",
    description: "UNCAPPED STEEL AP SHOT/SHELL (1890-1910)",
    ..DEFAULT_3
};

pub const RPR_3: ProjectileProps = ProjectileProps {
    nation: "Russia",
    description: "SOFT-CAPPED APC SHOT/SHELL (1896-1910)",
    ..DEFAULT_4
};

pub const RPR_4: ProjectileProps = ProjectileProps {
    nation: "Russia",
    description: "HARD-CAPPED SAPC (c.1909-45)",
    ..DEFAULT_7
};

const LATE_BASE: ProjectileProps = ProjectileProps {
    ald: 0.00006891,
    bld: 2.26,
    cld: 0.00333,
    aed: 0.0000971,
    bed: 2.283,
    ced: 0.0035,
    nsdamagl: 25.0,
    apcap: 2,
    shatres: 0,
    description: "",
    nation: "Russia",
    ..DEFAULT_1
};

pub const RPR_5: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    description: "COMMON WITH HOOD (\"GRUNDRING\") AFTER 1929",
    nation: "Russia",
    ..DEFAULT_5
};

pub const RPR_6: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    description: "CAPPED COMMON (SPGR.M.BDZ.U.K.)",
    nation: "Russia",
    ..DEFAULT_6
};

pub const RPR_7: ProjectileProps = ProjectileProps {
    plim: 0.988,
    pdam: 0.977,
    description: "12-16\" APC (EST. USING GERMAN 38CM PSGR)",
    ..LATE_BASE
};
