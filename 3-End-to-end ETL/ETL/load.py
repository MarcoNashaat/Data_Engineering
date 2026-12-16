import pandas as pd 
import sqlite3 

def load_to_csv(data):
    data.to_csv('')

def load_to_sql(data):
    db_name = 'store'
    conn = sqlite3.connect(db_name)
    data.to_sql(data,conn=conn,if_exists='replace',index=False)
    