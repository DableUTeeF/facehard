import pandas as pd

def find_data(file_path, sheet_name):
    xl = pd.ExcelFile(file_path)
    df = xl.parse(sheet_name, header=None)
    # Print the whole block where we expect data
    for i in range(10, 30):
        row = df.iloc[i].tolist()
        # Only print if there's more than one non-NaN value
        if sum(pd.notna(row)) > 1:
             print(f"Row {i}: {row[:20]}")

if __name__ == "__main__":
    print("--- Armor Data ---")
    find_data("FacehardExcel v0.7.xlsx", 'Armor Data')
    print("\n--- ProjectileProps Data ---")
    find_data("FacehardExcel v0.7.xlsx", 'ProjectileProps Data')
