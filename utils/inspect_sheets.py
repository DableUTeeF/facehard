import pandas as pd

def check_sheets(file_path, sheets):
    xl = pd.ExcelFile(file_path)
    for sheet in sheets:
        df = xl.parse(sheet)
        print(f"\n--- Sheet: {sheet} ---")
        # Print first few rows and columns to see headers and some data
        print(df.iloc[:15, :10])

if __name__ == "__main__":
    target_sheets = ['Armor Data', 'ProjectileProps Data', 'FACECALC', 'PLUGCALC']
    check_sheets("FacehardExcel v0.7.xlsx", target_sheets)
