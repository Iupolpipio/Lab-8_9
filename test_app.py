import unittest
import sys
import os

# Добавляем путь к тестируемому приложению
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Lab 5_6_7'))

from main import app


class TestFlaskApp(unittest.TestCase):
    """Unit-тесты для Flask-приложения из лабораторной работы №5,6,7"""

    @classmethod
    def setUpClass(cls):
        """Создаём тестовый клиент Flask один раз для всех тестов"""
        cls.app = app
        cls.app.config['TESTING'] = True
        cls.client = cls.app.test_client()

    def test_app_exists(self):
        """Проверяем, что объект приложения Flask создан"""
        self.assertIsNotNone(self.app)
        self.assertTrue(self.app.name == 'main')

    def test_index_route_status(self):
        """Проверяем, что маршрут / возвращает статус 200"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_named_index_route_status(self):
        """Проверяем, что маршрут /index возвращает статус 200"""
        response = self.client.get('/index')
        self.assertEqual(response.status_code, 200)

    def test_index_route_content_type(self):
        """Проверяем, что ответ — HTML"""
        response = self.client.get('/')
        self.assertIn('text/html', response.content_type)

    def test_index_page_has_title(self):
        """Проверяем, что страница содержит ожидаемый заголовок"""
        response = self.client.get('/')
        self.assertIn('Калькулятор сложного процента'.encode('utf-8'), response.data)

    def test_index_page_has_formula(self):
        """Проверяем, что страница содержит формулу сложного процента"""
        response = self.client.get('/')
        self.assertIn('A = P'.encode('utf-8'), response.data)

    def test_inexistent_route_returns_404(self):
        """Проверяем, что несуществующий маршрут возвращает 404"""
        response = self.client.get('/inexistent')
        self.assertEqual(response.status_code, 404)

    def test_app_routes_defined(self):
        """Проверяем, что у приложения есть ожидаемые маршруты"""
        rules = [rule.rule for rule in app.url_map.iter_rules()]
        self.assertIn('/', rules)
        self.assertIn('/index', rules)


if __name__ == '__main__':
    unittest.main()