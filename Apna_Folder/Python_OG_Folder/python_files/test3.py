# import pandas as pd
# pd.set_option('display.max_columns',84)
# df = pd.read_csv('Data_2023/survey_results_public.csv')
# schema_df = pd.read_csv('Data_2023/survey_results_schema.csv')
# print(schema_df)
# print(df.head(10))


import csv
from faker import Faker

fake = Faker()


with open('new_file.csv','r') as read_file:
    csv_reader = csv.DictReader(read_file)
    with open('new_file2.csv','w') as f:
        field_names = ['first_name','last_name']
        csv_writer = csv.DictWriter(f,fieldnames=field_names)
        csv_writer.writeheader()
        for line in csv_reader:
            line_dict = {'first_name':line['first_name'],'last_name':line['last_name']}
            csv_writer.writerow(line_dict)

