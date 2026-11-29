from django.test import TestCase


class DashboardTests(TestCase):
    def test_dashboard_opens(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
