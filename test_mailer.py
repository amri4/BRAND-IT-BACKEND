import os
from dotenv import load_dotenv
load_dotenv()
from cogs.accounts.mailer import send_verification_email

print("Working directory:", os.getcwd())
print("ENV file exists:", os.path.isfile(".env"))

recipient = "amri.supreme123@gmail.com"
first_name = "Amri"
last_name = "Mohamed"
code = "122010"

send = send_verification_email(recipient, first_name, last_name, code)

print(send)