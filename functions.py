from db.connection import *
from api import *
def insert_data():
    data = fetch_exchange_rate()
    for row in list(data["target"]):
        cursor.execute(
            "insert into rates (base_currency,target_currency,rate,rate_date) values(?,?,?,?)",
            (data["base"],row,data["rates"][row],data["date"],))
        connection.commit()
    
insert_data()