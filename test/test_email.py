import smtplib

def test_smtp_connection():
    try:
        print("Санҷидани пайвастшавии SMTP...")
        
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        smtp_username = "nasimisaodatsho@gmail.com"
        smtp_password = "mvuccxwtfvqdumnx"
        
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(smtp_username, smtp_password)
            print("✅ Пайвастшавии SMTP муваффақ!")
            return True
            
    except Exception as e:
        print(f"❌ Хатои SMTP: {e}")
        return False

test_smtp_connection()