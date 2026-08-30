

import smtplib
from email.mime.text import MIMEText

EMAIL = "dungtytuat@gmail.com"
APP_PASSWORD = "bgou ojun ofss sbbq"

def send_alert_email(lat, lon, gmail):

    subject = "CANH BAO TAI NAN"

    body = f"""
    Phat hien tai nan!

    Vi tri:
    https://maps.google.com/?q={lat},{lon}

    Vui long kiem tra tai xe.
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = gmail

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(EMAIL, APP_PASSWORD)
    server.send_message(msg)
    print("Email canh bao da duoc gui!")
    server.quit()
def send_alert_email_help(lat, lon, gmail):

    subject = " CẦN SỰ GIÚP ĐỠ"

    body = f"""

    Vi tri:
    https://maps.google.com/?q={lat},{lon}

    Vui long kiem tra tai xe.
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = gmail

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(EMAIL, APP_PASSWORD)
    server.send_message(msg)
    print("Email canh bao da duoc gui!")
    server.quit()
def send_email_OK(gmail):
    subject = " Tài xế vẫn ổn "

    body = f"""

    Tài xế vẫn ổn
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = gmail

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(EMAIL, APP_PASSWORD)
    server.send_message(msg)
    print("Email da duoc gui!")
    server.quit()

    




