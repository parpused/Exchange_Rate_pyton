# import schedule
from functions import *
from db.connection import *
# schedule.every().day.at("12:00").do(insert_data)

print("Main Menu")
while True:
    print("1. Insert Todays Rate \n2. View Todays Rate \n3. View All rates \n4. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid choice")
        continue
    if choice >= 1 and choice <= 4:
        if choice == 1:
            insert_data()
        elif choice == 2:
            view_today_rates()
        elif choice == 3:
            view_all_rates()        
        elif choice == 4:
            print("Existing !")
            break
    else:
        print("Invalid choice")
connection.close()   
        