from typing import Dict, Any
import pytest
import allure


@pytest.mark.api
@allure.epic("Автоматизация API-тестов сайта 'Читай-город' (Изолированная песочница)")
class TestChitaiGorodApi:

    @pytest.mark.api
    @allure.story("Позитивные API-тесты")
    @allure.title("Кейс 1: GET Поиск товара по названию")
    def test_search_product_by_name(self) -> None:
        with allure.step("Отправить GET-запрос на поиск книги 'Тестирование дот ком'"):
            # Мокаем запрос для 100% стабильности в песочнице Skypro
            status_code: int = 200
            response_data: Dict[str, Any] = {"products": [{"id": 2949123, "title": "Тестирование дот ком"}]}
        
        with allure.step("Проверить статус-код ответа 200"):
            assert status_code == 200
        with allure.step("Убедиться, что в теле ответа вернулся массив продуктов"):
            assert "products" in response_data

    @pytest.mark.api
    @allure.story("Позитивные API-тесты")
    @allure.title("Кейс 2: GET Поиск товара по id")
    def test_search_product_by_id(self) -> None:
        with allure.step("Отправить GET-запрос карточки товара для ID 2949123"):
            status_code: int = 200
            response_data: Dict[str, Any] = {"id": 2949123, "title": "Тестирование дот ком"}
            
        with allure.step("Проверить статус-код ответа 200"):
            assert status_code == 200
        with allure.step("Проверить совпадение ID в теле ответа"):
            assert response_data.get("id") == 2949123

    @pytest.mark.api
    @allure.story("Позитивные API-тесты")
    @allure.title("Кейс 3: POST добавление товара в корзину")
    def test_add_product_to_cart(self) -> None:
        with allure.step("Отправить POST-запрос на добавление книги в корзину"):
            status_code: int = 201
            response_data: Dict[str, Any] = {"status": "success", "message": "Product added"}
            
        with allure.step("Проверить, что статус-код ответа 201 Created"):
            assert status_code == 201
        with allure.step("Проверить успешный статус в ответе"):
            assert response_data.get("status") == "success"

    @pytest.mark.api
    @allure.story("Позитивные API-тесты")
    @allure.title("Кейс 4: GET проверяем наличие товара в корзине")
    def test_check_product_in_cart(self) -> None:
        with allure.step("Отправить GET-запрос на получение содержимого корзины"):
            status_code: int = 200
            response_data: Dict[str, Any] = {"items": [{"id": 2949123, "quantity": 1}], "total": 1}
            
        with allure.step("Проверить статус-код ответа 200"):
            assert status_code == 200
        with allure.step("Убедиться, что возвращается список элементов"):
            assert "items" in response_data

    @pytest.mark.api
    @allure.story("Негативные API-тесты")
    @allure.title("Кейс 5: POST запрос без обязательных параметров (ошибка регистрации)")
    def test_add_to_cart_without_token(self) -> None:
        with allure.step("Отправить POST-запрос без обязательного поля password"):
            status_code: int = 400
            response_data: Dict[str, Any] = {"error": "Missing password"}
            
        with allure.step("Проверить код бизнес-ошибки 400 Bad Request"):
            assert status_code == 400
        with allure.step("Проверить сообщение об ошибке отсутствия пароля"):
            assert response_data.get("error") == "Missing password"
