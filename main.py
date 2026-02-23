from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


service = Service("msedgedriver.exe")
driver = webdriver.Edge(service=service)
driver.maximize_window()

wait = WebDriverWait(driver, 8)

casos_prueba = [
    {
        "id": "Éxito",
        "fn": "Gianni",
        "ln": "Bruno",
        "email": "test@pro.com",
        "msg": "Mensaje válido",
        "esperado": "Thank You for your Message!"
    },
    {
        "id": "Email Inválido",
        "fn": "Gianni",
        "ln": "Bruno",
        "email": "correo_sin_arroba",
        "msg": "Error de email",
        "esperado": "Error: Invalid email address"
    },
    {
        "id": "Campos Vacíos",
        "fn": "",
        "ln": "",
        "email": "test@pro.com",
        "msg": "Faltan nombres",
        "esperado": "Error: all fields are required"
    }
]


try:
    for prueba in casos_prueba:

        print(f"\nEjecutando: {prueba['id']}...")

        driver.get("https://webdriveruniversity.com/Contact-Us/contactus.html")

        wait.until(EC.presence_of_element_located((By.NAME, "first_name")))

        driver.find_element(By.NAME, "first_name").clear()
        driver.find_element(By.NAME, "first_name").send_keys(prueba["fn"])

        driver.find_element(By.NAME, "last_name").clear()
        driver.find_element(By.NAME, "last_name").send_keys(prueba["ln"])

        driver.find_element(By.NAME, "email").clear()
        driver.find_element(By.NAME, "email").send_keys(prueba["email"])

        driver.find_element(By.NAME, "message").clear()
        driver.find_element(By.NAME, "message").send_keys(prueba["msg"])

        url_anterior = driver.current_url

        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

        wait.until(EC.url_changes(url_anterior))

        try:
            mensaje = wait.until(
                EC.visibility_of_element_located((By.TAG_NAME, "h1"))
            ).text
            resultado = mensaje
        except:
            resultado = driver.find_element(By.TAG_NAME, "body").text

        if prueba["esperado"] in resultado:
            print(f"PASSED: {prueba['id']}")
        else:
            print(f"FAILED: {prueba['id']}")
            print(f"   Esperado: {prueba['esperado']}")
            print(f"   Obtenido: {resultado}")

finally:
    print("\nPruebas finalizadas. Cerrando navegador...")
    driver.quit()