import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

service =Service(r"C:\Users\timka\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service = service)
start_time = time.perf_counter()
try:
    driver.maximize_window()
    driver.get("https://practicetestautomation.com/practice-test-login/")
    wait = WebDriverWait(driver, 10) 
    wait.until(
        EC.presence_of_element_located((By.ID,"username"))
    ).send_keys("student")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()

    success_element = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    assert "Logged In Successfully" in success_element.text
    print("Verification Successful: User logged in.")
    driver.save_screenshot(r"C:\Users\timka\selenium.png")
    end_time = time.perf_counter()
    print(f"Execution Time: {end_time - start_time:.2f} seconds")
    driver.find_element(By.LINK_TEXT, "Log out").click()
finally:
    driver.quit()

