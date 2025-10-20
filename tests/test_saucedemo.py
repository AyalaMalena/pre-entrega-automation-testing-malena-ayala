from utils.pages import go_to_login, login, get_inventory_title, get_products_list, get_first_product_name_price, add_first_product_to_cart, go_to_cart, get_cart_items
from selenium.webdriver.common.by import By
import pytest

def test_login(driver):
    """Login automatizado con espera explícita y validación de /inventory.html y título."""
    go_to_login(driver)
    login(driver)
    assert '/inventory.html' in driver.current_url
    title = get_inventory_title(driver)
    assert 'Products' in title.lower() or 'swag labs' in driver.title.lower()

def test_inventory_navigation(driver):
    go_to_login(driver)
    login(driver)
    title = get_inventory_title(driver)
    assert title.strip().lower() == 'products'
    products = get_products_list(driver)
    assert len(products) >= 1
    name, price = get_first_product_name_price(driver)
    assert name != ''
    assert price.startswith('$')
    print(f"Primer producto: {name} — {price}")

def test_add_to_cart(driver):
    go_to_login(driver)
    login(driver)
    add_first_product_to_cart(driver)
    badge = driver.find_element(By.CLASS_NAME, 'shopping_cart_badge')
    assert badge.text == '1'
    go_to_cart(driver)
    items = get_cart_items(driver)
    assert len(items) == 1
    assert items[0]['name'] != ''
