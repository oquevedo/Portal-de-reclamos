# Portal-de-reclamos

Portal anónimo para denunciar el mal uso de datos personales por parte de empresas. Permite a las personas reclamar de forma segura y sencilla, visibilizando prácticas abusivas y fomentando mayor responsabilidad en la protección de datos.

## Arquitectura

El proyecto sigue el patrón Modelo-Vista-Controlador (MVC):

- **Modelo**: definido con SQLAlchemy en `app/models.py`, describe personas, instituciones, reclamos y seguimientos.
- **Controlador**: `app/controllers.py` contiene la lógica de negocio para crear entidades, registrar reclamos y actualizar su estado.
- **Vista**: `app/views.py` y las plantillas HTML en `app/templates/` exponen una interfaz sencilla con formularios para ingresar reclamos y visualizar su detalle.

## Requisitos

- Python 3.10+
- Dependencias listadas en `requirements.txt`

Instálalas con:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Nota sobre la instalación en este entorno

El contenedor provisto para estas tareas no tiene acceso saliente a internet, por lo que
los comandos `pip install Flask` o `pip install -r requirements.txt` fallan con errores de
proxy (`Tunnel connection failed: 403 Forbidden`). Para probar la aplicación dentro de este
entorno es necesario contar con una copia local de los paquetes o instalar Flask y sus
dependencias manualmente desde archivos previamente descargados.

Como alternativa temporal se puede montar un directorio con las ruedas (`.whl`) requeridas
y ejecutar:

```bash
pip install --no-index --find-links /ruta/a/wheels Flask==3.0.3 Flask-SQLAlchemy==3.1.1 SQLAlchemy==2.0.29
```

Esto permitirá instalar Flask sin necesidad de conectarse a internet siempre que las
dependencias estén disponibles en el directorio especificado.

## Ejecución

Inicia la aplicación Flask con:

```bash
flask --app run run
```

El servidor se levantará en `http://127.0.0.1:5000/`. La base de datos SQLite se crea automáticamente en el archivo `portal.db` la primera vez que se ejecuta la aplicación.

## Próximos pasos sugeridos

- Agregar autenticación y autorización para moderadores.
- Registrar respuestas oficiales de las instituciones.
- Implementar exportación de estadísticas en formatos abiertos.
- Integrar notificaciones por correo electrónico para las actualizaciones de estado.
