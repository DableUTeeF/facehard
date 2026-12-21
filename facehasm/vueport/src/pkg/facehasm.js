/* @ts-self-types="./facehasm.d.ts" */

export class Armor {
    static __wrap(ptr) {
        const obj = Object.create(Armor.prototype);
        obj.__wbg_ptr = ptr;
        ArmorFinalization.register(obj, obj.__wbg_ptr, obj);
        return obj;
    }
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        ArmorFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_armor_free(ptr, 0);
    }
    /**
     * @returns {ArmorProps}
     */
    get props() {
        const ret = wasm.__wbg_get_armor_props(this.__wbg_ptr);
        return ArmorProps.__wrap(ret);
    }
    /**
     * @returns {number}
     */
    get q() {
        const ret = wasm.__wbg_get_armor_q(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get qdam() {
        const ret = wasm.__wbg_get_armor_qdam(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get softqpmax() {
        const ret = wasm.__wbg_get_armor_softqpmax(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ta() {
        const ret = wasm.__wbg_get_armor_ta(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get td() {
        const ret = wasm.__wbg_get_armor_td(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get teff() {
        const ret = wasm.__wbg_get_armor_teff(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get thin() {
        const ret = wasm.__wbg_get_armor_thin(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {boolean}
     */
    get thnchl() {
        const ret = wasm.__wbg_get_armor_thnchl(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {number}
     */
    get tpcal() {
        const ret = wasm.__wbg_get_armor_tpcal(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get truthin() {
        const ret = wasm.__wbg_get_armor_truthin(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ub() {
        const ret = wasm.__wbg_get_armor_ub(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {ArmorProps} arg0
     */
    set props(arg0) {
        _assertClass(arg0, ArmorProps);
        var ptr0 = arg0.__destroy_into_raw();
        wasm.__wbg_set_armor_props(this.__wbg_ptr, ptr0);
    }
    /**
     * @param {number} arg0
     */
    set q(arg0) {
        wasm.__wbg_set_armor_q(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set qdam(arg0) {
        wasm.__wbg_set_armor_qdam(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set softqpmax(arg0) {
        wasm.__wbg_set_armor_softqpmax(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ta(arg0) {
        wasm.__wbg_set_armor_ta(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set td(arg0) {
        wasm.__wbg_set_armor_td(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set teff(arg0) {
        wasm.__wbg_set_armor_teff(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set thin(arg0) {
        wasm.__wbg_set_armor_thin(this.__wbg_ptr, arg0);
    }
    /**
     * @param {boolean} arg0
     */
    set thnchl(arg0) {
        wasm.__wbg_set_armor_thnchl(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set tpcal(arg0) {
        wasm.__wbg_set_armor_tpcal(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set truthin(arg0) {
        wasm.__wbg_set_armor_truthin(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ub(arg0) {
        wasm.__wbg_set_armor_ub(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) Armor.prototype[Symbol.dispose] = Armor.prototype.free;

export class ArmorProps {
    static __wrap(ptr) {
        const obj = Object.create(ArmorProps.prototype);
        obj.__wbg_ptr = ptr;
        ArmorPropsFinalization.register(obj, obj.__wbg_ptr, obj);
        return obj;
    }
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        ArmorPropsFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_armorprops_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get cartwl() {
        const ret = wasm.__wbg_get_armorprops_cartwl(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {boolean}
     */
    get cmpnd() {
        const ret = wasm.__wbg_get_armorprops_cmpnd(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {string}
     */
    get description() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_armorprops_description(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {boolean}
     */
    get harveyize() {
        const ret = wasm.__wbg_get_armorprops_harveyize(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {string}
     */
    get nation() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_armorprops_nation(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {number}
     */
    get softshat() {
        const ret = wasm.__wbg_get_armorprops_softshat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get thkthn() {
        const ret = wasm.__wbg_get_armorprops_thkthn(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set cartwl(arg0) {
        wasm.__wbg_set_armorprops_cartwl(this.__wbg_ptr, arg0);
    }
    /**
     * @param {boolean} arg0
     */
    set cmpnd(arg0) {
        wasm.__wbg_set_armorprops_cmpnd(this.__wbg_ptr, arg0);
    }
    /**
     * @param {string} arg0
     */
    set description(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_armorprops_description(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {boolean} arg0
     */
    set harveyize(arg0) {
        wasm.__wbg_set_armorprops_harveyize(this.__wbg_ptr, arg0);
    }
    /**
     * @param {string} arg0
     */
    set nation(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_armorprops_nation(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {number} arg0
     */
    set softshat(arg0) {
        wasm.__wbg_set_armorprops_softshat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set thkthn(arg0) {
        wasm.__wbg_set_armorprops_thkthn(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) ArmorProps.prototype[Symbol.dispose] = ArmorProps.prototype.free;

export class BallisticEnvironment {
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        BallisticEnvironmentFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_ballisticenvironment_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get air_density_factor() {
        const ret = wasm.__wbg_get_ballisticenvironment_air_density_factor(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get density_function_type() {
        const ret = wasm.__wbg_get_ballisticenvironment_density_function_type(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get initial_altitude() {
        const ret = wasm.__wbg_get_ballisticenvironment_initial_altitude(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set air_density_factor(arg0) {
        wasm.__wbg_set_ballisticenvironment_air_density_factor(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set density_function_type(arg0) {
        wasm.__wbg_set_ballisticenvironment_density_function_type(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set initial_altitude(arg0) {
        wasm.__wbg_set_ballisticenvironment_initial_altitude(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) BallisticEnvironment.prototype[Symbol.dispose] = BallisticEnvironment.prototype.free;

export class DragTable {
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        DragTableFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_dragtable_free(ptr, 0);
    }
    /**
     * @returns {Vec2D[]}
     */
    get data() {
        const ret = wasm.__wbg_get_dragtable_data(this.__wbg_ptr);
        var v1 = getArrayJsValueFromWasm0(ret[0], ret[1]);
        wasm.__wbindgen_free(ret[0], ret[1] * 4, 4);
        return v1;
    }
    /**
     * @returns {string}
     */
    get name() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_dragtable_name(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @param {Vec2D[]} arg0
     */
    set data(arg0) {
        const ptr0 = passArrayJsValueToWasm0(arg0, wasm.__wbindgen_malloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_dragtable_data(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {string} arg0
     */
    set name(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_dragtable_name(this.__wbg_ptr, ptr0, len0);
    }
}
if (Symbol.dispose) DragTable.prototype[Symbol.dispose] = DragTable.prototype.free;

export class ExteriorBallistics {
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        ExteriorBallisticsFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_exteriorballistics_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get df_base() {
        const ret = wasm.__wbg_get_exteriorballistics_df_base(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set df_base(arg0) {
        wasm.__wbg_set_exteriorballistics_df_base(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) ExteriorBallistics.prototype[Symbol.dispose] = ExteriorBallistics.prototype.free;

export class FaceHard80 {
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        FaceHard80Finalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_facehard80_free(ptr, 0);
    }
    /**
     * @returns {Armor}
     */
    get armr() {
        const ret = wasm.__wbg_get_facehard80_armr(this.__wbg_ptr);
        return Armor.__wrap(ret);
    }
    /**
     * @returns {number}
     */
    get bdydm() {
        const ret = wasm.__wbg_get_facehard80_bdydm(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get bkeff() {
        const ret = wasm.__wbg_get_facehard80_bkeff(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get brk() {
        const ret = wasm.__wbg_get_facehard80_brk(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {boolean}
     */
    get caprmv() {
        const ret = wasm.__wbg_get_facehard80_caprmv(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {number}
     */
    get cart() {
        const ret = wasm.__wbg_get_facehard80_cart(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get crtapr() {
        const ret = wasm.__wbg_get_facehard80_crtapr(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get crvflag() {
        const ret = wasm.__wbg_get_facehard80_crvflag(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get crvrl() {
        const ret = wasm.__wbg_get_facehard80_crvrl(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {boolean}
     */
    get curv() {
        const ret = wasm.__wbg_get_facehard80_curv(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {number}
     */
    get deltaplugwt() {
        const ret = wasm.__wbg_get_facehard80_deltaplugwt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ex() {
        const ret = wasm.__wbg_get_facehard80_ex(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get exrad() {
        const ret = wasm.__wbg_get_facehard80_exrad(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get hf() {
        const ret = wasm.__wbg_get_facehard80_hf(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get maxdiff() {
        const ret = wasm.__wbg_get_facehard80_maxdiff(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get mo() {
        const ret = wasm.__wbg_get_facehard80_mo(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get mshat() {
        const ret = wasm.__wbg_get_facehard80_mshat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get nation() {
        const ret = wasm.__wbg_get_facehard80_nation(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get normplugwt() {
        const ret = wasm.__wbg_get_facehard80_normplugwt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get nsbrk() {
        const ret = wasm.__wbg_get_facehard80_nsbrk(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get nsshat() {
        const ret = wasm.__wbg_get_facehard80_nsshat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ob45() {
        const ret = wasm.__wbg_get_facehard80_ob45(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ob45calc() {
        const ret = wasm.__wbg_get_facehard80_ob45calc(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ob() {
        const ret = wasm.__wbg_get_facehard80_ob(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get obcrit() {
        const ret = wasm.__wbg_get_facehard80_obcrit(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get obdf() {
        const ret = wasm.__wbg_get_facehard80_obdf(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get obrad() {
        const ret = wasm.__wbg_get_facehard80_obrad(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get obrk() {
        const ret = wasm.__wbg_get_facehard80_obrk(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get penconst() {
        const ret = wasm.__wbg_get_facehard80_penconst(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get penflg() {
        const ret = wasm.__wbg_get_facehard80_penflg(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get pentp() {
        const ret = wasm.__wbg_get_facehard80_pentp(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get pni() {
        const ret = wasm.__wbg_get_facehard80_pni(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get pnl() {
        const ret = wasm.__wbg_get_facehard80_pnl(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get pnlpr() {
        const ret = wasm.__wbg_get_facehard80_pnlpr(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get pnlshat() {
        const ret = wasm.__wbg_get_facehard80_pnlshat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get poimod() {
        const ret = wasm.__wbg_get_facehard80_poimod(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get polmod() {
        const ret = wasm.__wbg_get_facehard80_polmod(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {Projectile}
     */
    get proj() {
        const ret = wasm.__wbg_get_facehard80_proj(this.__wbg_ptr);
        return Projectile.__wrap(ret);
    }
    /**
     * @returns {number}
     */
    get pshmax() {
        const ret = wasm.__wbg_get_facehard80_pshmax(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get sc() {
        const ret = wasm.__wbg_get_facehard80_sc(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get shat() {
        const ret = wasm.__wbg_get_facehard80_shat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get shatprt() {
        const ret = wasm.__wbg_get_facehard80_shatprt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get shatvdf() {
        const ret = wasm.__wbg_get_facehard80_shatvdf(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get shatvdfpr() {
        const ret = wasm.__wbg_get_facehard80_shatvdfpr(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {boolean}
     */
    get shtrsflg() {
        const ret = wasm.__wbg_get_facehard80_shtrsflg(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {number}
     */
    get skipshtr() {
        const ret = wasm.__wbg_get_facehard80_skipshtr(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get sncsmax() {
        const ret = wasm.__wbg_get_facehard80_sncsmax(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get swapflg() {
        const ret = wasm.__wbg_get_facehard80_swapflg(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get tothnflg() {
        const ret = wasm.__wbg_get_facehard80_tothnflg(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get totplugwt() {
        const ret = wasm.__wbg_get_facehard80_totplugwt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vdfbnd() {
        const ret = wasm.__wbg_get_facehard80_vdfbnd(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vdfbrk() {
        const ret = wasm.__wbg_get_facehard80_vdfbrk(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vdfstd() {
        const ret = wasm.__wbg_get_facehard80_vdfstd(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vdfused() {
        const ret = wasm.__wbg_get_facehard80_vdfused(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vdfusedpr() {
        const ret = wasm.__wbg_get_facehard80_vdfusedpr(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vdplug() {
        const ret = wasm.__wbg_get_facehard80_vdplug(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vebl() {
        const ret = wasm.__wbg_get_facehard80_vebl(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vhdam() {
        const ret = wasm.__wbg_get_facehard80_vhdam(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vhexrev() {
        const ret = wasm.__wbg_get_facehard80_vhexrev(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vhnd() {
        const ret = wasm.__wbg_get_facehard80_vhnd(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vhol() {
        const ret = wasm.__wbg_get_facehard80_vhol(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vhshat() {
        const ret = wasm.__wbg_get_facehard80_vhshat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vhshatmax() {
        const ret = wasm.__wbg_get_facehard80_vhshatmax(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vhtru() {
        const ret = wasm.__wbg_get_facehard80_vhtru(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vitru() {
        const ret = wasm.__wbg_get_facehard80_vitru(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vldam() {
        const ret = wasm.__wbg_get_facehard80_vldam(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vlexrev() {
        const ret = wasm.__wbg_get_facehard80_vlexrev(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vlmt() {
        const ret = wasm.__wbg_get_facehard80_vlmt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vlnd() {
        const ret = wasm.__wbg_get_facehard80_vlnd(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vlshat() {
        const ret = wasm.__wbg_get_facehard80_vlshat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vlshatmax() {
        const ret = wasm.__wbg_get_facehard80_vlshatmax(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vltru() {
        const ret = wasm.__wbg_get_facehard80_vltru(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vltruwk() {
        const ret = wasm.__wbg_get_facehard80_vltruwk(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vnoshatmax() {
        const ret = wasm.__wbg_get_facehard80_vnoshatmax(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vnplug() {
        const ret = wasm.__wbg_get_facehard80_vnplug(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vr() {
        const ret = wasm.__wbg_get_facehard80_vr(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vrat() {
        const ret = wasm.__wbg_get_facehard80_vrat(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vratmin() {
        const ret = wasm.__wbg_get_facehard80_vratmin(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vratvel() {
        const ret = wasm.__wbg_get_facehard80_vratvel(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vrpr() {
        const ret = wasm.__wbg_get_facehard80_vrpr(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vrshatns() {
        const ret = wasm.__wbg_get_facehard80_vrshatns(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vs() {
        const ret = wasm.__wbg_get_facehard80_vs(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vscheck() {
        const ret = wasm.__wbg_get_facehard80_vscheck(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vschkflg() {
        const ret = wasm.__wbg_get_facehard80_vschkflg(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vscrit() {
        const ret = wasm.__wbg_get_facehard80_vscrit(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {Armor} arg0
     */
    set armr(arg0) {
        _assertClass(arg0, Armor);
        var ptr0 = arg0.__destroy_into_raw();
        wasm.__wbg_set_facehard80_armr(this.__wbg_ptr, ptr0);
    }
    /**
     * @param {number} arg0
     */
    set bdydm(arg0) {
        wasm.__wbg_set_facehard80_bdydm(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set bkeff(arg0) {
        wasm.__wbg_set_facehard80_bkeff(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set brk(arg0) {
        wasm.__wbg_set_facehard80_brk(this.__wbg_ptr, arg0);
    }
    /**
     * @param {boolean} arg0
     */
    set caprmv(arg0) {
        wasm.__wbg_set_facehard80_caprmv(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set cart(arg0) {
        wasm.__wbg_set_facehard80_cart(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set crtapr(arg0) {
        wasm.__wbg_set_facehard80_crtapr(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set crvflag(arg0) {
        wasm.__wbg_set_facehard80_crvflag(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set crvrl(arg0) {
        wasm.__wbg_set_facehard80_crvrl(this.__wbg_ptr, arg0);
    }
    /**
     * @param {boolean} arg0
     */
    set curv(arg0) {
        wasm.__wbg_set_facehard80_curv(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set deltaplugwt(arg0) {
        wasm.__wbg_set_facehard80_deltaplugwt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ex(arg0) {
        wasm.__wbg_set_facehard80_ex(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set exrad(arg0) {
        wasm.__wbg_set_facehard80_exrad(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set hf(arg0) {
        wasm.__wbg_set_facehard80_hf(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set maxdiff(arg0) {
        wasm.__wbg_set_facehard80_maxdiff(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set mo(arg0) {
        wasm.__wbg_set_facehard80_mo(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set mshat(arg0) {
        wasm.__wbg_set_facehard80_mshat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set nation(arg0) {
        wasm.__wbg_set_facehard80_nation(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set normplugwt(arg0) {
        wasm.__wbg_set_facehard80_normplugwt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set nsbrk(arg0) {
        wasm.__wbg_set_facehard80_nsbrk(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set nsshat(arg0) {
        wasm.__wbg_set_facehard80_nsshat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ob45(arg0) {
        wasm.__wbg_set_facehard80_ob45(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ob45calc(arg0) {
        wasm.__wbg_set_facehard80_ob45calc(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ob(arg0) {
        wasm.__wbg_set_facehard80_ob(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set obcrit(arg0) {
        wasm.__wbg_set_facehard80_obcrit(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set obdf(arg0) {
        wasm.__wbg_set_facehard80_obdf(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set obrad(arg0) {
        wasm.__wbg_set_facehard80_obrad(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set obrk(arg0) {
        wasm.__wbg_set_facehard80_obrk(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set penconst(arg0) {
        wasm.__wbg_set_facehard80_penconst(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set penflg(arg0) {
        wasm.__wbg_set_facehard80_penflg(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set pentp(arg0) {
        wasm.__wbg_set_facehard80_pentp(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set pni(arg0) {
        wasm.__wbg_set_facehard80_pni(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set pnl(arg0) {
        wasm.__wbg_set_facehard80_pnl(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set pnlpr(arg0) {
        wasm.__wbg_set_facehard80_pnlpr(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set pnlshat(arg0) {
        wasm.__wbg_set_facehard80_pnlshat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set poimod(arg0) {
        wasm.__wbg_set_facehard80_poimod(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set polmod(arg0) {
        wasm.__wbg_set_facehard80_polmod(this.__wbg_ptr, arg0);
    }
    /**
     * @param {Projectile} arg0
     */
    set proj(arg0) {
        _assertClass(arg0, Projectile);
        var ptr0 = arg0.__destroy_into_raw();
        wasm.__wbg_set_facehard80_proj(this.__wbg_ptr, ptr0);
    }
    /**
     * @param {number} arg0
     */
    set pshmax(arg0) {
        wasm.__wbg_set_facehard80_pshmax(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set sc(arg0) {
        wasm.__wbg_set_facehard80_sc(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set shat(arg0) {
        wasm.__wbg_set_facehard80_shat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set shatprt(arg0) {
        wasm.__wbg_set_facehard80_shatprt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set shatvdf(arg0) {
        wasm.__wbg_set_facehard80_shatvdf(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set shatvdfpr(arg0) {
        wasm.__wbg_set_facehard80_shatvdfpr(this.__wbg_ptr, arg0);
    }
    /**
     * @param {boolean} arg0
     */
    set shtrsflg(arg0) {
        wasm.__wbg_set_facehard80_shtrsflg(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set skipshtr(arg0) {
        wasm.__wbg_set_facehard80_skipshtr(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set sncsmax(arg0) {
        wasm.__wbg_set_facehard80_sncsmax(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set swapflg(arg0) {
        wasm.__wbg_set_facehard80_swapflg(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set tothnflg(arg0) {
        wasm.__wbg_set_facehard80_tothnflg(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set totplugwt(arg0) {
        wasm.__wbg_set_facehard80_totplugwt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vdfbnd(arg0) {
        wasm.__wbg_set_facehard80_vdfbnd(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vdfbrk(arg0) {
        wasm.__wbg_set_facehard80_vdfbrk(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vdfstd(arg0) {
        wasm.__wbg_set_facehard80_vdfstd(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vdfused(arg0) {
        wasm.__wbg_set_facehard80_vdfused(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vdfusedpr(arg0) {
        wasm.__wbg_set_facehard80_vdfusedpr(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vdplug(arg0) {
        wasm.__wbg_set_facehard80_vdplug(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vebl(arg0) {
        wasm.__wbg_set_facehard80_vebl(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vhdam(arg0) {
        wasm.__wbg_set_facehard80_vhdam(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vhexrev(arg0) {
        wasm.__wbg_set_facehard80_vhexrev(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vhnd(arg0) {
        wasm.__wbg_set_facehard80_vhnd(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vhol(arg0) {
        wasm.__wbg_set_facehard80_vhol(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vhshat(arg0) {
        wasm.__wbg_set_facehard80_vhshat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vhshatmax(arg0) {
        wasm.__wbg_set_facehard80_vhshatmax(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vhtru(arg0) {
        wasm.__wbg_set_facehard80_vhtru(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vitru(arg0) {
        wasm.__wbg_set_facehard80_vitru(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vldam(arg0) {
        wasm.__wbg_set_facehard80_vldam(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vlexrev(arg0) {
        wasm.__wbg_set_facehard80_vlexrev(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vlmt(arg0) {
        wasm.__wbg_set_facehard80_vlmt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vlnd(arg0) {
        wasm.__wbg_set_facehard80_vlnd(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vlshat(arg0) {
        wasm.__wbg_set_facehard80_vlshat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vlshatmax(arg0) {
        wasm.__wbg_set_facehard80_vlshatmax(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vltru(arg0) {
        wasm.__wbg_set_facehard80_vltru(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vltruwk(arg0) {
        wasm.__wbg_set_facehard80_vltruwk(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vnoshatmax(arg0) {
        wasm.__wbg_set_facehard80_vnoshatmax(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vnplug(arg0) {
        wasm.__wbg_set_facehard80_vnplug(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vr(arg0) {
        wasm.__wbg_set_facehard80_vr(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vrat(arg0) {
        wasm.__wbg_set_facehard80_vrat(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vratmin(arg0) {
        wasm.__wbg_set_facehard80_vratmin(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vratvel(arg0) {
        wasm.__wbg_set_facehard80_vratvel(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vrpr(arg0) {
        wasm.__wbg_set_facehard80_vrpr(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vrshatns(arg0) {
        wasm.__wbg_set_facehard80_vrshatns(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vs(arg0) {
        wasm.__wbg_set_facehard80_vs(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vscheck(arg0) {
        wasm.__wbg_set_facehard80_vscheck(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vschkflg(arg0) {
        wasm.__wbg_set_facehard80_vschkflg(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vscrit(arg0) {
        wasm.__wbg_set_facehard80_vscrit(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) FaceHard80.prototype[Symbol.dispose] = FaceHard80.prototype.free;

export class Projectile {
    static __wrap(ptr) {
        const obj = Object.create(Projectile.prototype);
        obj.__wbg_ptr = ptr;
        ProjectileFinalization.register(obj, obj.__wbg_ptr, obj);
        return obj;
    }
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        ProjectileFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_projectile_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get bend() {
        const ret = wasm.__wbg_get_projectile_bend(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get caphdloss() {
        const ret = wasm.__wbg_get_projectile_caphdloss(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {boolean}
     */
    get caphdrmv() {
        const ret = wasm.__wbg_get_projectile_caphdrmv(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {number}
     */
    get d() {
        const ret = wasm.__wbg_get_projectile_d(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get den() {
        const ret = wasm.__wbg_get_projectile_den(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {string}
     */
    get description() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_projectile_description(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {string}
     */
    get drag_profile() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_projectile_drag_profile(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {number}
     */
    get form_factor() {
        const ret = wasm.__wbg_get_projectile_form_factor(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get hard() {
        const ret = wasm.__wbg_get_projectile_hard(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get lcmod() {
        const ret = wasm.__wbg_get_projectile_lcmod(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get muzzle_velocity() {
        const ret = wasm.__wbg_get_projectile_muzzle_velocity(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {string}
     */
    get nation() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_projectile_nation(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {number}
     */
    get ndap() {
        const ret = wasm.__wbg_get_projectile_ndap(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {ProjectileProps}
     */
    get props() {
        const ret = wasm.__wbg_get_projectile_props(this.__wbg_ptr);
        return ProjectileProps.__wrap(ret);
    }
    /**
     * @returns {number}
     */
    get shatmult() {
        const ret = wasm.__wbg_get_projectile_shatmult(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {string}
     */
    get ship() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_projectile_ship(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {number}
     */
    get wb() {
        const ret = wasm.__wbg_get_projectile_wb(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get wbsave() {
        const ret = wasm.__wbg_get_projectile_wbsave(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get wchwt() {
        const ret = wasm.__wbg_get_projectile_wchwt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {boolean}
     */
    get wrmv() {
        const ret = wasm.__wbg_get_projectile_wrmv(this.__wbg_ptr);
        return ret !== 0;
    }
    /**
     * @returns {number}
     */
    get wt() {
        const ret = wasm.__wbg_get_projectile_wt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get wtsave() {
        const ret = wasm.__wbg_get_projectile_wtsave(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get wwt() {
        const ret = wasm.__wbg_get_projectile_wwt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set bend(arg0) {
        wasm.__wbg_set_projectile_bend(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set caphdloss(arg0) {
        wasm.__wbg_set_projectile_caphdloss(this.__wbg_ptr, arg0);
    }
    /**
     * @param {boolean} arg0
     */
    set caphdrmv(arg0) {
        wasm.__wbg_set_projectile_caphdrmv(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set d(arg0) {
        wasm.__wbg_set_projectile_d(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set den(arg0) {
        wasm.__wbg_set_projectile_den(this.__wbg_ptr, arg0);
    }
    /**
     * @param {string} arg0
     */
    set description(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_projectile_description(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {string} arg0
     */
    set drag_profile(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_projectile_drag_profile(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {number} arg0
     */
    set form_factor(arg0) {
        wasm.__wbg_set_projectile_form_factor(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set hard(arg0) {
        wasm.__wbg_set_projectile_hard(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set lcmod(arg0) {
        wasm.__wbg_set_projectile_lcmod(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set muzzle_velocity(arg0) {
        wasm.__wbg_set_projectile_muzzle_velocity(this.__wbg_ptr, arg0);
    }
    /**
     * @param {string} arg0
     */
    set nation(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_projectile_nation(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {number} arg0
     */
    set ndap(arg0) {
        wasm.__wbg_set_projectile_ndap(this.__wbg_ptr, arg0);
    }
    /**
     * @param {ProjectileProps} arg0
     */
    set props(arg0) {
        _assertClass(arg0, ProjectileProps);
        var ptr0 = arg0.__destroy_into_raw();
        wasm.__wbg_set_projectile_props(this.__wbg_ptr, ptr0);
    }
    /**
     * @param {number} arg0
     */
    set shatmult(arg0) {
        wasm.__wbg_set_projectile_shatmult(this.__wbg_ptr, arg0);
    }
    /**
     * @param {string} arg0
     */
    set ship(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_projectile_ship(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {number} arg0
     */
    set wb(arg0) {
        wasm.__wbg_set_projectile_wb(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set wbsave(arg0) {
        wasm.__wbg_set_projectile_wbsave(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set wchwt(arg0) {
        wasm.__wbg_set_projectile_wchwt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {boolean} arg0
     */
    set wrmv(arg0) {
        wasm.__wbg_set_projectile_wrmv(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set wt(arg0) {
        wasm.__wbg_set_projectile_wt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set wtsave(arg0) {
        wasm.__wbg_set_projectile_wtsave(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set wwt(arg0) {
        wasm.__wbg_set_projectile_wwt(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) Projectile.prototype[Symbol.dispose] = Projectile.prototype.free;

export class ProjectileProps {
    static __wrap(ptr) {
        const obj = Object.create(ProjectileProps.prototype);
        obj.__wbg_ptr = ptr;
        ProjectilePropsFinalization.register(obj, obj.__wbg_ptr, obj);
        return obj;
    }
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        ProjectilePropsFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_projectileprops_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get aed() {
        const ret = wasm.__wbg_get_projectileprops_aed(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ald() {
        const ret = wasm.__wbg_get_projectileprops_ald(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get apcap() {
        const ret = wasm.__wbg_get_projectileprops_apcap(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get bed() {
        const ret = wasm.__wbg_get_projectileprops_bed(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get bend() {
        const ret = wasm.__wbg_get_projectileprops_bend(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get bld() {
        const ret = wasm.__wbg_get_projectileprops_bld(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get braak() {
        const ret = wasm.__wbg_get_projectileprops_braak(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get braik() {
        const ret = wasm.__wbg_get_projectileprops_braik(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get caphd() {
        const ret = wasm.__wbg_get_projectileprops_caphd(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get cardonald() {
        const ret = wasm.__wbg_get_projectileprops_cardonald(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ced() {
        const ret = wasm.__wbg_get_projectileprops_ced(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get cld() {
        const ret = wasm.__wbg_get_projectileprops_cld(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get critagl() {
        const ret = wasm.__wbg_get_projectileprops_critagl(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {string}
     */
    get description() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_projectileprops_description(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {number}
     */
    get ltcase() {
        const ret = wasm.__wbg_get_projectileprops_ltcase(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {string}
     */
    get nation() {
        let deferred1_0;
        let deferred1_1;
        try {
            const ret = wasm.__wbg_get_projectileprops_nation(this.__wbg_ptr);
            deferred1_0 = ret[0];
            deferred1_1 = ret[1];
            return getStringFromWasm0(ret[0], ret[1]);
        } finally {
            wasm.__wbindgen_free(deferred1_0, deferred1_1, 1);
        }
    }
    /**
     * @returns {number}
     */
    get nsdamagl() {
        const ret = wasm.__wbg_get_projectileprops_nsdamagl(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get pdam() {
        const ret = wasm.__wbg_get_projectileprops_pdam(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get plim() {
        const ret = wasm.__wbg_get_projectileprops_plim(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get shatres() {
        const ret = wasm.__wbg_get_projectileprops_shatres(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set aed(arg0) {
        wasm.__wbg_set_projectileprops_aed(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ald(arg0) {
        wasm.__wbg_set_projectileprops_ald(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set apcap(arg0) {
        wasm.__wbg_set_projectileprops_apcap(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set bed(arg0) {
        wasm.__wbg_set_projectileprops_bed(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set bend(arg0) {
        wasm.__wbg_set_projectileprops_bend(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set bld(arg0) {
        wasm.__wbg_set_projectileprops_bld(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set braak(arg0) {
        wasm.__wbg_set_projectileprops_braak(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set braik(arg0) {
        wasm.__wbg_set_projectileprops_braik(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set caphd(arg0) {
        wasm.__wbg_set_projectileprops_caphd(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set cardonald(arg0) {
        wasm.__wbg_set_projectileprops_cardonald(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ced(arg0) {
        wasm.__wbg_set_projectileprops_ced(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set cld(arg0) {
        wasm.__wbg_set_projectileprops_cld(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set critagl(arg0) {
        wasm.__wbg_set_projectileprops_critagl(this.__wbg_ptr, arg0);
    }
    /**
     * @param {string} arg0
     */
    set description(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_projectileprops_description(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {number} arg0
     */
    set ltcase(arg0) {
        wasm.__wbg_set_projectileprops_ltcase(this.__wbg_ptr, arg0);
    }
    /**
     * @param {string} arg0
     */
    set nation(arg0) {
        const ptr0 = passStringToWasm0(arg0, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
        const len0 = WASM_VECTOR_LEN;
        wasm.__wbg_set_projectileprops_nation(this.__wbg_ptr, ptr0, len0);
    }
    /**
     * @param {number} arg0
     */
    set nsdamagl(arg0) {
        wasm.__wbg_set_projectileprops_nsdamagl(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set pdam(arg0) {
        wasm.__wbg_set_projectileprops_pdam(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set plim(arg0) {
        wasm.__wbg_set_projectileprops_plim(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set shatres(arg0) {
        wasm.__wbg_set_projectileprops_shatres(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) ProjectileProps.prototype[Symbol.dispose] = ProjectileProps.prototype.free;

export class RangePenetration {
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        RangePenetrationFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_rangepenetration_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get ob() {
        const ret = wasm.__wbg_get_rangepenetration_ob(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get penetration() {
        const ret = wasm.__wbg_get_rangepenetration_penetration(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get range() {
        const ret = wasm.__wbg_get_rangepenetration_range(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vs() {
        const ret = wasm.__wbg_get_rangepenetration_vs(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set ob(arg0) {
        wasm.__wbg_set_rangepenetration_ob(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set penetration(arg0) {
        wasm.__wbg_set_rangepenetration_penetration(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set range(arg0) {
        wasm.__wbg_set_rangepenetration_range(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vs(arg0) {
        wasm.__wbg_set_rangepenetration_vs(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) RangePenetration.prototype[Symbol.dispose] = RangePenetration.prototype.free;

export class TrajectoryPoint {
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        TrajectoryPointFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_trajectorypoint_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get ao() {
        const ret = wasm.__wbg_get_trajectorypoint_ao(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get ld() {
        const ret = wasm.__wbg_get_trajectorypoint_ld(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get rg() {
        const ret = wasm.__wbg_get_trajectorypoint_rg(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get tt() {
        const ret = wasm.__wbg_get_trajectorypoint_tt(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get vo() {
        const ret = wasm.__wbg_get_trajectorypoint_vo(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set ao(arg0) {
        wasm.__wbg_set_trajectorypoint_ao(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set ld(arg0) {
        wasm.__wbg_set_trajectorypoint_ld(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set rg(arg0) {
        wasm.__wbg_set_trajectorypoint_rg(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set tt(arg0) {
        wasm.__wbg_set_trajectorypoint_tt(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set vo(arg0) {
        wasm.__wbg_set_trajectorypoint_vo(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) TrajectoryPoint.prototype[Symbol.dispose] = TrajectoryPoint.prototype.free;

export class Vec2D {
    static __wrap(ptr) {
        const obj = Object.create(Vec2D.prototype);
        obj.__wbg_ptr = ptr;
        Vec2DFinalization.register(obj, obj.__wbg_ptr, obj);
        return obj;
    }
    static __unwrap(jsValue) {
        if (!(jsValue instanceof Vec2D)) {
            return 0;
        }
        return jsValue.__destroy_into_raw();
    }
    __destroy_into_raw() {
        const ptr = this.__wbg_ptr;
        this.__wbg_ptr = 0;
        Vec2DFinalization.unregister(this);
        return ptr;
    }
    free() {
        const ptr = this.__destroy_into_raw();
        wasm.__wbg_vec2d_free(ptr, 0);
    }
    /**
     * @returns {number}
     */
    get k() {
        const ret = wasm.__wbg_get_vec2d_k(this.__wbg_ptr);
        return ret;
    }
    /**
     * @returns {number}
     */
    get m() {
        const ret = wasm.__wbg_get_vec2d_m(this.__wbg_ptr);
        return ret;
    }
    /**
     * @param {number} arg0
     */
    set k(arg0) {
        wasm.__wbg_set_vec2d_k(this.__wbg_ptr, arg0);
    }
    /**
     * @param {number} arg0
     */
    set m(arg0) {
        wasm.__wbg_set_vec2d_m(this.__wbg_ptr, arg0);
    }
}
if (Symbol.dispose) Vec2D.prototype[Symbol.dispose] = Vec2D.prototype.free;

/**
 * @param {any} armr
 * @param {any} proj
 * @param {any} params
 * @returns {any}
 */
export function calc_ob_pen(armr, proj, params) {
    const ret = wasm.calc_ob_pen(armr, proj, params);
    if (ret[2]) {
        throw takeFromExternrefTable0(ret[1]);
    }
    return takeFromExternrefTable0(ret[0]);
}

/**
 * @param {any} armr
 * @param {any} proj
 * @param {any} params
 * @returns {any}
 */
export function calc_pen_ranges(armr, proj, params) {
    const ret = wasm.calc_pen_ranges(armr, proj, params);
    if (ret[2]) {
        throw takeFromExternrefTable0(ret[1]);
    }
    return takeFromExternrefTable0(ret[0]);
}

/**
 * @returns {any}
 */
export function get_armor() {
    const ret = wasm.get_armor();
    if (ret[2]) {
        throw takeFromExternrefTable0(ret[1]);
    }
    return takeFromExternrefTable0(ret[0]);
}

/**
 * @returns {any}
 */
export function get_drag_tables() {
    const ret = wasm.get_drag_tables();
    if (ret[2]) {
        throw takeFromExternrefTable0(ret[1]);
    }
    return takeFromExternrefTable0(ret[0]);
}

/**
 * @returns {any}
 */
export function get_projectile_props() {
    const ret = wasm.get_projectile_props();
    if (ret[2]) {
        throw takeFromExternrefTable0(ret[1]);
    }
    return takeFromExternrefTable0(ret[0]);
}

/**
 * @returns {any}
 */
export function get_projectiles() {
    const ret = wasm.get_projectiles();
    if (ret[2]) {
        throw takeFromExternrefTable0(ret[1]);
    }
    return takeFromExternrefTable0(ret[0]);
}

/**
 * @param {any} armr
 * @param {any} proj
 * @returns {any}
 */
export function run_preset(armr, proj) {
    const ret = wasm.run_preset(armr, proj);
    if (ret[2]) {
        throw takeFromExternrefTable0(ret[1]);
    }
    return takeFromExternrefTable0(ret[0]);
}
function __wbg_get_imports() {
    const import0 = {
        __proto__: null,
        __wbg_Error_208446807d0d1e30: function(arg0, arg1) {
            const ret = Error(getStringFromWasm0(arg0, arg1));
            return ret;
        },
        __wbg_String_8564e559799eccda: function(arg0, arg1) {
            const ret = String(arg1);
            const ptr1 = passStringToWasm0(ret, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
            const len1 = WASM_VECTOR_LEN;
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 1, len1, true);
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 0, ptr1, true);
        },
        __wbg___wbindgen_bigint_get_as_i64_11da4b52cd0aedef: function(arg0, arg1) {
            const v = arg1;
            const ret = typeof(v) === 'bigint' ? v : undefined;
            getDataViewMemory0().setBigInt64((arg0 >>> 0) + 8 * 1, isLikeNone(ret) ? BigInt(0) : ret, true);
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 0, !isLikeNone(ret), true);
        },
        __wbg___wbindgen_boolean_get_4f1baf9a00be3c74: function(arg0) {
            const v = arg0;
            const ret = typeof(v) === 'boolean' ? v : undefined;
            return isLikeNone(ret) ? 0xFFFFFF : ret ? 1 : 0;
        },
        __wbg___wbindgen_debug_string_f249a2a76caa9a55: function(arg0, arg1) {
            const ret = debugString(arg1);
            const ptr1 = passStringToWasm0(ret, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
            const len1 = WASM_VECTOR_LEN;
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 1, len1, true);
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 0, ptr1, true);
        },
        __wbg___wbindgen_in_3f58a9d3b3a7eed2: function(arg0, arg1) {
            const ret = arg0 in arg1;
            return ret;
        },
        __wbg___wbindgen_is_bigint_5fa10641e039d3ef: function(arg0) {
            const ret = typeof(arg0) === 'bigint';
            return ret;
        },
        __wbg___wbindgen_is_function_741ff2bb612836f5: function(arg0) {
            const ret = typeof(arg0) === 'function';
            return ret;
        },
        __wbg___wbindgen_is_object_8b968c3ab8e96595: function(arg0) {
            const val = arg0;
            const ret = typeof(val) === 'object' && val !== null;
            return ret;
        },
        __wbg___wbindgen_is_string_fc456fee5d3317de: function(arg0) {
            const ret = typeof(arg0) === 'string';
            return ret;
        },
        __wbg___wbindgen_jsval_eq_38d7bfbe4cc84039: function(arg0, arg1) {
            const ret = arg0 === arg1;
            return ret;
        },
        __wbg___wbindgen_jsval_loose_eq_b2f214e2e4b30e36: function(arg0, arg1) {
            const ret = arg0 == arg1;
            return ret;
        },
        __wbg___wbindgen_number_get_934b640d0889af78: function(arg0, arg1) {
            const obj = arg1;
            const ret = typeof(obj) === 'number' ? obj : undefined;
            getDataViewMemory0().setFloat64((arg0 >>> 0) + 8 * 1, isLikeNone(ret) ? 0 : ret, true);
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 0, !isLikeNone(ret), true);
        },
        __wbg___wbindgen_string_get_7ce8eee7fd327545: function(arg0, arg1) {
            const obj = arg1;
            const ret = typeof(obj) === 'string' ? obj : undefined;
            var ptr1 = isLikeNone(ret) ? 0 : passStringToWasm0(ret, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
            var len1 = WASM_VECTOR_LEN;
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 1, len1, true);
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 0, ptr1, true);
        },
        __wbg___wbindgen_throw_4c88d8bf264fd984: function(arg0, arg1) {
            throw new Error(getStringFromWasm0(arg0, arg1));
        },
        __wbg_call_40b008ba32f73991: function() { return handleError(function (arg0, arg1) {
            const ret = arg0.call(arg1);
            return ret;
        }, arguments); },
        __wbg_done_57e08d0be6e30c02: function(arg0) {
            const ret = arg0.done;
            return ret;
        },
        __wbg_entries_7bb1459bd9b5c2b9: function(arg0) {
            const ret = Object.entries(arg0);
            return ret;
        },
        __wbg_error_757e9472f8410341: function(arg0, arg1) {
            let deferred0_0;
            let deferred0_1;
            try {
                deferred0_0 = arg0;
                deferred0_1 = arg1;
                console.error(getStringFromWasm0(arg0, arg1));
            } finally {
                wasm.__wbindgen_free(deferred0_0, deferred0_1, 1);
            }
        },
        __wbg_get_635eea311fa1a291: function() { return handleError(function (arg0, arg1) {
            const ret = Reflect.get(arg0, arg1);
            return ret;
        }, arguments); },
        __wbg_get_d7176cfb76d71114: function(arg0, arg1) {
            const ret = arg0[arg1 >>> 0];
            return ret;
        },
        __wbg_get_unchecked_e6325ad374eff861: function(arg0, arg1) {
            const ret = arg0[arg1 >>> 0];
            return ret;
        },
        __wbg_instanceof_ArrayBuffer_12cdaa4161423e6b: function(arg0) {
            let result;
            try {
                result = arg0 instanceof ArrayBuffer;
            } catch (_) {
                result = false;
            }
            const ret = result;
            return ret;
        },
        __wbg_instanceof_Map_0b4fc8b62e73f163: function(arg0) {
            let result;
            try {
                result = arg0 instanceof Map;
            } catch (_) {
                result = false;
            }
            const ret = result;
            return ret;
        },
        __wbg_instanceof_Uint8Array_d7aeb0dcb3108fea: function(arg0) {
            let result;
            try {
                result = arg0 instanceof Uint8Array;
            } catch (_) {
                result = false;
            }
            const ret = result;
            return ret;
        },
        __wbg_isArray_bcf1376d0d732d08: function(arg0) {
            const ret = Array.isArray(arg0);
            return ret;
        },
        __wbg_isSafeInteger_1a35ba4d31e71d38: function(arg0) {
            const ret = Number.isSafeInteger(arg0);
            return ret;
        },
        __wbg_iterator_e4c5e8f68ada7b58: function() {
            const ret = Symbol.iterator;
            return ret;
        },
        __wbg_length_186163212ffe79c3: function(arg0) {
            const ret = arg0.length;
            return ret;
        },
        __wbg_length_b03a0fabb109b1e9: function(arg0) {
            const ret = arg0.length;
            return ret;
        },
        __wbg_log_ff86bbb34c295e21: function(arg0) {
            console.log(arg0);
        },
        __wbg_new_13de428334042d26: function(arg0) {
            const ret = new Uint8Array(arg0);
            return ret;
        },
        __wbg_new_37eb45aaf5eeb820: function() {
            const ret = new Array();
            return ret;
        },
        __wbg_new_7075786089b89c5e: function() {
            const ret = new Map();
            return ret;
        },
        __wbg_new_bb74001155cb8ca8: function() {
            const ret = new Error();
            return ret;
        },
        __wbg_new_cd4348290afae586: function() {
            const ret = new Object();
            return ret;
        },
        __wbg_next_178c1651c11432b3: function(arg0) {
            const ret = arg0.next;
            return ret;
        },
        __wbg_next_af5ac6a08bb0a717: function() { return handleError(function (arg0) {
            const ret = arg0.next();
            return ret;
        }, arguments); },
        __wbg_prototypesetcall_13162965d1fe7aa3: function(arg0, arg1, arg2) {
            Uint8Array.prototype.set.call(getArrayU8FromWasm0(arg0, arg1), arg2);
        },
        __wbg_set_8282f7e0d2d01336: function(arg0, arg1, arg2) {
            const ret = arg0.set(arg1, arg2);
            return ret;
        },
        __wbg_set_d2d33b52458e984a: function(arg0, arg1, arg2) {
            arg0[arg1 >>> 0] = arg2;
        },
        __wbg_set_e4b9a833d288759a: function(arg0, arg1, arg2) {
            arg0[arg1] = arg2;
        },
        __wbg_stack_575c4e0918581b9c: function(arg0, arg1) {
            const ret = arg1.stack;
            const ptr1 = passStringToWasm0(ret, wasm.__wbindgen_malloc, wasm.__wbindgen_realloc);
            const len1 = WASM_VECTOR_LEN;
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 1, len1, true);
            getDataViewMemory0().setInt32((arg0 >>> 0) + 4 * 0, ptr1, true);
        },
        __wbg_value_e0f328965e184931: function(arg0) {
            const ret = arg0.value;
            return ret;
        },
        __wbg_vec2d_new: function(arg0) {
            const ret = Vec2D.__wrap(arg0);
            return ret;
        },
        __wbg_vec2d_unwrap: function(arg0) {
            const ret = Vec2D.__unwrap(arg0);
            return ret;
        },
        __wbindgen_generic_0000000000000001: function(arg0) {
            // Cast intrinsic for `F64 -> Externref`.
            const ret = arg0;
            return ret;
        },
        __wbindgen_generic_0000000000000002: function(arg0) {
            // Cast intrinsic for `I64 -> Externref`.
            const ret = arg0;
            return ret;
        },
        __wbindgen_generic_0000000000000003: function(arg0, arg1) {
            // Cast intrinsic for `Ref(String) -> Externref`.
            const ret = getStringFromWasm0(arg0, arg1);
            return ret;
        },
        __wbindgen_generic_0000000000000004: function(arg0) {
            // Cast intrinsic for `U64 -> Externref`.
            const ret = BigInt.asUintN(64, arg0);
            return ret;
        },
        __wbindgen_init_externref_table: function() {
            const table = wasm.__wbindgen_externrefs;
            table.set(0, undefined);
            table.set(1024, undefined);
            table.set(1025, null);
            table.set(1026, true);
            table.set(1027, false);
        },
    };
    return {
        __proto__: null,
        "./facehasm_bg.js": import0,
    };
}

const ArmorFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_armor_free(ptr, 1));
const ArmorPropsFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_armorprops_free(ptr, 1));
const BallisticEnvironmentFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_ballisticenvironment_free(ptr, 1));
const DragTableFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_dragtable_free(ptr, 1));
const ExteriorBallisticsFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_exteriorballistics_free(ptr, 1));
const FaceHard80Finalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_facehard80_free(ptr, 1));
const ProjectileFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_projectile_free(ptr, 1));
const ProjectilePropsFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_projectileprops_free(ptr, 1));
const RangePenetrationFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_rangepenetration_free(ptr, 1));
const TrajectoryPointFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_trajectorypoint_free(ptr, 1));
const Vec2DFinalization = (typeof FinalizationRegistry === 'undefined')
    ? { register: () => {}, unregister: () => {} }
    : new FinalizationRegistry(ptr => wasm.__wbg_vec2d_free(ptr, 1));

function addToExternrefTable0(obj) {
    const idx = wasm.__externref_table_alloc();
    wasm.__wbindgen_externrefs.set(idx, obj);
    return idx;
}

function _assertClass(instance, klass) {
    if (!(instance instanceof klass)) {
        throw new Error(`expected instance of ${klass.name}`);
    }
}

function debugString(val) {
    switch (typeof val) {
        // primitive types
        case 'number':
        case 'boolean':
        case 'undefined':
        return `${val}`;
        case 'string':
        return JSON.stringify(val);
        case 'bigint':
        return `${val}n`;
        case 'symbol':
        return val.description !== undefined
            ? `Symbol(${val.description})`
            : 'Symbol';
        case 'function':
        return typeof val.name === 'string' && val.name !== ''
            ? `Function(${val.name})`
            : 'Function';
        case 'object': {
            if (val === null) {
                return 'null';
            }
            // objects
            if (Array.isArray(val)) {
                return '[' + Array.from(val, debugString).join(', ') + ']';
            }
            // errors
            if (val instanceof Error) {
                return `${val.name}: ${val.message}\n${val.stack}`;
            }

            const toStringOutput = toString.call(val);
            // Test for built-in
            const className = /\[object ([^\]]+)\]/.exec(toStringOutput)?.[1];

            // Failed to match the standard '[object ClassName]'
            if (className === undefined) {
                return toStringOutput;
            }
            if (className === 'Object') {
                // we're a user defined class or Object
                // JSON.stringify avoids problems with cycles, and is generally much
                // easier than looping through ownProperties of `val`.
                try {
                    return 'Object(' + JSON.stringify(val) + ')';
                } catch (_) {
                    return 'Object';
                }
            }
            // TODO we could test for more things here, like `Set`s and `Map`s.
            return className;
        }
        // Per MDN: 'This list of values is exhaustive.'
        // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof#description
    }
}

function getArrayJsValueFromWasm0(ptr, len) {
    ptr = ptr >>> 0;
    const mem = getDataViewMemory0();
    const result = [];
    for (let i = ptr; i < ptr + 4 * len; i += 4) {
        result.push(wasm.__wbindgen_externrefs.get(mem.getUint32(i, true)));
    }
    wasm.__externref_drop_slice(ptr, len);
    return result;
}

function getArrayU8FromWasm0(ptr, len) {
    ptr = ptr >>> 0;
    return getUint8ArrayMemory0().subarray(ptr / 1, ptr / 1 + len);
}

let cachedDataViewMemory0 = null;
function getDataViewMemory0() {
    if (cachedDataViewMemory0 === null || cachedDataViewMemory0.buffer.detached === true || (cachedDataViewMemory0.buffer.detached === undefined && cachedDataViewMemory0.buffer !== wasm.memory.buffer)) {
        cachedDataViewMemory0 = new DataView(wasm.memory.buffer);
    }
    return cachedDataViewMemory0;
}

function getStringFromWasm0(ptr, len) {
    ptr = ptr >>> 0;
    return decodeText(getUint8ArrayMemory0().subarray(ptr, ptr + len));
}

let cachedUint8ArrayMemory0 = null;
function getUint8ArrayMemory0() {
    if (cachedUint8ArrayMemory0 === null || cachedUint8ArrayMemory0.byteLength === 0) {
        cachedUint8ArrayMemory0 = new Uint8Array(wasm.memory.buffer);
    }
    return cachedUint8ArrayMemory0;
}

function handleError(f, args) {
    try {
        return f.apply(this, args);
    } catch (e) {
        const idx = addToExternrefTable0(e);
        wasm.__wbindgen_exn_store(idx);
    }
}

function isLikeNone(x) {
    return x === undefined || x === null;
}

function passArrayJsValueToWasm0(array, malloc) {
    const ptr = malloc(array.length * 4, 4) >>> 0;
    for (let i = 0; i < array.length; i++) {
        const add = addToExternrefTable0(array[i]);
        getDataViewMemory0().setUint32(ptr + 4 * i, add, true);
    }
    WASM_VECTOR_LEN = array.length;
    return ptr;
}

function passStringToWasm0(arg, malloc, realloc) {
    if (realloc === undefined) {
        const buf = cachedTextEncoder.encode(arg);
        const ptr = malloc(buf.length, 1) >>> 0;
        getUint8ArrayMemory0().subarray(ptr, ptr + buf.length).set(buf);
        WASM_VECTOR_LEN = buf.length;
        return ptr;
    }

    let len = arg.length;
    let ptr = malloc(len, 1) >>> 0;

    const mem = getUint8ArrayMemory0();

    let offset = 0;

    for (; offset < len; offset++) {
        const code = arg.charCodeAt(offset);
        if (code > 0x7F) break;
        mem[ptr + offset] = code;
    }
    if (offset !== len) {
        if (offset !== 0) {
            arg = arg.slice(offset);
        }
        ptr = realloc(ptr, len, len = offset + arg.length * 3, 1) >>> 0;
        const view = getUint8ArrayMemory0().subarray(ptr + offset, ptr + len);
        const ret = cachedTextEncoder.encodeInto(arg, view);

        offset += ret.written;
        ptr = realloc(ptr, len, offset, 1) >>> 0;
    }

    WASM_VECTOR_LEN = offset;
    return ptr;
}

function takeFromExternrefTable0(idx) {
    const value = wasm.__wbindgen_externrefs.get(idx);
    wasm.__externref_table_dealloc(idx);
    return value;
}

let cachedTextDecoder = new TextDecoder('utf-8', { ignoreBOM: true });
cachedTextDecoder.decode();
const MAX_SAFARI_DECODE_BYTES = 2146435072;
let numBytesDecoded = 0;
function decodeText(bytes) {
    numBytesDecoded += bytes.length;
    if (numBytesDecoded >= MAX_SAFARI_DECODE_BYTES) {
        cachedTextDecoder = new TextDecoder('utf-8', { ignoreBOM: true });
        cachedTextDecoder.decode();
        numBytesDecoded = bytes.length;
    }
    return cachedTextDecoder.decode(bytes);
}

const cachedTextEncoder = new TextEncoder();

if (!('encodeInto' in cachedTextEncoder)) {
    cachedTextEncoder.encodeInto = function (arg, view) {
        const buf = cachedTextEncoder.encode(arg);
        view.set(buf);
        return {
            read: arg.length,
            written: buf.length
        };
    };
}

let WASM_VECTOR_LEN = 0;

let wasmModule, wasmInstance, wasm;
function __wbg_finalize_init(instance, module) {
    wasmInstance = instance;
    wasm = instance.exports;
    wasmModule = module;
    cachedDataViewMemory0 = null;
    cachedUint8ArrayMemory0 = null;
    wasm.__wbindgen_start();
    return wasm;
}

async function __wbg_load(module, imports) {
    if (typeof Response === 'function' && module instanceof Response) {
        if (!module.ok) {
            throw new Error(`failed to fetch Wasm: ${module.status} ${module.statusText} fetching '${module.url}'`);
        }

        if (typeof WebAssembly.instantiateStreaming === 'function') {
            try {
                return await WebAssembly.instantiateStreaming(module, imports);
            } catch (e) {
                const validResponse = expectedResponseType(module.type);

                if (validResponse && module.headers.get('Content-Type') !== 'application/wasm') {
                    console.warn("`WebAssembly.instantiateStreaming` failed because your server does not serve Wasm with `application/wasm` MIME type. Falling back to `WebAssembly.instantiate` which is slower. Original error:\n", e);

                } else { throw e; }
            }
        }

        const bytes = await module.arrayBuffer();
        return await WebAssembly.instantiate(bytes, imports);
    } else {
        const instance = await WebAssembly.instantiate(module, imports);

        if (instance instanceof WebAssembly.Instance) {
            return { instance, module };
        } else {
            return instance;
        }
    }

    function expectedResponseType(type) {
        switch (type) {
            case 'basic': case 'cors': case 'default': return true;
        }
        return false;
    }
}

function initSync(module) {
    if (wasm !== undefined) return wasm;


    if (module !== undefined) {
        if (Object.getPrototypeOf(module) === Object.prototype) {
            ({module} = module)
        } else {
            console.warn('using deprecated parameters for `initSync()`; pass a single object instead')
        }
    }

    const imports = __wbg_get_imports();
    if (!(module instanceof WebAssembly.Module)) {
        module = new WebAssembly.Module(module);
    }
    const instance = new WebAssembly.Instance(module, imports);
    return __wbg_finalize_init(instance, module);
}

let __wbg_init_promise;
async function __wbg_init(module_or_path) {
    if (wasm !== undefined) return wasm;
    if (__wbg_init_promise === undefined) {
        __wbg_init_promise = __wbg_init_once(module_or_path);
        __wbg_init_promise.catch(() => { __wbg_init_promise = undefined; });
    }
    return __wbg_init_promise;
}

async function __wbg_init_once(module_or_path) {

    if (module_or_path !== undefined) {
        if (Object.getPrototypeOf(module_or_path) === Object.prototype) {
            ({module_or_path} = module_or_path)
        } else {
            console.warn('using deprecated parameters for the initialization function; pass a single object instead')
        }
    }

    if (module_or_path === undefined) {
        module_or_path = new URL('facehasm_bg.wasm', import.meta.url);
    }
    const imports = __wbg_get_imports();

    if (typeof module_or_path === 'string' || (typeof Request === 'function' && module_or_path instanceof Request) || (typeof URL === 'function' && module_or_path instanceof URL)) {
        module_or_path = fetch(module_or_path);
    }

    const { instance, module } = await __wbg_load(await module_or_path, imports);

    return __wbg_finalize_init(instance, module);
}

export { initSync, __wbg_init as default };
