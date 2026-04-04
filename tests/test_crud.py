from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time

BASE_URL = "http://127.0.0.1:5500"


def crear_carpeta_si_no_existe(ruta):
    if not os.path.exists(ruta):
        os.makedirs(ruta)


def guardar_captura(driver, nombre_archivo):
    carpeta = "screenshots/crud"
    crear_carpeta_si_no_existe(carpeta)
    driver.save_screenshot(f"{carpeta}/{nombre_archivo}")


def iniciar_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver


def login(driver):
    driver.get(f"{BASE_URL}/login.html")
    time.sleep(2)

    driver.find_element(By.ID, "username").send_keys("admin")
    time.sleep(1)

    driver.find_element(By.ID, "password").send_keys("1234")
    time.sleep(1)

    driver.find_element(By.ID, "loginBtn").click()
    time.sleep(3)


def limpiar_tareas(driver):
    driver.execute_script("localStorage.setItem('tasks', '[]');")
    driver.refresh()
    time.sleep(2)


def test_crear_tarea():
    driver = iniciar_driver()
    login(driver)
    limpiar_tareas(driver)

    driver.find_element(By.ID, "taskInput").send_keys("Tarea Selenium")
    time.sleep(1)

    driver.find_element(By.ID, "addTaskBtn").click()
    time.sleep(3)

    guardar_captura(driver, "crear_tarea.png")

    assert "Tarea Selenium" in driver.page_source

    time.sleep(2)
    driver.quit()


def test_crear_tarea_vacia():
    driver = iniciar_driver()
    login(driver)
    limpiar_tareas(driver)

    driver.find_element(By.ID, "addTaskBtn").click()
    time.sleep(1)

    guardar_captura(driver, "crear_tarea_vacia.png")

    mensaje = driver.find_element(By.ID, "message").text
    assert mensaje == "Ingresa una tarea válida"

    time.sleep(2)
    driver.quit()

def test_editar_tarea():
    driver = iniciar_driver()
    login(driver)
    limpiar_tareas(driver)

    driver.find_element(By.ID, "taskInput").send_keys("Editar prueba")
    time.sleep(1)

    driver.find_element(By.ID, "addTaskBtn").click()
    time.sleep(2)

    driver.find_element(By.XPATH, "//button[contains(text(),'Editar')]").click()
    time.sleep(2)

    alert = driver.switch_to.alert
    alert.send_keys("Tarea editada Selenium")
    time.sleep(1)
    alert.accept()
    time.sleep(3)

    guardar_captura(driver, "editar_tarea.png")

    assert "Tarea editada Selenium" in driver.page_source

    time.sleep(2)
    driver.quit()


def test_eliminar_tarea():
    driver = iniciar_driver()
    login(driver)
    limpiar_tareas(driver)

    driver.find_element(By.ID, "taskInput").send_keys("Eliminar prueba")
    time.sleep(1)

    driver.find_element(By.ID, "addTaskBtn").click()
    time.sleep(2)

    driver.find_element(By.XPATH, "//button[contains(text(),'Eliminar')]").click()
    time.sleep(2)

    alert = driver.switch_to.alert
    alert.accept()
    time.sleep(3)

    guardar_captura(driver, "eliminar_tarea.png")

    assert "Eliminar prueba" not in driver.page_source

    time.sleep(2)
    driver.quit()