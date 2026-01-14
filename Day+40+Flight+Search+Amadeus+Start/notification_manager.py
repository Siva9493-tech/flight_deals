import os
import smtplib
from twilio.rest import Client

# Using a .env file to retrieve the phone numbers and tokens.

class NotificationManager:

    def __init__(self):
        self.client = Client(os.environ['TWILIO_SID'], os.environ["TWILIO_AUTH_TOKEN"])
        self.email_id=os.environ["FROM_ADDRS"]
        self.email_password=os.environ["EMAIL_PASSWORD"]
        self.smtplib_address=os.environ["SMTPLIB_ADDRESS"]
        self.connection=smtplib.SMTP(self.smtplib_address,587)

    def send_whatsapp(self, message_body):
        message = self.client.messages.create(
            from_=f'whatsapp:{os.environ["TWILIO_WHATSAPP_NUMBER"]}',
            body=message_body,
            to=f'whatsapp:{os.environ["TWILIO_VERIFIED_NUMBER"]}'
        )
        print(message.sid)

    def send_email(self,email_list,email_body):
        with self.connection:
            self.connection.starttls()
            self.connection.login(self.email_id,self.email_password)
            for email in email_list:
                self.connection.sendmail(
                    from_addr=self.email_id,
                    to_addrs=email,
                    msg=f"Subject: New Low Price Flight!\n\n{email_body}".encode('utf-8')
                )

