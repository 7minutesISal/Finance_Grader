class financial_calculate: #for calculate de_ratio
    def __init__(self,
                  total_debt:float = 0, #input debt
                  equity: float = 0, #input equtiy
                  NetIncome: float = 0, #input Netincome
                  Shareholder: float = 0 
                  ):
        self.total_debt = total_debt
        self.equity = equity
        self.NetIncome = NetIncome
        self.Shareholder = Shareholder

    def calculate_de_ratio(self):
        if self.equity == 0: #in math can't divide 0
            raise ValueError("None, Not 0")
        de_ratio = self.total_debt / self.equity
        return de_ratio #return value
    def calculate_ROE(self):
        if self.Shareholder == 0: #in math can't divide 0
            raise ValueError("None, Not 0")
        return self.NetIncome / self.Shareholder #return value

    