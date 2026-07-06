import matplotlib.pyplot as plt
import Selection
from main_moduls import stock

class graph:
    def __init__(self,stock_names,Total_debt_ser, equity_ser, Netincome_ser, ShareHolder_ser):
        self.stock_name = stock_names
        self.total_debt = Total_debt_ser
        self.equity = equity_ser
        self.NetIncome = Netincome_ser
        self.Shareholder = ShareHolder_ser

    def create_image(self):
        stock_names = []
        de_ratios = []
        Roe = []
        for i in range(len(self.stock_name)):
            stock_name = self.stock_name[i]

            #input raw data to calculate for graph
            calculate = stock(
                name = stock_name,
                total_debt=self.total_debt[i],
                equity=self.equity[i],
                NetIncome=self.NetIncome[i],
                Shareholder=self.Shareholder[i]
            )
            try: #calculate data
                De = calculate.calculate_de_ratio()
                roe = calculate.calculate_Roe()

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
    
    def create_image_yfinance(self):
        stock_names = []
        de_ratios = []
        Roe = []
        for i in range(len(self.stock_name)):
            stock_name = self.stock_name[i]

            #input raw data to calculate for graph
            calculate = stock(
                name=stock_name,
                total_debt=self.total_debt[i],
                equity=self.equity[i],
                NetIncome=self.NetIncome[i],
                Shareholder=self.Shareholder[i]
            )
            try: #calculate data
                De = calculate.calculate_de_ratio()
                roe = calculate.calculate_Roe()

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
        pass