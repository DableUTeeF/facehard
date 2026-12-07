import pandas as pd

def inspect_german_discrepancies():
    file_path = 'output/formatted/discrepancies_excel_formatted_GER.xlsx'
    xl = pd.ExcelFile(file_path)
    
    guns = ['15"_47 gun', '11.1"_54 gun', '8"_60 gun']
    
    for gun in guns:
        if gun in xl.sheet_names:
            print(f"\n=== {gun} ===")
            df = xl.parse(gun)
            # Display the first few rows (percentage differences)
            print("Percentage Differences (Top):")
            print(df[['Range', 'Angle', 'Velocity', 'GER']].head(10))
            
            # Find the 'Actual vs Reproduced' marker to show the absolute values
            marker_idx = df[df['Range'].astype(str).str.contains('Actual vs Reproduced', na=False)].index
            if not marker_idx.empty:
                start_idx = marker_idx[0] + 1
                print("\nActual vs Reproduced (Top):")
                print(df[['Range', 'Angle', 'Velocity', 'GER']].iloc[start_idx:start_idx+10])
        else:
            print(f"\nGun {gun} not found in sheets.")

if __name__ == "__main__":
    inspect_german_discrepancies()
