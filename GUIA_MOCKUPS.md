# GUÍA: CÓMO CREAR MOCKUPS GRÁFICOS PARA EL INFORME

## Método: Capturas de Pantalla del Sistema Real

Ya que el sistema está completamente implementado con diseño profesional (Tailwind CSS), las capturas de pantalla del sistema funcionando sirven como mockups de alta fidelidad.

---

## OPCIÓN 1: Capturas de Pantalla Manuales (Más Rápido)

### Paso 1: Preparar el Sistema

```bash
# 1. Asegúrate que el servidor esté corriendo
cd "/home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema de recomendacion/bookgeek"
source venv/bin/activate
python manage.py runserver

# 2. Abre el navegador en:
http://localhost:8000
```

### Paso 2: Herramienta de Captura en Linux

**Opción A: Gnome Screenshot (Ubuntu/Gnome)**
```bash
# Instalar si no está
sudo apt-get install gnome-screenshot

# Captura de ventana específica (espera 3 segundos)
gnome-screenshot -w -d 3

# Captura de pantalla completa
gnome-screenshot -d 3

# Captura de área seleccionada
gnome-screenshot -a
```

**Opción B: Flameshot (Más potente)**
```bash
# Instalar
sudo apt-get install flameshot

# Abrir interfaz de captura (recomendado)
flameshot gui

# Captura pantalla completa
flameshot full -p ~/Escritorio/mockups/
```

**Opción C: Atajo de teclado**
- `PrtScn` - Captura toda la pantalla
- `Alt + PrtScn` - Captura ventana activa
- `Shift + PrtScn` - Seleccionar área

### Paso 3: Capturas Necesarias para el Informe

Crea una carpeta para guardar:
```bash
mkdir -p ~/Escritorio/mockups_bookgeek
cd ~/Escritorio/mockups_bookgeek
```

#### Captura 1: Página Principal (Homepage)
**Archivo:** `01_homepage.png`
**Qué mostrar:**
- Logo BookGeek arriba
- Dropdown de usuarios visible
- Sección "Libros Más Populares" con libros
- Hero section con título y badges de algoritmos

**Pasos:**
1. Abre http://localhost:8000
2. Ajusta ventana del navegador a tamaño completo
3. Scroll hasta arriba
4. Presiona `PrtScn` o usa Flameshot

#### Captura 2: Selector de Usuario
**Archivo:** `02_user_selector.png`
**Qué mostrar:**
- Dropdown desplegado mostrando las 3 opciones:
  - 👤 Ana (Fantasía)
  - 👤 Carlos (Sci-Fi)
  - 👤 María (Romance)

**Pasos:**
1. Haz clic en el dropdown de usuarios
2. Usa `Alt + PrtScn` para capturar solo el navegador
3. Recorta si es necesario

#### Captura 3: Recomendaciones Personalizadas (Ana)
**Archivo:** `03_recomendaciones_ana.png`
**Qué mostrar:**
- Usuario 1 (Ana) seleccionado
- Sección "Recomendado para ti (🧙‍♀️ Ana)"
- Grid de libros recomendados con ratings predichos

**Pasos:**
1. Selecciona "Ana (Fantasía)" en dropdown
2. Haz clic en "Mis Recomendaciones"
3. Scroll para ver todas las recomendaciones
4. Captura pantalla completa

#### Captura 4: Recomendaciones Personalizadas (Carlos)
**Archivo:** `04_recomendaciones_carlos.png`
**Similar a Captura 3 pero con Usuario 2**

#### Captura 5: Recomendaciones Personalizadas (María)
**Archivo:** `05_recomendaciones_maria.png`
**Similar a Captura 3 pero con Usuario 3**

#### Captura 6: Detalle de Libro
**Archivo:** `06_detalle_libro.png`
**Qué mostrar:**
- Información completa del libro (título, autor, año)
- Sistema de calificación con estrellas
- Sección "Libros similares" abajo

**Pasos:**
1. Desde la homepage, haz clic en cualquier libro
2. Captura la página completa de detalle
3. Asegúrate que se vean los libros similares

#### Captura 7: Sistema de Calificación
**Archivo:** `07_calificar_libro.png`
**Qué mostrar:**
- Zoom en el sistema de calificación por estrellas
- Campo de User ID
- Botón "Enviar calificación"

**Pasos:**
1. En página de detalle de libro
2. Scroll hasta la sección de calificación
3. Captura solo esa sección (usa `Shift + PrtScn` para área)

#### Captura 8: Comparación Lado a Lado
**Archivo:** `08_comparacion_usuarios.png`
**Qué mostrar:**
- Ventanas lado a lado de recomendaciones para diferentes usuarios

**Pasos:**
1. Abre 2 ventanas del navegador
2. En una: recomendaciones de Ana
3. En otra: recomendaciones de Carlos
4. Captura ambas ventanas

---

## OPCIÓN 2: Script Automatizado (Requiere herramientas adicionales)

### Instalación de Dependencias

```bash
# Instalar Selenium para automatización de navegador
pip install selenium webdriver-manager pillow

# O para capturas directas
sudo apt-get install firefox-geckodriver
```

### Script de Capturas Automáticas

```python
# Archivo: take_screenshots.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

# Crear directorio para screenshots
os.makedirs('mockups', exist_ok=True)

# Configurar navegador
driver = webdriver.Firefox()
driver.set_window_size(1920, 1080)

base_url = "http://localhost:8000"

try:
    # 1. Homepage
    driver.get(base_url)
    time.sleep(2)
    driver.save_screenshot('mockups/01_homepage.png')
    
    # 2. Click en dropdown (necesitarías ajustar selectores)
    dropdown = driver.find_element(By.ID, "userId")
    dropdown.click()
    time.sleep(1)
    driver.save_screenshot('mockups/02_user_selector.png')
    
    # 3. Seleccionar Ana y ver recomendaciones
    # ... más código aquí
    
finally:
    driver.quit()
```

---

## OPCIÓN 3: Herramientas Online para Mockups Profesionales

Si quieres mockups aún más profesionales:

### A) Screely (screely.com)
1. Toma captura de pantalla normal
2. Sube a https://screely.com
3. Agrega fondo profesional y sombras
4. Descarga imagen mejorada

### B) Mockuphone (mockuphone.com)
1. Sube tu captura
2. Colócala en un dispositivo (laptop, tablet, phone)
3. Descarga mockup profesional

### C) Canva (canva.com)
1. Crea cuenta gratuita
2. Usa plantillas de "Website Mockup"
3. Inserta tus capturas
4. Exporta como PDF o PNG

---

## PASO 4: Organizar Mockups para el Informe

### Estructura de Carpetas

```
mockups_bookgeek/
├── 01_homepage.png
├── 02_user_selector.png
├── 03_recomendaciones_ana.png
├── 04_recomendaciones_carlos.png
├── 05_recomendaciones_maria.png
├── 06_detalle_libro.png
├── 07_calificar_libro.png
├── 08_comparacion_usuarios.png
└── README.txt  (descripción de cada captura)
```

### Crear Documento PDF de Mockups

```bash
# Instalar herramienta para convertir imágenes a PDF
sudo apt-get install imagemagick

# Convertir todas las capturas a un PDF
convert mockups/*.png ANEXO_B_Mockups.pdf

# O mejor, con mejor compresión
convert mockups/*.png -quality 90 ANEXO_B_Mockups.pdf
```

---

## PASO 5: Integrar en el Informe

### Opción A: Referencias en Markdown

```markdown
## Anexo B: Mockups y Diseño

### Página Principal
![Homepage](mockups/01_homepage.png)
*Figura 1: Página principal con libros populares y selector de usuario*

### Recomendaciones Personalizadas
![Recomendaciones Ana](mockups/03_recomendaciones_ana.png)
*Figura 2: Recomendaciones personalizadas para Ana (fan de fantasía)*
```

### Opción B: Crear Presentación

```bash
# Instalar LibreOffice Impress (si no está)
sudo apt-get install libreoffice-impress

# Crear presentación con las capturas
libreoffice --impress
```

### Opción C: Documento Word/PDF

1. Abre LibreOffice Writer
2. Inserta imágenes: `Insertar → Imagen → Desde archivo`
3. Agrega pies de figura
4. Exporta como PDF: `Archivo → Exportar como PDF`

---

## TIPS PROFESIONALES

### 1. Calidad de Imagen
- **Resolución:** Captura en 1920x1080 mínimo
- **Formato:** PNG para mejor calidad (no JPG)
- **Zoom del navegador:** 100% (Ctrl+0)

### 2. Limpiar Navegador
Antes de tomar capturas:
```bash
# Modo incógnito para navegador limpio
firefox --private-window http://localhost:8000

# O limpiar caché
# En Firefox: Ctrl+Shift+Delete
```

### 3. Edición Básica (si necesitas)
```bash
# Instalar GIMP (Photoshop gratis)
sudo apt-get install gimp

# Abrir imagen
gimp mockups/01_homepage.png

# Editar: recortar, ajustar brillo, agregar texto, etc.
```

### 4. Agregar Anotaciones
```bash
# Instalar herramienta de anotación
sudo apt-get install shutter

# Abrir y agregar flechas, texto, resaltados
shutter mockups/01_homepage.png
```

---

## SCRIPT COMPLETO DE CAPTURA

Crea este archivo y ejecútalo:

```bash
#!/bin/bash
# Archivo: capture_mockups.sh

echo "📸 Iniciando captura de mockups para BookGeek..."

# Crear directorio
mkdir -p ~/Escritorio/mockups_bookgeek
cd ~/Escritorio/mockups_bookgeek

# Verificar que el servidor esté corriendo
if ! curl -s http://localhost:8000 > /dev/null; then
    echo "❌ Error: Servidor no está corriendo"
    echo "Por favor ejecuta: python manage.py runserver"
    exit 1
fi

echo "✅ Servidor detectado"
echo ""
echo "📋 Instrucciones:"
echo "   1. Abre Firefox en http://localhost:8000"
echo "   2. Maximiza la ventana"
echo "   3. Presiona Enter cuando estés listo para cada captura"
echo ""

read -p "Captura 1: Homepage (presiona Enter)"
flameshot gui -p . &
sleep 1

read -p "Captura 2: Dropdown de usuarios (presiona Enter)"
flameshot gui -p . &

read -p "Captura 3: Recomendaciones Ana (presiona Enter)"
flameshot gui -p . &

read -p "Captura 4: Recomendaciones Carlos (presiona Enter)"
flameshot gui -p . &

read -p "Captura 5: Recomendaciones María (presiona Enter)"
flameshot gui -p . &

read -p "Captura 6: Detalle de libro (presiona Enter)"
flameshot gui -p . &

echo ""
echo "✅ Capturas completadas!"
echo "📁 Guardadas en: ~/Escritorio/mockups_bookgeek/"
echo ""
echo "Siguiente paso: Renombra los archivos a:"
echo "   01_homepage.png, 02_user_selector.png, etc."
```

**Ejecutar:**
```bash
chmod +x capture_mockups.sh
./capture_mockups.sh
```

---

## RESUMEN RÁPIDO

**Lo más fácil y rápido:**

1. **Instala Flameshot:**
   ```bash
   sudo apt-get install flameshot
   ```

2. **Inicia el servidor:**
   ```bash
   python manage.py runserver
   ```

3. **Abre Firefox en modo privado:**
   ```bash
   firefox --private-window http://localhost:8000
   ```

4. **Toma 8 capturas usando:**
   ```bash
   flameshot gui
   ```

5. **Guarda con nombres:**
   - 01_homepage.png
   - 02_user_selector.png
   - 03_recomendaciones_ana.png
   - 04_recomendaciones_carlos.png
   - 05_recomendaciones_maria.png
   - 06_detalle_libro.png
   - 07_calificar_libro.png
   - 08_comparacion_usuarios.png

6. **Convierte a PDF:**
   ```bash
   convert *.png ANEXO_B_Mockups.pdf
   ```

¡Listo! Eso es todo. Las capturas de tu sistema funcionando SON tus mockups. 📸
