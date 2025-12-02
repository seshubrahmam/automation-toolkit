import pandas as pd

def clean_excel(input_file, output_file):
    df = pd.read_excel(input_file)
    df = df.drop_duplicates()
    df = df.dropna(how='all')
    df.to_excel(output_file, index=False)

if __name__ == "__main__":
    print("This script cleans an Excel file by removing duplicates and empty rows.")