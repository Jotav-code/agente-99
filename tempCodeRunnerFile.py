from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://robsofreitas.com.br/");

print(driver.title)


