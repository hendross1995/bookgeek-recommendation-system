# GUÍA: DESPLEGAR BOOKGEEK EN SERVIDOR PÚBLICO

## Objetivo
Publicar BookGeek en internet para que el docente pueda acceder desde cualquier lugar con una URL como: `https://bookgeek-henryc.pythonanywhere.com`

---

## OPCIÓN 1: PythonAnywhere (⭐ MÁS FÁCIL Y RECOMENDADA)

### ✅ Ventajas
- 100% GRATUITO
- No requiere tarjeta de crédito
- Django pre-instalado
- 100% Python, ideal para este proyecto
- URL permanente

### ⏱️ Tiempo: 15-20 minutos

### Paso a Paso

#### 1. Crear Cuenta
1. Ve a https://www.pythonanywhere.com
2. Clic en "Start running Python online"
3. Crear cuenta gratuita (Beginner account)
4. Verifica tu email

#### 2. Subir Código

**Opción A: Desde tu computadora**
```bash
# En tu máquina local, crear archivo zip
cd /home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema\ de\ recomendacion/
zip -r bookgeek.zip bookgeek/ -x "*/venv/*" "*/db.sqlite3" "*/__pycache__/*"
```

Luego:
1. En PythonAnywhere → Files
2. Upload bookgeek.zip
3. Clic derecho → Extract here

**Opción B: Con Git (si usas GitHub)**
```bash
# En tu computadora
cd /home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema\ de\ recomendacion/bookgeek
git init
git add .
git commit -m "Initial commit"
# Sube a GitHub

# En PythonAnywhere console:
git clone https://github.com/tu-usuario/bookgeek.git
```

#### 3. Configurar Entorno Virtual

En PythonAnywhere → Console → Bash:
```bash
cd bookgeek
python3.10 -m venv venv
source venv/bin/activate
pip install django pandas numpy scikit-learn
```

#### 4. Configurar Base de Datos

```bash
python manage.py migrate
python create_demo_users.py
python manage.py shell
>>> from books.recommender import BookRecommender
>>> recommender = BookRecommender()
>>> recommender.calculate_similarities()
>>> exit()
```

#### 5. Ajustar settings.py

En PythonAnywhere Files → bookgeek/config/settings.py:
```python
# Cambiar esto:
DEBUG = False  # ¡Importante para producción!

ALLOWED_HOSTS = ['tu-usuario.pythonanywhere.com', 'localhost']

# Agregar al final:
STATIC_ROOT = '/home/tu-usuario/bookgeek/static'
```

#### 6. Colectar Archivos Estáticos

En console:
```bash
python manage.py collectstatic --noinput
```

#### 7. Configurar Web App

1. Ve a PythonAnywhere → Web
2. Clic en "Add a new web app"
3. Seleccionar "Manual configuration"
4. Python 3.10
5. Siguiente

**Configurar WSGI:**
1. Clic en "WSGI configuration file"
2. Borrar TODO el contenido
3. Pegar esto:

```python
import os
import sys

# Ruta a tu proyecto
path = '/home/TU-USUARIO/bookgeek'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

**Configurar Virtualenv:**
En la página Web:
- Virtualenv: `/home/TU-USUARIO/bookgeek/venv`

**Configurar Static Files:**
- URL: `/static/`
- Directory: `/home/TU-USUARIO/bookgeek/static`

#### 8. Recargar y Probar

1. Clic en botón verde "Reload"
2. Abre tu URL: `https://tu-usuario.pythonanywhere.com`
3. ¡Listo! 🎉

**Tu URL para el docente:**
```
https://tu-usuario.pythonanywhere.com
```

---

## OPCIÓN 2: Render.com (Más profesional)

### ✅ Ventajas
- Gratis
- Más potente que PythonAnywhere
- Auto-deploy desde GitHub
- HTTPS automático

### ⏱️ Tiempo: 30 minutos

### Paso a Paso

#### 1. Preparar Código Local

Crear estos archivos nuevos:

**requirements.txt:**
```txt
django==6.0.1
pandas
numpy
scikit-learn
gunicorn
whitenoise
```

**runtime.txt:**
```txt
python-3.12.0
```

**build.sh:**
```bash
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate

# Crear usuarios demo
python create_demo_users.py

# Calcular similaridades
python -c "
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()
from books.recommender import BookRecommender
recommender = BookRecommender()
recommender.calculate_similarities()
"
```

Dar permisos:
```bash
chmod +x build.sh
```

**Modificar config/settings.py:**
```python
# Agregar al inicio
from pathlib import Path
import os

# Después de BASE_DIR:
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = ['*']  # Para desarrollo

# Agregar middleware de whitenoise después de SecurityMiddleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Agregar esto
    # ... resto
]

# Al final del archivo:
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

#### 2. Subir a GitHub

```bash
cd /home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema\ de\ recomendacion/bookgeek

# Crear .gitignore
cat > .gitignore << EOF
venv/
__pycache__/
*.pyc
db.sqlite3
.env
staticfiles/
EOF

git init
git add .
git commit -m "Deploy to Render"

# Crear repo en GitHub y subir
git remote add origin https://github.com/tu-usuario/bookgeek.git
git push -u origin main
```

#### 3. Desplegar en Render

1. Ve a https://render.com
2. Registrarse con GitHub
3. New → Web Service
4. Connect tu repositorio bookgeek
5. Configurar:
   - **Name:** bookgeek-henry
   - **Environment:** Python 3
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn config.wsgi:application`
   - **Plan:** Free

6. Clic en "Create Web Service"
7. Esperar 5-10 minutos

**Tu URL:**
```
https://bookgeek-henry.onrender.com
```

⚠️ **Nota:** El plan gratuito se "duerme" después de 15 min de inactividad. Tarda ~30s en despertar.

---

## OPCIÓN 3: Railway.app (Alternativa moderna)

### ✅ Ventajas
- Muy fácil de usar
- Deploy automático
- Base de datos PostgreSQL gratis
- 500 horas gratis al mes

### ⏱️ Tiempo: 20 minutos

### Paso a Paso

#### 1. Preparar proyecto (mismo que Render)

Usar los mismos archivos: `requirements.txt`, `build.sh`, modificar `settings.py`

#### 2. Desplegar

1. Ve a https://railway.app
2. Login con GitHub
3. "New Project" → "Deploy from GitHub repo"
4. Seleccionar bookgeek
5. Configurar:
   - Build Command: `./build.sh`
   - Start Command: `gunicorn config.wsgi:application`
6. Deploy

**Tu URL:**
```
https://bookgeek-production.up.railway.app
```

---

## OPCIÓN 4: Vercel (Rápido pero limitado)

### ⚠️ Limitación
Vercel está más optimizado para Next.js, pero Django funciona con configuración extra.

**Recomendación:** Usa PythonAnywhere o Render para Django.

---

## OPCIÓN 5: Servidor Propio con ngrok (Temporal)

Si solo necesitas mostrar TEMPORALMENTE (para una presentación):

```bash
# 1. Instalar ngrok
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz
tar -xvzf ngrok-v3-stable-linux-amd64.tgz
sudo mv ngrok /usr/local/bin/

# 2. Registrarse en ngrok.com y obtener token
ngrok config add-authtoken TU-TOKEN

# 3. Iniciar servidor Django
cd /home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema\ de\ recomendacion/bookgeek
source venv/bin/activate
python manage.py runserver

# 4. En otra terminal, crear túnel público
ngrok http 8000
```

Te dará una URL temporal tipo: `https://a1b2c3d4.ngrok.io`

**Ventajas:**
- ✅ Súper rápido (5 minutos)
- ✅ No requiere modificar código

**Desventajas:**
- ❌ URL cambia cada vez que reinicias
- ❌ Limitado a 2 horas en plan gratis
- ❌ Tu computadora debe estar encendida

---

## COMPARACIÓN DE OPCIONES

| Opción | Dificultad | Tiempo | Costo | Permanente | Recomendado Para |
|--------|------------|--------|-------|------------|------------------|
| **PythonAnywhere** | ⭐ Fácil | 15 min | Gratis | ✅ Sí | **Proyectos académicos** |
| **Render** | ⭐⭐ Media | 30 min | Gratis | ✅ Sí | Proyectos profesionales |
| **Railway** | ⭐⭐ Media | 20 min | Gratis | ✅ Sí | Alternativa moderna |
| **ngrok** | ⭐ Fácil | 5 min | Gratis | ❌ No | Demostraciones rápidas |

---

## 🏆 RECOMENDACIÓN FINAL

Para tu caso académico:

### 👉 USA PYTHONANYWHERE

**Por qué:**
1. ✅ 100% Gratis sin tarjeta
2. ✅ URL permanente para entregar al docente
3. ✅ Específico para Python/Django
4. ✅ Más fácil de configurar
5. ✅ No requiere conocimientos avanzados

**URL que entregarás:**
```
Sistema BookGeek: https://henryc.pythonanywhere.com

Usuario 1: Ana (Fantasía)
Usuario 2: Carlos (Ciencia Ficción)
Usuario 3: María (Romance)
```

---

## SCRIPT DE DEPLOY AUTOMATIZADO

Guarda esto como `deploy_pythonanywhere.sh`:

```bash
#!/bin/bash

echo "🚀 DEPLOY A PYTHONANYWHERE"
echo "=========================="
echo ""

# 1. Preparar archivos
echo "📦 1. Preparando archivos..."
cd /home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema\ de\ recomendacion/

# Crear zip sin archivos innecesarios
zip -r bookgeek-deploy.zip bookgeek/ \
  -x "*/venv/*" \
  -x "*/db.sqlite3" \
  -x "*/__pycache__/*" \
  -x "*/.git/*"

echo "✅ Archivo creado: bookgeek-deploy.zip"
echo ""

# 2. Instrucciones
echo "📋 2. PASOS EN PYTHONANYWHERE:"
echo "   a) Ve a https://www.pythonanywhere.com"
echo "   b) Registra una cuenta gratuita"
echo "   c) Ve a Files → Upload"
echo "   d) Sube: $(pwd)/bookgeek-deploy.zip"
echo "   e) Extrae el archivo"
echo ""

# 3. Crear archivo de configuración
cat > bookgeek_setup.sh << 'EOF'
#!/bin/bash
# Script para ejecutar EN PYTHONANYWHERE

cd bookgeek
python3.10 -m venv venv
source venv/bin/activate
pip install django pandas numpy scikit-learn

python manage.py migrate
python create_demo_users.py

python manage.py shell << 'PYTHON'
from books.recommender import BookRecommender
recommender = BookRecommender()
recommender.calculate_similarities()
print("✅ Similaridades calculadas")
exit()
PYTHON

echo "✅ Setup completo!"
EOF

echo "✅ Script de setup creado: bookgeek_setup.sh"
echo ""

echo "📋 3. DESPUÉS DE SUBIR EL ZIP:"
echo "   En PythonAnywhere Console, ejecuta:"
echo "   bash bookgeek_setup.sh"
echo ""

echo "📋 4. CONFIGURAR WEB APP:"
echo "   a) Web → Add new web app → Manual config → Python 3.10"
echo "   b) WSGI file → Pegar configuración (ver guía)"
echo "   c) Virtualenv: /home/TU-USUARIO/bookgeek/venv"
echo "   d) Reload"
echo ""

echo "🎉 TU URL SERÁ:"
echo "   https://tu-usuario.pythonanywhere.com"
echo ""
echo "Guía completa: GUIA_DEPLOY.md"
```

Ejecutar:
```bash
chmod +x deploy_pythonanywhere.sh
./deploy_pythonanywhere.sh
```

---

## CHECKLIST ANTES DE ENTREGAR AL DOCENTE

- [ ] Sistema desplegado y accesible
- [ ] URL funciona desde otro dispositivo
- [ ] Los 3 usuarios cargan correctamente
- [ ] Recomendaciones se generan sin errores
- [ ] Libros populares se muestran
- [ ] Detalle de libro funciona
- [ ] Sistema de calificación funciona
- [ ] Diseño se ve bien en móvil

---

## URL PARA EL INFORME

Una vez desplegado, actualiza el informe:

```markdown
**Enlaces del Proyecto:**
- 🔗 Código Fuente: https://github.com/tu-usuario/bookgeek
- 🌐 Sistema en Vivo: https://tu-usuario.pythonanywhere.com
- 📚 Documentación: Ver INFORME_ACADEMICO.md
```

---

## SOPORTE

**Problemas comunes:**

1. **Error 502 Bad Gateway**
   - Revisar logs en PythonAnywhere → Web → Log files
   - Verificar que el path en WSGI sea correcto

2. **Static files no cargan**
   - Ejecutar `python manage.py collectstatic`
   - Verificar configuración en Web → Static files

3. **Base de datos vacía**
   - Ejecutar `python create_demo_users.py`
   - Calcular similaridades

**¿Necesitas ayuda?**
- PythonAnywhere forums: https://www.pythonanywhere.com/forums/
- Discord de ayuda con Django deployment

---

**¡ÉXITO! 🚀**
