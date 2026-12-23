import pandas as pd
def test_data():
 d=pd.read_csv('data/sales.csv'); assert len(d)==240 and (d.units>0).all()
