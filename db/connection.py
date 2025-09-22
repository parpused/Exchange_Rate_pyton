import pyodbc
connection = pyodbc.connect(
    'Driver={SQL Server};'
    'Server=DESKTOP-ENNKS2H\\SQLEXPRESS;' 
    'Database=Exchange_Rate;' 
    'Trusted_Connection=yes;')

cursor = connection.cursor()

# cursor.execute("select getdate();")
# row = cursor.fetchone()
# print("Connection successful, current DB time:", row[0])