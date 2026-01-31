import smtplib
from email.mime.text import MIMEText

def handle_email_task(payload):
    """Send an email"""
    to = payload.get("to")
    subject = payload.get("subject")
    body = payload.get("body")

    # Email sending logic

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['To'] = to
    msg['From'] = "derzzzhenry@gmail.com"


    smtp = smtplib.SMTP('smtp.gmail.com', 587)
    smtp.starttls() # Enable security
    smtp.login("derzzzhenry@gmail.com", "lycj xgzj xsmj cbsj")
    smtp.send_message(msg)
    smtp.quit

    print(f"Email sent to {to}")

TASK_HANDLERS = {
    "email": handle_email_task,
}


def process_task(task):
    """Route task to the appropriate handler"""
    handler = TASK_HANDLERS.get(task.task_type)
    
    if not handler:
        raise ValueError(f"Unknown task type: {task.task_type}")
    
    return handler(task.payload)