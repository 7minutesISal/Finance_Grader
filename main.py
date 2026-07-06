from main_moduls import stock
import Selection as ST
import plot_image #import module
import pandas as pd

def yfinance_open():
    try:
        my_favorite_stocks = str(input("Stock Name :"))
        include_name = [t.strip().upper() for t in my_favorite_stocks.split(",") if t.strip()]
    except ValueError:
        print("input just stock name")
    #my_favorite_stocks = ['AAPL', 'MSFT', 'PTT.BK', 'CPALL.BK']
    names, debts, equities, net_incomes, shareholders = ST.open_file_yfinance(include_name)
    for i in range(len(names)):
        stock_name = names[i]
        Total_debt = debts[i]
        equity = equities[i]
        Net_Income = net_incomes[i]
        Shareholder = shareholders[i]

        New_stock = stock(
            name=stock_name,
            total_debt=Total_debt,
            equity=equity,
            NetIncome=Net_Income,
            Shareholder=Shareholder
        )
        de_ratio = New_stock.condition_de_ratio()
        Roe = New_stock.condition_Roe()

        print(f"\n {stock_name} ")
        print(f"{de_ratio}")
        print(f"{Roe}")

    graph_Open(
        stockname=names, 
        Total_debt_ser=debts,
        equity_ser=equities,
        Netincome_ser=net_incomes,
        ShareHolder_ser=shareholders
        )
def calculate_all_stock():
    print("choose for calculate\n -----")

    file_data = ST.file_found()
    if file_data is None:
        return
    columns_file , df = file_data

    Total_debt_ser = ST.choose_and_change(df, columns_file, "เลือกข้อมูล Total Debt")
    equity_ser = ST.choose_and_change(df, columns_file, "เลือกข้อมูล Equity")
    Netincome_ser = ST.choose_and_change(df, columns_file, "เลือกข้อมูล NetIncome")
    ShareHolder_ser = ST.choose_and_change(df, columns_file, "เลือกข้อมูล Shareholder")

    excel_data_report = []
    stock_names_list = []
    for i in range(len(df)):#See data in selection.df
        stock_name = df.loc[i, "index"]if "index" in df.columns else f"Stock_{i}" # Look stock name in selection.df by use loc
        stock_names_list.append(stock_name)
        
        #input data one stock at the time
        Total_debt = Total_debt_ser[i]
        equity = equity_ser[i]
        Netincome = Netincome_ser[i]
        ShareHolder = ShareHolder_ser[i]

        #input raw data to calculate for grader
        New_stock = stock(
            name=stock_name,
            total_debt=Total_debt,
            equity=equity,
            NetIncome=Netincome,
            Shareholder=ShareHolder
        )

        de_ratio_report = New_stock.condition_de_ratio()
        Roe_report = New_stock.condition_Roe()

        excel_data_report.append({
            "Stock name" : stock_name,
            "total debt" : Total_debt,
            "Equity" : equity,
            "NetIncome" : Netincome,
            "Shareholder" : ShareHolder,
            "de Ratio" : de_ratio_report,
            "Roe" : Roe_report
        })

        print(f"\n {stock_name} ")
        print(f"{New_stock.condition_de_ratio()}")
        print(f"{New_stock.condition_Roe()}")

    excel_export(
        excel_file=excel_data_report
        )
    
    #this is function graph,input data 
    graph_Open(
        stockname=stock_names_list,
        Total_debt_ser=Total_debt_ser,
        equity_ser=equity_ser, 
        Netincome_ser=Netincome_ser,
        ShareHolder_ser=ShareHolder_ser
        )

def excel_export(excel_file):
    df_report = pd.DataFrame(excel_file)
    output_name = "Financial_Grader_Report.xlsx"
    return df_report.to_excel(output_name, index=False, engine='openpyxl')

def graph_Open(stockname,Total_debt_ser,equity_ser,Netincome_ser,ShareHolder_ser):#this function graph
    Choice = ['Yes','No']
    for number , Text in enumerate(Choice):
        print(f"{number + 1}: {Text}") #print Yes or No
    while True:
        try:
            graph_choice = int(input("You want gragh? :")) - 1 #Choice yes or no
            if graph_choice == 0 : #cheak You put 0
                #this input plot_image and call work graph
                graph = plot_image.graph(
                    stock_names=stockname,
                    Total_debt_ser=Total_debt_ser,
                    equity_ser=equity_ser, 
                    Netincome_ser=Netincome_ser,
                    ShareHolder_ser=ShareHolder_ser,
                )

                graph.create_image() #Call work for show
                break #Stop
            else:
                break #stop
        except ValueError:
            continue #if you put Error data ,lt ask with you again

Choose_what_you_want = ["yfinance", "Data raw"]
for i in range(len(Choose_what_you_want)):
    print(f"{i+1} : {Choose_what_you_want[i]}")

while True:
    try:
        What_NEED = int(input("Choose : ")) - 1
        if 0 <= What_NEED < 2 :
            pass
        else:
            continue
    except ValueError:
        print("input Number")
    if What_NEED == 0 :
        print(yfinance_open())
    elif What_NEED == 1 :
        print(calculate_all_stock())
    break
