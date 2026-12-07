import sys
import os
import math
import re
import pandas as pd
from openpyxl.styles import Font
from facehard.projectiles.projectiles import Temporary
from facehard.constants import Nation, Projectiles, Armor, LimitType, Projectile
from main import FaceHard80
from utils.navweaps_parser import get_table_names, get_penetration_data, PenetrationData, RangePenetrations
from bs4 import BeautifulSoup


def get_color(val):
    if val is None:
        return None
    abs_val = abs(val)
    if abs_val < 0.05:
        return "OMIT"
    elif 0.05 <= abs_val < 0.1:
        return "008000"  # Green
    elif 0.1 <= abs_val < 0.25:
        return "acb20c"  # Yellow (custom)
    elif 0.25 <= abs_val < 0.5:
        return "ea7500"  # Orange (custom)
    else:
        return "A00000"  # Dark Red

def get_proj_enum(nation, table_name):
    #  Mapping table names to ProjectileProps enums based on Temporary (3rd order nesting)
    proj_mapper = {
        # Germany
        '11.1"/52 gun': Temporary.GR._11_1_IN_52_GERMAN,
        '11.1"/54 gun': Temporary.GR._11_1_IN_54_GERMAN,
        '15"/47 gun': Temporary.GR._15_IN_47_GERMAN,
        '16"/52 gun': Temporary.GR._16_IN_52_GERMAN,
        '5.9"/55 gun': Temporary.GR._5_9_IN_55_GERMAN,
        '5.9"/60 gun': Temporary.GR._5_9_IN_60_GERMAN,
        '8"/60 gun': Temporary.GR._8_IN_60_GERMAN,

        # France
        '12"/45 gun': Temporary.FR._12_IN_45_FRENCH,
        '13"/50 gun': Temporary.FR._13_IN_50_FRENCH,
        '13.4"/50 gun': Temporary.FR._13_4_IN_50_FRENCH,
        '15"/45 gun, French shell': Temporary.FR._15_IN_45_FRENCH,
        '15"/45 gun, French shell, Dunkerque powder bags': Temporary.FR._15_IN_45_FRENCH_DUNKERQUE,
        '15"/45 gun, US shell and powder (1943)': Temporary.FR._15_IN_45_US_FOR_RICHELIEU,

        # Britain
        '14"/45 gun, Mk 1B': Temporary.BR._14_IN_45_BRITISH,
        '15"/42 gun, Mk 13A': Temporary.BR._15_IN_42_BRITISH_MK13A,
        '15"/42 gun, Mk 17B Cardonald': Temporary.BR._15_IN_42_BRITISH_CARDONALD,
        '15"/42 gun, Mk 17B Non-Cardonald': Temporary.BR._15_IN_42_BRITISH_NON_CARDONALD,
        '15"/42 gun, Mk 3A Greenboy': Temporary.BR._15_IN_42_BRITISH_GREENBOY,
        '15"/42 gun, Mk 5A Blue Band': Temporary.BR._15_IN_42_BRITISH_BLUEBAND,
        '16"/45 gun, Mk 1B': Temporary.BR._16_IN_45_BRITISH_MK1B,
        '16/45 gun, Mk 2B': Temporary.BR._16_IN_45_BRITISH_MK2B,
        '4.5"/45 gun, SAP': Temporary.BR._4_5_IN_45_BRITISH_SAP,
        '4.7"/45 gun, SAP': Temporary.BR._4_7_IN_45_BRITISH_SAP,
        '5.25"/50 gun, SAP': Temporary.BR._5_25_IN_50_BRITISH_SAP,
        '5.5"/50 gun, CPC': Temporary.BR._5_5_IN_50_BRITISH_CPC,
        '6"/50 gun, CPBC': Temporary.BR._6_IN_50_BRITISH_CPBC,
        '8"/50 gun, Mk 1B SAPC': Temporary.BR._8_IN_50_BRITISH_SAPC,
        '9.2"/47 gun, Mk 12B (1935-50)': Temporary.BR._9_2_IN_47_BRITISH,

        # Italy
        '12.6"/44 gun': Temporary.IT._12_6_IN_44_ITALIAN,
        '15"/50 gun': Temporary.IT._15_IN_50_ITALIAN,

        # Japan
        '14"/45 gun, Type 91 AP (1931-45)': Temporary.JP._14_IN_45_JAPANESE,
        '16.1"/45 gun, Type 91 AP (1931-45)': Temporary.JP._16_1_IN_45_JAPANESE,
        '18.1"/45 gun, Type 91 AP (1937-45)': Temporary.JP._18_1_IN_45_JAPANESE,
        '4.7"/45 gun, Mark 1 common (1920-45)': Temporary.JP._4_7_IN_45_JAPANESE_COMMON,
        '5.5"/50 gun, Mark 1 mod 1 common (1915-45)': Temporary.JP._5_5_IN_50_JAPANESE_COMMON,
        '6"/50 firing the 04 common (1905-45)': Temporary.JP._6_IN_50_JAPANESE_COMMON,
        '6.1"/60 gun, Type 91 AP (1931-45)': Temporary.JP._6_1_IN_60_JAPANESE,
        '8"/50 gun, Type 91 AP (1936-45)': Temporary.JP._8_IN_50_JAPANESE,

        # United States
        '12"/50 gun, Mk 15 Mod 6 (Midvale Unbreakable, 1916-45)': Temporary.US._12_IN_50_US_MIDVALE,
        '12"/50 gun, Mk 18-1 (1944-47, Alaska class)': Temporary.US._12_IN_50_US_MK18,
        '14"/45 gun, Mk 16 1-6 (1937-44)': Temporary.US._14_IN_45_US_MK16_EARLY,
        '14"/45 gun, Mk 16 7-11 (1944-46)': Temporary.US._14_IN_45_US_MK16_LATE,
        '14"/45 gun, Mk 20-1 (1943-45, New York class)': Temporary.US._14_IN_45_US_MK20,
        '14"/50 gun, Mk 16 1-6 (1937-44)': Temporary.US._14_IN_50_US_MK16_EARLY,
        '14"/50 gun, Mk 16 7-11 (1944-46)': Temporary.US._14_IN_50_US_MK16_LATE,
        '16"/45 gun, Mk 5 1-4 (1939-44)': Temporary.US._16_IN_45_US_MK5_EARLY,
        '16"/45 gun, Mk 5 5-5 (1945-46)': Temporary.US._16_IN_45_US_MK5_LATE,
        '16"/45 gun, Mk 8 1-5 (1939-44)': Temporary.US._16_IN_45_US_MK8_EARLY,
        '16"/45 gun, Mk 8 6-8 (1945-47)': Temporary.US._16_IN_45_US_MK8_LATE,
        '16"/50 gun, Mk 8 1-5 (1943-44)': Temporary.US._16_IN_50_US_MK8_EARLY,
        '16"/50 gun, Mk 8 6-8 (1945-92)': Temporary.US._16_IN_50_US_MK8_LATE,
        '5"/38 gun, MK38 base-fuzed special common projectile (1940-60)': Temporary.US._5_IN_38_US_SPECIAL_COMMON,
        '5"/51 gun, Mk 15 base-fuzed common projectile (1905 to 1950)': Temporary.US._5_IN_51_US_COMMON,
        '6"/47 gun, Mk 35 1-8 (1941-43)': Temporary.US._6_IN_47_US_MK35_EARLY,
        '6"/47 gun, Mk 35 9-11 (1943-80)': Temporary.US._6_IN_47_US_MK35_LATE,
        '6"/53 gun, Mk 27 1-6 hooded base-fuzed Special Common (1933-45)': Temporary.US._6_IN_53_US_SPECIAL_COMMON,
        '8"/55 gun, Mk 15 Hard-Nose Special Common (1930-45)': Temporary.US._8_IN_55_US_SPECIAL_COMMON,
        '8"/55 gun, Mk 19 1-3 (1938-45)': Temporary.US._8_IN_55_US_MK19_EARLY,
        '8"/55 gun, Mk 19 4-6 (1940-45)': Temporary.US._8_IN_55_US_MK19_LATE,
        '8"/55 gun, Mk 21 1-4 (1941-44)': Temporary.US._8_IN_55_US_MK21_EARLY,
        '8"/55 gun, Mk 21-5 (1944-72)': Temporary.US._8_IN_55_US_MK21_LATE,
    }

    if table_name in proj_mapper:
        return proj_mapper[table_name]

    #  Fallback to original logic for cases not in Temporary
    if nation == "France":
        if "15\"/45" in table_name:
            return Projectiles.France._38CM_1940_APC
        if "13\"/50" in table_name or "13.4\"/50" in table_name or "13.4\"/45" in table_name:
            return Projectiles.France._33CM_SAPC
        if "12\"/45" in table_name:
            return Projectiles.France.HARD_CAPPED_SAPC_1909_45
        return Projectiles.France.HARD_CAPPED_SAPC_1909_45
    elif nation == "Britain":
        if "15\"" in table_name:
            if "Cardonald" in table_name:
                return Projectiles.Britain._15IN_CARDONALD
            if "Mk 5A" in table_name:
                return Projectiles.Britain._15IN_MK5A_BLUE_BAND_APC
            if "Greenboy" in table_name:
                return Projectiles.Britain._9_2IN_GREEN_BOY_1919_1935
            return Projectiles.Britain._13_5IN_HVY_14_15IN_MK5A_APC
        if "16\"" in table_name:
            return Projectiles.Britain._13_5IN_HVY_14_15IN_MK5A_APC
        if "14\"" in table_name:
            return Projectiles.Britain._13_5IN_HVY_14_15IN_MK5A_APC
        if "9.2\"" in table_name:
            return Projectiles.Britain._9_2IN_COAST_DEFENSE_1935_1950
        if "8\"" in table_name:
            return Projectiles.Britain._8IN_SAPC
        if "6\"" in table_name or "5.25\"" in table_name or "4.7\"" in table_name or "4.5\"" in table_name or "5.5\"" in table_name:
            return Projectiles.Britain.POST_WWI_CPBC_SAP_WITH_HOOD
        return Projectiles.Britain._13_5IN_HY_14_15IN_FORGED_STEEL_APC
    elif nation == "United_States":
        us_mapping = {
            '12"/50 gun, Mk 15 Mod 6 (Midvale Unbreakable, 1916-45)': Projectiles.US.MIDVALE_UNBREAKABLE_APC,
            '12"/50 gun, Mk 18-1 (1944-47, Alaska class)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
            '14"/45 gun, Mk 16 1-6 (1937-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
            '14"/45 gun, Mk 16 7-11 (1944-46)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
            '14"/45 gun, Mk 20-1 (1943-45, New York class)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
            '14"/50 gun, Mk 16 1-6 (1937-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
            '14"/50 gun, Mk 16 7-11 (1944-46)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
            '16"/45 gun, Mk 5 1-4 (1939-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
            '16"/45 gun, Mk 5 5-5 (1945-46)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
            '16"/45 gun, Mk 8 1-5 (1939-44)': Projectiles.US._6IN_MK35_16IN_MK8_APC,
            '16"/45 gun, Mk 8 6-8 (1945-47)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
            '16"/50 gun, Mk 8 1-5 (1943-44)': Projectiles.US._6IN_MK35_16IN_MK8_APC,
            '16"/50 gun, Mk 8 6-8 (1945-92)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
            '5"/38 gun, MK38 base-fuzed special common projectile (1940-60)': Projectiles.US.POST_WWI_BASE_FUZED_SPECIAL_COMMON,
            '5"/51 gun, Mk 15 base-fuzed common projectile (1905 to 1950)': Projectiles.US.POST_WWI_BASE_FUZED_COMMON,
            '6"/47 gun, Mk 35 1-8 (1941-43)': Projectiles.US._6IN_MK35_16IN_MK8_APC,
            '6"/47 gun, Mk 35 9-11 (1943-80)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
            '6"/53 gun, Mk 27 1-6 hooded base-fuzed Special Common (1933-45)': Projectiles.US._6IN_MK27_SPECIAL_COMMON,
            '8"/55 gun, Mk 15 Hard-Nose Special Common (1930-45)': Projectiles.US._8IN_MK15_1_HARD_CAPPED_SPECIAL_COMMON,
            '8"/55 gun, Mk 19 1-3 (1938-45)': Projectiles.US._3IN_MK29_8IN_MK19_ACD_MK20_APC,
            '8"/55 gun, Mk 19 4-6 (1940-45)': Projectiles.US._8IN_MK19_4_6_APC,
            '8"/55 gun, Mk 21 1-4 (1941-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
            '8"/55 gun, Mk 21-5 (1944-72)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC
        }
        return us_mapping.get(table_name, Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC)
    elif nation == "Germany":
        if "38" in table_name or "40.6" in table_name or "15\"/47" in table_name:
            return Projectiles.Germany._38CM_PSGR
        return Projectiles.Germany._28_3_30_5_38CM_PSGR_MK_1911_1918
    elif nation == "Japan":
        if "16\"" in table_name:
            return Projectiles.Japan._16IN_FORGED_STEEL_APC
        return Projectiles.Japan.CAPPED_TYPE_91_AP_SAP
    elif nation == "Italy":
        return Projectiles.Italy.POST_1930_15_38CM_APC
    
    return 1  # Default

def main():
    table_names = get_table_names()
    base_dir = os.path.join('raw_data', 'penetration')
    files = [f for f in os.listdir(base_dir) if f.endswith('.html')]
    
    table_to_nation = {}
    for f in files:
        nation = f.replace('Penetration_', '').replace('.html', '')
        path = os.path.join(base_dir, f)
        with open(path, 'r', encoding='utf-8') as fh:
            soup = BeautifulSoup(fh.read(), 'html.parser')
            for h2 in soup.find_all('h2'):
                name = h2.get_text().strip()
                if name: table_to_nation[name] = nation

    armors = [
        (Armor.CA, "British CA"),
        (Armor.WWIICLA, "US Class A"),
        (Armor.TERNI, "Terni"),
        (Armor.KCNA1, "KC n/A"),
        (Armor.VH, "VH")
    ]
    
    nation_map = {
        "Britain": "BR",
        "France": "FR",
        "Germany": "GER",
        "United_States": "US",
        "Japan": "JP",
        "Italy": "IT"
    }
    
    armor_to_short = {
        "British CA": "BR",
        "US Class A": "US",
        "Terni": "IT",
        "KC n/A": "GER",
        "VH": "JP"
    }
    short_to_armor = {v: k for k, v in armor_to_short.items()}
    fixed_columns = ["Range", "Angle", "Velocity", "BR", "US", "IT", "GER", "JP"]

    # Summary statistics accumulator
    # Structure: nation_stats[short_nation][table_name] = { 'NL_diffs': [], 'EFF_diffs': [] }
    summary_stats_accumulator = {}

    nation_data = {}

    for name in table_names:
        nation = table_to_nation.get(name, "Unknown")
        short_nation = nation_map.get(nation, nation)
        if nation not in nation_data: 
            nation_data[nation] = {}
        if short_nation not in summary_stats_accumulator: 
            summary_stats_accumulator[short_nation] = {}
        summary_stats_accumulator[short_nation][name] = {'NL_diffs': [], 'EFF_diffs': []}

        data = get_penetration_data(name)
        if not data or not hasattr(data, 'ranges') or not data.ranges: 
            continue

        proj_enum = get_proj_enum(nation, name)
        #  If proj_enum is from Temporary, it might have pre-set values
        d = data.diameter
        wt = data.total_weight
        
        num_rows = len(data.ranges)
        
        results = []
        actual_results = []
        repro_results = []
        color_info = []
        
        for item in data.ranges:
            rng = item.range
            ob = item.angle_of_descent
            vs = item.velocity

            row_res = {'Range': rng, 'Angle': ob, 'Velocity': vs}
            row_act = {'Range': rng, 'Angle': ob, 'Velocity': vs}
            row_repro = {'Range': rng, 'Angle': ob, 'Velocity': vs}
            
            # Use binary search with run_preset logic
            def solve_ta(target_vs, limit_type, aid):
                # target_vs is striking velocity from table
                # limit_type is 'vlmt' or 'vebl'
                low, high = 0.1, 60.0
                # Using the user's debugfile approach: linear scan or binary search
                # Binary search is faster for Excel generation
                for _ in range(14): 
                    mid = (low + high) / 2
                    app = FaceHard80()
                    res_vlmt = app.run_preset(
                        ta=mid,
                        armr=aid,
                        proj=proj_enum,
                        d=d,
                        wt=wt,
                        ob=ob,
                        vs=vs
                    )
                    val = res_vlmt
                    if limit_type == 'vebl':
                         val = app.vebl if hasattr(app, 'vebl') else res_vlmt
                    
                    if val < target_vs:
                        low = mid
                    else:
                        high = mid
                return (low + high) / 2

            armor_map = {
                "BR": item.br,
                "IT": item.it,
                "GER": item.gr,
                "US": item.us,
                "JP": item.jp
            }
            
            # ARMOR_IDS mapping for solve_ta
            armor_ids = {
                "BR": Armor.Britain.CA,
                "IT": Armor.Italy.TERNI,
                "GER": Armor.Germany.KC_NA_1936,
                "US": Armor.US.WWIICLA,
                "JP": Armor.Japan.VH
            }

            for short_arm in ["BR", "US", "IT", "GER", "JP"]:
                pen = armor_map[short_arm]
                raw_nl = pen.nl
                raw_eff = pen.ef
                aid = armor_ids[short_arm]
                
                repro_nl_val, repro_eff_val = None, None
                diff_nl, diff_eff = None, None
                
                if isinstance(raw_nl, float) and raw_nl != 0:
                    repro_nl_val = solve_ta(vs, 'vlmt', aid)
                    diff_nl = round((repro_nl_val - raw_nl) / raw_nl, 4)
                    summary_stats_accumulator[short_nation][name]['NL_diffs'].append(diff_nl)
                    
                if isinstance(raw_eff, float) and raw_eff != 0:
                    repro_eff_val = solve_ta(vs, 'vebl', aid)
                    diff_eff = round((repro_eff_val - raw_eff) / raw_eff, 4)
                    summary_stats_accumulator[short_nation][name]['EFF_diffs'].append(diff_eff)

                row_res[f"{short_arm}_NL"] = diff_nl
                row_res[f"{short_arm}_EFF"] = diff_eff
                row_act[f"{short_arm}_NL"] = raw_nl
                row_act[f"{short_arm}_EFF"] = raw_eff
                row_repro[f"{short_arm}_NL"] = repro_nl_val
                row_repro[f"{short_arm}_EFF"] = repro_eff_val
            
            results.append(row_res)
            actual_results.append(row_act)
            repro_results.append(row_repro)
        
        if results:
            sheet_name = re.sub(r'[\\/*?:\[\]]', '_', name[:31])
            
            # Prepare full column list
            full_columns = ["Range", "Angle", "Velocity"]
            for sa in ["BR", "US", "IT", "GER", "JP"]:
                full_columns.append(f"{sa}_NL")
                full_columns.append(f"{sa}_EFF")

            df_res = pd.DataFrame(results).reindex(columns=full_columns)
            df_act = pd.DataFrame(actual_results).reindex(columns=full_columns)
            df_repro = pd.DataFrame(repro_results).reindex(columns=full_columns)
            
            nation_data[nation][sheet_name] = (df_res, df_act, df_repro)

    os.makedirs(os.path.join('output', 'formatted'), exist_ok=True)
    for nation, tables in nation_data.items():
        if not tables:
            continue
        short_nation = nation_map.get(nation, nation)
        filename = os.path.join('output', 'formatted', f"discrepancies_excel_formatted_{short_nation}.xlsx")
        print(f"Saving {filename}...")
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            for table_name, (df, df_actual, df_repro) in tables.items():
                # Write top-level nation headers
                # We will write the DataFrame starting from row 3 to leave room for headers
                df.to_excel(writer, sheet_name=table_name, index=False, startrow=1)
                worksheet = writer.sheets[table_name]
                
                # Merge and write Nation headers in Row 1
                from openpyxl.styles import Alignment
                center_align = Alignment(horizontal='center')
                for sa_idx, sa in enumerate(["BR", "US", "IT", "GER", "JP"]):
                    col_start = 4 + sa_idx * 2 # 1-indexed: 4 is D
                    worksheet.merge_cells(start_row=1, start_column=col_start, end_row=1, end_column=col_start+1)
                    cell = worksheet.cell(row=1, column=col_start)
                    cell.value = sa
                    cell.alignment = center_align

                # Format discrepancy table (MAPE %)
                # Row 2 (headers written by to_excel) has NL, EFF suffixes
                for col_idx, col_name in enumerate(df.columns):
                    col_letter = chr(65 + (col_idx % 26)) # basic support for A-Z
                    if col_idx >= 26: col_letter = chr(65 + col_idx // 26 - 1) + chr(65 + col_idx % 26)
                    
                    max_len = 10
                    if not df[col_name].empty:
                        max_val = df[col_name].astype(str).map(len).max()
                        max_len = max(max_len, max_val)
                    worksheet.column_dimensions[col_letter].width = (max_len + 2) * 1.2

                    if col_name.endswith("_NL") or col_name.endswith("_EFF"):
                        # Clean up headers in row 2 (strip nation prefix)
                        header_cell = worksheet.cell(row=2, column=col_idx+1)
                        header_cell.value = "NL" if col_name.endswith("_NL") else "EFF"
                        
                        for row_idx, val in enumerate(df[col_name], start=3):
                            if val is not None and not (isinstance(val, float) and math.isnan(val)):
                                cell = worksheet.cell(row=row_idx, column=col_idx + 1)
                                color = get_color(val)
                                is_bold = (color != "OMIT")
                                if color == "OMIT": color = "000000"
                                cell.font = Font(color=color, bold=is_bold)
                                cell.value = f"{round(val * 100, 2)}%"

                # Write Actual / Reproduced table below
                start_row = len(df) + 6
                worksheet.cell(row=start_row - 2, column=1, value="Actual / Reproduced: Actual / Reproduced")
                
                # Write nation headers for second table
                for sa_idx, sa in enumerate(["BR", "US", "IT", "GER", "JP"]):
                    col_start = 4 + sa_idx * 2
                    worksheet.merge_cells(start_row=start_row - 1, start_column=col_start, end_row=start_row - 1, end_column=col_start+1)
                    cell = worksheet.cell(row=start_row - 1, column=col_start)
                    cell.value = sa
                    cell.alignment = center_align

                # Prepare the "Actual / Reproduced" combined string view
                # We reuse the column structure of the top table
                for row_idx in range(len(df)):
                    # Range, Angle, Velocity
                    for c_idx in range(3):
                        worksheet.cell(row=start_row + 1 + row_idx, column=c_idx + 1, value=df_actual.iloc[row_idx, c_idx])
                    
                    # NL/EFF pairs
                    for sa_idx, sa in enumerate(["BR", "US", "IT", "GER", "JP"]):
                        for type_suffix in ["NL", "EFF"]:
                            col_key = f"{sa}_{type_suffix}"
                            col_idx = 4 + sa_idx * 2 + (0 if type_suffix == "NL" else 1)
                            
                            act_val = df_actual.iloc[row_idx].get(col_key)
                            rep_val = df_repro.iloc[row_idx].get(col_key)
                            diff_val = df.iloc[row_idx].get(col_key)
                            
                            if act_val is not None and rep_val is not None and not (isinstance(diff_val, float) and math.isnan(diff_val)):
                                cell = worksheet.cell(row=start_row + 1 + row_idx, column=col_idx)
                                color = get_color(diff_val)
                                is_bold = (color != "OMIT")
                                if color == "OMIT": color = "000000"
                                
                                act_s = round(act_val, 2) if isinstance(act_val, (int, float)) else act_val
                                rep_s = round(rep_val, 2) if isinstance(rep_val, (int, float)) else rep_val
                                
                                from openpyxl.cell.rich_text import CellRichText, TextBlock, InlineFont
                                rt = CellRichText()
                                rt.append(TextBlock(InlineFont(color=color, b=is_bold), f"{act_s} / {rep_s}"))
                                cell.value = rt
                            
                            # Sub headers for second table
                            worksheet.cell(row=start_row, column=col_idx, value=type_suffix)
                
                # Fix subheaders in second table for Range/Angle/Velocity
                for c_idx, c_name in enumerate(["Range", "Angle", "Velocity"]):
                    worksheet.cell(row=start_row, column=c_idx+1, value=c_name)

    # After all nations are done, create the summary file
    import numpy as np
    summary_filename = os.path.join('output', 'formatted', "discrepancy_summary.xlsx")
    print(f"Saving summary to {summary_filename}...")
    with pd.ExcelWriter(summary_filename, engine='openpyxl') as writer:
        for short_nation in sorted(summary_stats_accumulator.keys()):
            nation_stats_rows = []
            nation_stats_colors = []
            tables_in_nation = summary_stats_accumulator[short_nation]
            def sort_key(name):
                # Match diameter (d) and barrel length (L)
                # Example: 15"/45 gun -> d=15.0, L=45
                display_name = name
                if name == '16/45 gun, Mk 2B':
                    display_name = '16"/45 gun, Mk 2B'
                
                match_d = re.search(r'(\d+\.?\d*)"', display_name)
                match_l = re.search(r'/(\d+)', display_name)
                d = float(match_d.group(1)) if match_d else 0.0
                l = int(match_l.group(1)) if match_l else 0
                return (d, l, display_name.lower())

            sorted_table_names = sorted(tables_in_nation.keys(), key=sort_key, reverse=True)
            for table_name in sorted_table_names:
                diffs = tables_in_nation[table_name]
                nl_list = diffs['NL_diffs']
                eff_list = diffs['EFF_diffs']
                
                if not nl_list and not eff_list:
                    continue
                
                display_name = table_name
                if table_name == '16/45 gun, Mk 2B':
                    display_name = '16"/45 gun, Mk 2B'
                
                row_stat = {'Table Name': display_name}
                
                def fmt_stat(nl_val, eff_val):
                    nl_s = f"({round(nl_val * 100, 2)}%)" if nl_val is not None else ""
                    eff_s = f"{round(eff_val * 100, 2)}%" if eff_val is not None else ""
                    return f"{nl_s} {eff_s}".strip()

                def get_bias(data_list):
                    if not data_list: return None
                    pos_diffs = [d for d in data_list if d > 0]
                    neg_diffs = [d for d in data_list if d < 0]
                    if len(pos_diffs) / len(data_list) > 2/3:
                        return np.mean(pos_diffs)
                    elif len(neg_diffs) / len(data_list) > 2/3:
                        return np.mean(neg_diffs)
                    return None

                nl_bias_v = get_bias(nl_list)
                eff_bias_v = get_bias(eff_list)
                
                nl_mean = np.mean(np.abs(nl_list)) if nl_list else None
                eff_mean = np.mean(np.abs(eff_list)) if eff_list else None

                nl_max = np.max(np.abs(nl_list)) if nl_list else None
                eff_max = np.max(np.abs(eff_list)) if eff_list else None

                nl_min = np.min(np.abs(nl_list)) if nl_list else None
                eff_min = np.min(np.abs(eff_list)) if eff_list else None

                nl_std = np.std(np.abs(nl_list)) if nl_list else None
                eff_std = np.std(np.abs(eff_list)) if eff_list else None

                row_stat['Bias'] = (nl_bias_v, eff_bias_v)
                row_stat['Mean'] = (nl_mean, eff_mean)
                row_stat['Max'] = (nl_max, eff_max)
                row_stat['Min'] = (nl_min, eff_min)
                row_stat['Std'] = (nl_std, eff_std)
                
                nation_stats_rows.append(row_stat)
            
            if nation_stats_rows:
                df_summary = pd.DataFrame(nation_stats_rows)
                df_summary.to_excel(writer, sheet_name=short_nation, index=False)
                
                # Auto-adjust column width and apply colors
                worksheet = writer.sheets[short_nation]
                from openpyxl.cell.rich_text import CellRichText, TextBlock, InlineFont

                for col_idx, col in enumerate(worksheet.columns):
                    max_length = 0
                    column_letter = col[0].column_letter
                    col_name = col[0].value
                    
                    if col_name in ['Bias', 'Mean', 'Max', 'Min', 'Std']:
                        for cell in col[1:]: # skip header
                            row_idx = cell.row
                            row_data = df_summary.iloc[row_idx-2][col_name]
                            if isinstance(row_data, tuple):
                                v_nl, v_eff = row_data
                                rt = CellRichText()
                                if v_nl is not None:
                                    c_nl = get_color(v_nl)
                                    if c_nl == "OMIT": c_nl = "000000"
                                    rt.append(TextBlock(InlineFont(color=c_nl), f"({round(v_nl * 100, 2)}%)"))
                                if v_nl is not None and v_eff is not None:
                                    rt.append(" ")
                                if v_eff is not None:
                                    c_eff = get_color(v_eff)
                                    if c_eff == "OMIT": c_eff = "000000"
                                    rt.append(TextBlock(InlineFont(color=c_eff), f"{round(v_eff * 100, 2)}%"))
                                cell.value = rt
                                val_str = str(rt)
                            else:
                                val_str = str(cell.value) if cell.value else ""
                            max_length = max(max_length, len(val_str))
                    else:
                        for cell in col:
                            if cell.value:
                                max_length = max(max_length, len(str(cell.value)))

                    adjusted_width = (max_length + 2) * 1.2
                    worksheet.column_dimensions[column_letter].width = adjusted_width

if __name__ == "__main__":
    main()
