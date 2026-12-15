import math
from facehard.calculations import (
    armor_info, calc_sc, calc_m_mshat, deflection_logic, post_impact_calc, damage_logic,
    calc_vlmt, calc_vitru, calc_vdf, modify_vdf, nosedam_logic, shatrdam_logic,
    shtrmult_select, promod_calc, plug_calc, face_calc, shatter_logic, calc_ap_cap
)
from facehard.constants import DEG_TO_RAD, M, MS, VXP, VDFSTDWW1, VDFSTDWW2, VDFHARVEY, VDFBRK
from facehard.projectiles.projectiles import Temporary


class FaceHard80:
    def __init__(self):
        self.reset()

    def reset(self):
        #  Original state variables in all-lowercase (FH80MAIN.BAS lines 69-99)
        self.nation = 0
        self.proj = 0
        self.armr = 0
        self.sc = 0.0
        self.d = 0.0
        self.pentp = 0
        self.q = 1.0
        self.qdam = 1.0
        self.ub = 65  # AVERAGE FRACTIONAL THICKNESS OF PLATE'S UNHARDENED BACK LAYER
        self.cartwl = 0
        self.cmpnd = 0
        self.softshat = 0
        self.thnchl = 0
        self.ta = 0.0
        self.tpcal = 0.0
        self.thin = 0.0
        self.truthin = 0.0
        self.td = 0.0
        self.shat = 0
        self.cart = 0
        self.vs = 0.0
        self.ob = 0.0
        self.obrad = 0.0
        self.ex = 0.0
        self.exrad = 0.0
        self.vlmt = 0.0
        self.vlshat = 0.0
        self.vltru = 0.0
        self.vitru = 0.0
        self.normplugwt = 0.0
        self.deltaplugwt = 0.0
        self.totplugwt = 0.0
        self.apcap = 2
        self.ltcase = 0
        self.plim = 1.0
        self.pdam = 1.0
        self.ald = 0.0
        self.bld = 0.0
        self.cld = 0.0
        self.aed = -1
        self.bed = -1
        self.ced = -1
        self.brk = 0
        self.nsbrk = 0
        self.bdydm = 0
        self.bend = 0
        self.wt = 0.0
        self.wb = 0.0
        self.vhshat = 0.0
        self.penflg = 0
        self.vldam = 0.0
        self.vhdam = 0.0
        self.vhol = 0.0
        self.vebl = 0.0
        self.thkthn = 0
        self.vr = 0.0
        self.vrpr = -1.0
        self.vrshatns = 0.0
        self.shatres = 0
        self.critagl = 0.0
        self.nsdamagl = 0.0
        self.braak = 0
        self.braik = 0
        self.vdfusedpr = 0.1
        self.shatvdfpr = 0.2
        self.nsshat = 0
        self.hard = 0
        self.ob45 = 0.0
        self.sncsmax = 0.5
        self.vlexrev = 0.0
        self.vhexrev = 0.0
        self.maxdiff = 20.0
        self.tothnflg = 0
        self.crvflag = 0
        self.crvrl = 0
        self.vnoshatmax = 0.0
        self.vdfstd = 0.0
        self.vdfused = 0.0
        self.vdfbnd = 0.0
        self.vdfbrk = VDFBRK
        self.vlnd = 0.0
        self.vhnd = 0.0
        self.vhshatmax = 0.0
        self.vlshatmax = 0.0
        self.shatvdf = 0.0
        self.obcrit = -1.0
        self.vscrit = 0.0
        self.vscheck = -1.0
        self.polmod = 1.0
        self.poimod = 1.0
        self.penconst = 0.0
        self.pnl = 1.0
        self.pni = 1.0
        self.pnlpr = 1.0
        self.pnlshat = 1.0
        self.pshmax = 1.0
        self.softqpmax = 1.0
        self.vltruwk = 0.0
        self.swapflg = 0
        self.teff = 0.0
        self.mo = 1.0
        self.mshat = 1.0
        self.caphd = 0.0
        self.cardonald = 0
        self.caprmv = False  # "Has the AP Cap (and all other nose coverings) been removed? (Y/N) "
        self.wrmv = False  # "Has only the Windscreen, if any, been removed? (Y/N) "
        self.wchwt = 0.0  #  Combined Windscreen and Cap Head Weights (WCH), pounds:
        self.wwt = 0.  # Windscreen Weight (WW), pounds:
        self.max_ob = 75.

    def apply_armor(self, armor_type, ta):
        self.armr = armor_type
        self.ta = ta
        info = armor_info(armor_type, ta)
        for k, v in info.asdict().items():
            setattr(self, k, v)
        # todo: FaceHard80/FH80MAIN.BAS:292
        self.tp = self.ta * self.q
        self.tpcal = self.tp / self.d
        self.td = self.ta * self.qdam
        self.teff = self.tpcal
        
        #  Thin selection logic (FH80MAIN.BAS lines 410+), FH80SBM2.BAS: 1222,
        if self.thkthn == 1:
            self.thin = 0.35
        elif self.thkthn == 2:
            self.thin = 0.45
        else:
            self.thin = 0.55
        self.truthin = self.thin - 0.1
        self.thntp = 100 * self.truthin * self.d + .5
        self.thinprt = int(self.thntp) / 100
        self.thktp = 100 * self.thin * self.d + .5
        self.thkprt = int(self.thktp) / 100

        self.max_ob = 80 if self.tpcal < self.thin else 75
        self.softqpmax = 0.95
        if self.ta > 8.0:
            self.softqpmax = 1.0

    def apply_projectile(self, proj):
        if hasattr(proj, 'props'):
            self.nation = proj.nation
            props_dict = proj.props.asdict()
        else:
            # Fallback for old integer-based lookup if still used anywhere
            from facehard.projectiles.projectiles import get_proj_data
            props_dict = get_proj_data(self.nation, proj)

        for k, v in props_dict.items():
            setattr(self, k, v)
        # todo: FaceHard80/FH80MAIN.BAS:434
        # todo: FaceHard80/FH80MAIN.BAS:292
        self.hard = self.apcap if self.wb != self.wt else 0
        self.wtsave = self.wt
        self.caphdloss = 0.0
        self.wb = self.wb if self.wb > 0 else self.wt * 0.95
        self.wbsave = self.wb

    def calc_ap_cap(self,):
        if (self.apcap > 0) and (self.caphd != 1) and (self.wt > self.wb) and self.caprmv:
            self.wt = self.wb
        if self.caphd > 0:
            if self.caphdrmv:
                if self.caphd == 1:
                    self.wt = self.wb
                else:
                    self.wt = self.wt - self.wchwt
        else:
            if self.apcap <= 0 and self.wt > self.wb and self.caprmv:
                self.wt = self.wb
                self.hard = 0
            if self.wt > self.wb:
                wdiff = self.wt - self.wb
                if self.wrmv:
                    if self.wwt > wdiff or ((self.apcap != 0) and (self.wwt==wdiff)):
                        self.wwt = 0
                    self.wt = self.wt - self.wwt

        # CAPGONE:
        # 'LOSS OF AP CAP ASSUMES LOSS OF ALL PROJ NOSE COVERINGS
        if self.wt == self.wb:
            # 'WHEN UNCAPPED TYPE 91 AP PROJ LOSES ITS CAP HEAD, SWITCH TO
            # '  PRE-WWI UNCAPPED AP & COMMON PROJ PARAMETERS (DEFAULT #3)
            if self.caphd == 1 and self.proj == 10:
                self.shatres = 1
                self.apcap = 0
                self.nsdamagl = 5
                self.plim = .795
                self.pdam = .7

                self.ald = .000143
                self.bld = 2.249
                self.cld = .00267
                self.critagl = 0
                self.braak = 2
                self.ltcase = 0

                self.aed = .000247
                self.bed = 2.129
                self.ced = .00172
                self.bend = 0
                self.cardonald = 0
            self.hard = 0
        else:
            self.hard = self.apcap

        # Cap head loss logic for capped Jap Type 88/91/1 proj FH80MAIN.BAS lines 442+
        if self.caphd == 2 and self.caphdrmv:  # 442+
            self.caphdloss = 0.045
            if self.ob >= 45.0:
                self.caphdloss = self.caphdloss * (math.cos(2 * (self.ob - 45.0) * DEG_TO_RAD)) ** 2
        else:
            self.caphdloss = 0.0

        self.braik = self.braak


    def calculate(self):
        if self.wb != self.wt and not self.ap_cap_loss:
            self.calc_ap_cap()

        self.obrad = self.ob * DEG_TO_RAD
        self.sc = calc_sc(self.ub, self.d, self.armr)
        
        #  FH80MAIN.BAS lines 440+ (Shatter/Deflection Init)
        self.sncsmax = 0.5  #  Approx for sin(45)*cos(45)

        self.mo, self.mshat = calc_m_mshat(self.ob, M, MS)
        
        #  FH80MAIN.BAS lines 500+ (Shatter Determination)
        self.shat, self.nsshat = shatter_logic(
            self.hard,
            self.ob,
            self.softshat,
            self.ta,
            self.d,
            self.caphd,
            self.nsdamagl,
            self.vs,
            self.obrad,
            self.cardonald,
        )
        
        if self.shat == 1:
            self.cart = 0
        else:
            self.cart = self.cartwl
        
        #  FH80MAIN.BAS lines 650+ (Penetration Quality Bonuses)
        pplus = 0.0
        if self.cmpnd == 1:
            if self.shatres == 2:
                pplus = 0.0
            elif self.braik == 2:
                pplus = 0.1
            elif self.bend == 2:
                pplus = 0.1
            else:
                pplus = 0.2
        elif self.thnchl == 1:
            if self.shatres == 2:
                pplus = 0.0
            elif self.braik == 2:
                pplus = 0.0
            elif self.bend == 2:
                pplus = 0.0
            else:
                pplus = 0.1
            
        self.pnl = self.plim - self.caphdloss
        if self.pnl < 1.0:
            self.pnl += pplus
            maxplm = self.softqpmax if abs(self.hard) == 1 else 1.0
            if self.pnl > maxplm:
                self.pnl = maxplm

        self.pni = self.pdam - self.caphdloss
        if 0 < self.pni < 1.0:
            self.pni += pplus
        if self.pni > self.pnl:
            self.pni = self.pnl
        elif self.pni < 0:
            self.pni = self.pnl

        den = (self.wt / (self.d ** 3)) ** 0.2
        self.penconst = 1.9822e-06 * self.d * self.sc * den
        
        #  FH80MAIN.BAS line 760+ (OBCRIT / CRTAPR)
        # todo: crtapr
        if self.critagl <= 0:
            self.crtapr = 0.0
        else:
            self.crtapr = self.critagl
        
        if self.critagl > 0 and self.cmpnd == 1 and self.shatres < 2:
            self.crtapr = self.critagl + 10
        if self.critagl > 0 and self.thnchl == 1:
            if self.braik != 2 and self.shatres != 2:
                self.crtapr = self.critagl + 5
            
        if self.bend == 1:
            self.obcrit = abs(self.critagl)
            if (self.softshat == 0 or self.cart > 0) and self.thnchl == 0:
                self.obcrit += (12 if self.cmpnd == 1 else 6)
        else:
            self.obcrit = -1.0
        
        #  FH80SBM1.BAS: SUB PROJQMODS
        tcal = self.teff / self.d
        self.polmod, self.poimod = promod_calc(self.ob, tcal, self.ltcase, self.ald, self.bld, self.cld, self.aed, self.bed, self.ced)
        
        #  FH80MAIN.BAS lines 800+ (PNLPR, VITRU)
        if (self.pnl < 1.0 and self.hard > 1) or self.hard == 0:
            self.pnlpr = 1.0
        elif abs(self.hard) == 1:
            self.pnlpr = self.softqpmax
        else:
            self.pnlpr = self.pnl
        
        if self.pnl > self.pnlpr:
            self.pnl = self.pnlpr
        
        #  NBL and Limits
        self.vlnd = int((self.teff * self.mo / (self.penconst * self.pnlpr)) ** VXP)
        self.vltru = (self.teff * self.mo / (self.penconst * self.pnl * self.polmod)) ** VXP
        self.vltruwk = self.vltru
        if self.plim < 0.85:
            self.vltruwk = ((self.mshat / self.mo) ** VXP) * self.vltru
            if (self.softshat != 1 and self.cmpnd == 0 and self.thnchl == 0) or \
               (self.cmpnd == 1 and pplus < 0.2) or (self.thnchl == 1 and pplus < 0.1):
                self.swapflg = 1
        
        self.vltru = int(self.vltru)
        if abs(self.vltru - self.vlnd) <= 1:
            self.vltru = self.vlnd
        
        self.vdfstd, self.vdfused, self.vdfbnd = calc_vdf(
            self.thkthn,
            self.braik,
            self.ltcase,
            self.hard,
            self.armr,
            self.bend,
            self.cardonald,
            self.ob,
            0.1
        )
        
        shatmult = shtrmult_select(
            self.armr,
            self.ta,
            self.softshat,
            self.hard,
            self.nsshat,
            self.ob
        )
        if self.ob <= 45.0:
            self.shatvdf = 1.0 / (1.0 - self.vdfstd)
        else:
            self.shatvdf = 1.0 / (1.0 - (self.vdfstd * math.cos(2 * (self.ob - 45.0) * DEG_TO_RAD) ** 8))
        
        self.vhshatmax = int((self.teff * shatmult * self.mshat / (self.penconst * 1.0)) ** VXP)
        self.vlshatmax = int(self.shatvdf * self.vhshatmax)
        self.vhshat = int(
            (self.teff * shatmult * self.mshat / (self.penconst * self.pnlshat)) ** VXP
        )
        if abs(self.vhshat - self.vhshatmax) <= 1:
            self.vhshat = self.vhshatmax
        self.vlshat = int(self.shatvdf * self.vhshat)
        
        self.vhtru, self.vhnd, self.vhshat, self.vhshatmax, self.vdfusedpr, self.shatvdfpr = modify_vdf(
            self.armr,
            self.ta,
            VDFBRK,
            self.vdfstd,
            self.vdfbnd,
            self.vdfused,
            self.vltru,
            self.vlnd,
            self.vlshat,
            self.vlshatmax,
            self.shatvdf,
            self.plim,
            self.ub,
            self.cart,
            self.softshat,
            self.vltruwk,
            self.swapflg,
            self.vhshat,
            self.vhshatmax
        )
        
        if self.pnl == self.pni and self.polmod == self.poimod:
            self.vitru = self.vltru
        else:
            self.vitru = int(
                (self.teff * self.mo / (self.penconst * self.pni * self.poimod)) ** VXP
            )
            if self.vitru < self.vltru:
                self.vitru = self.vltru
            
        self.vscrit = int(self.vhshat / (1.0 - 0.83 * self.vdfstd))
        
        #  Final Limits Selection for CLI
        self.vlmt = self.vltru if self.shat == 0 else self.vlshat
        self.vhol = self.vhtru if self.shat == 0 else self.vhshat
        self.vhdam = self.vhol
        self.vldam = self.vlmt
        self.vebl = self.vitru if self.shat == 0 else self.vlmt
        
        #  Deflection and Damage
        deflec = deflection_logic(
            self.ob,
            self.vs,
            self.vhol,
            self.vlmt,
            10.0,
            self.shat,
            self.hard,
            self.vhshat,
            self.vlshat
        )
        self.ex, self.exrad, self.penflg = deflec['ex'], deflec['exrad'], deflec['penflg']
        
        dam = damage_logic(
            self.vs,
            self.vhol,
            self.vlmt,
            self.ob,
            self.armr,
            self.shat,
            self.softshat,
            self.crvflag,
            self.plim,
            self.pdam,
            self.cardonald,
            self.bend
        )
        self.nsbrk, self.brk, self.bdydm = dam['nsbrk'], dam['brk'], dam['bdydm']
        
        self.normplugwt, self.deltaplugwt, self.totplugwt = plug_calc(
            self.shat,
            self.cart,
            self.ta,
            self.d,
            self.obrad,
            self.vs,
            self.vlmt,
            self.vlshat,
            self.vltru,
            self.tpcal,
            self.thin,
            self.truthin
        )
        
        res = post_impact_calc(
            self.vs,
            self.vhdam,
            self.vldam,
            self.wb,
            self.normplugwt,
            self.deltaplugwt,
            self.obrad,
            self.exrad,
            self.shat,
            self.vdfusedpr,
            self.shatvdfpr,
            self.nsbrk,
            self.brk
        )
        for k, v in res.items():
            if hasattr(self, k): setattr(self, k, v)
            
        return self.vlmt

    def yesno(self, prompt):
        while True:
            ans = input(prompt).strip().upper()
            if ans in ['Y', 'N']:
                return ans == 'Y'

    def input_float(self, prompt, current=None):
        while True:
            val_str = input(prompt).strip()
            if val_str == "" and current is not None:
                return current
            try:
                return float(val_str)
            except ValueError:
                print("Invalid input.")

    def run_cli(self):
        print(">>>>**** FACE-HARDENED ARMOR PENETRATION PROGRAM BY NATHAN OKUN ****<<<<")
        print("             >>>>**** VERSION 8.0 OF 8 AUGUST 2018 ****<<<<")

        while True:
            ta = self.input_float("Armor plate actual thickness (TA), inches: ", self.ta)
            
            print("\nSELECT FACE-HARDENED ARMOR PLATE TYPE:")
            print(" 1. Gruson Chilled Cast Iron")
            print(" 2. Average Compound")
            print(" 3. Harveyized Mild Steel")
            print(" 4. Harveyized Nickel-Steel")
            print(" 9. German KC n/A (Improved 1928)")
            print(" 20. US WWII Class A")
            print(" 25. Most WWII Defaults (Post-1930 KC)")
            armr = int(self.input_float("SELECTION (1-25): ", self.armr if self.armr > 0 else 25))
            self.apply_armor(armr, ta)
            
            print("\nSELECT PROJECTILE'S NATION:")
            print(" 1. UNITED STATES")
            print(" 2. GREAT BRITAIN")
            print(" 3. GERMANY")
            print(" 6. JAPAN")
            nation = int(self.input_float("SELECTION (1-8): ", self.nation if self.nation > 0 else 1))
            
            print("\nSELECT SPECIFIC PROJECTILE TYPE:")
            if nation == 1:
                print(" 1. Ave. Army/Navy Chilled Cast Iron")
                print(" 20. US WWII 16-in Mk 8 APC")
            elif nation == 3:
                print(" 8. 38cm PSGR.M.K. L/4,4 (Bismarck)")
            proj = int(self.input_float("SELECTION: ", self.proj if self.proj > 0 else 1))
            self.apply_projectile(proj)
            
            self.d = self.input_float(f"Projectile diameter (D), inches (current {self.d}): ", self.d)
            self.wt = self.input_float(f"Projectile total weight (WT), pounds (current {self.wt}): ", self.wt)
            self.wb = self.input_float(f"Projectile body weight (WB), pounds (current {self.wb}): ", self.wt * 0.95)
            
            self.ob = self.input_float("Impact obliquity (OB), degrees: ", self.ob)
            self.vs = self.input_float("Striking velocity (VS), ft/sec: ", 2500.0)
            
            vlmt = self.calculate()
            
            print(f"\n--- FINAL RESULTS ---")
            print(f"Plate Thickness, inches: Actual = {self.ta:.2f} & Effective (Q+backing) = {self.ta*self.q:.2f}")
            
            #  Original NBL/HBL/EBL nomenclature
            print(f"N1> Navy BL (NBL) (Complete Penetration) = {self.vlmt:.0f} ft/sec")
            print(f"H1> Holing BL (HBL) (Large Hole Made) = {self.vhol:.0f} ft/sec")
            
            if self.nsbrk > 0:
                print("PROJECTILE NOSE BROKE UP DURING IMPACT.")
            if self.brk > 0:
                print("PROJECTILE BODY BROKE UP DURING IMPACT.")
            
            if self.vs >= self.vlmt:
                print(f"Projectile Remaining Velocity (VRPR) = {self.vrpr:.0f} ft/sec")
            elif self.vs >= self.vhol:
                print(f"Broken piece Pen Velocity (VRSHATNS) = {self.vrshatns:.0f} ft/sec")
            else:
                print("PROJECTILE FAILED TO PENETRATE OR HOLE PLATE.")
            
            if not self.yesno("\nAnother run? (Y/N) "):
                break


    def run_preset(self, ta, armr, proj, d, wt, ob, vs, wb=None, caphdrmv=False, caprmv=False):
        self.reset()
        self.apply_armor(armr, ta)
        self.apply_projectile(proj)
        self.d = d
        self.wt = wt
        self.wb = wb if wb is not None else wt * 0.95
        self.ob = ob
        self.vs = vs
        self.caphdrmv = caphdrmv
        self.caprmv = caprmv
        return self.calculate()


if __name__ == "__main__":
    app = FaceHard80()
    x = app.run_preset(
        ta=26.5,
        armr=14,
        proj=Temporary.BR._15_IN_42_BRITISH_GREENBOY,
        d=15.0,
        wt=1910,
        ob=2,
        vs=2342,
        # wb=1680,
    )
    print(app.vlmt, app.vebl)
