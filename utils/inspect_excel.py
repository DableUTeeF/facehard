import pandas as pd

def inspect_excel(file_path):
    xl = pd.ExcelFile(file_path)
    print(f"Sheets in {file_path}: {xl.sheet_names}")
    for sheet in xl.sheet_names:
        df = xl.parse(sheet)
        print(f"\n--- Sheet: {sheet} ---")
        print(df.head(10))

if __name__ == "__main__":
    inspect_excel("FacehardExcel v0.7.xlsx")
