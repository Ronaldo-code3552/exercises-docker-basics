FROM golang:1.16

WORKDIR /usr/src/app

# Copiamos el proyecto (no debemos alterar el código)
COPY . .

# Construimos el binario, tal como indica el README
RUN go build -o server

EXPOSE 8080

CMD ["./server"]