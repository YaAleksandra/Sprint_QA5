import random
import string

def generate_name():
    """Генерация случайного имени"""
    names = ['Иван', 'Петр', 'Мария', 'Анна', 'Сергей', 'Ольга', 'Алексей', 'Елена']
    surnames = ['Иванов', 'Петров', 'Сидоров', 'Смирнов', 'Кузнецов', 'Попов', 'Васильев']
    return f"{random.choice(names)} {random.choice(surnames)}"

def generate_email(cohort_number="99"):
    """
    Генерация email в формате: имя_фамилия_номер_когорты_3цифры@домен
    """
    names = ['ivan', 'petr', 'maria', 'anna', 'sergey', 'olga', 'alexey', 'elena']
    surnames = ['ivanov', 'petrov', 'sidorov', 'smirnov', 'kuznetsov', 'popov', 'vasilev']
    
    name = random.choice(names)
    surname = random.choice(surnames)
    random_digits = ''.join(random.choices(string.digits, k=3))
    
    domains = ['yandex.ru', 'mail.ru', 'gmail.com', 'test.ru']
    
    return f"{name}_{surname}_{cohort_number}_{random_digits}@{random.choice(domains)}"

def generate_password(length=6):
    """Генерация пароля"""
    if length < 6:
        length = 6
        
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def generate_short_password():
    """Генерация короткого пароля (менее 6 символов)"""
    return ''.join(random.choice(string.ascii_letters) for _ in range(5))