import os

class Config(object):
    BOT_TOKEN = os.environ.get("BOT_TOKEN", '8408673218:AAF7ynuN-t92qdHp7N2fMpf_0NUSDxNLRnM')
    API_ID = int(os.environ.get("API_ID", '21442913'))
    API_HASH = os.environ.get("API_HASH", "b95b8bae367e19c3356b9f0004b218c2")
    AUTH_USER = os.environ.get('AUTH_USERS', '7197125636').split(',')
    AUTH_USERS = [int(user_id) for user_id in AUTH_USER]
    HOST = "https://drm-api-six.vercel.app"
    CREDIT = "—‌‌ 𝐈тᷟʑ‌꯭𓄂︪︫︠𓆩〭〬STRANGER BOY⍣⃪‌ ꭗ‌‌𝆺꯭𝅥𔘓༌🪽⎯꯭‌⎯꯭ ꯭"#Here You Can Change with Your Name  or any custom name or title you prefer

