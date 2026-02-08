import smtplib
import argparse
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

def send_email(recipient, subject, body, smtp_server="smtp.gmail.com", smtp_port=587, sender_email=None, sender_password=None):
    """Sends an email using SMTP."""
    
    # In a real scenario, use environment variables
    # sender_email = os.getenv('EMAIL_USER')
    # sender_password = os.getenv('EMAIL_PASS')
    
    if not sender_email or not sender_password:
        # Mocking email sending for demo purposes if no credentials provided
        print(f"--- MOCK EMAIL SENT ---")
        print(f"To: {recipient}")
        print(f"Subject: {subject}")
        print(f"Body: {body}")
        print("-----------------------")
        return

    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, recipient, text)
        server.quit()
        print(f"Email sent successfully to {recipient}")
        
    except Exception as e:
        print(f"Failed to send email: {e}")

def main():
    parser = argparse.ArgumentParser(description="Email Sender Skill")
    parser.add_argument('--to', required=True, help="Recipient email")
    parser.add_argument('--subject', required=True, help="Email subject")
    parser.add_argument('--body', required=True, help="Email body")
    
    # Optional arguments for credentials (in real usage, better via env vars)
    parser.add_argument('--user', help="SMTP Sender Email")
    parser.add_argument('--password', help="SMTP Password")

    args = parser.parse_args()
    
    send_email(args.to, args.subject, args.body, sender_email=args.user, sender_password=args.password)

if __name__ == "__main__":
    main()
