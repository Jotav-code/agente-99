from selenium import webdriver
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
import os
import time
driver = webdriver.Chrome()

# Dados principais iniciais
load_dotenv();
driver.get("https://www.99freelas.com.br/login");
email = os.getenv("EMAIL_USER");
senha = os.getenv("EMAIL_PASS");

driver.implicitly_wait(4.5);

# Mapeando área de login
input_email = driver.find_element(By.ID, "email");
input_senha = driver.find_element(By.ID, "senha");
submit_button = driver.find_element(By.ID, "btnEfetuarLogin");

#Fazendo login
input_email.send_keys(email);
time.sleep(5)
input_senha.send_keys(senha);
time.sleep(5)
submit_button.click()


