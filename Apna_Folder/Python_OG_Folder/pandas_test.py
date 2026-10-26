# import csv

# # Open the original CSV file for reading
# with open('Mar_Data_1.csv', 'r', newline='', encoding='utf-8') as infile:
#     reader = csv.reader(infile)
    
#     # Open a new CSV file for writing cleaned data
#     with open('Mar_new_Data.csv', 'w', newline='', encoding='utf-8') as outfile:
#         writer = csv.writer(outfile)
        
#         # Process each row
#         for row in reader:
#             # Strip spaces from each field in the row
#             cleaned_row = [field.strip() for field in row]
#             cleaned_row = [field.replace(' ', '') for field in cleaned_row]
#             # Write the cleaned row to the new CSV
#             writer.writerow(cleaned_row)


with open("0001294888_data_new.txt", "r") as file:
    lines = file.readlines()

# Process each line to remove the first column (before the first semicolon)
processed_lines = []
for line in lines:
    columns = line.split(";")
    # Skip the first column and join the rest back together
    processed_line = ";".join(columns[1:]).strip()  # Strip is to remove any leading/trailing whitespace
    
    # Replace semicolons with commas
    processed_line = processed_line.replace(";", ",")
    
    processed_lines.append(processed_line)

# Write the processed lines back to a new file
with open("0001294888_data_new.txt", "w") as file:
    for line in processed_lines:
        file.write(line + "\n")

print("First column removed and semicolons replaced with commas successfully!")
