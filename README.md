Asegúrate de tener Python y VS Code instalados.

Para conectar Python con MySQL, necesitaremos un conector.

Instala MySQL Server o Xammp

Crea el entorno virtual python. Este nos ayuda a estructurar nuestro proyecto:

python -m venv venv

Activa tu Entorno Virtual:

En Windows: .\venv\Scripts\activate

En macOS/Linux: source venv/bin/activate

Instala las Librerías Necesarias: pip install "fastapi[all]" uvicorn


//Para correr la app :

uvicorn main:app --reload

//Abre tu navegador web y ve a la dirección: http://127.0.0.1:8000   Deberías ver: {"mensaje":"¡Bienvenido a la API de tu Biblioteca!"}

FastApi genera Documentación Automática:

Ahora ve a http://127.0.0.1:8000/docs
verás una interfaz de usuario interactiva (Swagger UI) para tu API. Puedes ver tu endpoint y probar directamente desde ahí.
