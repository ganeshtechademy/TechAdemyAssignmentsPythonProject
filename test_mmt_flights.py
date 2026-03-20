import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def driver():
    # Setup Chrome options to handle notifications and popups
    chrome_options = Options()
    chrome_options.add_argument("--disable-notifications")
    
    # Initialize WebDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_makemytrip_flight_search(driver):
    wait = WebDriverWait(driver, 20)

    time.sleep(2)
    # 1. Launch Browser and Open URL
    driver.get("https://makemytrip.global/?cc=GB")

    # 1.1 Accept Cookies by clicking on the button
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@class='cookiesModal__acceptCookiesBtn buttonCls btn__primary uppercase ']"))).click()
    

    # Handle initial login popup if it appears
    # try:
    #     close_popup = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "span.commonModal__close")))
    #     close_popup.click()
    # except:
    #     pass


    # 2. Click on Flights (usually selected by default, but ensuring click)
    time.sleep(5)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Flights']"))).click()
    # 3. Select ROUND TRIP
    wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Round Trip')]"))).click()

    # 4. Enter FROM Location (HYD)
    from_input = wait.until(EC.element_to_be_clickable((By.ID, "fromCity")))
    from_input.click()
    search_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='From']")))
    search_input.send_keys("HYD")
    time.sleep(3)  #
    wait.until(EC.element_to_be_clickable((By.XPATH, "//li[@id='react-autowhatever-1-section-0-item-0']"))).click()

    # 5. Enter TO Location (MAA)
    # The 'To' field often opens automatically after selecting 'From'
    to_input = wait.until(EC.element_to_be_clickable((By.ID, "toCity")))
    to_input.click()
    search_to = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='To']")))
    search_to.send_keys("MAA")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//p[contains(text(),'Chennai')]"))).click()

    # 6. Select DEPARTURE and RETURN Dates
    # Selecting the first available date for demo purposes
    wait.until(EC.element_to_be_clickable((By.XPATH, "//label[@for='departure']"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "(//div[@class='DayPicker-Day'])[1]"))).click()
    # Selecting a date 5 days later for Return
    wait.until(EC.element_to_be_clickable((By.XPATH, "(//div[@class='DayPicker-Day'])[5]"))).click()

    time.sleep(2)
    # 7. Click on Search Button
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Search']"))).click()
    time.sleep(5)
    # 8. Verify the Search page is displayed
    # We verify if the filter section or a flight list is present
    search_results = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='listingRhs']/p/span"))).text
    assert search_results.is_displayed()

    expectedResult ="Flights from Hyderabad to Chennai, and back"
    assert search_results.strip().lower() == expectedResult.lower()
    print("Search results page displayed successfully.")
