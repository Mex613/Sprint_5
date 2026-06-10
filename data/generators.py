import random
import string


def generate_email():
    random_digits = random.randint(100, 999)
    return f'test_testov_12_{random_digits}@yandex.ru'


def generate_password(length=8):
    letters = string.ascii_letters + string.digits

    password = ''.join(
        random.choice(letters)
        for _ in range(length)
    )

    return password