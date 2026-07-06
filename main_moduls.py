
class stock:
    def __init__(
            self,
            name : str = "",
            total_debt:float = 0, #input debt
            equity: float = 0, #input equtiy
            NetIncome: float = 0, #input Netincome
            Shareholder: float = 0
            ):
        self.name = name
        self._total_debt = total_debt
        self._equity = equity
        self._NetIncome = NetIncome
        self._Shareholder = Shareholder
    
    @property
    def total_debt(self):
        return self._total_debt
    
    #Error
    @total_debt.setter
    def total_debt(self, value):
        if value < 0 :
            raise ValueError(f"{self.name} debt - ")
        self._total_debt = value
        
    def calculate_de_ratio(self):#calculate de ratio
        if self._equity == 0:
            return 0.0
        return self._total_debt / self._equity
    
    def calculate_Roe (self): #calculate Roe
        if self._Shareholder == 0:
            return 0.0
        return (self._NetIncome / self._Shareholder) * 100
    
    #condition de ratio , roe
    def condition_de_ratio(self):
        de_ratio = self.calculate_de_ratio()
        if de_ratio > 2:
            return f"De Ratio | {de_ratio:.2f} high risk"
        elif de_ratio <= 2 and de_ratio >= 1:
            return f"De Ratio | {de_ratio:.2f} Be careful"
        else:
            return f"De Ratio | {de_ratio:.2f} Strong"
        
    def condition_Roe(self):
        Roe = self.calculate_Roe()
        if Roe < 10:
            return f"ROE | {Roe:.2f} It kinna Bad |"
        elif Roe >= 10 and Roe < 15 :
            return f"ROE | {Roe:.2f} It.. uhh... GOOD |"
        elif Roe >= 15:
            return f"ROE | {Roe:.2f} WOW, IT GOOD |"
        