import pandas as pd

def check_calc_sheets(file_path):
    xl = pd.ExcelFile(file_path)
    sheets = ['FACECALC', 'PLUGCALC', 'THRESHOLDCALC']
    for s in sheets:
        df = xl.parse(s, header=None)
        print(f"\n=== Sheet: {s} ===")
        # Print first 20 rows and 10 columns
        print(df.iloc[:20, :10])

if __name__ == "__main__":
    check_calc_sheets("FacehardExcel v0.7.xlsx")
