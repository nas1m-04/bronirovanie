import smtplib

def test_smtp_connection():
    try:
        print("Testing SMTP connection...")
        
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        smtp_username = "nasimisaodatsho@gmail.com"
        smtp_password = "mvuccxwtfvqdumnx"
        
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(smtp_username, smtp_password)
            print("✅ SMTP connection successful!")
            return True
            
    except Exception as e:
        print(f"❌ SMTP error: {e}")
        return False

test_smtp_connection()