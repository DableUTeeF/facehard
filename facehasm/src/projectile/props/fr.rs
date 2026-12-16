use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_2, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_7};

//  FH80SBM1.BAS: FRPROJDATA
//  FCMN: use UNCAPPED GERMAN SPGR.M.BDZ. (POST-1922)
pub const FCMN: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    ltcase: 0,
    ald: 0.000143,
    bld: 2.249,
    cld: 0.00267,
    aed: 0.000247,
    bed: 2.129,
    ced: 0.00172,
    description: "USE UNCAPPED GERMAN SPGR.M.BDZ. (POST-1922)",
    nation: "France",
    ..DEFAULT_5
};

pub const FPR_1: ProjectileProps = ProjectileProps {
    description: "UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1910)",
    nation: "France",
    ..DEFAULT_1
};

pub const FPR_2: ProjectileProps = ProjectileProps {
    description: "SOFT-CAPPED CHILLED CAST IRON APC SHOT/SHELL (1898-1910)",
    nation: "France",
    ..DEFAULT_2
};

pub const FPR_3: ProjectileProps = ProjectileProps {
    description: "UNCAPPED STEEL AP SHOT/SHELL",
    nation: "France",
    ..DEFAULT_3
};

pub const FPR_4: ProjectileProps = ProjectileProps {
    description: "SOFT-CAPPED SAPC (c.1900-c.1909)",
    nation: "France",
    ..DEFAULT_4
};

pub const FPR_5: ProjectileProps = ProjectileProps {
    description: "HARD-CAPPED SAPC (c.1909-45)",
    nation: "France",
    ..DEFAULT_7
};

pub const FPR_6: ProjectileProps = FCMN;

pub const FPR_7: ProjectileProps = ProjectileProps {
    ald: 0.00335,
    bld: 2.13,
    cld: 0.08701,
    critagl: 15.0,
    braak: 1,
    nsdamagl: 20.0,
    plim: 1.0,
    pdam: 1.0,
    apcap: 2,
    shatres: 0,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    description: "33CM SAPC",
    ..FPR_5
};

pub const FPR_8: ProjectileProps = ProjectileProps {
    ald: 0.00336,
    bld: 1.418,
    cld: 0.0091701,
    critagl: 20.0,
    nsdamagl: 20.0,
    apcap: 2,
    shatres: 0,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    description: "38CM FRENCH 1940 APC",
    ..FPR_7
};

pub const FPR_9: ProjectileProps = ProjectileProps {
    ald: 0.0,
    bld: 0.0,
    cld: 0.0,
    critagl: 30.0,
    braak: 0,
    nsdamagl: 30.0,
    apcap: 2,
    shatres: 0,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    description: "38CM US CRUCIBLE STEEL COMPANY 380MM AP MK 1 SHELL FOR RICHELIEU",
    ..FPR_8
};
