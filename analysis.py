import sqlite3, pandas as pd, matplotlib.pyplot as plt
# Synthetic sample data for portfolio demonstration.
df=pd.read_csv('data/sales.csv',parse_dates=['date']); df['revenue']=df.units*df.unit_price
con=sqlite3.connect(':memory:'); df.to_sql('sales',con,index=False)
q='''SELECT category, ROUND(SUM(revenue),2) revenue, SUM(units) units FROM sales GROUP BY category ORDER BY revenue DESC'''
print(pd.read_sql(q,con).to_string(index=False))
df.groupby(df.date.dt.to_period('M').astype(str)).revenue.sum().plot(marker='o',title='Monthly revenue (synthetic data)'); plt.tight_layout(); plt.savefig('monthly_revenue.png')
