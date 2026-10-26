import connections as c
import psycopg2
conn = psycopg2.connect(database = c.database, 
                        user = c.user, 
                        host= c.host,
                        password = c.password,
                        port = c.port)

cur = conn.cursor()
cur.execute('create table sum(firstnum integer,lastnum integer,sum integer)')
# for i in range(5):
while True:
    prompt = input("Do you want to enter more records?")
    if prompt == 'Yes':
        fnum = int(input("Enter first number:"))
        lnum = int(input("Enter second number:"))
        res = fnum + lnum
        cur.execute(f'insert into sum(firstnum,lastnum,sum) values({fnum},{lnum},{res})')
        conn.commit()
    elif prompt == 'No':
        break
# cur.execute('select * from billings')
# fetch_data = cur.fetchall()
# print(fetch_data)
cur.close()
conn.close()
