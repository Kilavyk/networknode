#  python fill_db.py

import os
import sys
import django

# Настройка Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

from products.models import Product
from network.models import NetworkNode


def create_test_user():
    username = "testuser"
    email = "testuser@example.com"
    password = "testpass123"

    user, created = User.objects.get_or_create(
        username=username,
        defaults={"email": email, "is_active": True}
    )
    if created:
        user.set_password(password)
        user.save()
        print(f"Создан пользователь: {username}")
    else:
        print(f"Пользователь уже существует: {username}")

    token, _ = Token.objects.get_or_create(user=user)
    print(f"Token для пользователя: {token.key}")
    return user


def create_products():
    products_data = [
        {"name": "Router A", "model": "RA-2000", "release_date": "2023-01-15"},
        {"name": "Switch B", "model": "SB-3000", "release_date": "2022-11-20"},
        {"name": "Modem C", "model": "MC-100", "release_date": "2024-03-10"},
    ]
    products = []
    for data in products_data:
        product, created = Product.objects.get_or_create(**data)
        if created:
            print(f"Создан продукт: {product}")
        products.append(product)
    return products


def create_network_nodes(products):
    # Удалим существующие узлы, чтобы избежать конфликтов (опционально)
    NetworkNode.objects.all().delete()

    # Фабрика
    factory = NetworkNode.objects.create(
        name="Завод Электроники",
        email="factory@example.com",
        country="Россия",
        city="Москва",
        street="Ленина",
        house_number="10",
        supplier=None,
        debt=0
    )
    print(f"Создан узел: {factory}")

    # Дистрибьютор
    distributor = NetworkNode.objects.create(
        name="Центральный Дистрибьютор",
        email="distributor@example.com",
        country="Россия",
        city="Санкт-Петербург",
        street="Невский",
        house_number="25",
        supplier=factory,
        debt=125000.00
    )
    distributor.products.set(products[:2])
    print(f"Создан узел: {distributor}")

    # Дилер
    dealer = NetworkNode.objects.create(
        name="Региональный Дилер",
        email="dealer@example.com",
        country="Россия",
        city="Екатеринбург",
        street="Космонавтов",
        house_number="78",
        supplier=distributor,
        debt=87500.50
    )
    dealer.products.set(products)
    print(f"Создан узел: {dealer}")

    # Индивидуальный предприниматель
    individual = NetworkNode.objects.create(
        name="ИП Сидоров",
        email="sidorov@example.com",
        country="Россия",
        city="Новосибирск",
        street="Гоголя",
        house_number="5",
        supplier=dealer,
        debt=32000.75
    )
    individual.products.set(products[1:])
    print(f"Создан узел: {individual}")


def main():
    print("Начинаем наполнение базы тестовыми данными...")
    user = create_test_user()
    products = create_products()
    create_network_nodes(products)
    print("Тестовые данные успешно созданы!")


if __name__ == "__main__":
    main()
