import pandas as pd
import os
import yfinance as yf

def open_file_yfinance(Ticker_list):
    stock_name = []
    total_debt_ser = []
    equity_ser = []
    Net_income_ser = []
    Shareholder_ser = []
    for ticker in Ticker_list:
        try:
            stock_Data = yf.Ticker(ticker)
            df_balance = stock_Data.balance_sheet
            df_finance = stock_Data.financials

            debt = df_balance.loc['Total Debt'].iloc[0]
            equity = df_balance.loc['Stockholders Equity'].iloc[0]
            net_income = df_finance.loc['Net Income'].iloc[0]
            Shareholder = equity

            stock_name.append(ticker)
            total_debt_ser.append(debt)
            equity_ser.append(equity)
            Net_income_ser.append(net_income)
            Shareholder_ser.append(Shareholder)
        except KeyError as e:
            print(f"Not found {e}")
        except Exception as e:
            print(f"something wrong{e}")
    
    return stock_name, total_debt_ser, equity_ser, Net_income_ser, Shareholder_ser

def file_found():
    #file_address = input("Address file Excel(stock.xlsx)")
    file_name = input("Name File : ").strip()

    #find the location file
    Current_address_file = os.path.dirname(__file__)

    if not (file_name.endswith('.xlsx') or file_name.endswith('.xls') or file_name.endswith('.csv')):#if file on .??? ,it put .csv
            file_name += ".csv"

    file_name_safe = os.path.basename(file_name)
    #connet addressfile with file for see data
    file_address = os.path.join(Current_address_file, file_name_safe)

    if file_name_safe.endswith('.xlsx') or file_name_safe.endswith('.xls'):#cheak this excel
        df = pd.read_excel(file_address, index_col=0, engine="openpyxl").T
        #df = pd.read_excel(file_address, index_col=0, engine="openpyxl").T
    else:
        df = pd.read_csv(file_address, encoding='utf-8', index_col=0).T

    df = df.reset_index()
    colums_file = df.columns.to_list()

    #print number is connet with data
    for index, headerName in enumerate(colums_file):
        print(f"{index} | {headerName}")
    return colums_file , df

def choose_and_change(df, columns_file, prompt_text):
    print(f"\n>> [ {prompt_text} ]")
    #choose number is connet data you want
    while True:
        try:
            Choose_number = int(input("What is you need :"))
            if 0 <= Choose_number < len(columns_file):
                selection = columns_file[Choose_number]
                break
            else:
                continue
        except ValueError:
            print("Number only")
    df[selection] = pd.to_numeric(df[selection], errors='coerce')
    return df[selection]

if __name__ == "__main__":
    pass