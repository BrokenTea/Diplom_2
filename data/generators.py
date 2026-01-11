import random
import string
import time
from typing import Dict, List, Tuple, Any

class UserDataGenerator:
    """Класс для генерации данных пользователей"""
    
    @staticmethod
    def generate_email(prefix: str = "testuser") -> str:
        """Генерация уникального email"""
        timestamp = int(time.time() * 1000)
        random_string = ''.join(random.choices(string.ascii_lowercase, k=6))
        return f"{prefix}_{timestamp}_{random_string}@test.com"
    
    @staticmethod
    def generate_password(length: int = 10) -> str:
        """Генерация пароля"""
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        return ''.join(random.choices(chars, k=length))
    
    @staticmethod
    def generate_name() -> str:
        """Генерация имени пользователя"""
        first_names = ["Иван", "Анна", "Петр", "Мария", "Сергей", "Елена", "Алексей", "Ольга"]
        last_names = ["Иванов", "Петрова", "Сидоров", "Кузнецова", "Смирнов", "Васильева"]
        return f"{random.choice(first_names)} {random.choice(last_names)}"
    
    @classmethod
    def generate_user(cls, prefix: str = "testuser") -> Dict[str, str]:
        """Генерация полного набора данных пользователя"""
        return {
            "email": cls.generate_email(prefix),
            "password": cls.generate_password(),
            "name": cls.generate_name()
        }

class IngredientDataGenerator:
    """Класс для генерации данных ингредиентов"""
    
    # Статические валидные ингредиенты из документации API
    VALID_INGREDIENTS = [
        "60d3463f7034a000269f45e7",  # Флюоресцентная булка R2-D3
        "60d3463f7034a000269f45e9",  # Соус фирменный Space Sauce
        "60d3463f7034a000269f45e8",  # Соус с шипами Антарианского плоскоходца
        "60d3463f7034a000269f45ea",  # Хрустящие минеральные кольца
        "60d3463f7034a000269f45e6",  # Мини-салат Экзо-Плантаго
        "609646e4dc916e00276b2870",  # Мясо бессмертных моллюсков Protostomia
        "6043b41abdacab0626a733c6"   # Биокотлета из марсианской Магнолии
    ]
    
    @staticmethod
    def get_valid_ingredient() -> str:
        """Получение одного валидного ингредиента"""
        return random.choice(IngredientDataGenerator.VALID_INGREDIENTS)
    
    @classmethod
    def generate_valid_ingredients_list(cls, count: int = 2) -> List[str]:
        """Генерация списка валидных ингредиентов"""
        ingredients = []
        for _ in range(count):
            ingredient = cls.get_valid_ingredient()
            # Убедимся, что ингредиенты не повторяются в списке
            while ingredient in ingredients:
                ingredient = cls.get_valid_ingredient()
            ingredients.append(ingredient)
        return ingredients
    
    @staticmethod
    def generate_invalid_hash() -> str:
        """Генерация невалидного хеша ингредиента"""
        options = [
            # Слишком короткий (меньше 24 символов)
            ''.join(random.choices(string.ascii_letters + string.digits, k=10)),
            # Слишком длинный (больше 24 символов)
            ''.join(random.choices(string.ascii_letters + string.digits, k=30)),
            # Спецсимволы
            ''.join(random.choices(string.punctuation, k=24)),
            # Частично валидный с неверными символами
            '6043b41abdacab0626a733c' + 'INVALID',
            # Пустая строка
            '',
            # Пробелы
            '   ',
            # Неверный формат (не hex)
            'G' * 24,
            # Некорректные символы в hex
            'gggggggggggggggggggggggg'
        ]
        return random.choice(options)
    
    @classmethod
    def generate_invalid_ingredients_list(cls, count: int = 2) -> List[str]:
        """Генерация списка невалидных ингредиентов"""
        return [cls.generate_invalid_hash() for _ in range(count)]

class OrderDataGenerator:
    """Класс для генерации данных заказов"""

class TestDataGenerator:
    """Фасадный класс для доступа ко всем генераторам"""
    
    user = UserDataGenerator
    ingredient = IngredientDataGenerator
    order = OrderDataGenerator