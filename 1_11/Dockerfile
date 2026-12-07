# Java 8 vía Amazon Corretto, como sugiere la pista del ejercicio
FROM amazoncorretto:8

WORKDIR /usr/src/app

# Copiamos todo el proyecto (es pequeño, no necesitamos separar dependencias aquí)
COPY . .

# El wrapper de Maven a veces pierde el permiso de ejecución al clonar/copiar
RUN chmod +x mvnw

# Construimos el proyecto, tal como indica el README
RUN ./mvnw package

EXPOSE 8080

# Ejecutamos el jar generado, tal como indica el README
CMD ["java", "-jar", "./target/docker-example-1.1.3.jar"]