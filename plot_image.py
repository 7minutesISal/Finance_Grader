import matplotlib.pyplot as plt
import Selection
import calculate_automated_finance

class graph:
    def __init__(self,Total_debt_ser, equity_ser, Netincome_ser, ShareHolder_ser):
        self.total_debt = Total_debt_ser
        self.equity = equity_ser
        self.NetIncome = Netincome_ser
        self.Shareholder = ShareHolder_ser

    def create_image(self):
        stock_names = []
        de_ratios = []
        Roe = []
        for i in range(len(Selection.df)):
            stock_name = Selection.df.loc[i, "index"]

            #input raw data to calculate for graph
            calculate = calculate_automated_finance.financial_calculate(
                total_debt=self.total_debt[i],
                equity=self.equity[i],
                NetIncome=self.NetIncome[i],
                Shareholder=self.Shareholder[i]
            )
            try: #calculate data
                De = calculate.calculate_de_ratio()
                roe = calculate.calculate_ROE()

                de_ratios.append(De)
                Roe.append(roe)
                stock_names.append(stock_name)
            except ValueError:
                print(f"{stock_name} this have divide 0")
        plt.figure(figsize=(10, 6))
        #create graph x = de_ratio , y = Roe
        plt.scatter(de_ratios, Roe, color='blue',edgecolors='Black',s=120, zorder=3)
        for i , Text in enumerate(stock_names):
            plt.annotate(Text, (de_ratios[i], Roe[i]),xytext=(8, 5),fontsize=10,textcoords='offset points', weight='bold')
        plt.xlabel('De_ratio (the less the better)')
        plt.ylabel('Roe (higher the better)')
        plt.show()