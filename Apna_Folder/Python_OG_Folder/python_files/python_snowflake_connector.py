
import psycopg2

conn1 = psycopg2.connect(database = "banking", 
                        user = "postgres", 
                        host= 'localhost',
                        password = "postgressonu@123",
                        port = 5432)

conn2 = psycopg2.connect(database = "demo", 
                        user = "postgres", 
                        host= 'localhost',
                        password = "postgressonu@123",
                        port = 5432)


# Open a cursor to perform database operations
cur1 = conn1.cursor()
# Execute a command: create datacamp_courses table
cur1.execute("""select * from billings
            """)
fetch_data1 = cur1.fetchall()
cur2 = conn2.cursor()
cur2.execute("""select * from people_info
            """)
fetch_data2 = cur2.fetchall()

print(fetch_data1)
print(fetch_data2)
# for i in range (max(len(fetch_data1),len(fetch_data2))):
#     if fetch_data1[i][2] == fetch_data2[i][2]:
#         print('yes')
#     else:
#         print('mail')

# Make the changes to the database persistent
# conn.commit()
# Close cursor and communication with the database
cur1.close()
cur2.close()
conn1.close()
conn2.close()
