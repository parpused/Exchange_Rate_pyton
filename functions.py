from db.connection import *
from api import *
import datetime
from validators import *

def insert_data():
    target_list = []
    while True:
        base_currency = input("Enter the base currency: ")  # Add input() to get user input
        if not currency_code_validator(base_currency):
            print("Invalid currency code")
            continue
        break
    while True:
        target_currency = input("Enter the target currency: ")  # Add input()
        if currency_code_validator(target_currency):
            target_list.append(target_currency)
            choice = input("Do you want to add more currency (y/n): ").lower()
            if choice == "y":
                continue
            elif choice == "n":
                break
            else:
                print("Invalid choice")
                continue  # Continue to allow retry instead of breaking
        else:
            print("Invalid currency code")  # Add error message
            continue  # Continue to allow retry instead of breaking
    if base_currency != target_currency:    
        data = fetch_exchange_rate(base_currency,target_currency)
        if "base" not in data or "rates" not in data or "date" not in data:
            print("Invalid api response fromat")
            return False
        insert_count = 0
        for row in data["target"]:
            cursor.execute(
                """
                select base_currency,target_currency,rate_date 
                from rates 
                where base_currency = ? and target_currency = ? and rate_date = ?""",
                (data["base"],row,data["date"],) )
            result = cursor.fetchone()
            if not result:        
                try:
                    cursor.execute(
                        "insert into rates (base_currency,target_currency,rate,rate_date) values(?,?,?,?)",
                        (data["base"],row,data["rates"][row],data["date"],))
                    insert_count +=1
                except Exception as e:
                    print(f"Failed to insert {row}: {e}")    
            else:
                print(f"The exchange rate for {data['base']} to {row} already exist for today")
                continue    
        if insert_count > 0:
            print(f"Inserted {insert_count} new rate(s) successfully")
        else:
            print("No new data was inserted")
        connection.commit()
        return True
    else:
        print("Base currency and target currency cannot be same")
        return False

# insert_data()

def view_today_rates():
    cursor.execute(
        """SELECT base_currency, target_currency,rate 
        FROM rates 
        WHERE rate_date = ?
        """,
        (str(datetime.date.today()),))
    result = cursor.fetchall()
    if not result:
        print("Todays data does not exist")
        return False
    print("-"*40)
    print(f"{'Base Currency':<15} | {'Target Currency':<15} | {'Rate':<10}")
    print("-"*40)
    for row in result:
        base_currency,target_currency,rate = row
        print(f"{base_currency:<15} | {target_currency:<15} | {rate:<10}")
    return True

# view_today_rates()

def view_all_rates():
    cursor.execute(
        """
        select r.base_currency,r.target_currency,r.rate, r.rate_date
        from rates r
        inner join(
        select base_currency,target_currency,MAX(rate_date) as latestdate
        from rates
        group by base_currency,target_currency
        ) t 
        on r.base_currency = t.base_currency
        and r.target_currency = t.target_currency
        and r.rate_date = t.latestdate;
        """)
    result = cursor.fetchall()
    if not result:
        print("Data does not exist")
        return False
    print("-"*60)
    print(f"{'Base Currency':<13} | {'Target Currency':<15} | {'Rate':<10} | {'Date':<10}")
    print("-"*60)
    for row in result:
        base_currency,target_currency,rate,date = row
        print(f"{base_currency:<13} | {target_currency:<15} | {rate:<10} | {date:<10}")
    return True

# view_all_rates()

def all_highest_rate():
    while True:
        start_date = input("Enter Start Date format(YYYY-MM-DD): ")
        if not date_validate(start_date):
            print("Invalid start date")
            continue
        else:
            break        
    while True:
        end_date = input("Enter End Date format(YYYY-MM-DD): ")
        if not date_validate(end_date):
            print("Invalid end date")
            continue
        else:
            break
    if end_date < start_date:
        print("Invalid time line")
        return False
    cursor.execute(
        """
        WITH RankedRates AS (
            SELECT base_currency,
                   target_currency,
                   rate,
                   rate_date,
                   ROW_NUMBER() OVER (
                       PARTITION BY base_currency, target_currency
                       ORDER BY rate DESC, rate_date DESC
                   ) AS rn
            FROM rates
            WHERE rate_date >= ? AND rate_date <= ?
        )
        SELECT base_currency, target_currency, rate, rate_date
        FROM RankedRates
        WHERE rn = 1;
        """,
        (start_date, end_date))
    result = cursor.fetchall()
    if not result:
        print("Data does not exist")
        return False
    print("-" * 60)
    print(f"{'Base Currency':<13} | {'Target Currency':<15} | {'Rate':<10} | {'Date':<10}")
    print("-" * 60)
    for row in result:
        base_currency, target_currency, rate, date = row
        print(f"{base_currency:<13} | {target_currency:<15} | {rate:<10} | {date:<10}")
    return True

# all_highest_rate()

def all_lowest_rate():
    while True:
        start_date = input("Enter Start Date format(YYYY-MM-DD): ")
        if not date_validate(start_date):
            print("Invalid start date")
            continue
        else:
            break        
    while True:
        end_date = input("Enter End Date format(YYYY-MM-DD): ")
        if not date_validate(end_date):
            print("Invalid end date")
            continue
        else:
            break
    if end_date < start_date:
        print("Invalid time line")
        return False
    cursor.execute(
        """
        WITH RankedRates AS (
            SELECT base_currency,
                   target_currency,
                   rate,
                   rate_date,
                   ROW_NUMBER() OVER (
                       PARTITION BY base_currency, target_currency
                       ORDER BY rate ASC, rate_date ASC
                   ) AS rn
            FROM rates
            WHERE rate_date >= ? AND rate_date <= ?
        )
        SELECT base_currency, target_currency, rate, rate_date
        FROM RankedRates
        WHERE rn = 1;
        """,
        (start_date, end_date))
    result = cursor.fetchall()
    if not result:
        print("Data does not exist")
        return False
    print("-" * 60)
    print(f"{'Base Currency':<13} | {'Target Currency':<15} | {'Rate':<10} | {'Date':<10}")
    print("-" * 60)
    for row in result:
        base_currency, target_currency, rate, date = row
        print(f"{base_currency:<13} | {target_currency:<15} | {rate:<10} | {date:<10}")
    return True

# all_lowest_rate()

def search_feature():
    while True:
        base = input("Enter Base Currency: ").upper()
        if not currency_code_validator(base):
            print("Currency code must be 3 alphabetic letters")
            continue
        else:
            break
    while True:
        target = input("Enter Target Currency: ").upper()
        if not currency_code_validator(target):
            print("Currency code must be 3 alphabetic letters")
            continue
        else:
            break
    if base != target:
        cursor.execute(
            """
            select base_currency,target_currency,rate,rate_date 
            from rates 
            where base_currency = ? and target_currency = ? 
            order by rate_date desc
            """,(base,target))
        result = cursor.fetchall()
        if not result:
            print("Data does not exist")
            return False
        print("-" * 60)
        print(f"{'Base Currency':<13} | {'Target Currency':<15} | {'Rate':<10} | {'Date':<10}")
        print("-" * 60)
        for row in result:
            base_currency, target_currency, rate, date = row
            print(f"{base_currency:<13} | {target_currency:<15} | {rate:<10} | {date:<10}")
        return True
    else:
        print(f"You cannot convert {base} to {target}")
        return False

# search_feature()