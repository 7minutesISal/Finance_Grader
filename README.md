Automated Finance Grader

this is tool for finance deratio, ROE , other(Now have two option) and read file csv and excel but excel not work okay, it in Progress, now I add graph already (sorry HAHAH in future I maybe better than now)

and location your file should in same location finance program file

Project Structure
- main.py - this is center program
- Selection.py - this selection data file choose index(something) 
- automated_Finance_Grader.py - class center connet data with calculate and return value to condition
- calculate_automated_finance.py - class calculate ROE , De_ratio and other
- importdata.py - class condition
- Test my finance.csv - example file for use this program
- plot_image.py - create graph

this program use Module
- pandas 3.0.2
- os
- matplotlib 3.10.9

In Progress
- excel calculate , graph , condition , other
- yfinance

program work in csv like this
Stockname,PTT,CPALL
Total_debt,100,150
equity,20,50
NetIncome,15,30
Shareholder,120,200

you can install like this
pip install -r requirements.txt

Warn
this program version 1.025 , lt maybe work something wrong. Now you can use stock than One stock , So be careful to use 

