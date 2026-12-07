import os
import re
from main import FaceHard80
from facehard.constants import Nation
from debugfile import Projectiles
from utils.navweaps_parser import get_penetration_data

def run_audit(table_name, data):
    # Audit for German 15"/47 gun (SK C/34)
    table_name = '15"/47 gun'
    data = get_penetration_data(table_name)
    if not data:
        print(f"Could not find data for {table_name}")
        return

    # Metadata for 15"/47: Mass 1764-lb with 1552-lb body
    # Using German Proj 15 (38CM PSGR.M.K. L/4,4)
    # Caliber 15.0" (38cm)
    
    app = FaceHard80()
    results = []
    
    # We check first few rows against German armor (KC n/A)
    # In the raw data table, Column 16-19 (0-based) are KC n/A (H, NL, EFF, Deck)
    # Based on xargs -n 28:
    # 0 (range) 0 (angle) 2690 (vel) ... 
    # Col 16: H, Col 17: NL, Col 18: EFF
    
    # Actually, from xargs output:
    # 0 0 2690 32.2 (Brit CA H) - (Brit CA NL) 31.4 (Brit CA EFF) 31.1 (Brit CA Deck) 
    # 0 (US ClA H) 36 (US ClA NL) - (US ClA EFF) 35.1 (US ClA Deck) 34.8 (US ClA Deck?)
    # Wait, the structure is complex. Let's use the parser's mapped columns.
    
    nation = Nation.GERMANY.value
    # Get metadata from parser
    meta = data.get('_metadata', {})
    shell_props = meta.get('shell_props', {})
    
    d = shell_props.get('diameter', 15.0)
    wt = shell_props.get('total_weight', 1764.0)
    
    # German shell constants - need to map from table_name or comments
    # Bismarck 15" is Proj 15
    # Hipper 8" is Proj 13
    # Scharnhorst 11" is Proj 14
    
    if "15\"" in table_name:
        proj_id = 15
    elif "11.1\"" in table_name:
        proj_id = 14
    elif "8\"" in table_name:
        proj_id = 13
    else:
        proj_id = 15 # Default
    
    # Body weight (wb) extraction
    mass_text = shell_props.get('Mass', '')
    match_wb = re.search(r'with ([\d,]+)-lb body', mass_text)
    wb = float(match_wb.group(1).replace(',', '')) if match_wb else wt * 0.88 # rough approx if missing
    
    print(f"Auditing {table_name}: D={d}, WT={wt}, WB={wb}, Proj={proj_id}")
    print(f"{'Range':>6} {'Vel':>6} {'Ang':>6} | {'Target NL':>10} {'Repo NL':>10} {'Diff':>8} | {'Target EFF':>10} {'Repo EFF':>10} {'Diff':>8}")
    
    for i in range(len(data['Range'])):
        rng = data['Range'][i]
        vs = data['Velocity'][i]
        ang = data['Angle'][i]
        
        # Target values (German KC n/A)
        target_nl = data.get('KC n/A_NL', [None]*len(data['Range']))[i]
        target_eff = data.get('KC n/A_EFF', [None]*len(data['Range']))[i]
        
        if target_nl is None or target_nl == '-':
             continue
        
        # Calculate NBL for target thickness
        ta = float(target_nl)
        # We need to set armor_id=10 for KC n/A
        repo_nl = app.run_preset(ta, 10, nation, proj_id, d, wt, ang, vs, wb)
        
        # For EFF, we check app.vltru or app.vlshat
        # EFF is usually the limit where projectile breaks or damage is accounted.
        # In FaceHard80, vlmt is the lower of vltru/vlshat
        
        ta_eff = float(target_eff) if target_eff != '-' else ta
        app.run_preset(ta_eff, 10, nation, proj_id, d, wt, ang, vs, wb)
        # Check if it was a shatter or intact limit
        # vebl in BASIC was often vitru
        repo_eff = app.vltru if app.shat == 0 else app.vlshat
        
        diff_nl = repo_nl - vs
        diff_eff = repo_eff - vs
        
        print(f"{rng:>6} {vs:>6} {ang:>6} | {vs:>10} {repo_nl:>10.2f} {diff_nl:>8.2f} | {vs:>10} {repo_eff:>10.2f} {diff_eff:>8.2f}")

def main():
    guns = ['15"/47 gun', '11.1"/54 gun', '8"/60 gun']
    for gun in guns:
        print(f"\n{'='*20} {gun} {'='*20}")
        data = get_penetration_data(gun)
        if data:
            run_audit(gun, data)
        else:
            print(f"No data for {gun}")

if __name__ == "__main__":
    main()
