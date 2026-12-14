# Configuración de Logging

El logging de GeoNode se controla con la variable de entorno `LOG_VERBOSITY` (definida en `geonode/settings.py`).

## Niveles disponibles

| `LOG_VERBOSITY` | Default cuando | Descripción |
|---|---|---|
| `quiet` | `DEBUG=False` | Configuración original de producción. Solo `ERROR` en consola. |
| `verbose` | `DEBUG=True` | Desarrollo normal: `DEBUG` en geonode/importer/upload, `INFO` en consola. Sin ruido de SQL ni HTTP. |
| `debug` | — (opt-in) | Máximo detalle: todo a `DEBUG`, incluye queries SQL, peticiones HTTP (`urllib3`, `requests`), GDAL, boto3, etc. |

## Uso

```bash
# Docker Compose: añadir al .env o al docker-compose.yml
LOG_VERBOSITY=debug
```

## Personalización

La lógica está en `geonode/settings.py`. Cada nivel define tres variables que alimentan el diccionario `LOGGING`:

| Variable | Controla |
|---|---|
| `_console_level` | Nivel mínimo del handler de consola (`ERROR` / `INFO` / `DEBUG`) |
| `_console_fmt` | Formato de salida (`simple` / `dev`) |
| `_root_level` | Nivel del logger raíz (captura logs de librerías no listadas) |
| `_root_handlers` | Handlers del logger raíz |
| `_loggers` | Diccionario con todos los loggers y sus niveles |

### Añadir un logger nuevo

Dentro del bloque `if`/`elif`/`else` que corresponda, agrega una entrada en `_loggers`:

```python
# Ejemplo: añadir logs de un módulo propio a nivel DEBUG en modo verbose
"geonode.mi_modulo": {"level": "DEBUG", "handlers": ["console"], "propagate": False},
```

### Cambiar el nivel de un logger existente

Busca la entrada en `_loggers` dentro del nivel de verbosidad que quieras modificar y cambia su `"level"`:

```python
# Subir geoserver-restconfig de INFO a DEBUG en modo verbose
"geoserver-restconfig.catalog": {"level": "DEBUG", "handlers": ["console"]},
```

### Loggers clave por área funcional

| Área | Loggers a revisar |
|---|---|
| Subida de archivos | `importer`, `geonode.upload`, `geonode_lock_handler` |
| Publicación en GeoServer | `geonode.geoserver`, `geoserver-restconfig.catalog`, `owslib` |
| Modelos / capas | `geonode.layers`, `geonode.resource` |
| Tareas Celery | `celery`, `geonode.geoserver.tasks`, `geonode.layers.tasks` |
| HTTP / REST | `urllib3`, `requests` |
| SQL | `django.db.backends` |
| S3 / almacenamiento | `boto3`, `botocore` |
