import smtplib
import random
email = input("SENDER EMAIL: ")
password = input("APP PASSWORD: ")
receiver_email  = input("RECEIVER EMAIL: ")
url = "https://www.python.org"
text = "Python website test"
htmlString =f'<a href = "{url}">{text}</a>'

subD = {1: 'Temple account veification Required', 2: 'Important Financial Aid Update', 3:'Temple Student Employment Opportunity'}
mesD = {1:
           f'''
Dear Student,

Our records indicate unusual activity on your Temple account.

Please verify your account within 24 hours to avoid interruption of services.

Click here to redirect to TUPortal
{htmlString}

Thank you,
Temple IT Support
           
           ''',
           2:
           f'''
Dear Student,

A recent review of your financial aid records requires additional action.

Please review your account information and submit the requested documents as soon as possible to avoid delays in processing.

This matter requires prompt attention.

Click here to redirect to TUPortal
{htmlString}

Thank you,
Temple Financial Services
           ''',
           3:
f'''
Dear Student,

You have been selected for a flexible on-campus employment opportunity available exclusively to Temple students.

This position offers competitive pay and flexible hours that can be scheduled around your classes.

To secure your spot, please complete the required information form within 24 hours.

Click here to redirect to TUPortal
{htmlString}

Thank you,
Temple Student Employment Office
'''
           }

random = random.randint(1,3)
subject = subD[random]



message = mesD[random]

text = f"Subject: {subject}\n\n{message}"

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

server.login(email,password)
server.sendmail(email,receiver_email,text)

print(f"email has been sent to {receiver_email}")
