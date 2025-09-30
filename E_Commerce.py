
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time
import csv

# Setup Edge WebDriver
options = Options()
options.use_chromium = True
service = Service(r"C:\Users\Libin Daniel\OneDrive - KRiAN GmbH\Desktop\Selenium\msedgedriver.exe")

driver = webdriver.Edge(service=service, options=options)
driver.get("https://example-ecommerce-site.com/products")  # Replace with actual URL

time.sleep(15) 

# Open CSV file to save data
with open("products.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Availability"])

    # Loop through product listings
    products = driver.find_elements(By.CLASS_NAME, "product-card")  # Update selector
    for product in products:
        title = product.find_element(By.CLASS_NAME, "product-title").text
        price = product.find_element(By.CLASS_NAME, "product-price").text
        availability = product.find_element(By.CLASS_NAME, "stock-status").text
        writer.writerow([title, price, availability])

driver.quit()
