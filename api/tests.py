from django.test import SimpleTestCase
from django.urls import reverse


class ApiEndpointsTests(SimpleTestCase):
    def test_calculate_returns_result(self):
        response = self.client.post(
            reverse("raschet"),
            {"a": 4, "b": 2, "operator": "+"},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"результат": 6, "оператор": "+"})

    def test_temperature_returns_category(self):
        response = self.client.post(
            reverse("temperatura"),
            {"temperature": 12},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"температура": 12.0, "категория": "нормальная"})
