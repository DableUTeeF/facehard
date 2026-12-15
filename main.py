import math
from facehard.calculations import (
    armor_info, calc_sc, calc_m_mshat, deflection_logic, post_impact_calc, damage_logic,
    calc_vlmt, calc_vitru, calc_vdf, modify_vdf, nosedam_logic, shatrdam_logic,
    shtrmult_select, promod_calc, plug_calc, face_calc, shatter_logic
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
        self.curv = False # 'CURVED-PLATE RULE CAN APPLY
        self.vnplug = 0
        self.hf = 1
        self.skipshtr = 0

    def thinselect(self):
        if self.thkthn == 1:
            self.thin = 0.35
        elif self.thkthn == 2:
            self.thin = 0.45
        else:
            self.thin = 0.55


    def apply_armor(self, armor_type, ta):
        self.armr = armor_type
        self.ta = ta
        info = armor_info(armor_type, ta)
        for k, v in info.asdict().items():
            setattr(self, k, v)
        # todo: FaceHard80/FH80MAIN.BAS:245
        self.thinselect()
        self.tp = self.ta * self.q
        self.td = self.ta * self.qdam
        self.wd, self.cmt, self.mtlback, self.nbk = 0, 0, 0, 0
        self.btp, self.qbk, self.bkeff, self.teff = 0, 0, 0, self.tp

        self.tpcal = self.tp / self.d

        #  Thin selection logic (FH80MAIN.BAS lines 410+), FH80SBM2.BAS: 1222,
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

    def shatter_logic(self,):
        shat = 0
        shatprt = 0
        cart = self.cartwl
        nsshat = 0
        tothnflg = 0  # 'SOME PLATES TOO THIN TO DAMAGE STEEL PROJ MUCH IF SET TO 1
        if ((self.td / self.d) / math.cos(self.obrad)) < .25:
            tothnflg = 1
        if (self.shatres != 2 or (self.shatres == 2 and self.hard == 1 and self.ob < 20.)) and (tothnflg == 1):
            if self.cmpnd == 1:
                self.skipshtr = 2
            else:
                self.skipshtr = 1
                self.shatprt = 1
        elif self.shatres != 2 and (self.armr == 3 or self.armr == 4):
            if (self.braik < 2) or (self.bend == 2):
                self.skipshtr = 1
                self.shatprt = 2
        elif self.cmpnd==1:
            self.skipshtr = 2
            if self.shatres == 2:
                if self.hard == 0:
                    self.shat = 1
                    self.cart = 0
                    # 'ALWAYS SHATR
                    self.skipshtr = 1
            else:
                self.skipshtr = 1
                # 'NOT IRON PROJ, SO SKIP ALL SHATR LOGIC
                self.shatprt = 3
        if self.skipshtr == 1:
            self.skipshtr = 0
            self.ironproj()
            return
        if self.skipshtr == 2:
            self.skipshtr = 0
            self.castironcmpnd()
            return

        toothick = 1 if (self.ta / self.d) >= 0.67 else 0
        if self.hard in [0, -1]:
            shat = 1
        elif self.hard == 1:
            if self.ob > 20.0 or self.softshat == 1:
                shat = 1
        elif self.hard == 3:
            if self.softshat == 1 and toothick == 1 and self.ob > 30.0:
                shat = 1
        elif self.caphd == 1 and self.hard == 2:
            shat = 1

        if shat == 1:
            if self.hard == 1 and ((self.softshat == 2 and self.cardonald < 2) or self.softshat == 1) and self.ob <= 20.0:
                nsshat = 1
            elif self.hard == -1 and self.softshat == 0 and self.ob <= 20.0:
                nsshat = 4
        self.shat, self.nsshat, self.cart = shat, nsshat, cart

        self.castironcmpnd()
        self.ironproj()
        if self.shat == 1:
            self.cart = 0

    def castironcmpnd(self):
        # todo: this block is skipped for the moment
        # IF ((OB > 15!) AND (OB <= 20!) AND (ABS(HARD) = 1)) THEN
        # 'USER SELECTS SOFT CAP FUNCTION (RAPID ROLL-OFF W/INCREASING OB IN REAL IMPACTS)
        #   PRINT "INSIDE SOFT AP CAP & HOOD 15-20 DEGREE SHATTER ZONE OF MIXED RESULTS."
        #   IF (SHATRPRT <> 0) THEN SHATRPRT = 0: 'REGULAR SHATR LOGIC
        #   PRINT "  Do you wish the projectile's SOFT AP cap or HOOD to work? (Y/N) ";
        #   GOSUB CHKYESNO: PRINT YS$
        #   IF (YS = 0) THEN
        #     SHAT = 1: CART = 0: NSSHAT = 0: 'NO -- USE COMPLETE SHTR AGAIN
        #   END IF
        # END IF

        #  Nose-only shatter threshold logic (FH80MAIN.BAS lines 555+)
        if self.shat == 1 and self.nsshat == 0:
            if self.nsdamagl > 0 and self.ob <= 15.0:
                nsvalue = self.nsdamagl / 20.0
                minshvel = 1 + (math.sqrt(nsvalue) * 1170.0 * math.cos(self.obrad))
                if self.vs < minshvel:
                    self.nsshat = 2

    def ironproj(self):
        if self.shat == 1:
            self.cart = 0
        else:
            self.cart = self.cartwl
        self.hf = 1 if ((self.shat == 0) and (self.ob > 70)) else 0

    def cal_cbl(self):
        self.sc = calc_sc(self.ub, self.d, self.armr)
        self.den = (self.wt / (self.d ** 3)) ** 0.2
        self.pplus = 0.0
        if self.cmpnd == 1:
            if self.shatres == 2:
                self.pplus = 0.0
            elif self.braik == 2:
                self.pplus = 0.1
            elif self.bend == 2:
                self.pplus = 0.1
            else:
                self.pplus = 0.2
        elif self.thnchl == 1:
            if self.shatres == 2:
                self.pplus = 0.0
            elif self.braik == 2:
                self.pplus = 0.0
            elif self.bend == 2:
                self.pplus = 0.0
            else:
                self.pplus = 0.1
        if self.plim > 1.0 and self.apcap != self.hard:
            self.plm = 1.0
        else:
            self.plm = self.plim - self.caphdloss
        if self.plm < 1.0:
            self.plm += self.pplus
            maxplm = self.softqpmax if abs(self.hard) == 1 else 1.0
            if self.plm > maxplm:
                self.plm = maxplm
        if self.plim > 1.0 and self.apcap != self.hard:
            self.pdm = self.pdam * (1.0 - (self.plim - 1.0) / self.plim)
        else:
            self.pdm = self.pdam - self.caphdloss
        if 0 < self.pdm < 1.0:
            self.pdm += self.pplus
        if self.nation == 1 and self.proj == 20 and self.pplus == 0:
            damchk = (self.td / self.d) * self.ob
            if damchk > 32.175:
                self.plm = 0.94
                self.pdm = 0.94
                self.critagl = 25
                self.nsdamagl = 25
        self.pnl = self.plm

        self.penconst = 1.9822e-06 * self.d * self.sc * self.den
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

        self.set_ob_mult()
        self.proj_q_mods()

        if (self.pnl < 1.0 and self.hard > 1) or self.hard == 0:
            self.pnlpr = 1.0
        elif abs(self.hard) == 1:
            self.pnlpr = self.softqpmax
        else:
            self.pnlpr = self.pnl
        if self.pnl > self.pnlpr:
            self.pnl = self.pnlpr
        self.pni = self.pdm
        if self.pni < 0 or self.pni > self.pnl:
            self.pni = self.pnl
        if self.ltcase > 0 or self.braik > 0:
            self.pnlshat = self.pnl
            if self.ltcase == 2:
                self.pnlshat *= (1 - self.lcmod)
            if abs(self.apcap) == 1 and self.wt != self.wb:
                self.pshmax = self.softqpmax
            else:
                self.pshmax = 1.0
            if self.pnlshat < 0.095:
                self.pnlshat = 0.095
            if self.pnlshat > self.pshmax:
                self.pnlshat = self.pshmax
        else:
            self.pnlshat = 1.0
            self.pshmax = 1.0
        if self.bend == 1 and self.pnlshat < 1.0:
            if self.ob >= 30:
                self.pnlshat = self.pshmax
            elif 15 < self.ob and self.ob < 30:
                self.pnlshat += (self.pshmax - self.pnlshat) * (self.ob - 15) / 15
        if self.shat == 1:
            self.pni = self.pnlshat
        self.vlnd = int((self.teff * self.mo / (self.penconst * self.pnlpr)) ** VXP)
        self.calc_vdf()
        self.shtr_mult_select()
        if self.ob <= 45.0:
            self.shatvdf = 1.0 / (1.0 - self.vdfstd)
        else:
            self.shatvdf = 1.0 / (1.0 - (self.vdfstd * math.cos(2 * (self.ob - 45.0) * DEG_TO_RAD) ** 8))
        self.vhshatmax = int((self.teff * self.shatmult * self.mshat / (self.penconst * 1.0)) ** VXP)
        self.vlshatmax = int(self.shatvdf * self.vhshatmax)
        self.vhshat = (self.teff * self.shatmult * self.mshat / (self.penconst * self.pnlshat)) ** VXP

        if abs(self.vhshat - self.vhshatmax) <= 1:
            self.vhshat = self.vhshatmax
        self.vlshat = int(self.shatvdf * self.vhshat)
        self.vltru = (self.teff * self.mo / (self.penconst * self.pnl * self.polmod)) ** VXP
        self.vltruwk = self.vltru
        self.swapflg = 0
        if self.plim < 0.85:
            self.vltruwk = ((self.mshat / self.mo) ** VXP) * self.vltru
            if (self.softshat != 1 and self.cmpnd == 0 and self.thnchl == 0) or \
                (self.cmpnd == 1 and self.pplus < 0.2) or (self.thnchl == 1 and self.pplus < 0.1):
                self.swapflg = 1
        self.vltru = int(self.vltru)
        if abs(self.vltru - self.vlnd) <= 1:
            self.vltru = self.vlnd
        self.modify_vdf()
        if self.pnl == self.pni and self.critagl != 0:
            self.vitru = -1
        else:
            self.vitru = (self.teff * self.mo / (self.penconst * self.pni * self.poimod)) ** VXP
            self.vitru = int(self.vitru)

            if self.vitru < self.vltru:
                self.vitru = self.vltru

        self.vscrit = self.vhshat / (1 - 0.83 * self.vdfstd)
        self.vscrit = int(self.vscrit)

    def modify_vdf(self):
        self.vdfusedpr = self.vdfused
        self.shatvdfpr = self.vdfused
        if self.armr == 3 or self.armr == 4:
            # HARVEYIZED STEEL ARMOR
            if self.ta >= 8:
                vdfthin = 0
            else:
                vdfthin = -0.023 * self.ta + 0.184
            self.vhtru = (1 - (self.vdfbrk + vdfthin)) * self.vltru
            self.vhnd = (1 - (self.vdfbrk + vdfthin)) * self.vlnd
            self.vhshat = (1 - (self.vdfbrk + vdfthin)) * self.vlshat
            self.vhshat = int(self.vhshat)
            self.vhshatmax = (1 - (self.vdfbrk + vdfthin)) * self.vlshatmax
            self.vhshatmax = int(self.vhshatmax)
            self.vdfusedpr = self.vdfbrk + vdfthin
            if (self.vdfbrk + vdfthin) < self.shatvdf:
                self.shatvdfpr = self.vdfbrk + vdfthin
        else:
            # ALL NON-HARVEY ARMOR
            if self.vdfbnd == 0 and (self.braik == 0 or self.ltcase == 2):
                self.vhtru = (1 - self.vdfstd) * self.vltru
                self.vhnd = (1 - self.vdfstd) * self.vlnd
            elif self.vdfbnd > 0:
                if 45 < self.ub < 70 and self.cart == 0 and self.softshat == 1:
                    self.vhtru = (1 - (self.vdfstd + self.vdfbnd) / 2) * self.vltru
                    self.vhnd = (1 - (self.vdfstd + self.vdfbnd) / 2) * self.vlnd
                    self.vdfusedpr = (self.vdfstd + self.vdfbnd) / 2
                else:
                    self.vhtru = (1 - self.vdfbnd) * self.vltru
                    self.vhnd = (1 - self.vdfbnd) * self.vlnd
                    self.vdfusedpr = self.vdfbnd
            else:
                # WEAK-BODIED PROJECTILES
                self.vhtru = (1 - self.vdfbrk) * self.vltru
                self.vhnd = (1 - self.vdfbrk) * self.vlnd
                self.vhshat = (1 - self.vdfbrk) * self.vlshat
                self.vhshat = int(self.vhshat)
                self.vhshatmax = (1 - self.vdfbrk) * self.vlshatmax
                self.vhshatmax = int(self.vhshatmax)
                self.vdfusedpr = self.vdfbrk
                if self.vdfbrk < self.shatvdf:
                    self.shatvdfpr = self.vdfbrk
        # WEAK PROJECTILE: HBL ALWAYS USES SHATTER OB CURVE
        if self.plim < 0.85:
            self.vhtru = self.vhtru * (self.vltruwk / self.vltru)
            if self.swapflg == 1:
                self.vltru = self.vltruwk
                self.vltru = int(self.vltru)
        self.vhtru = int(self.vhtru)
        self.vhnd = int(self.vhnd)

    def shtr_mult_select(self):
        if self.armr == 3 or self.armr == 4:
            if self.ta >= 8:
                self.shatmult = 1.0
            else:
                self.shatmult = 1.25 - 0.03125 * self.ta
        elif self.softshat == 2 and abs(self.hard) == 1 and self.nsshat == 1 and self.ob <= 20.0:
            self.shatmult = 1.2
        elif self.softshat == 1 and self.hard < 3 and self.bend == 0 and (self.nsshat in (0, 2) or self.ob > 20.0):
            self.shatmult = 1.4
        else:
            self.shatmult = 1.3
        # WORST CASE FOR REGULAR SHATTER CALCULATION
        if self.plim / self.shatmult < 0.607:
            self.shatmult = self.plim / 0.607
        if self.shatmult < 1.0:
            self.shatmult = 1.0

    def calc_vdf(self):
        if self.thkthn > 0 or (self.braik > 0 and self.ltcase == 2 and abs(self.hard) == 1):
            self.vdfstd = VDFSTDWW2
        elif self.armr == 3 or self.armr == 4:
            self.vdfstd = VDFHARVEY
        else:
            self.vdfstd = VDFSTDWW1
        self.vdfused = self.vdfstd
        self.vdfbnd = 0
        if self.bend == 1 and self.cardonald == 0:
            self.obvdf = self.ob
            if self.ob < 22.5:
                self.obvdf = 22.5
            if self.ob > 45:
                self.obvdf = 45
            self.vdfval = 1.570796313445772 * (2 * ((self.obvdf - 22.5) / 22.5) + 1)
            dif1 = 0.08
            dif2 = 0.01
            self.vdfbnd = (self.vdfused / (dif1 + dif2)) * (dif1 * (1 - math.sin(self.vdfval)) / 2 + dif2)

    def proj_q_mods(self):
        lcdam = 0
        tcal = self.td / self.d
        if self.ltcase == 2 and tcal > 0.67:
            lcdam = 0.5
        oprimel = self.ob
        oprimed = self.ob
        if self.ob > 60.0:
            oprimel = 60.0
            oprimed = 60.0
        # BENDING/COMPRESSION/BREAKAGE DAMAGE EFFECTS ON HBL & NBL
        self.lcmod = lcdam * (tcal - 0.67)
        self.polmod = 1 + self.cld * oprimel - self.ald * tcal * (oprimel ** self.bld) - self.lcmod
        if self.polmod > 1.0:
            self.polmod = 1.0
        if self.polmod < 0.1:
            self.polmod = 0.1
        if self.aed < 0:  # AED = -1 MEANS POIMOD FORMULA NOT USED BY THIS PROJ TYPE
            self.poimod = self.polmod
        else:  # BENDING/COMPRESSION/BREAKAGE DAMAGE EFFECTS ON EFFECTIVE LIMIT
            self.poimod = 1 + self.ced * oprimed - self.aed * tcal * (oprimed ** self.bed) - self.lcmod
            if self.poimod > 1.0:
                self.poimod = 1.0
            elif self.poimod < 0.095:
                self.poimod = 0.095

    def set_ob_mult(self):
        idx = int(self.ob / 5)
        frac = (self.ob - 5 * idx) / 5
        def interpolate(table):
            if self.ob < 70.0:
                point5 = 0.5
                if idx > 11:
                    point5 = 0.0
                val = table[idx] + frac * (table[idx + 1] - table[idx]) + \
                      point5 * frac * (frac - 1) * (table[idx + 2] - 2 * table[idx + 1] + table[idx])
                return val
            elif abs(self.ob - 70.0) < 0.0001:
                return 8.0  # Approximate for M at 70
            else:
                return 100.0
        self.mo = interpolate(M)
        self.mshat = interpolate(MS)
        if self.ob > 70.0:
            self.mo = 100.0
            self.mshat = 100.0

    def bl_pl_exit(self):
        self.penflg = 2
        self.vrat = 0
        self.ob45 = 0
        self.ob45calc = 0
        self.vhdam = 0
        self.vldam = 0
        self.crvflag = 0
        if self.curv and self.ob > 45 and self.shatres < 2:
            self.crvflag = 1
        self.exmin = 15
        if self.ob <= 15:
            self.exmin = self.ob
        crtgd = 0
        self.vscheck = 0
        if self.shat == 1 and self.hard != 2 and self.vs >= self.vhshat:
            self.exmin = 0
        maxdfdeg = self.ob - self.exmin
        if maxdfdeg > 45:
            maxdfdeg = 45
        maxdf = maxdfdeg / 57.29578
        self.sncsmax = math.sin(maxdf) * math.cos(maxdf)
        if self.shat == 0 or (self.shat == 1 and self.hard == 2):
            if self.shat == 1:
                self.vlmt = self.vlshat
                self.vldam = self.vlshat
                self.n2 = "-!#-"
                self.vhol = self.vhtru
                self.vhdam = self.vhtru
                self.h1 = "-!#-"
                if self.vhol >= self.vhshat:
                    self.vhol = self.vhshat
                    self.vhdam = self.vhshat
                    self.h1 = ""
                    self.h2 = "-!#-"
                if self.vhshat == self.vhshatmax:
                    self.n2 = ""
                    self.n3 = "-!#-"
                    if self.h2 == "-!#-":
                        self.h2 = ""
                        self.h3 = "-!#-"
            else:
                self.vlmt = self.vltru
                self.vldam = self.vltru
                self.n1 = "-!#-"
                self.vhol = self.vhtru
                self.vhdam = self.vhtru
                self.h1 = "-!#-"
                if self.bend == 1 and self.cardonald == 0 and self.ob >= self.obcrit:
                    self.vscheck = 9999
                elif self.cardonald == 1 and self.ob >= self.obcrit:
                    self.vscheck = self.vscrit
                elif self.bend == 1 and self.ob < self.obcrit:
                    self.vscheck = 0
                else:
                    self.vscheck = -1
                if self.vltru == self.vlnd:
                    self.vlmt = self.vlnd
                    self.vldam = self.vlnd
                    self.n1 = ""
                    self.n4 = "-!#-"
                    self.vhol = self.vhnd
                    self.vhdam = self.vhnd
                    self.h1 = ""
                    self.h4 = "-!#-"
                else:
                    self.vschkflg = 0
                    if self.vscheck == -1 and self.vltru > self.vlnd and self.vitru >= 0 and self.vs >= self.vitru:
                        self.vschkflg = 1
                    if self.vscheck > 0 and self.vs >= self.vscheck:
                        self.vschkflg = 2
                    if self.vscheck == 0:
                        self.vschkflg = 3
                    if self.vschkflg != 0:
                        self.vldam = self.vlnd
                        self.n1 = "-!-"
                        self.n4 = "-#-"
                        self.vhdam = self.vhnd
                        self.h1 = "-!-"
                        self.h4 = "-#-"
                if self.ob <= 45 and self.bend == 0:
                    if (self.n4 == "-!#-" or (self.n4 == "-#-" and self.vlshat == self.vlshatmax)) and self.vlmt >= self.vlshat:
                        self.vlmt = self.vlshatmax
                        self.vldam = self.vlshatmax
                        self.n1 = ""
                        self.n2 = ""
                        self.n4 = ""
                        self.n3 = "-!#-"
                        self.vhol = self.vhshatmax
                        self.vhdam = self.vhshatmax
                        self.h1 = ""
                        self.h2 = ""
                        self.h4 = ""
                        self.h3 = "-!#-"
                    elif self.n4 == "-#-" and self.vlmt >= self.vlshat:
                        self.vlmt = self.vlshat
                        self.vldam = self.vlshatmax
                        self.n1 = ""
                        self.n4 = ""
                        self.n2 = "-!-"
                        self.n3 = "-#-"
                        self.vhol = self.vhshat
                        self.vhdam = self.vhshatmax
                        self.h1 = ""
                        self.h4 = ""
                        self.h2 = "-!-"
                        self.h3 = "-#-"
                    elif self.vlmt >= self.vlshat:
                        self.vlmt = self.vlshat
                        self.vldam = self.vlshat
                        self.vhol = self.vhshat
                        self.vhdam = self.vhshat
                        if self.n1 == "-!#-":
                            self.n1 = ""
                            self.n3 = ""
                            self.n4 = ""
                            self.n2 = "-!#-"
                            self.h1 = ""
                            self.h3 = ""
                            self.h4 = ""
                            self.h2 = "-!#-"
                            if self.vlshat == self.vlshatmax:
                                self.n2 = ""
                                self.n3 = "-!#-"
                                self.h2 = ""
                                self.h3 = "-!#-"
                        else:
                            self.n1 = ""
                            self.n4 = ""
                            self.n2 = "-!-"
                            self.n3 = "-#-"
                            self.h1 = ""
                            self.h4 = ""
                            self.h2 = "-!-"
                            self.h3 = "-#-"
                            if self.vlshat == self.vlshatmax:
                                self.n2 = ""
                                self.n3 = "-!#-"
                                self.h2 = ""
                                self.h3 = "-!#-"
                    elif self.vhol >= self.vhshat:
                        if self.vhdam < self.vhol:
                            if self.vhdam > self.vhshatmax:
                                self.vhdam = self.vhshatmax
                                xdam = 1
                            else:
                                xdam = 2
                        else:
                            xdam = 0
                        if self.n4 == "-!#-" or (self.n4 == "-#-" and self.vlshat == self.vlshatmax):
                            self.vhol = self.vhshatmax
                            if xdam == 2:
                                if self.n4 == "-!#-":
                                    self.h1 = ""
                                    self.h2 = ""
                                    self.h3 = "-!-"
                                    self.h4 = "-#-"
                            else:
                                self.vhdam = self.vhshatmax
                                self.h1 = ""
                                self.h2 = ""
                                self.h4 = ""
                                self.h3 = "-!#-"
                        elif self.n4 == "-#-":
                            self.vhol = self.vhshat
                            if xdam < 2:
                                self.vhdam = self.vhshatmax
                                self.h1 = ""
                                self.h4 = ""
                                self.h2 = "-!-"
                                self.h3 = "-#-"
                        else:
                            self.vhol = self.vhshat
                            self.vhdam = self.vhshat
                            if self.h1 == "-!#-":
                                self.h1 = ""
                                self.h3 = ""
                                self.h4 = ""
                                self.h2 = "-!#-"
                                if self.vhshat == self.vhshatmax:
                                    self.h2 = ""
                                    self.h3 = "-!#-"
                            else:
                                self.h1 = ""
                                self.h4 = ""
                                self.h2 = "-!-"
                                self.h3 = "-#-"
                                if self.vhshat == self.vhshatmax:
                                    self.h2 = ""
                                    self.h3 = "-!#-"
                else:
                    if self.vhol >= self.vhshat:
                        if self.vhdam < self.vhol:
                            if self.vhdam > self.vhshatmax:
                                self.vhdam = self.vhshatmax
                                xdam = 1
                            else:
                                xdam = 2
                        else:
                            xdam = 0

                        if self.h4 == "-!#-" or (self.h4 == "-#-" and self.vlshat == self.vlshatmax):
                            self.vhol = self.vhshatmax
                            if xdam == 2:
                                self.h1 = ""
                                self.h2 = ""
                                self.h3 = "-!-"
                                self.h4 = "-#-"
                            else:
                                self.vhdam = self.vhshatmax
                                self.h1 = ""
                                self.h2 = ""
                                self.h4 = ""
                                self.h3 = "-!#-"
                        elif self.h4 == "-#-":
                            self.vhol = self.vhshat
                            if xdam < 2:
                                self.vhdam = self.vhshatmax
                                self.h1 = ""
                                self.h4 = ""
                                self.h2 = "-!-"
                                self.h3 = "-#-"
                        else:
                            self.vhol = self.vhshat
                            self.vhdam = self.vhshat
                            if self.h1 == "-!#-":
                                self.h1 = ""
                                self.h3 = ""
                                self.h4 = ""
                                self.h2 = "-!#-"
                                if self.vhshat == self.vhshatmax:
                                    self.h2 = ""
                                    self.h3 = "-!#-"
                            elif self.h1 == "-!-":
                                self.h1 = ""
                                self.h4 = ""
                                self.h2 = "-!-"
                                self.h3 = "-#-"
                                if self.vhshat == self.vhshatmax:
                                    self.h2 = ""
                                    self.h3 = "-!#-"
        else:
            self.vlmt = self.vlshat
            self.vldam = self.vlshat
            self.n2 = "-!#-"
            self.vhol = self.vhshat
            self.vhdam = self.vhshat
            self.h2 = "-!#-"
            if self.vhshat == self.vhshatmax:
                self.n2 = ""
                self.n3 = "-!#-"
                self.h2 = ""
                self.h3 = "-!#-"
            if self.vs >= self.vhol and self.vs < self.vlmt:
                self.penflg = 1
        self.vratmin = self.vlmt  # Default value for EX computation in DEFLECTION subroutine
        rtnnow = False
        if self.shat == 1 and self.hard != 2 and self.vs >= self.vhshat:
            self.vratmin = self.vhol
        if self.vs < self.vhol:
            self.vrat = -1
            self.penflg = 0
            self.ex = -1
            self.exrad = -1
            self.obdf = -1
            if (self.ob - self.exmin) > 45:
                self.ob45 = ((self.ob - self.exmin) - 45) / 45
            else:
                self.ob45 = 0
            rtnnow = True
        if rtnnow:
            return
        if self.shat == 0 or (self.shat == 1 and self.hard == 2):
            if self.vs >= self.vhol and self.vs < self.vlmt:
                self.exnbl = self.exmin
                self.penflg = 1
                self.ex = self.exmin * (self.vs - self.vhol) / (self.vlmt - self.vhol)
                if (self.ob - self.exmin) > 45:
                    self.ob45 = ((self.ob - self.exmin) - 45) / 45
                else:
                    self.ob45 = 0
                self.ex_finish()
        else:
            if self.vs >= self.vhshat and self.vs < self.vlshat:
                self.penflg = 1
        if self.shat == 1 or self.ob > 15:
            if self.ob <= 0.005:
                self.ex = 0
                self.exnbl = 0
            else:
                self.vratvel = self.vs
                tmpobdf = self.deflection()
                self.ob45 = self.ob45calc
                self.ex = self.ob - tmpobdf
                if self.shat == 1:
                    self.vratvel = self.vlshat
                    self.deflection()
                    self.exnbl = self.ob - tmpobdf
                else:
                    self.exnbl = self.exmin
        else:
            self.ex = self.ob
            self.exnbl = self.ob
        self.ex_finish()

    def deflection(self):
        self.vrat = self.vratvel / self.vratmin
        tmpv = self.vrat ** 2 - 1
        tmpvel = self.vrat ** 2 + self.vrat * math.sqrt(tmpv)
        tmpdf1 = self.sncsmax / tmpvel
        tmpdf2 = 1 - 4 * tmpdf1 ** 2
        if self.ob <= 15 and self.shat == 1 and self.hard == 2:
            tmpobdf = 0
        else:
            tanobdf = (1 - math.sqrt(tmpdf2)) / (2 * tmpdf1)
            tmpobdf = math.atan(tanobdf) * 57.29578
        if self.ob - self.exmin > 45:
            self.ob45calc = ((self.ob - self.exmin) - 45) / 45
        else:
            self.ob45calc = 0
        tmpobdf = tmpobdf * (1 + self.ob45calc)
        return tmpobdf

    def ex_finish(self):
        self.exrad = self.ex / 57.29578
        self.obdf = self.ob - self.ex

    def damage_calc(self):
        self.nsbrk, self.brk, self.bdydm, self.crvrl, = 0, 0, 0, 0
        self.obrk = 50.0 if self.armr == 2 else 40.0
        if self.penflg == 1 and self.crvflag==1:
            self.crvrl = 1
        if self.shat == 1:
            self.shatrdam()
        else:
            self.nosedam()
            if self.penflg < 2:
                self.nosebroke()
            else:
                if (self.ob - self.ex) > self.ndap:
                    self.nsbrk = 3
                elif (self.armr == 3 or self.armr == 4) and (self.bend == 2):
                    self.nsbrk = 8
        if self.vitru == -1:
            self.docrtgood()
            self.bendlogic()
        else:
            if (self.vs < self.vitru) and (self.brk == 0) and (self.penflg == 2):
                self.brk = 3
        if self.penflg < 2 and self.brk == 0:
            self.shtrsflg = 0
            if self.shatres == 2 or (self.shatres < 2 and self.penflg == 0):
                self.shtrsflg = 1
            if self.braik > 0 and (self.cmpnd == 0 or (self.cmpnd == 1 and self.shtrsflg == 1)):
                self.brk = 5
            elif self.ob > self.obrk and (self.penflg == 0 or self.shatres > 0):
                self.brk = 6
            elif self.vitru > self.vlmt:
                self.brk = 3
        if self.nsshat == 2:
            self.brk = 0
        elif self.crvrl == 1 and self.braik == 0:
            self.brk = 0
            self.nsshat = 3
        elif (self.nsshat == 1 or self.nsshat == 4) and self.vs >= self.vlmt:
            self.brk = 0
        if self.brk > 0:
            if self.shatres == 2:
                if self.nsbrk == 0:
                    self.nsbrk = 1
                self.bdydm = 2
            else:
                if self.bdydm == 0:
                    self.bdydm = 1

    def bendlogic(self):
        if (self.bend == 1) and (self.shat == 0):
            if self.ob >= self.obcrit:
                if self.cardonald == 1:
                    if self.vs >= self.vscrit:
                        self.brk = 0
                    else:
                        self.brk = 7
                else:
                    self.brk = 8
            else:
                if (self.braik == 0 and self.penflg < 2) or self.penflg == 2:
                    self.brk = 0
                else:
                    self.brk = 9

    def docrtgood(self):
        if (self.nsbrk > 0) or (self.penflg == 2):
            if not (self.crtapr <= 0 or (self.crtapr > 0 and ((self.ob - self.ex) >= self.crtapr)) or (self.shat == 1 and self.hard != 2)):
                self.crtgd = 1
                self.vhdam, self.vldam = self.vhnd, self.vlnd
                if self.vhdam > self.vhshatmax:
                    self.vhdam = self.vhshatmax
                if self.shat == 1:
                    self.vldam = self.vlshatmax
                if self.h1 == "-!#-":
                    self.h4, self.h1 = "-#-", "-!-"
                elif self.h2 == "-!#-":
                    self.h3, self.h2 = "-#-", "-!-"
                if self.n1 == "-!#-":
                    self.n4, self.n1 = "-#-", "-!-"
                elif self.n2 == "-!#-":
                    self.n3, self.n2 = "-#-", "-!-"
        else:
            self.crtgd = 1
        if self.penflg > 0 and self.crtgd == 0:
            self.brk = 4

    def nosebroke(self):
        if self.nsbrk == 0:
            if self.braik > 0:
                if (self.armr == 3 or self.armr == 4) and self.bend == 2:
                    self.nsbrk = 8
                else:
                    self.nsbrk = 1
            if self.nsbrk != 1:
                if self.hard == -1 and self.shatres == 1 and self.cmpnd == 0 and self.armr != 3 and self.armr != 4:
                    self.nsbrk = 4
                elif abs(self.hard) == 1 and self.softshat == 1:
                    self.nsbrk = 5
                elif abs(self.hard) == 1 and self.softshat == 2 and self.cardonald < 2:
                    self.nsbrk = 5
                elif self.penflg == 0 and self.ob >= self.ndap:
                    self.nsbrk = 3
                elif self.penflg == 1 and (self.ob - self.ex) > self.ndap:
                    self.nsbrk = 3
                elif self.hard > 1 and self.penflg == 0 and self.vlmt > self.vlnd and self.cardonald == 0:
                    self.nsbrk = 6
                elif self.ob > 45:
                    self.nsbrk = 7

    def nosedam(self):
        self.ndap = self.nsdamagl  # NSDAMAGL values are for average WWI armor
        if self.cmpnd == 1:
            self.ndap += 10
        elif self.armr == 3 or self.armr == 4:
            if self.ta >= 8:
                self.ndap += 10
            else:
                if self.thnchl == 1:
                    self.ndap += 5 + 5 * ((self.ta - 5) / 3)
        elif self.thnchl == 1:
            self.ndap += 5
        if self.softshat == 1:
            self.ndap -= 10
        elif self.softshat == 2:
            self.ndap -= 5
        if self.ndap < 5 and self.nsdamagl > 0:
            self.ndap = 5
        if self.ndap < 0:
            self.ndap = 0

    def shatrdam(self):
        if (self.crvrl == 1 and self.braik == 0) or (self.penflg == 2 and self.nsshat > 0 and self.nsshat != 2) or self.nsshat == 2:
            self.nsbrk, self.brk, self.bdydm = 2, 0, 0
        elif self.penflg < 2 and self.nsshat > 0:
            self.nsbrk, self.brk, self.bdydm = 2, 2, 2
        else:
            self.nsbrk, self.brk, self.bdydm = 2, 1, 2

    def plug_wts(self):
        #  FH80MAIN.BAS: SUB PLUGCALC
        if self.shat == 1:
            plugmult = 1.5
        elif self.cart == 1:
            plugmult = 2.0
        elif self.cart == 2:
            plugmult = 1.0 / math.cos(self.obrad)
            if plugmult > 2.0:
                plugmult = 2.0
        else:
            plugmult = 1.0
        rndplugwt = 0.011 * self.ta * (self.ta ** 2 + 4.5 * self.d * self.ta + 20.25 * (self.d ** 2)) * plugmult
        self.normplugwt = rndplugwt
        if self.ob >= 45.0:
            self.normplugwt /= math.cos(2 * (self.obrad - 0.7853981))
        self.deltaplugwt = rndplugwt * ((1.0 / math.cos(self.exrad)) - 1.0)
        if self.vs < self.vlmt and ((self.shat == 1 and self.ob >= 45.0) or self.shat == 0):
            self.deltaplugwt = 0.0
        if self.tpcal < self.thin and self.vs >= self.vlshat and self.vltru > self.vlshat:
            npwtpr = self.normplugwt / math.cos(self.obrad)
            if self.thin > self.tpcal > self.truthin:
                npwtpr = (npwtpr + self.normplugwt) / 2
            self.normplugwt = max(2 * self.normplugwt, npwtpr)
        self.totplugwt = self.normplugwt + self.deltaplugwt

    def finalresults(self):
        if self.vs < self.vhol:
            self.pentp = 0
            if self.bkeff <= 0 and self.cart > 0:
                self.pentp = 1
            self.totplugwt, self.normplugwt, self.deltaplugwt = 0, 0, 0
            self.vr, self.vnplug = -1, -1
            self.vdplug, self.ex, self.exrad, self.obdf, self.hf, self.vrpr = -1, -1, -1, -1, -1, -1
            return

        ketotal = 0.5 * self.wb * (self.vs ** 2)
        kepunch = 0.5 * self.wb * (self.vhdam ** 2)
        ke1 = ketotal - kepunch
        v1 = math.sqrt(ke1 / (0.5 * self.wb))
        self.vnplug = math.sqrt(self.wb / (self.wb + self.normplugwt)) * v1 * math.cos(self.obrad)
        vspr = self.vnplug / math.cos(self.obrad)
        kevspr = 0.5 * self.wb * (vspr ** 2)
        keobmnsex = kevspr * (math.sin(self.obrad) ** 2 - math.sin(self.exrad) ** 2)
        ke2 = kevspr - keobmnsex
        if ke2 < 0:
            raise ValueError
        v2 = math.sqrt(ke2 / (0.5 * self.wb))
        if self.brk > 0:
            bfract = 0.5
        elif self.nsbrk > 0:
            bfract = 0.667
        else:
            bfract = 1.0
        self.vrshatns = v2 * math.sqrt(self.wb / (self.wb + (1.0 - bfract) * self.deltaplugwt))
        self.vrpr = -1.0
        if self.vs < self.vlmt:
            self.vrpr = -1
        else:
            if self.shat == 1:
                vdfcalc = self.shatvdfpr
            else:
                vdfcalc = self.vdfusedpr
            topvel = (1 / (1 - vdfcalc)) * self.vhdam
            if self.vldam < topvel:
                topvel = self.vldam
            kenbl = 0.5 * self.wb * topvel ** 2
            ke1nbl = kenbl - kepunch
            v1nbl = math.sqrt(ke1nbl / (0.5 * self.wb))
            vnplugnbl = math.sqrt(self.wb / (self.wb + self.normplugwt)) * v1nbl * math.cos(self.obrad)
            vnblpr = vnplugnbl / math.cos(self.obrad)
            kenblpr = 0.5 * self.wb * vnblpr ** 2
            kenome = 0.5 * self.wb * vnblpr ** 2 * (math.sin(self.obrad) ** 2 - math.sin(self.exrad) ** 2)
            ke2nbl = kenblpr - kenome
            v2nbl = math.sqrt(ke2nbl / (0.5 * self.wb))
            self.vrpr = math.sqrt((self.wb / (self.wb + bfract * self.deltaplugwt)) * (v2 ** 2 - v2nbl ** 2))
        self.penvrvplgcalc()

    def roundplug(self):
        self.vnplug, self.vdplug, self.vr = int(self.vnplug), int(self.vdplug), int(self.vr)

    def penvrvplgcalc(self):
        if self.hf == 1 or self.vs < self.vlmt:
            if self.ob < 45:
                if self.shat == 0 or (self.shat == 1 and self.hard == 2 and self.vs < self.vhshat and self.vhol < self.vhshat):
                    if self.brk == 0:
                        self.ltlprojpen()
                    else:
                        self.pentp, self.vr, self.vdplug = 5, -1, self.vrshatns
                        self.roundplug()
                else:
                    if self.brk == 0:
                        self.ltlprojpen()
                    else:
                        self.pentp, self.vr, self.vdplug = 5, -1, self.vrshatns
                        self.roundplug()
            else:
                if self.brk > 0:
                    self.pentp, self.vdplug, self.vr = 4, self.vrshatns, -1
                    self.roundplug()
                else:
                    self.ltlprojpen()
        else:
            self.pentp = 6
            if self.shat == 1:
                self.vr = self.vrpr
                self.vdplug = self.vrshatns
                if self.vdplug < self.vr:
                    self.vdplug = self.vr
            else:
                if self.ob < 45 or (self.ob >= 45 and self.bdydm == 0):
                    self.vr = self.vrpr
                    self.vdplug = self.vr
                else:
                    self.vr = self.vrpr
                    self.vdplug = self.vrshatns
                    if self.vdplug < self.vr:
                        self.vdplug = self.vr

    def ltlprojpen(self):
        self.vr = -1
        self.totplugwt, self.deltaplugwt = self.normplugwt, 0
        if self.nsbrk > 0:
            self.pentp = 3
            if self.ob >= 45:
                self.vdplug = -1
            else:
                self.vdplug = 0
        else:
            self.pentp = 2
            self.vdplug = -1
        self.roundplug()

    def calculate(self):
        self.obrad = self.ob * DEG_TO_RAD
        self.calc_ap_cap()
        self.shatter_logic()
        self.cal_cbl()

        self.bl_pl_exit()
        self.damage_calc()
        self.plug_wts()
        self.finalresults()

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
        self.d = d
        self.wt = wt
        self.wb = wb if wb is not None else wt * 0.95
        self.ob = ob
        self.vs = vs
        self.caphdrmv = caphdrmv
        self.caprmv = caprmv
        self.apply_armor(armr, ta)
        self.apply_projectile(proj)
        return self.calculate()


if __name__ == "__main__":
    app = FaceHard80()
    x = app.run_preset(
        ta=26.5,
        armr=14,
        proj=Temporary.BR._15_IN_42_BRITISH_GREENBOY,
        d=15.0,
        wt=1910,
        ob=1.2,
        vs=2342,
        # wb=1680,
    )
    print(app.vlmt, app.vebl)
