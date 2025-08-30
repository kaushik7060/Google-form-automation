from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time
import pandas as pd

path = "C:\\Users\\pandi\\Desktop\\Selenium\\chromedriver-win64\\chromedriver.exe"
service = Service(executable_path=path)
website = 'https://forms.gle/FQ6gjp162Z25N5s28'
driver = webdriver.Chrome(service=service)
df = pd.read_csv('fake_data.csv')

for i in range(len(df)):
    driver.get(website)
    time.sleep(3)
    for column in df.columns:
        text_input = driver.find_element(by='xpath', value=f'//div[contains(@data-params, "{column}")]//input | '
                                                   f'//div[contains(@data-params, "{column}")]//textarea')
        text_input.send_keys(df.loc[i,column])
    submit = driver.find_element(by='xpath', value='//div[@role="button"]//span[text()="Submit"]')
    submit.click()
driver.quit()

