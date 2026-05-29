#Paso 1 buscar una imagen base de python
FROM python:3.12-alpine

#Paso 2 crear un directorio de trabajo
WORKDIR /app

#Paso 3 copiar los archivos necesarios para la aplicación
COPY requirements.txt /app

#Paso 4 instalar las dependencias
RUN pip install --no-cache-dir -r requirements.txt

#Paso 5 copiar el código de la aplicación
COPY app.py /app

#Paso 6 exponer el puerto en el que la aplicación va a correr
EXPOSE 5000

#Paso 7 definir el comando para correr la aplicación
CMD ["python", "app.py"]


