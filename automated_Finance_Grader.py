import calculate_automated_finance as calculate_automated_finance #Modul calculate Finance
import importdata as importdata #import Module if else 

class inputdata:
    def __init__(self,total_debt:float = 0, #input debt
                    equity: float = 0, #input equtiy
                    NetIncome: float = 0, #input Netincome
                    Shareholder: float = 0 
                    ):
        self.total_debt = total_debt
        self.equity = equity
        self.NetIncome = NetIncome
        self.Shareholder = Shareholder
    #de_ratio
    #input data finance in calculate finance
    def de_ratio_calculate_succeed(self):
        de_ratio = calculate_automated_finance.financial_calculate(total_debt=self.total_debt,equity=self.equity).calculate_de_ratio()
        #input de_ratio in if_else 
        condition_de_ratio = importdata.condition(de_ratio=de_ratio)
        #condition 
        calculate_De_Ratio = condition_de_ratio.de_ratioIFelse()
        return calculate_De_Ratio

    #ROE
    #input financial_calculate_ROE first for input data before calculate
    def ROE_calculate_succeed(self):
        ROE_ratio = calculate_automated_finance.financial_calculate(NetIncome=self.NetIncome,Shareholder=self.Shareholder).calculate_ROE()
        #input for condition
        condition_ROE = importdata.condition(ROE_ratio=ROE_ratio)
        calculate_ROE = condition_ROE.ROE_ratio_condition()
        return calculate_ROE

#test test lt nothing
#printdata = inputdata(total_debt=120, equity=20).de_ratio_calculate_succeed()
#print(printdata)
#printROE = inputdata(NetIncome=120, Shareholder=30).ROE_calculate_succeed()
#print(printROE)