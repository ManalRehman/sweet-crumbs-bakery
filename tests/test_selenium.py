import os
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")


class BakeryTests(unittest.TestCase):

    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        self.driver = webdriver.Chrome(options=options)

    def tearDown(self):
        self.driver.quit()

    def test_1_homepage_loads(self):
        self.driver.get(BASE_URL)
        self.assertIn("Sweet Crumbs", self.driver.title)

    def test_2_dashboard_shows_five_products(self):
        self.driver.get(BASE_URL)
        count = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located((By.ID, "total-products"))
        )
        self.assertEqual(count.text.strip(), "5")

    def test_3_product_list_is_displayed(self):
        self.driver.get(BASE_URL)
        rows = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located((By.ID, "product-rows"))
        )
        self.assertTrue(rows.text.strip())


if __name__ == "__main__":
    unittest.main()
