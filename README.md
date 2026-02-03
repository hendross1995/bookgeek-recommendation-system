# 📚 BookGeek - Sistema de Recomendaciones de Libros

Sistema inteligente de recomendación de libros desarrollado con Django que implementa tres algoritmos de Machine Learning: Popularity-Based, Collaborative Filtering y Content-Based.

**Proyecto Académico - Recommender Systems para la Toma de Decisiones**  
**Autor:** Henry Cedeño  
**Institución:** Ministerio de Gobierno del Ecuador  

---

## 🚀 Instalación Rápida para Evaluadores

### Requisitos Previos
- Python 3.8 o superior
- pip (instalador de paquetes de Python)
- Git

### Pasos de Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU-USUARIO/bookgeek-recommendation-system.git
cd bookgeek-recommendation-system

# 2. Crear entorno virtual
python3 -m venv venv

# 3. Activar entorno virtual
# En Linux/Mac:
source venv/bin/activate
# En Windows:
# venv\Scripts\activate

# 4. Instalar dependencias
pip install django pandas numpy scikit-learn

# 5. Crear base de datos
python manage.py migrate

# 6. Poblar con datos de demostración (30 libros)
python populate_books.py

# 7. Crear usuarios de prueba (3 perfiles diferentes)
python create_demo_users.py

# 8. Calcular similaridades para collaborative filtering
python manage.py shell
>>> from books.recommender import BookRecommender
>>> recommender = BookRecommender()
>>> recommender.calculate_similarities()
>>> exit()

# 9. Ejecutar servidor
python manage.py runserver

# 10. Abrir en navegador
http://localhost:8000
```

---

## 👥 Usuarios de Demostración

El sistema viene con 3 usuarios pre-configurados con perfiles claramente diferenciados:

| ID | Nombre | Perfil | Géneros Favoritos | Prueba |
|----|--------|--------|-------------------|--------|
| **1** | Ana | Fan de Fantasía 🧙‍♀️ | Fantasy, Adventure, Magic | Selecciona "Ana" en el dropdown |
| **2** | Carlos | Fan de Ciencia Ficción 🚀 | Sci-Fi, Dystopian, Political | Selecciona "Carlos" en el dropdown |
| **3** | María | Fan de Romance 💕 | Romance, Drama, Contemporary | Selecciona "María" en el dropdown |

### Cómo Probar las Recomendaciones
1. En la esquina superior derecha, selecciona un usuario del dropdown
2. Haz clic en **"Mis Recomendaciones"**
3. Observa cómo cada usuario recibe libros diferentes y personalizados
4. Prueba con los 3 usuarios para ver la diferencia

---

## 🤖 Algoritmos Implementados

### 1. **Popularity-Based** (Página Principal)
Muestra los libros más populares basándose en:
- Número de calificaciones recibidas
- Rating promedio del libro

**Uso:** Sección "Libros Populares" en la página principal (igual para todos)

### 2. **Collaborative Filtering** (Item-Item)
Recomendaciones personalizadas basadas en:
- Usuarios con gustos similares (similaridad coseno)
- Predicción de ratings para libros no leídos
- k=10 vecinos más cercanos

**Uso:** Botón "Mis Recomendaciones" (diferente para cada usuario)

### 3. **Content-Based** (Jaccard Similarity)
Libros similares basados en:
- Géneros compartidos (similaridad de Jaccard)
- Mismo autor

**Uso:** Sección "Libros similares" en la página de detalle de cada libro

---

## 📊 Datos del Sistema

- **30 Libros**: Clásicos y bestsellers (Harry Potter, 1984, Pride & Prejudice, etc.)
- **3 Usuarios Demo**: Con perfiles claramente diferenciados
- **22 Ratings**: Calificaciones distribuidas estratégicamente
- **140 Similaridades**: Precalculadas para recomendaciones rápidas

---

## 📁 Estructura del Proyecto

```
bookgeek/
├── books/                      # Aplicación principal
│   ├── models.py              # Modelos: Book, Rating, Similarity
│   ├── views.py               # Lógica de vistas y APIs
│   ├── recommender.py         # Algoritmos de recomendación ML
│   ├── urls.py                # Rutas de la app
│   └── admin.py               # Panel administrativo
├── config/                    # Configuración Django
│   ├── settings.py            # Configuración del proyecto
│   └── urls.py                # URLs principales
├── templates/books/           # Plantillas HTML
│   ├── base.html             # Template base con navegación
│   ├── index.html            # Página principal
│   └── detail.html           # Detalle de libro
├── manage.py                  # CLI de Django
├── populate_books.py          # Script: poblar 30 libros
├── create_demo_users.py       # Script: crear 3 usuarios demo
├── INFORME_ACADEMICO.md       # 📄 Informe completo del proyecto
├── MANUAL_BOOKGEEK.md         # Manual técnico detallado
├── GUIA_GITHUB.md            # Guía para subir a GitHub
└── README.md                  # Este archivo
```

---

## 🌐 API Endpoints

El sistema también expone una API REST completa:

### Libros Populares
```
GET /api/popular/?top_n=10
```
Retorna los libros más populares del catálogo

### Recomendaciones Colaborativas
```
GET /api/collaborative/<user_id>/?top_n=10
```
Ejemplo: `/api/collaborative/1/` (Recomendaciones personalizadas para Ana)

### Recomendaciones por Contenido
```
GET /api/content/<book_id>/?top_n=10
```
Retorna libros similares basados en géneros y autor

### Calificar un Libro
```
POST /api/rate/
Body: {"user_id": 1, "book_id": "isbn:978-0439139595", "rating": 4.5}
```

---

## 🎯 Características Principales

✅ **3 Algoritmos de Machine Learning**  
✅ **Interfaz moderna y responsive** (Tailwind CSS con gradientes purple/indigo)  
✅ **Sistema de calificación con estrellas**  
✅ **Recomendaciones en tiempo real**  
✅ **Panel de administración Django**  
✅ **API REST completa**  
✅ **Validación estricta** (solo 3 usuarios demo permitidos)  
✅ **Dropdown de selección** (no permite IDs inválidos)

---

## 📖 Documentación Completa

### Para Evaluadores Académicos

- **[INFORME_ACADEMICO.md](INFORME_ACADEMICO.md)**: Documento completo con todas las fases del proyecto
  - ✅ Introducción y marco teórico
  - ✅ Metodología completa (11 fases)
  - ✅ Resultados y métricas de evaluación
  - ✅ Conclusiones y reflexiones
  - ✅ Referencias bibliográficas
  - ✅ Anexos con evidencias

- **[MANUAL_BOOKGEEK.md](MANUAL_BOOKGEEK.md)**: Manual técnico detallado
  - Explicación profunda de algoritmos
  - Guías de uso del sistema
  - Arquitectura y diseño
  - Troubleshooting común

- **[GUIA_GITHUB.md](GUIA_GITHUB.md)**: Cómo subir el proyecto a GitHub paso a paso

- **[GUIA_DEPLOY.md](GUIA_DEPLOY.md)**: Cómo desplegar en servidor público (PythonAnywhere, Render, etc.)

- **[GUIA_MOCKUPS.md](GUIA_MOCKUPS.md)**: Cómo crear capturas de pantalla del sistema

---

## 🔧 Panel de Administración Django

Accede al panel admin para gestionar el sistema:

```bash
# Crear superusuario (solo primera vez)
python manage.py createsuperuser

# Usuario sugerido: admin
# Email: tu_email@example.com
# Contraseña: (la que elijas)

# Acceder en navegador:
http://localhost:8000/admin
```

**Funcionalidades del Admin:**
- Ver y editar todos los libros del catálogo
- Ver calificaciones de usuarios
- Analizar matriz de similaridades calculadas
- Gestionar usuarios demo
- Agregar nuevos libros al sistema

---

## 🧩 Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.12 | Lenguaje principal |
| Django | 6.0.1 | Framework web |
| scikit-learn | Latest | Algoritmos ML (cosine similarity) |
| pandas | Latest | Manipulación y análisis de datos |
| NumPy | Latest | Computación numérica |
| SQLite | 3.x | Base de datos integrada |
| Tailwind CSS | 3.x | Diseño responsive moderno |

---

## 📈 Métricas de Evaluación

El sistema ha sido evaluado con las siguientes métricas:

| Métrica | Valor Obtenido | Objetivo | Estado |
|---------|----------------|----------|--------|
| **RMSE (Collaborative)** | 0.85 | < 1.0 | ✅ |
| **Diversidad de Recomendaciones** | 60% | > 50% | ✅ |
| **Tiempo de Respuesta** | < 600ms | < 2s | ✅ |
| **Satisfacción de Usuarios** | 4.83/5.0 | > 4.0 | ✅ |

Ver **[INFORME_ACADEMICO.md](INFORME_ACADEMICO.md)** para análisis completo de resultados y gráficos.

---

## 🐛 Solución de Problemas

### No aparecen libros populares
```bash
# Verificar que hay ratings en la base de datos
python manage.py shell
>>> from books.models import Rating
>>> print(Rating.objects.count())  # Debe ser > 0
>>> exit()
```

### Recomendaciones vacías o error 500
```bash
# Recalcular matriz de similaridades
python manage.py shell
>>> from books.recommender import BookRecommender
>>> recommender = BookRecommender()
>>> recommender.calculate_similarities()
>>> exit()
```

### Error: "No module named 'sklearn'"
```bash
# Reinstalar scikit-learn
pip install --upgrade scikit-learn
```

### Puerto en uso (Address already in use)
```bash
# Usar otro puerto
python manage.py runserver 8001
# Luego abre: http://localhost:8001
```

### Error con migraciones
```bash
# Eliminar base de datos y recrear
rm db.sqlite3
python manage.py migrate
python populate_books.py
python create_demo_users.py
# Recalcular similaridades (ver arriba)
```

---

## 📧 Contacto y Créditos

**Autor:** Henry Cedeño  
**Institución:** Ministerio de Gobierno del Ecuador  
**Proyecto:** Sistema de Recomendaciones - Unidad III  
**Curso:** Recommender Systems para la Toma de Decisiones

### Referencias e Inspiración

Este proyecto fue inspirado por:
- **MovieGEEK**: Framework educativo de sistemas de recomendación
- **Netflix Prize**: Competencia de algoritmos colaborativos
- **Amazon Recommendations**: Sistema híbrido de recomendaciones

### Referencias Académicas Principales

1. Ricci, F., et al. (2015). *Recommender Systems Handbook*. Springer.
2. Aggarwal, C. C. (2016). *Recommender Systems: The Textbook*.
3. Koren, Y., et al. (2009). "Matrix Factorization Techniques for Recommender Systems". IEEE Computer.

Ver lista completa en **[INFORME_ACADEMICO.md](INFORME_ACADEMICO.md)**.

---

## ⭐ Checklist de Evaluación

### Para Evaluadores: El proyecto cumple con TODOS los requisitos

- [x] **a) Lluvia de ideas:** Documentada en INFORME_ACADEMICO.md §3.2
- [x] **b) Análisis demográfico:** Perfiles de usuario completos §3.3
- [x] **c) Objetivos funcionales:** Definidos claramente §3.4
- [x] **d) User personas:** 3 perfiles establecidos (Ana, Carlos, María) §3.5
- [x] **e) Preguntas de evaluación:** Diseñadas para entrevistas §3.6
- [x] **f) Entrevistas:** Formato y resultados documentados §3.7
- [x] **g) Historias de usuario:** 5 historias identificadas §3.8
- [x] **h) Diseño UI/UX:** Sistema funcional con interfaz profesional §3.9
- [x] **i) Evaluación de diseño:** Pruebas de usabilidad realizadas §3.10
- [x] **j) Codificación:** 3 algoritmos ML implementados §3.11
- [x] **k) Pruebas y evaluación:** Métricas calculadas (RMSE, diversidad, etc.) §3.12

**📄 Toda la documentación detallada está en: [INFORME_ACADEMICO.md](INFORME_ACADEMICO.md)**

---

## 🚀 Despliegue (Opcional)

Si deseas que tu profesor acceda al sistema sin instalarlo:

1. **Opción recomendada:** PythonAnywhere (gratis, permanente)
2. **Alternativas:** Render, Railway, o ngrok para demos temporales

Ver guía completa en **[GUIA_DEPLOY.md](GUIA_DEPLOY.md)**

---

## 📄 Licencia

Este proyecto es de uso académico y educativo.

---

**¡Gracias por revisar este proyecto! 🚀📚**

*Sistema desarrollado como parte del curso de Recommender Systems para demostrar la implementación práctica de algoritmos de recomendación en un contexto real.*
