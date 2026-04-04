from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time

BASE_URL = "http://127.0.0.1:5500"


def crear_carpeta_si_no_existe(ruta):
    if not os.path.exists(ruta):
        os.makedirs(ruta)


def guardar_captura(driver, nombre_archivo):
    carpeta = "screenshots/login"
    crear_carpeta_si_no_existe(carpeta)
    driver.save_screenshot(f"{carpeta}/{nombre_archivo}")


def iniciar_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver


def test_login_camino_feliz():
    driver = iniciar_driver()
    driver.get(f"{BASE_URL}/login.html")
    time.sleep(2)

    driver.find_element(By.ID, "username").send_keys("admin")
    time.sleep(1)

    driver.find_element(By.ID, "password").send_keys("1234")
    time.sleep(1)

    driver.find_element(By.ID, "loginBtn").click()
    time.sleep(3)

    guardar_captura(driver, "login_camino_feliz.png")

    assert "Gestión de Tareas" in driver.page_source

    time.sleep(2)
    driver.quit()


def test_login_negativo_credenciales_invalidas():
    driver = iniciar_driver()
    driver.get(f"{BASE_URL}/login.html")
    time.sleep(2)

    driver.find_element(By.ID, "username").send_keys("admin")
    time.sleep(1)

    driver.find_element(By.ID, "password").send_keys("0000")
    time.sleep(1)

    driver.find_element(By.ID, "loginBtn").click()
    time.sleep(3)

    guardar_captura(driver, "login_negativo_credenciales_invalidas.png")

    mensaje_error = driver.find_element(By.ID, "errorMessage").text
    assert mensaje_error == "Datos incorrectos"

    time.sleep(2)
    driver.quit()


def test_login_limite_campos_vacios():
    driver = iniciar_driver()
    driver.get(f"{BASE_URL}/login.html")
    time.sleep(2)

    driver.find_element(By.ID, "loginBtn").click()
    time.sleep(3)

    guardar_captura(driver, "login_limite_campos_vacios.png")

    mensaje_error = driver.find_element(By.ID, "errorMessage").text
    assert mensaje_error == "Datos incorrectos"

    time.sleep(2)
    driver.quit()