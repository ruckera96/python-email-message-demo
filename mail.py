from email.message import EmailMessage

message = EmailMessage()

message["Subject"] = "Hello from Python"
message["From"] = "sender@example.com"
message["To"] = "recipient@example.com"

message.set_content("Greetings from Python!")

print(message)
