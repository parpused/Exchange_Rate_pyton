from db.connection import *
from api import *
import datetime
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
        else:
            print(f"The exchange rate for {data['base']} to {row} already exist for today")
            continue    
        print("Data inserted successfuly")
    connection.commit()
    return True
# insert_data()

def view_today_rates():
    cursor.execute(
        "SELECT base_currency, target_currency, rate FROM rates WHERE rate_date = ?",
        (str(datetime.date.today()),))
    result = cursor.fetchall()
    if not result:
        print("Todays data does not exist")
        return False
    for row in result:
        base_currency,target_currency,rate = row
        print("-"*40)
        print(f"{'Base Currency':<15} | {'Target Currency':<15} | {'Rate':<10}")
        print("-"*40)
        print(f"{base_currency:<15} | {target_currency:<15} | {rate:<10}")
    return True

# view_today_rates()
