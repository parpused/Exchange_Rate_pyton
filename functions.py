from db.connection import *
from api import *

def insert_data():
    data = fetch_exchange_rate()
    if not data:
        print("Api failed")
        return False
    for row in data["target"]:
        cursor.execute(
            "select base_currency,target_currency,rate_date from rates where base_currency = ? and target_currency = ?  and rate_date = ?",
            (data["base"],row,data["date"],) 
        )
        result = cursor.fetchone()
        if not result:        
            cursor.execute(
                "insert into rates (base_currency,target_currency,rate,rate_date) values(?,?,?,?)",
                (data["base"],row,data["rates"][row],data["date"],))
            print("Data inserted successfuly")
        else:
            print(f"The exchange rate for {data['base']} to {row} already exist for today")
            continue    
    connection.commit()
    return True

insert_data()