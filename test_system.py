# coding=utf-8
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

def test_login():
  
    driver_path = r"F:\d603\自动化测试\zidonghua6\chromedriver-win64\chromedriver-win64\chromedriver.exe"
    service = Service(driver_path)
    driver = webdriver.Chrome(service=service)
    driver.implicitly_wait(10)
    
    try:
       
        driver.get("https://www.baidu.com") 
       
        driver.find_element(By.NAME, "wd").send_keys("admin")
        time.sleep(2)
        print("自动化测试脚本执行成功")
    except Exception as e:
        print(f"测试执行出错: {e}")
    finally:
        driver.quit()

if __name__ == '__main__':
    test_login()