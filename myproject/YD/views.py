from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from django.db import connection
from django.middleware.csrf import get_token


def index(request):
    """Главная страница — навигация по приложению"""
    return render(request, 'index.html')


@csrf_protect
@require_http_methods(["POST"])
def create_order(request):
    client_name = request.POST.get("client_name")
    phone_number = request.POST.get("phone_number")
    employee_name = request.POST.get("employee_name")
    position = request.POST.get("position", "")
    product_name = request.POST.get("product_name")
    product_price = request.POST.get("product_price", 0.0)
    country_of_origin = request.POST.get("country_of_origin", "")
    purchase_date = request.POST.get("purchase_date")

    if not all([client_name, phone_number, employee_name, product_name, purchase_date]):
        return JsonResponse({"error": "Missing required fields"}, status=400)

    with connection.cursor() as cursor:
        cursor.execute("SELECT client_code FROM Client WHERE client_name = %s AND phone_number = %s", [client_name, phone_number])
        client = cursor.fetchone()
        if client:
            client_code = client[0]
        else:
            cursor.execute("INSERT INTO Client (client_name, phone_number) VALUES (%s, %s)", [client_name, phone_number])
            client_code = cursor.lastrowid

        cursor.execute("SELECT product_code FROM Product WHERE product_name = %s", [product_name])
        product = cursor.fetchone()
        if product:
            product_code = product[0]
        else:
            cursor.execute("INSERT INTO Product (product_name, product_price, country_of_origin) VALUES (%s, %s, %s)", [product_name, product_price, country_of_origin])
            product_code = cursor.lastrowid

        cursor.execute("SELECT employee_code FROM Employee WHERE employee_name = %s AND position = %s", [employee_name, position])
        employee = cursor.fetchone()
        if employee:
            employee_code = employee[0]
        else:
            cursor.execute("INSERT INTO Employee (employee_name, position) VALUES (%s, %s)", [employee_name, position])
            employee_code = cursor.lastrowid

        cursor.execute("INSERT INTO OrderTable (client_code, product_name, purchase_date, employee_code) VALUES (%s, %s, %s, %s)", [client_code, product_name, purchase_date, employee_code])

    return JsonResponse({"status": "Order created", "order_code": cursor.lastrowid})


def order_form(request):
    context = {
        'csrf_token': get_token(request),
    }
    return render(request, 'order_form.html', context)


def list_orders(request):
    """Список всех заказов"""
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT o.order_code, c.client_name, o.product_name, o.purchase_date, e.employee_name
            FROM OrderTable o
            JOIN Client c ON o.client_code = c.client_code
            JOIN Employee e ON o.employee_code = e.employee_code
        """)
        orders = cursor.fetchall()

    return render(request, 'list_orders.html', {'orders': orders})


def list_clients(request):
    """Список всех клиентов"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM Client")
        clients = cursor.fetchall()

    return render(request, 'list_clients.html', {'clients': clients})


def list_products(request):
    """Список всех товаров"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM Product")
        products = cursor.fetchall()

    return render(request, 'list_products.html', {'products': products})


def list_employees(request):
    """Список всех сотрудников"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM Employee")
        employees = cursor.fetchall()

    return render(request, 'list_employees.html', {'employees': employees})

@require_http_methods(["GET"])
def get_stats(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM OrderTable")
        orders = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM Client")
        clients = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM Product")
        products = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM Employee")
        employees = cursor.fetchone()[0]

    return JsonResponse({
        "orders": orders,
        "clients": clients,
        "products": products,
        "employees": employees,
    })