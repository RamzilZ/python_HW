import pytest
import allure
from selenium import webdriver
from MainShop import MainShopPage
from CartPageShop import CartPage

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.epic("Интернет-магазин")
@allure.id("Автотест интернет-магазин")
@allure.story("Проверка функциональности интернет-магазина")
@allure.feature("TEST")
@allure.title("Оформление заказа в интернет-магазине")
def test_shop(driver):
    shop_page = MainShopPage(driver, "https://www.saucedemo.com/")
    with allure.step("Открытие страницы интернет-магазина"):
        shop_page.open()
    with allure.step("Авторизация"):
        shop_page.authorization()
    with allure.step("Добавление товаров в корзину"):
        shop_page.get_add_product()
    shop_page = CartPage(driver, "https://www.saucedemo.com/cart.html")
    with allure.step("Переход на страницу корзины"):
        shop_page.get_shopping_card()
    with allure.step("Клик по кнопке CHECKOUT"):
        shop_page.get_checkout()
    with allure.step("Заполнение формы пользователя"):
        shop_page.get_form()
    with allure.step("Клик по кнопке CONTINUE"):
        shop_page.get_continue()
    with allure.step("Чтение стоимости товара"):
        shop_page.get_total()
    with allure.step("Получение и вывод итоговой стоимости в консоль"):
        shop_page.get_result()
        assert shop_page.get_result() == "Total: $58.29"