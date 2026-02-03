#!/bin/bash
# Script para subir BookGeek a GitHub
# Ejecutar línea por línea copiando y pegando en la terminal

# PASO 1: Verificar que estás en la carpeta correcta
pwd
# Debería mostrar: /home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema de recomendacion/bookgeek

# PASO 2: Configurar Git (SOLO LA PRIMERA VEZ)
git config --global user.name "Henry Cedeño"
git config --global user.email "tu_email@example.com"  # CAMBIA ESTO por tu email real

# PASO 3: Inicializar repositorio Git
git init

# PASO 4: Agregar todos los archivos
git add .

# PASO 5: Ver qué archivos se agregarán (opcional)
git status
# NO debe aparecer: venv/, db.sqlite3, __pycache__/
# SÍ debe aparecer: manage.py, books/, templates/, INFORME_ACADEMICO.md, etc.

# PASO 6: Hacer el primer commit
git commit -m "Initial commit: Sistema de Recomendaciones BookGeek completo con 3 algoritmos ML, documentación académica y 3 usuarios demo"

# PASO 7: Renombrar rama a 'main'
git branch -M main

# =====================================================
# AHORA VE A GITHUB Y CREA EL REPOSITORIO:
# =====================================================
# 1. Abre: https://github.com/new
# 2. Repository name: bookgeek-recommendation-system
# 3. Description: Sistema de Recomendaciones de Libros con Django y Machine Learning - Proyecto Académico
# 4. Visibilidad: PUBLIC (importante para que el profesor pueda verlo)
# 5. NO marques ninguna casilla (README, gitignore, license)
# 6. Click "Create repository"
# 7. COPIA la URL que te muestra (será algo como: https://github.com/TU-USUARIO/bookgeek-recommendation-system.git)
# =====================================================

# PASO 8: Conectar con GitHub (REEMPLAZA TU-USUARIO con tu usuario real)
git remote add origin https://github.com/TU-USUARIO/bookgeek-recommendation-system.git

# PASO 9: Verificar la conexión
git remote -v
# Debería mostrar la URL de tu repositorio

# PASO 10: Subir el código a GitHub (PUSH)
git push -u origin main

# GitHub te pedirá:
# Username: tu_usuario_de_github
# Password: USAR PERSONAL ACCESS TOKEN (NO tu contraseña normal)
#
# Para crear el token:
# 1. Ve a: https://github.com/settings/tokens
# 2. "Generate new token" -> "Generate new token (classic)"
# 3. Note: "BookGeek Upload"
# 4. Expiration: 90 days
# 5. Scopes: marca solo "repo"
# 6. "Generate token"
# 7. COPIA EL TOKEN (solo lo verás una vez)
# 8. Pégalo cuando Git pida la contraseña

# =====================================================
# ¡LISTO! Tu código está en GitHub
# =====================================================

# PASO 11: Verificar en el navegador
# Abre: https://github.com/TU-USUARIO/bookgeek-recommendation-system
# Deberías ver todos tus archivos

# =====================================================
# COMPARTIR CON EL PROFESOR
# =====================================================
# Envía este mensaje:

echo "
==========================================
MENSAJE PARA EL PROFESOR:
==========================================

Estimado Profesor,

Le comparto mi proyecto BookGeek - Sistema de Recomendaciones:

🔗 GitHub: https://github.com/TU-USUARIO/bookgeek-recommendation-system

📚 DOCUMENTACIÓN:
- README.md: Instrucciones completas de instalación
- INFORME_ACADEMICO.md: Las 11 fases del proyecto
- MANUAL_BOOKGEEK.md: Manual técnico detallado

🚀 INSTALACIÓN RÁPIDA:

git clone https://github.com/TU-USUARIO/bookgeek-recommendation-system.git
cd bookgeek-recommendation-system
python3 -m venv venv
source venv/bin/activate
pip install django pandas numpy scikit-learn
python manage.py migrate
python populate_books.py
python create_demo_users.py
python manage.py shell
>>> from books.recommender import BookRecommender
>>> recommender = BookRecommender()
>>> recommender.calculate_similarities()
>>> exit()
python manage.py runserver

Abrir: http://localhost:8000

👥 USUARIOS: Ana (1), Carlos (2), María (3)
   Seleccionar en dropdown y hacer click en 'Mis Recomendaciones'

Saludos,
Henry Cedeño
==========================================
"
