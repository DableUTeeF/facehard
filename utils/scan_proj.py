import pandas as pd

def scan_sheet(file_path, sheet_name, rows=(0, 50), cols=(0, 40)):
    xl = pd.ExcelFile(file_path)
    df = xl.parse(sheet_name, header=None)
    subset = df.iloc[rows[0]:rows[1], cols[0]:cols[1]]
    
    # Print row by row, only non-empty parts
    for i, row in subset.iterrows():
        non_na = row[row.notna()]
        if not non_na.empty:
            print(f"Row {i:2}: {non_na.to_dict()}")

if __name__ == "__main__":
    print("=== Scanning ProjectileProps Data ===")
    scan_sheet("FacehardExcel v0.7.xlsx", 'ProjectileProps Data')
