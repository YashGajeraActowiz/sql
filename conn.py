import mysql.connector

conn = mysql.connector.connect(host="localhost",user="root",password="actowiz")
cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS temp")
print("Database Connection Done")
cursor.execute("USE temp1")
cursor.execute("CREATE TABLE IF NOT EXISTS customers (name VARCHAR(255), address VARCHAR(255))") #executemany
cursor.execute("INSERT INTO customers VALUES ('YYAS', 'adedkbqw')")
cursor.execute("UPDATE customers SET address = 'Canyon 123' WHERE address = 'adedkbqw'")
# cursor.execute("DELETE FROM customers WHERE address = 'adedkbqw'")
cursor.execute("select * from customers")   
x=cursor.fetchall()
conn.commit()
print(x)
print(cursor.rowcount)