import pandas as pd

x = pd.read_csv('sales.csv', sep=';', encoding='utf-8')
print(x)

x['Листопад'] = [140, 310, 120, 260, 85]
x['Грудень'] = [180, 400, 150, 330, 110]
print(x)

x.to_csv('sales_new.csv', sep=';', encoding='utf-8', index=False)
