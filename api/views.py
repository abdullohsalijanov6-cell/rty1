import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def raschet(request):
    if request.method != "POST":
        return JsonResponse({"ошибка": "Разрешён только метод POST"}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"ошибка": "Некорректный JSON"}, status=400)

    a = data.get("a")
    b = data.get("b")
    operator = data.get("operator")

    if not all([a is not None, b is not None, operator]):
        return JsonResponse({"ошибка": "Нужно передать a, b и operator"}, status=400)

    try:
        a = float(a)
        b = float(b)
    except (TypeError, ValueError):
        return JsonResponse({"ошибка": "a и b должны быть числами"}, status=400)

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        if b == 0:
            return JsonResponse({"ошибка": "Деление на ноль"}, status=400)
        result = a / b
    else:
        return JsonResponse({"ошибка": "Неподдерживаемый оператор"}, status=400)

    if isinstance(result, float) and result.is_integer():
        result = int(result)

    return JsonResponse({"результат": result, "оператор": operator})


@csrf_exempt
def temperatura(request):
    if request.method != "POST":
        return JsonResponse({"ошибка": "Разрешён только метод POST"}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"ошибка": "Некорректный JSON"}, status=400)

    value = data.get("temperature")
    if value is None:
        return JsonResponse({"ошибка": "Нужно передать temperature"}, status=400)

    try:
        temperature = float(value)
    except (TypeError, ValueError):
        return JsonResponse({"ошибка": "temperature должен быть числом"}, status=400)

    if -10 <= temperature <= 10:
        category = "низкая"
    elif 10 < temperature <= 25:
        category = "нормальная"
    elif 25 < temperature <= 40:
        category = "очень_жарко"
    else:
        category = "вне_диапазона"

    return JsonResponse({"температура": temperature, "категория": category})


def calculate(request):
    return raschet(request)


def temperature(request):
    return temperatura(request)
