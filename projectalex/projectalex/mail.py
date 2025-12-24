import smtplib

server = smtplib.SMTP_SSL('mail.atomicmail.io', 465, timeout=10)  # SSL port
server.login('alexmartin02@atomicmail.io', 'martin@0202')
print("Connected successfully!")
server.quit()
