/* tslint:disable */
/* eslint-disable */

export class Armor {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    props: ArmorProps;
    q: number;
    qdam: number;
    softqpmax: number;
    ta: number;
    td: number;
    teff: number;
    thin: number;
    thnchl: boolean;
    tpcal: number;
    truthin: number;
    ub: number;
}

export class ArmorProps {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    cartwl: number;
    cmpnd: boolean;
    description: string;
    harveyize: boolean;
    nation: string;
    softshat: number;
    thkthn: number;
}

export class BallisticEnvironment {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    air_density_factor: number;
    density_function_type: number;
    initial_altitude: number;
}

export class DragTable {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    data: Vec2D[];
    name: string;
}

export class ExteriorBallistics {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    df_base: number;
}

export class FaceHard80 {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    armr: Armor;
    bdydm: number;
    bkeff: number;
    brk: number;
    caprmv: boolean;
    cart: number;
    crtapr: number;
    crvflag: number;
    crvrl: number;
    curv: boolean;
    deltaplugwt: number;
    ex: number;
    exrad: number;
    hf: number;
    maxdiff: number;
    mo: number;
    mshat: number;
    nation: number;
    normplugwt: number;
    nsbrk: number;
    nsshat: number;
    ob45: number;
    ob45calc: number;
    ob: number;
    obcrit: number;
    obdf: number;
    obrad: number;
    obrk: number;
    penconst: number;
    penflg: number;
    pentp: number;
    pni: number;
    pnl: number;
    pnlpr: number;
    pnlshat: number;
    poimod: number;
    polmod: number;
    proj: Projectile;
    pshmax: number;
    sc: number;
    shat: number;
    shatprt: number;
    shatvdf: number;
    shatvdfpr: number;
    shtrsflg: boolean;
    skipshtr: number;
    sncsmax: number;
    swapflg: number;
    tothnflg: number;
    totplugwt: number;
    vdfbnd: number;
    vdfbrk: number;
    vdfstd: number;
    vdfused: number;
    vdfusedpr: number;
    vdplug: number;
    vebl: number;
    vhdam: number;
    vhexrev: number;
    vhnd: number;
    vhol: number;
    vhshat: number;
    vhshatmax: number;
    vhtru: number;
    vitru: number;
    vldam: number;
    vlexrev: number;
    vlmt: number;
    vlnd: number;
    vlshat: number;
    vlshatmax: number;
    vltru: number;
    vltruwk: number;
    vnoshatmax: number;
    vnplug: number;
    vr: number;
    vrat: number;
    vratmin: number;
    vratvel: number;
    vrpr: number;
    vrshatns: number;
    vs: number;
    vscheck: number;
    vschkflg: number;
    vscrit: number;
}

export class Projectile {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    bend: number;
    caphdloss: number;
    caphdrmv: boolean;
    d: number;
    den: number;
    description: string;
    drag_profile: string;
    form_factor: number;
    hard: number;
    lcmod: number;
    muzzle_velocity: number;
    nation: string;
    ndap: number;
    props: ProjectileProps;
    shatmult: number;
    ship: string;
    wb: number;
    wbsave: number;
    wchwt: number;
    wrmv: boolean;
    wt: number;
    wtsave: number;
    wwt: number;
}

export class ProjectileProps {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    aed: number;
    ald: number;
    apcap: number;
    bed: number;
    bend: number;
    bld: number;
    braak: number;
    braik: number;
    caphd: number;
    cardonald: number;
    ced: number;
    cld: number;
    critagl: number;
    description: string;
    ltcase: number;
    nation: string;
    nsdamagl: number;
    pdam: number;
    plim: number;
    shatres: number;
}

export class RangePenetration {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    ob: number;
    penetration: number;
    range: number;
    vs: number;
}

export class TrajectoryPoint {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    ao: number;
    ld: number;
    rg: number;
    tt: number;
    vo: number;
}

export class Vec2D {
    private constructor();
    free(): void;
    [Symbol.dispose](): void;
    k: number;
    m: number;
}

export function calc_ob_pen(armr: any, proj: any, params: any): any;

export function calc_pen_ranges(armr: any, proj: any, params: any): any;

export function get_armor(): any;

export function get_drag_tables(): any;

export function get_projectile_props(): any;

export function get_projectiles(): any;

export function run_preset(armr: any, proj: any, params: any): any;

export type InitInput = RequestInfo | URL | Response | BufferSource | WebAssembly.Module;

export interface InitOutput {
    readonly memory: WebAssembly.Memory;
    readonly __wbg_armor_free: (a: number, b: number) => void;
    readonly __wbg_armorprops_free: (a: number, b: number) => void;
    readonly __wbg_ballisticenvironment_free: (a: number, b: number) => void;
    readonly __wbg_dragtable_free: (a: number, b: number) => void;
    readonly __wbg_exteriorballistics_free: (a: number, b: number) => void;
    readonly __wbg_facehard80_free: (a: number, b: number) => void;
    readonly __wbg_get_armor_props: (a: number) => number;
    readonly __wbg_get_armor_q: (a: number) => number;
    readonly __wbg_get_armor_qdam: (a: number) => number;
    readonly __wbg_get_armor_softqpmax: (a: number) => number;
    readonly __wbg_get_armor_ta: (a: number) => number;
    readonly __wbg_get_armor_td: (a: number) => number;
    readonly __wbg_get_armor_teff: (a: number) => number;
    readonly __wbg_get_armor_thin: (a: number) => number;
    readonly __wbg_get_armor_thnchl: (a: number) => number;
    readonly __wbg_get_armor_tpcal: (a: number) => number;
    readonly __wbg_get_armor_truthin: (a: number) => number;
    readonly __wbg_get_armor_ub: (a: number) => number;
    readonly __wbg_get_armorprops_cartwl: (a: number) => number;
    readonly __wbg_get_armorprops_cmpnd: (a: number) => number;
    readonly __wbg_get_armorprops_description: (a: number) => [number, number];
    readonly __wbg_get_armorprops_harveyize: (a: number) => number;
    readonly __wbg_get_armorprops_nation: (a: number) => [number, number];
    readonly __wbg_get_armorprops_softshat: (a: number) => number;
    readonly __wbg_get_armorprops_thkthn: (a: number) => number;
    readonly __wbg_get_ballisticenvironment_air_density_factor: (a: number) => number;
    readonly __wbg_get_ballisticenvironment_density_function_type: (a: number) => number;
    readonly __wbg_get_ballisticenvironment_initial_altitude: (a: number) => number;
    readonly __wbg_get_dragtable_data: (a: number) => [number, number];
    readonly __wbg_get_dragtable_name: (a: number) => [number, number];
    readonly __wbg_get_exteriorballistics_df_base: (a: number) => number;
    readonly __wbg_get_facehard80_armr: (a: number) => number;
    readonly __wbg_get_facehard80_bdydm: (a: number) => number;
    readonly __wbg_get_facehard80_bkeff: (a: number) => number;
    readonly __wbg_get_facehard80_brk: (a: number) => number;
    readonly __wbg_get_facehard80_caprmv: (a: number) => number;
    readonly __wbg_get_facehard80_cart: (a: number) => number;
    readonly __wbg_get_facehard80_crtapr: (a: number) => number;
    readonly __wbg_get_facehard80_crvflag: (a: number) => number;
    readonly __wbg_get_facehard80_crvrl: (a: number) => number;
    readonly __wbg_get_facehard80_curv: (a: number) => number;
    readonly __wbg_get_facehard80_deltaplugwt: (a: number) => number;
    readonly __wbg_get_facehard80_ex: (a: number) => number;
    readonly __wbg_get_facehard80_exrad: (a: number) => number;
    readonly __wbg_get_facehard80_hf: (a: number) => number;
    readonly __wbg_get_facehard80_maxdiff: (a: number) => number;
    readonly __wbg_get_facehard80_mo: (a: number) => number;
    readonly __wbg_get_facehard80_mshat: (a: number) => number;
    readonly __wbg_get_facehard80_nation: (a: number) => number;
    readonly __wbg_get_facehard80_normplugwt: (a: number) => number;
    readonly __wbg_get_facehard80_nsbrk: (a: number) => number;
    readonly __wbg_get_facehard80_nsshat: (a: number) => number;
    readonly __wbg_get_facehard80_ob: (a: number) => number;
    readonly __wbg_get_facehard80_ob45: (a: number) => number;
    readonly __wbg_get_facehard80_ob45calc: (a: number) => number;
    readonly __wbg_get_facehard80_obcrit: (a: number) => number;
    readonly __wbg_get_facehard80_obdf: (a: number) => number;
    readonly __wbg_get_facehard80_obrad: (a: number) => number;
    readonly __wbg_get_facehard80_obrk: (a: number) => number;
    readonly __wbg_get_facehard80_penconst: (a: number) => number;
    readonly __wbg_get_facehard80_penflg: (a: number) => number;
    readonly __wbg_get_facehard80_pentp: (a: number) => number;
    readonly __wbg_get_facehard80_pni: (a: number) => number;
    readonly __wbg_get_facehard80_pnl: (a: number) => number;
    readonly __wbg_get_facehard80_pnlpr: (a: number) => number;
    readonly __wbg_get_facehard80_pnlshat: (a: number) => number;
    readonly __wbg_get_facehard80_poimod: (a: number) => number;
    readonly __wbg_get_facehard80_polmod: (a: number) => number;
    readonly __wbg_get_facehard80_proj: (a: number) => number;
    readonly __wbg_get_facehard80_pshmax: (a: number) => number;
    readonly __wbg_get_facehard80_sc: (a: number) => number;
    readonly __wbg_get_facehard80_shat: (a: number) => number;
    readonly __wbg_get_facehard80_shatprt: (a: number) => number;
    readonly __wbg_get_facehard80_shatvdf: (a: number) => number;
    readonly __wbg_get_facehard80_shatvdfpr: (a: number) => number;
    readonly __wbg_get_facehard80_shtrsflg: (a: number) => number;
    readonly __wbg_get_facehard80_skipshtr: (a: number) => number;
    readonly __wbg_get_facehard80_sncsmax: (a: number) => number;
    readonly __wbg_get_facehard80_swapflg: (a: number) => number;
    readonly __wbg_get_facehard80_tothnflg: (a: number) => number;
    readonly __wbg_get_facehard80_totplugwt: (a: number) => number;
    readonly __wbg_get_facehard80_vdfbnd: (a: number) => number;
    readonly __wbg_get_facehard80_vdfbrk: (a: number) => number;
    readonly __wbg_get_facehard80_vdfstd: (a: number) => number;
    readonly __wbg_get_facehard80_vdfused: (a: number) => number;
    readonly __wbg_get_facehard80_vdfusedpr: (a: number) => number;
    readonly __wbg_get_facehard80_vdplug: (a: number) => number;
    readonly __wbg_get_facehard80_vebl: (a: number) => number;
    readonly __wbg_get_facehard80_vhdam: (a: number) => number;
    readonly __wbg_get_facehard80_vhexrev: (a: number) => number;
    readonly __wbg_get_facehard80_vhnd: (a: number) => number;
    readonly __wbg_get_facehard80_vhol: (a: number) => number;
    readonly __wbg_get_facehard80_vhshat: (a: number) => number;
    readonly __wbg_get_facehard80_vhshatmax: (a: number) => number;
    readonly __wbg_get_facehard80_vhtru: (a: number) => number;
    readonly __wbg_get_facehard80_vitru: (a: number) => number;
    readonly __wbg_get_facehard80_vldam: (a: number) => number;
    readonly __wbg_get_facehard80_vlexrev: (a: number) => number;
    readonly __wbg_get_facehard80_vlmt: (a: number) => number;
    readonly __wbg_get_facehard80_vlnd: (a: number) => number;
    readonly __wbg_get_facehard80_vlshat: (a: number) => number;
    readonly __wbg_get_facehard80_vlshatmax: (a: number) => number;
    readonly __wbg_get_facehard80_vltru: (a: number) => number;
    readonly __wbg_get_facehard80_vltruwk: (a: number) => number;
    readonly __wbg_get_facehard80_vnoshatmax: (a: number) => number;
    readonly __wbg_get_facehard80_vnplug: (a: number) => number;
    readonly __wbg_get_facehard80_vr: (a: number) => number;
    readonly __wbg_get_facehard80_vrat: (a: number) => number;
    readonly __wbg_get_facehard80_vratmin: (a: number) => number;
    readonly __wbg_get_facehard80_vratvel: (a: number) => number;
    readonly __wbg_get_facehard80_vrpr: (a: number) => number;
    readonly __wbg_get_facehard80_vrshatns: (a: number) => number;
    readonly __wbg_get_facehard80_vs: (a: number) => number;
    readonly __wbg_get_facehard80_vscheck: (a: number) => number;
    readonly __wbg_get_facehard80_vschkflg: (a: number) => number;
    readonly __wbg_get_facehard80_vscrit: (a: number) => number;
    readonly __wbg_get_projectile_bend: (a: number) => number;
    readonly __wbg_get_projectile_caphdloss: (a: number) => number;
    readonly __wbg_get_projectile_caphdrmv: (a: number) => number;
    readonly __wbg_get_projectile_d: (a: number) => number;
    readonly __wbg_get_projectile_den: (a: number) => number;
    readonly __wbg_get_projectile_description: (a: number) => [number, number];
    readonly __wbg_get_projectile_drag_profile: (a: number) => [number, number];
    readonly __wbg_get_projectile_form_factor: (a: number) => number;
    readonly __wbg_get_projectile_hard: (a: number) => number;
    readonly __wbg_get_projectile_lcmod: (a: number) => number;
    readonly __wbg_get_projectile_muzzle_velocity: (a: number) => number;
    readonly __wbg_get_projectile_nation: (a: number) => [number, number];
    readonly __wbg_get_projectile_ndap: (a: number) => number;
    readonly __wbg_get_projectile_props: (a: number) => number;
    readonly __wbg_get_projectile_shatmult: (a: number) => number;
    readonly __wbg_get_projectile_ship: (a: number) => [number, number];
    readonly __wbg_get_projectile_wb: (a: number) => number;
    readonly __wbg_get_projectile_wbsave: (a: number) => number;
    readonly __wbg_get_projectile_wchwt: (a: number) => number;
    readonly __wbg_get_projectile_wrmv: (a: number) => number;
    readonly __wbg_get_projectile_wt: (a: number) => number;
    readonly __wbg_get_projectile_wtsave: (a: number) => number;
    readonly __wbg_get_projectile_wwt: (a: number) => number;
    readonly __wbg_get_projectileprops_aed: (a: number) => number;
    readonly __wbg_get_projectileprops_ald: (a: number) => number;
    readonly __wbg_get_projectileprops_apcap: (a: number) => number;
    readonly __wbg_get_projectileprops_bed: (a: number) => number;
    readonly __wbg_get_projectileprops_bend: (a: number) => number;
    readonly __wbg_get_projectileprops_bld: (a: number) => number;
    readonly __wbg_get_projectileprops_braak: (a: number) => number;
    readonly __wbg_get_projectileprops_braik: (a: number) => number;
    readonly __wbg_get_projectileprops_caphd: (a: number) => number;
    readonly __wbg_get_projectileprops_cardonald: (a: number) => number;
    readonly __wbg_get_projectileprops_ced: (a: number) => number;
    readonly __wbg_get_projectileprops_cld: (a: number) => number;
    readonly __wbg_get_projectileprops_critagl: (a: number) => number;
    readonly __wbg_get_projectileprops_description: (a: number) => [number, number];
    readonly __wbg_get_projectileprops_ltcase: (a: number) => number;
    readonly __wbg_get_projectileprops_nation: (a: number) => [number, number];
    readonly __wbg_get_projectileprops_nsdamagl: (a: number) => number;
    readonly __wbg_get_projectileprops_pdam: (a: number) => number;
    readonly __wbg_get_projectileprops_plim: (a: number) => number;
    readonly __wbg_get_projectileprops_shatres: (a: number) => number;
    readonly __wbg_get_rangepenetration_ob: (a: number) => number;
    readonly __wbg_get_rangepenetration_penetration: (a: number) => number;
    readonly __wbg_get_rangepenetration_range: (a: number) => number;
    readonly __wbg_get_rangepenetration_vs: (a: number) => number;
    readonly __wbg_get_trajectorypoint_ao: (a: number) => number;
    readonly __wbg_get_trajectorypoint_ld: (a: number) => number;
    readonly __wbg_get_trajectorypoint_rg: (a: number) => number;
    readonly __wbg_get_trajectorypoint_tt: (a: number) => number;
    readonly __wbg_get_trajectorypoint_vo: (a: number) => number;
    readonly __wbg_get_vec2d_k: (a: number) => number;
    readonly __wbg_get_vec2d_m: (a: number) => number;
    readonly __wbg_projectile_free: (a: number, b: number) => void;
    readonly __wbg_projectileprops_free: (a: number, b: number) => void;
    readonly __wbg_rangepenetration_free: (a: number, b: number) => void;
    readonly __wbg_set_armor_props: (a: number, b: number) => void;
    readonly __wbg_set_armor_q: (a: number, b: number) => void;
    readonly __wbg_set_armor_qdam: (a: number, b: number) => void;
    readonly __wbg_set_armor_softqpmax: (a: number, b: number) => void;
    readonly __wbg_set_armor_ta: (a: number, b: number) => void;
    readonly __wbg_set_armor_td: (a: number, b: number) => void;
    readonly __wbg_set_armor_teff: (a: number, b: number) => void;
    readonly __wbg_set_armor_thin: (a: number, b: number) => void;
    readonly __wbg_set_armor_thnchl: (a: number, b: number) => void;
    readonly __wbg_set_armor_tpcal: (a: number, b: number) => void;
    readonly __wbg_set_armor_truthin: (a: number, b: number) => void;
    readonly __wbg_set_armor_ub: (a: number, b: number) => void;
    readonly __wbg_set_armorprops_cartwl: (a: number, b: number) => void;
    readonly __wbg_set_armorprops_cmpnd: (a: number, b: number) => void;
    readonly __wbg_set_armorprops_description: (a: number, b: number, c: number) => void;
    readonly __wbg_set_armorprops_harveyize: (a: number, b: number) => void;
    readonly __wbg_set_armorprops_nation: (a: number, b: number, c: number) => void;
    readonly __wbg_set_armorprops_softshat: (a: number, b: number) => void;
    readonly __wbg_set_armorprops_thkthn: (a: number, b: number) => void;
    readonly __wbg_set_ballisticenvironment_air_density_factor: (a: number, b: number) => void;
    readonly __wbg_set_ballisticenvironment_density_function_type: (a: number, b: number) => void;
    readonly __wbg_set_ballisticenvironment_initial_altitude: (a: number, b: number) => void;
    readonly __wbg_set_dragtable_data: (a: number, b: number, c: number) => void;
    readonly __wbg_set_dragtable_name: (a: number, b: number, c: number) => void;
    readonly __wbg_set_exteriorballistics_df_base: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_armr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_bdydm: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_bkeff: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_brk: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_caprmv: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_cart: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_crtapr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_crvflag: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_crvrl: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_curv: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_deltaplugwt: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_ex: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_exrad: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_hf: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_maxdiff: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_mo: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_mshat: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_nation: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_normplugwt: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_nsbrk: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_nsshat: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_ob: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_ob45: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_ob45calc: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_obcrit: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_obdf: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_obrad: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_obrk: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_penconst: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_penflg: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_pentp: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_pni: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_pnl: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_pnlpr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_pnlshat: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_poimod: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_polmod: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_proj: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_pshmax: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_sc: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_shat: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_shatprt: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_shatvdf: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_shatvdfpr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_shtrsflg: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_skipshtr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_sncsmax: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_swapflg: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_tothnflg: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_totplugwt: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vdfbnd: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vdfbrk: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vdfstd: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vdfused: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vdfusedpr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vdplug: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vebl: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vhdam: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vhexrev: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vhnd: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vhol: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vhshat: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vhshatmax: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vhtru: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vitru: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vldam: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vlexrev: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vlmt: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vlnd: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vlshat: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vlshatmax: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vltru: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vltruwk: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vnoshatmax: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vnplug: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vrat: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vratmin: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vratvel: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vrpr: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vrshatns: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vs: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vscheck: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vschkflg: (a: number, b: number) => void;
    readonly __wbg_set_facehard80_vscrit: (a: number, b: number) => void;
    readonly __wbg_set_projectile_bend: (a: number, b: number) => void;
    readonly __wbg_set_projectile_caphdloss: (a: number, b: number) => void;
    readonly __wbg_set_projectile_caphdrmv: (a: number, b: number) => void;
    readonly __wbg_set_projectile_d: (a: number, b: number) => void;
    readonly __wbg_set_projectile_den: (a: number, b: number) => void;
    readonly __wbg_set_projectile_description: (a: number, b: number, c: number) => void;
    readonly __wbg_set_projectile_drag_profile: (a: number, b: number, c: number) => void;
    readonly __wbg_set_projectile_form_factor: (a: number, b: number) => void;
    readonly __wbg_set_projectile_hard: (a: number, b: number) => void;
    readonly __wbg_set_projectile_lcmod: (a: number, b: number) => void;
    readonly __wbg_set_projectile_muzzle_velocity: (a: number, b: number) => void;
    readonly __wbg_set_projectile_nation: (a: number, b: number, c: number) => void;
    readonly __wbg_set_projectile_ndap: (a: number, b: number) => void;
    readonly __wbg_set_projectile_props: (a: number, b: number) => void;
    readonly __wbg_set_projectile_shatmult: (a: number, b: number) => void;
    readonly __wbg_set_projectile_ship: (a: number, b: number, c: number) => void;
    readonly __wbg_set_projectile_wb: (a: number, b: number) => void;
    readonly __wbg_set_projectile_wbsave: (a: number, b: number) => void;
    readonly __wbg_set_projectile_wchwt: (a: number, b: number) => void;
    readonly __wbg_set_projectile_wrmv: (a: number, b: number) => void;
    readonly __wbg_set_projectile_wt: (a: number, b: number) => void;
    readonly __wbg_set_projectile_wtsave: (a: number, b: number) => void;
    readonly __wbg_set_projectile_wwt: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_aed: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_ald: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_apcap: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_bed: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_bend: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_bld: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_braak: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_braik: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_caphd: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_cardonald: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_ced: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_cld: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_critagl: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_description: (a: number, b: number, c: number) => void;
    readonly __wbg_set_projectileprops_ltcase: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_nation: (a: number, b: number, c: number) => void;
    readonly __wbg_set_projectileprops_nsdamagl: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_pdam: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_plim: (a: number, b: number) => void;
    readonly __wbg_set_projectileprops_shatres: (a: number, b: number) => void;
    readonly __wbg_set_rangepenetration_ob: (a: number, b: number) => void;
    readonly __wbg_set_rangepenetration_penetration: (a: number, b: number) => void;
    readonly __wbg_set_rangepenetration_range: (a: number, b: number) => void;
    readonly __wbg_set_rangepenetration_vs: (a: number, b: number) => void;
    readonly __wbg_set_trajectorypoint_ao: (a: number, b: number) => void;
    readonly __wbg_set_trajectorypoint_ld: (a: number, b: number) => void;
    readonly __wbg_set_trajectorypoint_rg: (a: number, b: number) => void;
    readonly __wbg_set_trajectorypoint_tt: (a: number, b: number) => void;
    readonly __wbg_set_trajectorypoint_vo: (a: number, b: number) => void;
    readonly __wbg_set_vec2d_k: (a: number, b: number) => void;
    readonly __wbg_set_vec2d_m: (a: number, b: number) => void;
    readonly __wbg_trajectorypoint_free: (a: number, b: number) => void;
    readonly __wbg_vec2d_free: (a: number, b: number) => void;
    readonly calc_ob_pen: (a: any, b: any, c: any) => [number, number, number];
    readonly calc_pen_ranges: (a: any, b: any, c: any) => [number, number, number];
    readonly get_armor: () => [number, number, number];
    readonly get_drag_tables: () => [number, number, number];
    readonly get_projectile_props: () => [number, number, number];
    readonly get_projectiles: () => [number, number, number];
    readonly run_preset: (a: any, b: any, c: any) => [number, number, number];
    readonly __wbindgen_malloc: (a: number, b: number) => number;
    readonly __wbindgen_realloc: (a: number, b: number, c: number, d: number) => number;
    readonly __wbindgen_free: (a: number, b: number, c: number) => void;
    readonly __wbindgen_exn_store: (a: number) => void;
    readonly __externref_table_alloc: () => number;
    readonly __wbindgen_externrefs: WebAssembly.Table;
    readonly __externref_table_dealloc: (a: number) => void;
    readonly __externref_drop_slice: (a: number, b: number) => void;
    readonly __wbindgen_start: () => void;
}

export type SyncInitInput = BufferSource | WebAssembly.Module;

/**
 * Instantiates the given `module`, which can either be bytes or
 * a precompiled `WebAssembly.Module`.
 *
 * @param {{ module: SyncInitInput }} module - Passing `SyncInitInput` directly is deprecated.
 *
 * @returns {InitOutput}
 */
export function initSync(module: { module: SyncInitInput } | SyncInitInput): InitOutput;

/**
 * If `module_or_path` is {RequestInfo} or {URL}, makes a request and
 * for everything else, calls `WebAssembly.instantiate` directly.
 *
 * @param {{ module_or_path: InitInput | Promise<InitInput> }} module_or_path - Passing `InitInput` directly is deprecated.
 *
 * @returns {Promise<InitOutput>}
 */
export default function __wbg_init (module_or_path?: { module_or_path: InitInput | Promise<InitInput> } | InitInput | Promise<InitInput>): Promise<InitOutput>;
