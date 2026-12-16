use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_6};

//  FH80SBM1.BAS: JAPROJDATA
pub const JPR_1: ProjectileProps = ProjectileProps {
    nation: "Japan",
    description: "PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)",
    ..DEFAULT_1
};

pub const JPR_2: ProjectileProps = ProjectileProps {
    nation: "Japan",
    description: "UNCAPPED STEEL AP SHOT/SHELL (1890-1910)",
    ..DEFAULT_3
};

pub const JPR_3: ProjectileProps = ProjectileProps {
    nation: "Japan",
    description: "SOFT-CAPPED APC SHOT/SHELL (1896-1910)",
    ..DEFAULT_4
};

pub const JPR_4: ProjectileProps = ProjectileProps {
    plim: 0.728,
    pdam: 0.5,
    ltcase: 2,
    braak: 2,
    cardonald: 0,
    ald: 0.0004301,
    bld: 1.845,
    cld: 0.0027,
    aed: 0.03322,
    bed: 1.172,
    ced: 0.02222,
    critagl: 0.0,
    nsdamagl: 15.0,
    bend: 0,
    shatres: 1,
    nation: "Japan",
    description: "BRITISH-TYPE CP (UNCAPPED) (1895-1923)",
    ..DEFAULT_1
};

pub const JPR_5: ProjectileProps = ProjectileProps {
    apcap: 1,
    nation: "Japan",
    description: "BRITISH-TYPE CPC (1896-1923)",
    ..JPR_4
};

pub const JPR_6: ProjectileProps = ProjectileProps {
    apcap: 1,
    plim: 0.985,
    pdam: 0.985,
    ltcase: 0,
    braak: 1,
    nation: "Japan",
    description: "AVE 6-12\" CAST-STEEL APC (1913-1923)",
    ..JPR_4
};

pub const JPR_7: ProjectileProps = ProjectileProps {
    plim: 1.0,
    pdam: 1.0,
    braak: 0,
    cardonald: 2,
    nation: "Japan",
    description: "14\" FORGED-STEEL APC (1913-1923)",
    ..JPR_6
};

pub const JPR_8: ProjectileProps = ProjectileProps {
    shatres: 1,
    apcap: -1,
    plim: 0.9,
    pdam: 0.9,
    ald: 0.000184977,
    bld: 2.46,
    cld: 0.02549452,
    critagl: -33.0,
    cardonald: 0,
    ltcase: 1,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    bend: 1,
    braak: 0,
    nsdamagl: 25.0,
    nation: "Japan",
    description: "POST-1923 SAP (EST. USING BRITISH POST-WWI CPBC/SAP)",
    ..DEFAULT_1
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
    nation: "Japan",
    description: "",
    ..DEFAULT_1
};

pub const JPR_9: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    nation: "Japan",
    description: "COMMON WITH HOOD (\"GRUNDRING\") AFTER 1929",
    ..DEFAULT_5
};

pub const JPR_10: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    nation: "Japan",
    description: "CAPPED COMMON (SPGR.M.BDZ.U.K.)",
    ..DEFAULT_6
};

pub const JPR_11: ProjectileProps = ProjectileProps {
    plim: 0.979,
    pdam: 0.926,
    description: "14-16\" APC (EST. USING GERMAN 28.3CM PSGR)",
    ..LATE_BASE
};

pub const JPR_12: ProjectileProps = ProjectileProps {
    plim: 0.988,
    pdam: 0.977,
    description: "18.1\" (46CM) TYPE 91 APC (EST. USING GERMAN 38CM PSGR)",
    ..LATE_BASE
};
