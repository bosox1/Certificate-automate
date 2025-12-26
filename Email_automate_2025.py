import csv
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

# Конфігурація SMTP
smtp_server = 'smtp.gmail.com'
smtp_port = 587
smtp_username = 'ifdentalasif@gmail.com'
smtp_password = 'cugf mjtd nodu itcg'

# Завантаження останнього відправленого індексу
last_sent_index = 0
if os.path.exists("last_sent_index.txt"):
    with open("last_sent_index.txt", "r") as index_file:
        last_sent_index = int(index_file.read().strip())

# Читаємо CSV та відправляємо листи
try:
    with open("email_list2.csv", encoding="utf-8") as csvfile, \
            smtplib.SMTP(smtp_server, smtp_port) as server:

        server.starttls()
        server.login(smtp_username, smtp_password)

        csv_reader = csv.reader(csvfile, delimiter=";")
        for i, row in enumerate(csv_reader):
            if i < last_sent_index:
                continue  # Пропускаємо вже відправлені

            email_to = row[1]
            certificate_path = row[2]

            if not os.path.exists(certificate_path):
                print(f"Файл {certificate_path} не знайдено, пропускаємо {email_to}")
                continue  # Пропускаємо, якщо сертифіката немає

            msg = MIMEMultipart()
            msg["To"] = email_to
            msg["Subject"] = "Сертифікат конференції Медвін 15.03.25"

            # Тіло листа
            body = "Шановні колеги,\n\nВаш сертифікат у вкладенні.\n\nЗ повагою, організатори."
            msg.attach(MIMEText(body, "plain", "utf-8"))

            # Додаємо вкладення
            with open(certificate_path, "rb") as certificate:
                attachment = MIMEApplication(certificate.read(), _subtype="pdf")
            attachment.add_header("Content-Disposition", "attachment", filename="certificate.pdf")
            msg.attach(attachment)

            # Надсилаємо email
            try:
                server.sendmail(smtp_username, email_to, msg.as_string())
                last_sent_index = i + 1
                with open("last_sent_index.txt", "w") as index_file:
                    index_file.write(str(last_sent_index))
                print(f"Відправлено {email_to}")
            except Exception as email_error:
                print(f"❌ Не вдалося відправити {email_to}: {email_error}")

except Exception as e:
    print(f"⚠ Загальна помилка: {e}")
