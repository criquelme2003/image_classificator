# Image Classificator

Proyecto backend desarrollado con Django y Django REST Framework para recibir imágenes, clasificarlas con un modelo de visión y almacenarlas automáticamente en una carpeta según la categoría detectada.

Este proyecto me sirve como evidencia práctica de experiencia trabajando con:

- Django como framework principal
- Django REST Framework para exponer endpoints
- Modelado de datos y persistencia con ORM
- Carga de archivos con `ImageField`
- Integración de modelos de IA con Python
- Organización de lógica de negocio fuera de la capa HTTP

## Objetivo del proyecto

La aplicación expone un endpoint que recibe una imagen vía `multipart/form-data`, ejecuta una clasificación zero-shot usando un modelo de `transformers` y guarda el archivo en el sistema de archivos bajo una ruta dinámica basada en la categoría predicha.

En el estado actual del proyecto, las categorías evaluadas son:

- `matrimonio`
- `familia`
- `empresa`

## Stack tecnológico

- Python
- Django 6
- Django REST Framework
- Pillow
- PyTorch
- Hugging Face Transformers
- `deep-translator`
- `django-cors-headers`
- SQLite para desarrollo

## Arquitectura resumida

### Backend

El backend vive en [`backend/`](/home/carlos/proyectos/image_classificator/backend) y está dividido en:

- [`backend/api/models.py`](/home/carlos/proyectos/image_classificator/backend/api/models.py): modelo `Image` y definición de la ruta dinámica de almacenamiento.
- [`backend/api/serializers.py`](/home/carlos/proyectos/image_classificator/backend/api/serializers.py): serializer de escritura para recibir la imagen.
- [`backend/api/views.py`](/home/carlos/proyectos/image_classificator/backend/api/views.py): `ModelViewSet` con lógica de creación y clasificación.
- [`backend/api/model.py`](/home/carlos/proyectos/image_classificator/backend/api/model.py): carga del modelo y función de inferencia.
- [`backend/api/urls.py`](/home/carlos/proyectos/image_classificator/backend/api/urls.py): endpoint de la API.
- [`backend/backend/settings.py`](/home/carlos/proyectos/image_classificator/backend/backend/settings.py): configuración general del proyecto, CORS, SQLite y archivos media.

### Frontend de prueba

Existe una interfaz simple en [`frontend/index.html`](/home/carlos/proyectos/image_classificator/frontend/index.html) para subir imágenes manualmente y probar el endpoint desde el navegador.

## Flujo funcional

1. El cliente envía una imagen al endpoint `POST /api/images/`.
2. El serializer valida el archivo recibido.
3. La vista carga el modelo de clasificación.
4. La imagen se procesa con `Pillow`.
5. Las etiquetas candidatas se traducen a inglés.
6. El modelo calcula probabilidades por categoría.
7. Se obtiene la categoría con mayor score.
8. La imagen se guarda en `media/<categoria>/archivo.ext`.

## Modelo de datos

El modelo principal es `Image`:

- `topic`: categoría predicha para la imagen.
- `content`: archivo de imagen almacenado con ruta dinámica.

La lógica `upload_to` usa la categoría para decidir la carpeta de destino, lo que permite una organización automática del contenido subido.

## Endpoint disponible

### Crear imagen clasificada

`POST /api/images/`

Campo esperado:

- `content`: archivo de imagen

Ejemplo con `curl`:

```bash
curl -X POST http://localhost:8000/api/images/ \
  -F "content=@/ruta/a/tu/imagen.jpg"
```

Si la operación resulta exitosa, Django crea el registro y almacena el archivo en la carpeta correspondiente dentro de `media/`.

## Cómo ejecutar el proyecto

### 1. Crear entorno virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Instalar dependencias

Actualmente el repositorio no incluye un archivo `requirements.txt`, por lo que las dependencias deben instalarse manualmente:

```bash
pip install django djangorestframework django-cors-headers pillow torch transformers deep-translator
```

### 3. Aplicar migraciones

```bash
cd backend
python manage.py migrate
```

### 4. Levantar el servidor

```bash
python manage.py runserver
```

La API quedará disponible en:

```text
http://localhost:8000/api/images/
```

## Configuración relevante

Algunos puntos importantes de la configuración actual:

- Base de datos local con SQLite
- `CORS_ALLOW_ALL_ORIGINS = True` para facilitar pruebas durante desarrollo
- Archivos subidos servidos desde `MEDIA_URL` cuando `DEBUG=True`
- Persistencia local en [`backend/media/`](/home/carlos/proyectos/image_classificator/backend/media)

## Qué demuestra este proyecto en términos de experiencia con Django

Este proyecto refleja experiencia práctica en:

- Creación de proyectos y apps en Django
- Diseño de modelos con el ORM
- Uso de migraciones
- Exposición de endpoints con DRF
- Manejo de serializers y viewsets
- Gestión de archivos subidos por usuarios
- Separación entre capa web y lógica de negocio
- Configuración de rutas, settings y archivos media
- Integración de librerías externas de machine learning dentro de un flujo web

## Decisiones técnicas destacables

- La clasificación se ejecuta en la capa de aplicación al momento de crear el recurso, lo que mantiene coherencia entre el archivo almacenado y la categoría persistida.
- La lógica de inferencia se aisló en [`backend/api/model.py`](/home/carlos/proyectos/image_classificator/backend/api/model.py) para evitar acoplarla directamente a la vista.
- El almacenamiento depende del valor de `topic`, permitiendo una organización automática de archivos por dominio funcional.

## Estado actual y mejoras posibles

El proyecto está funcional como MVP, pero todavía tiene espacio para evolucionar. Algunas mejoras razonables serían:

- agregar `requirements.txt` o `pyproject.toml`
- cachear o inicializar el modelo una sola vez para evitar recargarlo en cada request
- usar `TextChoices` en el campo `topic`
- incorporar tests para modelo, serializer y endpoint
- agregar validaciones más estrictas sobre tipo y tamaño de archivo
- documentar la API con OpenAPI/Swagger
- desacoplar la clasificación a tareas asíncronas si el volumen de tráfico crece
- preparar settings separados para desarrollo y producción
- mover almacenamiento a S3 o MinIO en una siguiente etapa

## Notas importantes

- Aunque el README anterior mencionaba MinIO, la implementación actual del repositorio guarda archivos en almacenamiento local usando `MEDIA_ROOT`.
- El proyecto incluye un script experimental en [`test_model.py`](/home/carlos/proyectos/image_classificator/test_model.py) para probar la clasificación de forma aislada.
- El archivo [`backend/api/tests.py`](/home/carlos/proyectos/image_classificator/backend/api/tests.py) aún no contiene tests automatizados.

## Vista rápida de la estructura

```text
image_classificator/
├── backend/
│   ├── api/
│   │   ├── model.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── backend/
│   │   ├── settings.py
│   │   └── urls.py
│   ├── manage.py
│   └── media/
├── frontend/
│   └── index.html
└── test_model.py
```

## Próximo paso recomendado

Si quieres usar este proyecto para respaldar experiencia en Django en procesos laborales, el siguiente paso con más impacto sería agregar:

- un `requirements.txt`
- tests básicos con `pytest` o `unittest`
- una sección de despliegue
- ejemplos de respuesta del endpoint

Con esos ajustes, el proyecto queda mucho más sólido como pieza de portafolio técnico.
