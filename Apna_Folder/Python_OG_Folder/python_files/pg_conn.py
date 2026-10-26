import psycopg2
import csv
import pandas as pd
hostname = 'localhost'
database = 'demo'
username = 'postgres'
pwd = 'postgressonu@123'
port_id = 5432


conn = None
cur = None
try:
    conn = psycopg2.connect(host = hostname,
                            dbname = database,
                            user = username,
                            password = pwd,
                            port = port_id)

    



    cur = conn.cursor()
    cur.execute("select * from people_info")
    cur_records = cur.fetchall()
    print(cur_records)
    total_rows = cur.rowcount
    print(total_rows)

    #Case 1: writing with pandas

    # with open('/Users/AN20379044/Desktop/DB/untitled.csv', 'a') as f :

    #     for i in range(0,total_rows+1,3):
    
    #         # f = open('/Users/AN20379044/Desktop/DB/info.csv', 'a')
    #         # writer = csv.writer(f)
    #         df  = pd.DataFrame(cur_records)
    #         df.columns = ['id','f_name','l_name']

    #         print(df.iloc[i:i+3])
    #         df.iloc[i:i+3].to_csv(f,index = False)
    #         f.write('\n')
    #         print()
        
            # f.close()
            

            # print(df.columns)
            # print(df.loc[0:5])


    
    
    #Case 2: File handling

    # for i in range(0,total_rows+1,3):


    #     # open the file in the write mode
    #     f = open('/Users/AN20379044/Desktop/DB/info.csv', 'a')

    #     # # create the csv writer
    #     writer = csv.writer(f)


    #     writer.writerow(['id','f_name','l_name'])
    #     writer.writerows(cur_records[i:i+3])
    #     f.write('\n')


    #     f.close()




    #case 3:writing to different csvs 

    for i in range(0,total_rows+1,3):
        df = pd.DataFrame(cur_records)
        df.columns = ['id','f_name','l_name']
        df.iloc[i:i+3].to_csv('/Users/AN20379044/Desktop/DB/person_info{}.csv'.format(i+1),index = False)

    


    

except Exception as error:
    print(error)
finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()