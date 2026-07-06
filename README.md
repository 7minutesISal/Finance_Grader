Automated Finance Grader

this is tool for finance deratio, ROE , other(Now have two option) and read file csv and excel, Now you can use yfinance alright (sorry HAHAH in future I maybe better than now)

and location your file should in same location finance program file

Project Structure
- main.py - this is center program
- main_moduls.py include moduls about condition, calculate
- Selection.py - this selection data file choose index(something) 
- plot_image.py - create graph

this program use Module
- pandas 3.0.2
- os
- matplotlib 3.10.9
- openpyxl

In Progress
- calculate about ROA, other

program work in csv like this
- Stockname,NVA,GOLD
- Total_debt,100,150
- equity,20,50
- NetIncome,15,30
- Shareholder,120,200

Program work in excel like this
- Stockname   NVD GOLD
- Total_debt  100 150
- equity      20  50
- NetIncome   15  30
- Shareholder 120 200

you can install like this
pip install -r requirements.txt

Warn
this program version 1.025 , lt maybe work something wrong. Now you can use stock than One stock , So be careful to use 

