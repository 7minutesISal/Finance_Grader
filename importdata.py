class condition:
    def __init__(self,
                de_ratio:float = 0,
                ROE_ratio:float = 0
                ):
        self.de_ratio = de_ratio #value
        self.ROE_ratio = ROE_ratio
    def de_ratioIFelse(self): #condition
        if self.de_ratio > 2:
            return f"De Ratio | {self.de_ratio} high risk"
        elif self.de_ratio <= 2 and self.de_ratio >= 1:
            return f"De Ratio | {self.de_ratio} Be careful"
        else:
            return f"De Ratio | {self.de_ratio} Strong"
        
    def ROE_ratio_condition(self):#condition
        if self.ROE_ratio < 10:
            return f"ROE | {self.ROE_ratio} It kinna Bad |"
        elif self.ROE_ratio >= 10 and self.ROE_ratio < 15 :
            return f"ROE | {self.ROE_ratio} It.. uhh... GOOD |"
        elif self.ROE_ratio >= 15:
            return f"ROE | {self.ROE_ratio} WOW, IT GOOD |"