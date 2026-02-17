from utilities.configurations import open_sql_connection, close_sql_connection



conn = open_sql_connection()
print(conn.is_connected())
cursor = conn.cursor()
cursor.execute('select * from CutsomerInfo')
first_row = cursor.fetchone() # returns first row
all_row = cursor.fetchall() # returns all row
print(first_row) # returns as tuple -> ('selenium', datetime.date(2020,6,7), 120, 'Africa')
print(first_row[0])


# update query
query = 'update customerInfo set Location = %s where CourseName = %s'
data = ('UK','Jmeter')
cursor.execute(query, data)
conn.commit()
close_sql_connection(cursor, conn)


