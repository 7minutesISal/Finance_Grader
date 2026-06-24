from automated_Finance_Grader import inputdata
import plot_image
import Selection #import module

def calculate_all_stock():
    print("choose for calculate\n -----")

    print("Choose total debt")
    Total_debt_ser = Selection.choose_and_change() #Choose total debt data

    print("Choose equity")
    equity_ser = Selection.choose_and_change()#Choose eqity data

    print("Choose NetIncome")
    Netincome_ser = Selection.choose_and_change()

    print("Choose Shareholder")
    ShareHolder_ser = Selection.choose_and_change()

    for i in range(len(Selection.df)):#See data in selection.df
        stock_name = Selection.df.loc[i, "index"] # Look stock name in selection.df by use loc
        #input data one stock at the time
        Total_debt = Total_debt_ser[i]
        equity = equity_ser[i]
        Netincome = Netincome_ser[i]
        ShareHolder = ShareHolder_ser[i]

        #input raw data to calculate for grader
        grader = inputdata(
            total_debt=Total_debt,
            equity=equity,
            NetIncome=Netincome,
            Shareholder=ShareHolder
        )
        
        print(f"\n-- Stock Name : {stock_name} --"),
        print(f"{grader.de_ratio_calculate_succeed()}"),
        print(f"{grader.ROE_calculate_succeed()}")

    #this is function graph,input data 
    graph_Open(
        Total_debt_ser=Total_debt_ser,
        equity_ser=equity_ser, 
        Netincome_ser=Netincome_ser,
        ShareHolder_ser=ShareHolder_ser
        )
        
def graph_Open(Total_debt_ser,equity_ser,Netincome_ser,ShareHolder_ser):#this function graph
    Choice = ['Yes','No']
    for number , Text in enumerate(Choice):
        print(f"{number + 1}: {Text}") #print Yes or No
    while True:
        try:
            graph_choice = int(input("You want gragh? :")) - 1 #Choice yes or no
            if graph_choice == 0 : #cheak You put 0
                #this input plot_image and call work graph
                graph = plot_image.graph(
                    Total_debt_ser=Total_debt_ser,
                    equity_ser=equity_ser, 
                    Netincome_ser=Netincome_ser,
                    ShareHolder_ser=ShareHolder_ser
                )
            
                graph.create_image() #Call work for show
                break #Stop
            else:
                break #stop
        except ValueError:
            continue #if you put Error data ,lt ask with you again
if __name__ == "__main__":
    calculate_all_stock()