import time
import argparse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def send_email(email, password, recipient, subject, message):
    print("Starting browser...")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    print("Opening Outlook...")
    driver.get("https://outlook.live.com/owa/")

    # Click Sign in
    time.sleep(3)
    driver.find_element(By.LINK_TEXT, "Sign in").click()

    # Enter email
    time.sleep(3)
    email_box = driver.find_element(By.NAME, "loginfmt")
    email_box.send_keys(email)
    email_box.send_keys(Keys.ENTER)

    # Enter password
    time.sleep(3)
    password_box = driver.find_element(By.NAME, "passwd")
    password_box.send_keys(password)
    password_box.send_keys(Keys.ENTER)

    # Click "Yes" for Stay signed in?
    time.sleep(3)
    try:
        driver.find_element(By.ID, "idBtn_Back").click()
    except:
        pass

    # Wait for Outlook Home
    time.sleep(8)

    print("Composing email...")
    driver.find_element(By.XPATH, "//button[contains(text(),'New mail')]").click()

    time.sleep(3)

    # Recipient
    to_box = driver.find_element(By.XPATH, "//input[@aria-label='To']")
    to_box.send_keys(recipient)
    time.sleep(1)

    # Subject
    subject_box = driver.find_element(By.XPATH, "//input[@placeholder='Add a subject']")
    subject_box.send_keys(subject)

    time.sleep(1)

    # Message body
    body = driver.find_element(By.XPATH, "//div[@aria-label='Message body']")
    body.send_keys(message)

    time.sleep(1)

    # Click Send
    print("Sending email...")
    send_button = driver.find_element(By.XPATH, "//button[@title='Send']")
    send_button.click()

    print("Email sent successfully!")
    time.sleep(5)
    driver.quit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--email", required=True, help="Your Outlook email")
    parser.add_argument("--password", required=True, help="Your Outlook password")
    parser.add_argument("--to", required=True, help="Recipient email")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--message", required=True, help="Email message")

    args = parser.parse_args()

    send_email(
        args.email,
        args.password,
        args.to,
        args.subject,
        args.message
    )
