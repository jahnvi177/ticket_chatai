import re

def mask_email(email):
    parts = email.split("@")
    return parts[0][:3] + "*****@" + parts[1]

def mask_phone(phone):
    return phone[:5] + "*****"

def mask_text(text):
    text = re.sub(
        r'[\w\.-]+@[\w\.-]+',
        lambda x: mask_email(x.group()),
        text
    )

    text = re.sub(
        r'\d{10}',
        lambda x: mask_phone(x.group()),
        text
    )

    return text