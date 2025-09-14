# Web Scraper de Mercado Libre

Este proyecto es un **Web Scraper de precios** para Mercado Libre. Permite buscar un producto y obtener:

- Título del producto
- Precio
- Link al producto

Se extraen los **primeros 10 resultados** de la búsqueda y se guardan en un archivo CSV.

⚠️ **Importante**: Este proyecto es solo para **práctica educativa**. No debe usarse para fines comerciales ni infringir los términos de uso de Mercado Libre.

---

## Funcionalidad

1. El usuario ingresa un producto (ej: `"notebook"`).
2. El scraper abre Mercado Libre y busca el producto.
3. Extrae **título, precio y link** de los primeros 10 resultados.
4. Guarda la información en un archivo CSV con timestamp.

---

## Tecnologías y librerías

- Python 3
- Selenium (para navegación automatizada)
- Pandas (para guardar resultados en CSV)

---