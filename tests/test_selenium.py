"""Optional Selenium smoke test. Install selenium and a matching browser driver."""
import os
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")

class BakerySmokeTest(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        self.driver = webdriver.Chrome(options=options)

    def tearDown(self):
        self.driver.quit()

    def test_dashboard_and_products_load(self):
        self.driver.get(BASE_URL)
        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located((By.ID, "total-products"))
        )
        WebDriverWait(self.driver, 20).until(
            EC.text_to_be_present_in_element((By.ID, "total-products"), "5")
        )
        self.assertIn("Sweet Crumbs", self.driver.title)
        self.assertTrue(self.driver.find_element(By.ID, "product-rows").text)

if __name__ == "__main__":
    unittest.main()
