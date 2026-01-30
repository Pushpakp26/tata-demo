import smtplib
import mimetypes
from email.message import EmailMessage
from pathlib import Path
import os

def send_email_with_latest_image():
    # ========== CONFIG ==========
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587

    SENDER_EMAIL = ""
    SENDER_PASSWORD = ""   # Gmail App Password
    RECEIVER_EMAIL = ""

    SUBJECT = "Tata Motor's 🚨 Human Detected Alert"
    BODY = (
        "Hello,\n\n"
        "A human has been detected by the system.\n"
        "The captured image is attached.\n\n"
        "Regards,\n"
        "AI Surveillance System"
    )

    IMAGE_DIR = "images"   # same folder used in detection code
    # ============================

    # 🔍 Find latest image
    images = list(Path(IMAGE_DIR).glob("*.jpg"))
    if not images:
        print("❌ No images found to send")
        return

    latest_image = max(images, key=os.path.getctime)
    print(f"📸 Sending image: {latest_image}")

    # 📧 Create email
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = SUBJECT
    msg.set_content(BODY)

    mime_type, _ = mimetypes.guess_type(latest_image)
    main_type, sub_type = mime_type.split("/")

    with open(latest_image, "rb") as img:
        msg.add_attachment(
            img.read(),
            maintype=main_type,
            subtype=sub_type,
            filename=latest_image.name
        )

    # 🚀 Send mail
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)

    print("✅ Email sent successfully!")


if __name__ == "__main__":
    send_email_with_latest_image()
