from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
import time

# Setup Edge WebDriver
options = Options()
options.use_chromium = True
service = Service(r"C:\Users\Libin Daniel\OneDrive - KRiAN GmbH\Desktop\Selenium\msedgedriver.exe")

driver = webdriver.Edge(service=service, options=options)

# Open Bing
driver.get("https://www.bing.com")
time.sleep(3)

# Search for a query
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Smart Micro DE")
search_box.submit()
time.sleep(5)

# Find and click the first search result
first_result = driver.find_element(By.CSS_SELECTOR, "li.b_algo h2 a")
print("Opening:", first_result.text)
first_result.click()

# Wait to observe the opened page
time.sleep(25)

# Close the browser
driver.quit()