#Image Base
FROM ubuntu:24.04

# work directory
WORKDIR /usr/src/app

# Actualizar lsita paquetes
RUN apt-get update && apt-get install -y curl

#Copiar script dentro de la imagen
COPY script.sh .

#Dar permisos de ejecucion al script
RUN chmod +x script.sh

#Comando ejecutar docker
CMD ["./script.sh"]