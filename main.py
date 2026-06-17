from automated_Finance_Grader import inputdata
import Selection #import module

def calculate_de_ratio():
    print("Choose total debt")
    total_debt = Selection.choose_and_change() #Choose total debt data
    print("Choose equity")
    equity = Selection.choose_and_change() #Choose eqity data
    #calculate de_ratio 
    return inputdata(total_debt=total_debt, equity=equity).de_ratio_calculate_succeed()

def calculate_ROE():
    print("Choose NetIncome")
    Netincome = Selection.choose_and_change()
    print("Choose Shareholder")
    ShareHolder = Selection.choose_and_change()
    return inputdata(NetIncome=Netincome, Shareholder=ShareHolder).ROE_calculate_succeed()

print(calculate_ROE())

