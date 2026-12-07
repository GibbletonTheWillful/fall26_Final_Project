import smtplib
import random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
emailAddress = input("SENDER EMAIL: ")
emailPassword = input("APP PASSWORD: ")
receiverEmail  = input("RECEIVER EMAIL: ")
smtpServer = "smtp.gmail.com"
smtpPort = 587

def sendEmail(receiverEmail,subject, body):
    try:
        msg = MIMEMultipart()
        msg['From']= emailAddress
        msg['To'] = receiverEmail
        msg['Subject'] = subject

        msg.attach(MIMEText(body,'html'))

        with smtplib.SMTP(smtpServer,smtpPort) as server:
            server.starttls()
            server.login(emailAddress,emailPassword)
            server.sendmail(emailAddress,receiverEmail,msg.as_string())

            print('email sent successfully')
    except Exception as e:
        print(f"error sending mail: {e}")



subD = {1: 'Temple account veification Required', 2: 'Important Financial Aid Update', 3:'Temple Student Employment Opportunity'}
mesD = {1:
           '''
<img src="longLogo.png" alt="Description" width="300"><br></br>
Dear Student,<br></br><br></br>



Our records indicate unusual activity on your Temple account.
<br></br><br></br>


Please verify your account within 24 hours to avoid interruption of services.
<br></br><br></br>


Click here to redirect to TUPortal<br></br>

<a href="https://owlsecure-a-phishing-awareness-simulator.onrender.com/">Click here</a> to access TUportal
<br></br><br></br>

Thank you,<br></br>

Temple IT Support
           
           ''',
           2:
           '''
<img src="longLogo.png" alt="Description" width="300"><br></br>
Dear Student,

<br></br><br></br>



A recent review of your financial aid records requires additional action.

<br></br>
<br></br>

Please review your account information and submit the requested documents as soon as possible to avoid delays in processing.
<br></br>
<br></br>

This matter requires prompt attention.
<br></br>
<br></br>

Click here to redirect to TUPortal
<br></br>
<a href="https://owlsecure-a-phishing-awareness-simulator.onrender.com/">Click Here!</a>

<br></br>
<br></br>

Thank you,
<br></br>
Temple Financial Services
           ''',
           3:
'''
<img src="longLogo.png" alt="Description" width="300"><br></br>
Dear Student,
<br></br><br></br>

You have been selected for a flexible on-campus employment opportunity available exclusively to Temple students.
<br></br><br></br>

This position offers competitive pay and flexible hours that can be scheduled around your classes.
<br></br><br></br>

To secure your spot, please complete the required information form within 24 hours.
<br></br><br></br>

Click here to redirect to TUPortal<br></br>
<a href="https://owlsecure-a-phishing-awareness-simulator.onrender.com/">Click Here!</a>
<br></br><br></br>


Thank you,<br></br><br></br>

Temple Student Employment Office
'''
           }

random = random.randint(1,3)
subject = subD[random]



body = mesD[random]


if __name__=='__main__':
    
    
    sendEmail(receiverEmail, subject, body)