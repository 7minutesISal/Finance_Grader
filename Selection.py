import pandas as pd
import os

#file_address = input("Address file Excel(stock.xlsx)")
file_name = input("Name File :")

#find the location file
Current_address_file = os.path.dirname(__file__)

#connet addressfile with file for see data
file_address = os.path.join(Current_address_file, file_name)
df = pd.read_csv(file_address, encoding='utf-8', index_col=0).T
df = df.reset_index()
colums_file = df.columns.to_list()

#print number is connet with data
for index, headerName in enumerate(colums_file):
    print(f"{index} | {headerName}")

def choose_and_change():
    #choose number is connet data you want
    Choose_data = int(input("Choose :"))
    selection = colums_file[Choose_data]
    
    #Show selection data
    df[selection] = pd.to_numeric(df[selection], errors='coerce')
    choose_dict = df[selection].to_dict()
    return choose_dict[0]

