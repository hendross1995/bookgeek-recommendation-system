# 🚀 GUÍA: Subir BookGeek a GitHub

Esta guía te mostrará paso a paso cómo subir tu proyecto a GitHub para que tu profesor pueda descargarlo y evaluarlo.

---

## 📋 PARTE 1: Preparación Previa (Ya Completado ✅)

Ya tienes:
- ✅ Código completamente funcional
- ✅ Archivo `.gitignore` creado (para excluir archivos innecesarios)
- ✅ Documentación completa (INFORME_ACADEMICO.md, etc.)

---

## 🔧 PARTE 2: Configurar Git en tu Computadora

### Paso 1: Verificar si tienes Git instalado

```bash
git --version
```

**Si ves algo como:** `git version 2.x.x` → ✅ Continúa al Paso 2

**Si ves un error:**
```bash
# Instalar Git en Linux Ubuntu/Debian
sudo apt update
sudo apt install git

# Verificar nuevamente
git --version
```

### Paso 2: Configurar tu identidad (SOLO LA PRIMERA VEZ)

```bash
# Reemplaza con tu nombre real
git config --global user.name "Henry Cedeño"

# Reemplaza con tu email (usa el mismo que usarás en GitHub)
git config --global user.email "henry.cedeno@ministeriodegobierno.gob.ec"

# Verificar configuración
git config --list
```

---

## 📦 PARTE 3: Inicializar Git en tu Proyecto

### Paso 1: Navegar a la carpeta del proyecto

```bash
cd "/home/henry.cedeno@ministeriodegobierno.gob.ec/Escritorio/sistema de recomendacion/bookgeek"
```

### Paso 2: Inicializar repositorio Git

```bash
git init
```

**Verás:** `Initialized empty Git repository in ...`

### Paso 3: Agregar todos los archivos al staging

```bash
git add .
```

Este comando agrega:
- Todos los archivos .py
- Templates HTML
- Documentación (INFORME_ACADEMICO.md, etc.)
- manage.py, requirements, etc.

**NO agrega** (gracias a .gitignore):
- venv/ (carpeta enorme del entorno virtual)
- db.sqlite3 (base de datos local)
- __pycache__/ (archivos compilados)

### Paso 4: Verificar qué se agregará

```bash
git status
```

**Verás una lista verde** de todos los archivos que se subirán.

**❌ SI VES `venv/` o `db.sqlite3` en la lista:**
```bash
# Asegurarte que .gitignore existe
cat .gitignore

# Si no existe o está mal, debes corregirlo primero
```

### Paso 5: Hacer el primer commit

```bash
git commit -m "Initial commit: Sistema de Recomendaciones BookGeek completo"
```

**Verás algo como:**
```
[main (root-commit) abc1234] Initial commit...
 X files changed, Y insertions(+)
```

---

## 🌐 PARTE 4: Crear Repositorio en GitHub

### Opción A: Crear desde el Navegador (RECOMENDADO)

1. **Ir a GitHub:** https://github.com
2. **Iniciar sesión** (o crear cuenta si no tienes)
3. **Click en el botón verde "New"** (esquina superior derecha, o en "Repositories" → "New")
4. **Configurar el repositorio:**
   - **Repository name:** `bookgeek-recommendation-system`
   - **Description:** `Sistema de Recomendaciones de Libros con Django y Machine Learning - Proyecto Académico`
   - **Visibilidad:** 
     - ✅ **Public** (para que tu profesor pueda acceder sin cuenta)
     - ⚠️ NO uses Private (tu profesor no podría verlo sin invitación)
   - **❌ NO marques:**
     - "Add a README file"
     - "Add .gitignore"
     - "Choose a license"
     - (Ya tienes estos archivos localmente)
5. **Click en "Create repository"**

### Paso 6: Copiar la URL del repositorio

**GitHub te mostrará una pantalla con comandos.** Copia la URL que aparece, será algo como:

```
https://github.com/TU-USUARIO/bookgeek-recommendation-system.git
```

---

## 📤 PARTE 5: Subir tu Código a GitHub

### Paso 1: Conectar tu repositorio local con GitHub

```bash
# Reemplaza TU-USUARIO con tu nombre de usuario de GitHub
git remote add origin https://github.com/TU-USUARIO/bookgeek-recommendation-system.git
```

### Paso 2: Verificar la conexión

```bash
git remote -v
```

**Deberías ver:**
```
origin  https://github.com/TU-USUARIO/bookgeek-recommendation-system.git (fetch)
origin  https://github.com/TU-USUARIO/bookgeek-recommendation-system.git (push)
```

### Paso 3: Renombrar la rama a 'main'

```bash
git branch -M main
```

### Paso 4: Subir el código (PUSH)

```bash
git push -u origin main
```

**GitHub te pedirá autenticación:**

#### Si te pide usuario/contraseña:
- **Usuario:** Tu nombre de usuario de GitHub
- **Contraseña:** ⚠️ **NO uses tu contraseña normal**
  - Necesitas un **Personal Access Token (PAT)**

#### Crear Personal Access Token:
1. Ve a: https://github.com/settings/tokens
2. Click en "Generate new token" → "Generate new token (classic)"
3. **Note:** "BookGeek Project Upload"
4. **Expiration:** 90 days (o más)
5. **Scopes:** Marca solo **`repo`** (acceso completo a repositorios)
6. Click "Generate token"
7. **⚠️ COPIA EL TOKEN** (solo lo verás una vez)
8. Usa este token como contraseña cuando Git te lo pida

### Paso 5: Esperar la subida

**Verás algo como:**
```
Enumerating objects: 45, done.
Counting objects: 100% (45/45), done.
Delta compression...
Writing objects: 100% (45/45), 125 KiB | 1.5 MiB/s, done.
To https://github.com/TU-USUARIO/bookgeek-recommendation-system.git
 * [new branch]      main -> main
```

✅ **¡LISTO!** Tu código está en GitHub.

---

## 🎓 PARTE 6: Compartir con tu Profesor

### Paso 1: Obtener la URL del repositorio

Tu URL será:
```
https://github.com/TU-USUARIO/bookgeek-recommendation-system
```

### Paso 2: Verificar que todo se subió correctamente

1. Abre la URL en tu navegador
2. Deberías ver:
   - ✅ Lista de archivos (manage.py, books/, templates/, etc.)
   - ✅ README.md mostrándose en la página principal
   - ✅ Documentación (INFORME_ACADEMICO.md, etc.)
   - ❌ NO debe aparecer: venv/, db.sqlite3, __pycache__/

### Paso 3: Crear un mensaje para tu profesor

Copia y personaliza esto:

```
Estimado Profesor,

Le comparto el enlace de mi proyecto "BookGeek - Sistema de Recomendaciones":

🔗 Repositorio GitHub: https://github.com/TU-USUARIO/bookgeek-recommendation-system

📚 DOCUMENTACIÓN COMPLETA:
- INFORME_ACADEMICO.md: Documento con las 11 fases requeridas
- README.md: Instrucciones de instalación y uso
- MANUAL_BOOKGEEK.md: Manual técnico detallado

🚀 INSTRUCCIONES DE INSTALACIÓN (para el profesor):

1. Clonar el repositorio:
   git clone https://github.com/TU-USUARIO/bookgeek-recommendation-system.git
   cd bookgeek-recommendation-system

2. Crear entorno virtual e instalar dependencias:
   python3 -m venv venv
   source venv/bin/activate  # En Linux/Mac
   pip install django pandas numpy scikit-learn

3. Preparar base de datos:
   python manage.py migrate
   python populate_books.py
   python create_demo_users.py

4. Calcular similaridades:
   python manage.py shell
   >>> from books.recommender import BookRecommender
   >>> recommender = BookRecommender()
   >>> recommender.calculate_similarities()
   >>> exit()

5. Ejecutar servidor:
   python manage.py runserver

6. Abrir en navegador:
   http://localhost:8000

👥 USUARIOS DE PRUEBA:
- Usuario 1: Ana (Fan de Fantasía)
- Usuario 2: Carlos (Fan de Ciencia Ficción)
- Usuario 3: María (Fan de Romance)

Selecciona un usuario en el dropdown superior y haz click en "Mis Recomendaciones" 
para ver recomendaciones personalizadas diferentes para cada perfil.

🎯 CARACTERÍSTICAS:
- 3 algoritmos de ML (Popularity, Collaborative, Content-Based)
- 30 libros pre-cargados
- 3 perfiles de usuario diferenciados
- Interfaz responsive moderna
- API REST completa

Cualquier duda, estoy disponible.

Saludos,
Henry Cedeño
```

---

## 🔄 PARTE 7: Si Necesitas Hacer Cambios Después

### Hacer cambios y subirlos nuevamente:

```bash
# 1. Ver qué archivos cambiaron
git status

# 2. Agregar los cambios
git add .

# 3. Hacer commit
git commit -m "Descripción del cambio (ej: Corrección de bug en recommender)"

# 4. Subir a GitHub
git push
```

---

## 🐛 Solución de Problemas Comunes

### Error: "Permission denied (publickey)"

**Solución:** Usa HTTPS en lugar de SSH:
```bash
git remote set-url origin https://github.com/TU-USUARIO/bookgeek-recommendation-system.git
```

### Error: "Updates were rejected"

**Solución:** Hacer pull primero:
```bash
git pull origin main --allow-unrelated-histories
git push
```

### Error: "Authentication failed"

**Solución:** Usar Personal Access Token:
1. Genera token en: https://github.com/settings/tokens
2. Úsalo como contraseña cuando Git lo pida

### Se subió venv/ o db.sqlite3 por error

**Solución:**
```bash
# Eliminar del repositorio (sin borrar localmente)
git rm -r --cached venv/
git rm --cached db.sqlite3

# Hacer commit y push
git commit -m "Remove venv and database from repository"
git push
```

### Quiero cambiar el nombre del repositorio

1. Ve a: https://github.com/TU-USUARIO/bookgeek-recommendation-system/settings
2. En "Repository name" cambia el nombre
3. Click "Rename"
4. Actualiza la URL local:
```bash
git remote set-url origin https://github.com/TU-USUARIO/NUEVO-NOMBRE.git
```

---

## 📊 Checklist Final

Antes de enviar al profesor, verifica:

- [ ] ✅ Repositorio es **público**
- [ ] ✅ README.md se ve correctamente en GitHub
- [ ] ✅ INFORME_ACADEMICO.md está visible
- [ ] ✅ No aparece carpeta venv/ en GitHub
- [ ] ✅ No aparece db.sqlite3 en GitHub
- [ ] ✅ Todos los archivos .py están subidos
- [ ] ✅ Templates HTML están subidos
- [ ] ✅ Documentación completa está presente
- [ ] ✅ URL del repositorio es accesible sin login

---

## 🎉 ¡Todo Listo!

Tu profesor ahora puede:
1. ✅ Visitar la URL de GitHub
2. ✅ Leer la documentación completa
3. ✅ Clonar el repositorio
4. ✅ Seguir las instrucciones del README
5. ✅ Ejecutar y probar tu sistema

**¡Mucha suerte con tu evaluación! 🚀📚**
