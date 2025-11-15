
from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        # Можно оставить пустым, если нет зависимостей
    ]

    operations = [
        migrations.RunSQL("""
            CREATE TABLE Client (
                client_code INTEGER PRIMARY KEY AUTOINCREMENT,
                client_name TEXT NOT NULL,
                phone_number TEXT
            );
        """),

        migrations.RunSQL("""
            CREATE TABLE Employee (
                employee_code INTEGER PRIMARY KEY AUTOINCREMENT,
                employee_name TEXT NOT NULL,
                position TEXT
            );
        """),

        migrations.RunSQL("""
            CREATE TABLE Product (
                product_code INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                product_price REAL NOT NULL,
                country_of_origin TEXT
            );
        """),

        migrations.RunSQL("""
            CREATE TABLE OrderTable (
                order_code INTEGER PRIMARY KEY AUTOINCREMENT,
                client_code INTEGER NOT NULL,
                product_name TEXT NOT NULL,
                purchase_date DATE NOT NULL,
                employee_code INTEGER NOT NULL,
                FOREIGN KEY (client_code) REFERENCES Client(client_code),
                FOREIGN KEY (employee_code) REFERENCES Employee(employee_code)
            );
        """),
    ]