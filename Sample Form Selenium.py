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

# Open the sample form page
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Wait for page to load
time.sleep(360)

# Fill in the text input
driver.find_element(By.NAME, "my-text").send_keys("Libin Babu Daniel")

# Fill in the password field
driver.find_element(By.NAME, "my-password").send_keys("SecurePassword123")

# Select a checkbox
driver.find_element(By.NAME, "my-check").click()

# Select a radio button
driver.find_element(By.ID, "my-radio-2").click()

# Choose an option from the dropdown
dropdown = driver.find_element(By.NAME, "my-select")
dropdown.find_element(By.XPATH, "//option[text()='Two']").click()

# Submit the form
driver.find_element(By.TAG_NAME, "form").submit()

# Wait to see the result
time.sleep(5)

# Close the browser
driver.quit()
