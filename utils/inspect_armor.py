import pandas as pd

def check_armor_data(file_path):
    xl = pd.ExcelFile(file_path)
    df = xl.parse('Armor Data', header=None)  # No header to see indices clearly
    print(df.iloc[10:25, 0:15])


if __name__ == "__main__":
    check_armor_data("FacehardExcel v0.7.xlsx")
