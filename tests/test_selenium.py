
import os
import json
import re
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = os.getenv("BASE_URL", "http://localhost:8081")
SHOW_BROWSER = os.getenv("SHOW_BROWSER", "0") == "1"


class BakeryTests(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()

        # Visible Chrome locally; headless Chrome in GitHub Actions
        if not SHOW_BROWSER:
            options.add_argument("--headless=new")

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 20)

    def tearDown(self):
        if hasattr(self, "driver"):
            self.driver.quit()

    def open_homepage(self):
        self.driver.get(BASE_URL)

    # TEST 1: Homepage loads successfully
    def test_1_homepage_loads(self):
        self.open_homepage()

        self.assertIn("Sweet Crumbs", self.driver.title)

    # TEST 2: Dashboard displays five products
    def test_2_dashboard_shows_five_products(self):
        self.open_homepage()

        count = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "total-products")
            )
        )

        self.assertEqual(count.text.strip(), "5")

    # TEST 3: Product list is visible
    def test_3_product_list_is_displayed(self):
        self.open_homepage()

        rows = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "product-rows")
            )
        )

        self.assertTrue(rows.text.strip())

    # TEST 4: All five expected product names are displayed
    def test_4_product_names_are_displayed(self):
        self.open_homepage()

        rows = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "product-rows")
            )
        )

        displayed_products = rows.text.lower()

        expected_products = [
            "chocolate cake",
            "cupcake",
            "croissant",
            "brownie",
            "red velvet cake"
        ]

        for product in expected_products:
            with self.subTest(product=product):
                self.assertIn(product, displayed_products)

    # TEST 5: Product prices are displayed
    def test_5_product_prices_are_displayed(self):
        self.open_homepage()

        rows = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "product-rows")
            )
        )

        displayed_text = rows.text

        # Remove commas and other formatting from prices
        normalized_text = re.sub(r"\D", "", displayed_text)

        expected_prices = ["1200", "150", "250", "200", "850"]

        for price in expected_prices:
            with self.subTest(price=price):
                self.assertIn(price, normalized_text)

    # TEST 6: Backend API returns all five products
    def test_6_backend_api_returns_products(self):
        self.driver.get(BASE_URL + "/api/products")

        api_data = self.wait.until(
            lambda driver: driver.find_element(By.TAG_NAME, "body").text
        )

        products = json.loads(api_data)

        self.assertEqual(len(products), 5)
        self.assertEqual(products[0]["name"], "Chocolate Cake")


if __name__ == "__main__":
    unittest.main(verbosity=2)
