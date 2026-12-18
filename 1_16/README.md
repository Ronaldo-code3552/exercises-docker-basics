# Flask app - Railway deployment

## Enfoque de despliegue

Esta app no usa el deploy nativo de Railway vía GitHub (ya que el servicio fue creado
a partir de una imagen Docker). En su lugar, el pipeline funciona así:

1. GitHub Actions construye y sube la imagen a Docker Hub en cada push a `main`
   que modifique la carpeta `1_16/`.
2. Railway está configurado con "auto-updates" activado sobre esa imagen de Docker Hub,
   por lo que redespliega automáticamente apenas detecta una nueva versión.

## Aplicación desplegada

https://hello-ronaldo16-production.up.railway.app