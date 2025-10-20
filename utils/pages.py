from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.saucedemo.com"

def go_to_login(driver):
    driver.get(BASE_URL)
    return driver

def login(driver, username="standard_user", password="secret_sauce"):
    wait = WebDriverWait(driver, 10)
    user_input = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    pass_input = driver.find_element(By.ID, "password")
    login_btn = driver.find_element(By.ID, "login-button")

    user_input.clear()
    user_input.send_keys(username)
    pass_input.clear()
    pass_input.send_keys(password)
    login_btn.click()

    wait.until(EC.url_contains('/inventory.html'))

def get_inventory_title(driver):
    wait = WebDriverWait(driver, 10)
    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, 'title')))
    return title.text

def get_products_list(driver):
    wait = WebDriverWait(driver, 10)
    products = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, 'inventory_item')))
    return products

def get_first_product_name_price(driver):
    products = get_products_list(driver)
    first = products[0]
    name = first.find_element(By.CLASS_NAME, 'inventory_item_name').text
    price = first.find_element(By.CLASS_NAME, 'inventory_item_price').text
    return name, price

def add_first_product_to_cart(driver):
    products = get_products_list(driver)
    first = products[0]
    add_btn = first.find_element(By.TAG_NAME, 'button')
    add_btn.click()

    wait = WebDriverWait(driver, 10)
    wait.until(EC.text_to_be_present_in_element((By.CLASS_NAME, 'shopping_cart_badge'), '1'))

def go_to_cart(driver):
    cart_btn = driver.find_element(By.CLASS_NAME, 'shopping_cart_link')
    cart_btn.click()
    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_contains('/cart.html'))

def get_cart_items(driver):
    wait = WebDriverWait(driver, 10)
    items = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, 'cart_item')))
    results = []
    for it in items:
        name = it.find_element(By.CLASS_NAME, 'inventory_item_name').text
        price = it.find_element(By.CLASS_NAME, 'inventory_item_price').text
        results.append({'name': name, 'price': price})
    return results
