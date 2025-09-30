from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time
# Set up Edge WebDriver
service = Service(r"C:\Users\Libin Daniel\OneDrive - KRiAN GmbH\Desktop\Selenium\msedgedriver.exe") 
driver = webdriver.Edge(service=service)

# Open a webpage
driver.get("https://www.example.com")

# Print the page title
print("Page title is:", driver.title)

# Find and print heading text
heading = driver.find_element(By.TAG_NAME, "h1")
print("Heading text is:", heading.text)

# Close the browser
time.sleep(15)

driver.quit()
