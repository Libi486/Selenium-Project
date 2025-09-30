from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time

# Set up Edge options
options = Options()
options.use_chromium = True  # Required for Chromium-based Edge

# Path to your downloaded msedgedriver.exe
service = Service("C:/Users/Libin Daniel/OneDrive - KRiAN GmbH/Desktop/Selenium/edgedriver_win64/msedgedriver.exe")

# Launch Edge browser
driver = webdriver.Edge(service=service, options=options)

# Open a webpage
driver.get("https://www.example.com")

# Print the page title
print("Page title is:", driver.title)

# Close the browser
time.sleep(20)
driver.quit()