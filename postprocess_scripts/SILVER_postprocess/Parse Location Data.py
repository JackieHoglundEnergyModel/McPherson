import pandas as pd
import os
Province = "SK"
#need updated version of pandas to run this line. the engine solver Changed in jan 2020
#owd = os.getcwd()
os.chdir("chargedup")
#AB
df = pd.read_excel(r'C:\Users\joelg\Documents\0_School\4B\CIVE 499\visualizations\postprocess_scripts\SILVER_postprocess\chargedup\200131-'+ Province +'-DataInventory.xlsx',
                   sheet_name='Generation-SILVER', engine='openpyxl', skiprows=2)

df = df.drop([0],axis=0)
#This line is not woring on some provinces??
#df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
#df = df[1:187]
df.to_csv(Province+'.csv',index=False)

