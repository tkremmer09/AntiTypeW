from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, random, os

driver = webdriver.Firefox()

def startLvl():
    element = driver.find_element(
            By.XPATH,
            "//div[@class='bodyText' and contains(., 'Zeichen') and not(contains(., 'noch'))]"
        )
    zeichen = ""
    for c in element.text[1:]:
        if c == " ":
            break
        zeichen += c

    element.click()
    driver.execute_script("""
            window.text = "";
    
            const original = CanvasRenderingContext2D.prototype.fillText;
    
            CanvasRenderingContext2D.prototype.fillText = function(...args) {
                window.text = args[0];
                return original.apply(this, args);
            };
        """)
    driver.find_element(By.XPATH, "//button[contains(., 'Start')]").click()
    writeJob(int(zeichen))
    return

def main():
    global usr, pwd

    driver.get("https://at4.typewriter.at/")

    wait = WebDriverWait(driver, 5)
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(., 'Consent')]")
    )).click()

    driver.find_element(By.ID, "LoginForm_username").send_keys(usr)
    driver.find_element(By.ID, "LoginForm_pw").send_keys(pwd)
    driver.find_element(By.ID, "login-submit-btn").click()

    while True:
        driver.find_element(By.CSS_SELECTOR, 'a[title="Übersicht - Home"]').click()
        startLvl();

def writeJob(zeichen):
    time.sleep(2)

    speed = random.randint(1650, 1700)
    delay = 60*10/speed
    wrongPercent = round(random.uniform(1.7, 3), 1)
    wrongAmount =  round(zeichen*wrongPercent/100)
    interval = round(zeichen/wrongAmount)

    count = 0
    while True:
        try:
            text = driver.execute_script("return window.text")
            for char in text:
                driver.find_element(By.TAG_NAME, "body").send_keys(char)
                count += 1
                if count % interval == 0:
                    driver.find_element(By.TAG_NAME, "body").send_keys(text[-1])
                time.sleep(delay)
        except:
            return

if os.path.exists("antitype.conf"):
        with open("antitype.conf", "r") as file:
            all = file.read()
            usr = all.split(":")[0]
            pwd = all.split(":")[1]

else: 
    usr = input("Username:")
    pwd = input("Password:")

    with open("antitype.conf", "w") as file:
        file.write(usr + ":" + pwd)

if __name__ == "__main__":
    main()