FROM ubuntu:24.04

WORKDIR /usr/src/app

# Instalamos curl (necesario para el script de NodeSource) y luego Node.js 16.x
RUN apt-get update && apt-get install -y curl
RUN curl -fsSL https://deb.nodesource.com/setup_16.x | bash -
RUN apt-get install -y nodejs

# Copiamos el proyecto (no debemos alterar el código, solo copiarlo)
COPY . .

# Instalamos dependencias y construimos el proyecto, tal como indica el README
RUN npm install
RUN npm run build

# Instalamos "serve" globalmente para servir el build estático
RUN npm install -g serve

EXPOSE 5001

# Comando para servir la app en el puerto 5001
CMD ["serve", "-s", "-l", "5001", "build"]