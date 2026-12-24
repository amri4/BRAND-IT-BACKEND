from cogs.accounts.mailer import send_verification_email
from dotenv import load_dotenv

load_dotenv()

recipient = "amri.supreme123@gmail.com"
first_name = "Amri"
last_name = "Mohamed"
code = "122010"

send = send_verification_email(recipient, first_name, last_name, code)

print(send)