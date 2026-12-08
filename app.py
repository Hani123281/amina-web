import secrets
import string


def generate_strong_password(length=20):
    # تجميع كافة أنواع الرموز لضمان أقصى درجات التعقيد
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"

    # ضمان وجود حرف كبير وصغير ورقم ورمز واحد على الأقل
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    # إكمال باقي الطول باختيار عشوائي مشفر من كل المجموعات
    all_chars = lowercase + uppercase + digits + symbols
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    # خلط مواقع الأحرف عشوائيًا
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# توليد 3 خيارات قوية بطول 20 خانة
print("أقوى كلمات المرور المقترحة لك:")
for i in range(3):
    print(f"{i+1}: {generate_strong_password(20)}")
