import pandas as pd

def scan_sheet_full(file_path, sheet_name):
    xl = pd.ExcelFile(file_path)
    df = xl.parse(sheet_name, header=None)
    for i, row in df.iterrows():
        non_na = row[row.notna()]
        if not non_na.empty:
            print(f"Row {i:2}: {non_na.to_dict()}")

if __name__ == "__main__":
    print("=== Scanning main calculation sheet ===")
    scan_sheet_full("FacehardExcel v0.7.xlsx", 'main calculation sheet')
