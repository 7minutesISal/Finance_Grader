import pandas as pd
import os
import openpyxl

def open_file_excel():
    return pd.read_excel(file_address, index_col=0, engine="openpyxl").T

#file_address = input("Address file Excel(stock.xlsx)")
file_name = input("Name File :")

#find the location file
Current_address_file = os.path.dirname(__file__)

if not (file_name.endswith('.xlsx') or file_name.endswith('.xls') or file_name.endswith('.csv')):#if file on .??? ,it put .csv
        file_name += ".csv"

file_name_safe = os.path.basename(file_name)
#connet addressfile with file for see data
file_address = os.path.join(Current_address_file, file_name_safe)

if file_name_safe.endswith('.xlsx') or file_name_safe.endswith('.xls'):#cheak this excel
    df = open_file_excel()
    #df = pd.read_excel(file_address, index_col=0, engine="openpyxl").T
else:
    df = pd.read_csv(file_address, encoding='utf-8', index_col=0).T

df = df.reset_index()
colums_file = df.columns.to_list()

#print number is connet with data
for index, headerName in enumerate(colums_file):
    print(f"{index} | {headerName}")

def choose_and_change():
    #choose number is connet data you want
    while True:
        try:
            Choose_number = int(input("What is you need :"))
            if 0 < Choose_number < len(colums_file):
                selection = colums_file[Choose_number]
                break
            else:
                continue
        except ValueError:
            print("Number only")
    df[selection] = pd.to_numeric(df[selection], errors='coerce')
    return df[selection]

if __name__ == "__main__":
    open_file_excel()