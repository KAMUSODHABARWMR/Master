import os

class Config(object):
    BOT_TOKEN = os.environ.get("BOT_TOKEN", '7706748405:AAGwlDLqlUvsl1B41gwR_cjUd1wcLmil4D4')
    API_ID = int(os.environ.get("API_ID", '21567814'))
    API_HASH = os.environ.get("API_HASH", "cd7dc5431d449fd795683c550d7bfb7e")
    AUTH_USER = os.environ.get('AUTH_USERS', '6126688051').split(',')
    AUTH_USERS = [int(user_id) for user_id in AUTH_USER]
    HOST = "https://drm-api-six.vercel.app"
    CREDIT = "—‌‌ 𝐈тᷟʑ‌꯭𓄂︪︫︠𓆩〭〬STRANGER BOY⍣⃪‌ ꭗ‌‌𝆺꯭𝅥𔘓༌🪽⎯꯭‌⎯꯭ ꯭"#Here You Can Change with Your Name  or any custom name or title you prefer
