import smtplib


def send_message(message, recipient):
    s = smtplib.SMTP('smtp.timeweb.ru', 2525)

    s.login("j.akhmedov@predictory.pro", "1h1z9V6J")

    s.sendmail("j.akhmedov@predictory.pro", recipient, message)
    s.quit()

    return True