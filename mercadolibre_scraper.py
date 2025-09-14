# mercadolibre_scraper.py
# Web Scraper de Mercado Libre
# Autor: Juan Manuel Sala García
# Descripción: Este script permite buscar un producto en Mercado Libre y extraer
# título, precio y link de los primeros 10 resultados. Guarda los datos en un CSV.

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# Ruta al chromedriver
CHROMEDRIVER_PATH = r"C:\Users\juanm\Downloads\chromedriver_140\chromedriver-win32\chromedriver.exe"

# Configuración de opciones de Chrome
chrome_options = Options()
chrome_options.add_argument("--start-maximized")  # Abrir navegador maximizado
chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # Evita que la web detecte Selenium
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-extensions")

# Inicializar WebDriver
driver = webdriver.Chrome(service=Service(CHROMEDRIVER_PATH), options=chrome_options)

try:
    # Input del usuario
    producto = input("🔎 Ingresá el producto que querés buscar: ").strip()
    url = f"https://listado.mercadolibre.com.ar/{producto.replace(' ', '-')}"
    print("🔗 URL:", url)

    # Abrir la página en Chrome
    driver.get(url)

    # Esperar hasta que se carguen los productos
    wait = WebDriverWait(driver, 15)
    productos = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.ui-search-layout__item")))

    # Lista para almacenar los datos
    data = []

    # Extraer información de los primeros 10 productos
    for i, p in enumerate(productos[:10], 1):
        try:
            # Extraer título
            nombre = p.find_element(By.CSS_SELECTOR, "h3.poly-component__title-wrapper").text
            # Extraer precio
            precio = p.find_element(By.CSS_SELECTOR, "div.poly-price__current span.andes-money-amount__fraction").text
            # Extraer link
            link = p.find_element(By.CSS_SELECTOR, "h3.poly-component__title-wrapper a").get_attribute("href")

            print(f"{i}. {nombre} - {precio}\n   Link: {link}")

            # Guardar en la lista
            data.append({"Titulo": nombre, "Precio": precio, "Link": link})
        except:
            print(f"{i}. Sin nombre - Sin precio\n   Link: Sin link")

    # Guardar datos en CSV
    df = pd.DataFrame(data)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"resultados_mercadolibre_{producto}_{timestamp}.csv"
    df.to_csv(filename, index=False, encoding="utf-8-sig")
    print(f"\n✅ Datos guardados en {filename}")

finally:
    # Cerrar navegador
    driver.quit()