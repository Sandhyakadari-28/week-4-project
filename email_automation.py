import smtplib
from email.message import EmailMessage

sender_email = input("Enter your email: ")
app_password = input("Enter your Gmail App Password: ")

receiver_email = input("Enter receiver email: ")
subject = input("Enter subject: ")
message = input("Enter message: ")

email = EmailMessage()
email["From"] = sender_email
email["To"] = receiver_email
email["Subject"] = subject
email.set_content(message)

try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(email)

    print("Email sent successfully!")

except Exception as e:
    print("Email could not be sent.")
    print("Error:", e)