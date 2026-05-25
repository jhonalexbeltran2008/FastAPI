--Datos

Nombre: Jhon Alex Beltran Herrera
Ficha : 3407180
Análisis y Desarrollo de Software (ADSO)

FastApi
Jhonny Guerrero
25 de Mayo de 2026

--paso a paso, Comandos y descripción

PASOS 1-5(CONSOLA)

Paso 1.
python --version /Saber si se tiene instalado python o que version de python se tiene.
pip --version /Saber si se tiene pip instalado o que version se tiene.

Paso 2.
python -m venv pro /Crear el entorno virtual.

Paso 3.
.\pro\Scripts\activate /Activar el entorno virtual creado anteriormente.

Paso 4.
pip install "fastapi[standard]" /Instalar el framework.

Paso 5.
pip list /Muestra todos los paquetes Python instalados en el entorno.

Paso 6.
Importar la clase y Crear los endpoints.

Paso 7. (CONSOLA)
fastapi dev main.py /Iniciar el servidor local.

Paso 8. (CONSOLA) - OPCIONAL DEPENDIENDO DE LA SITUACIÓN
Ctrl + C /Apagar el servidor.

--Comandos y paso a paso para crear un repo en GITHUB

Paso 1.
Git init -b main / Inicia un repositorio con la rama main

Paso 2.
Git config --global --replace-all user.name jhonalexbeltran2008 / Define tu nombre de usuario globalmente   
Git config --global --replace-all user.email jhonalexbeltran2008@gmail.com / Define tu correo globalmente   

Paso 3.
Git add . /prepara todos los archivos para el próximo commit

Paso 4.
Git commit -m "iniciando repo" / Guarda los cambios con un mensaje descriptivo

Paso 5.
Git remote add origin https://github.com/jhonalexbeltran2008/FastAPI.git /Conecta tu repo local con GitHub

Paso 6.
Git push -u origin main / Sube el código a GitHub en la rama main