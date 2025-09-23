# import schedule
from functions import *
from db.connection import *
# schedule.every().day.at("12:00").do(insert_data)

print("Main Menu")
while True:
    print("1. Insert Todays Rate \n2. View Todays Rate \n3. View All rates \n4. View highest rates in a range \n5. View lowest rates in a range \n6. Search for a specific pair \n7. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid choice")
        continue
    if  1 <= choice <= 7:
        if choice == 1:
            insert_data()
        elif choice == 2:
            view_today_rates()
        elif choice == 3:
            view_all_rates()        
        elif choice == 4:
            all_highest_rate()        
        elif choice == 5:
            all_lowest_rate()        
        elif choice == 6:
            search_feature()
        elif choice == 7:
            print("Exiting!....")
            break
    else:
        print("Invalid choice")
        break        
connection.close()   