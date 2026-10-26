import connections as c
import psycopg2
import pandas as pd
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


static_content = "Hello! Here are the results of the query:\n\n"

conn = psycopg2.connect(database = c.database, 
                        user = c.user, 
                        host= c.host,
                        password = c.password,
                        port = c.port)

cur = conn.cursor()
cur.execute('select * from sum')


# Convert query results to DataFrame
df = pd.DataFrame(cur.fetchall())

# Format DataFrame as HTML table
html_table = df.to_html(index=False)


# Email configuration
email_sender = 'anckeeteshdash@outlook.com'
email_receiver = 'anckeetplaydash@gmail.com'
email_subject = 'Query Results'
smtp_server = 'smtp-mail.outlook.com'
smtp_port = 587
smtp_username = 'anckeeteshdash@outlook.com'
smtp_password = 'sonu@123'

# Compose email
msg = MIMEMultipart()
msg['From'] = email_sender
msg['To'] = email_receiver
msg['Subject'] = email_subject

# Email body
email_body = static_content + html_table
msg.attach(MIMEText(email_body, 'html'))


# Connect to SMTP server
server = smtplib.SMTP(smtp_server, smtp_port)
server.starttls()
server.login(smtp_username, smtp_password)

# Send email
server.sendmail(email_sender, email_receiver, msg.as_string())
print("Email sent successfully!")

# Disconnect from SMTP server
server.quit()

cur.close()
conn.close()