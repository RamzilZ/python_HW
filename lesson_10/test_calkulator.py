import pytest
import allure
from selenium import webdriver
from calkulator  import CalculatorPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.epic("Калькулятор")
@allure.id("Автотест калькулятор")
@allure.story("Проверка функциональности калькулятора")
@allure.feature("TEST")
@allure.title("Работа с калькулятором")
def test_from_calculator(driver):
    calculator_page = CalculatorPage(driver)
    with allure.step("Открытие страницы калькулятора"):
        calculator_page.open_calculator_page()
    with allure.step("Ввод задержки"):
        calculator_page.set_delay()
    with allure.step("Набор значении на калькуляторе"):
        calculator_page.fill_numbers()
    with allure.step("Получение результата"):
        result = calculator_page.check_form_result()
    with allure.step("Сравнение результата"):
        assert result == "15", f"Результат не равен 15"
