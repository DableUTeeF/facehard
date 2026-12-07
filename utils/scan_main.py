import pandas as pd

def scan_sheet_selective(file_path, sheet_name):
    xl = pd.ExcelFile(file_path)
    df = xl.parse(sheet_name, header=None)
    print(f"--- {sheet_name} ---")
    for i, row in df.iterrows():
        non_na = row[row.notna()]
        # Print rows that look like labels or key-value pairs
        if not non_na.empty:
            # Check if it contains some keywords
            row_str = str(non_na.values)
            if any(k in row_str for k in ['=', 'NBL', 'HBL', 'Limit', 'calc', 'FACECALC']):
                 print(f"Row {i:2}: {non_na.to_dict()}")

if __name__ == "__main__":
    scan_sheet_selective("FacehardExcel v0.7.xlsx", 'main calculation sheet')
    scan_sheet_selective("FacehardExcel v0.7.xlsx", 'Ins&Outs')
