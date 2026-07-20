# A-Small-Route: Motor de Enrutamiento Geográfico Optimizado 

Este proyecto implementa un motor de enrutamiento web dinámico a escala de distrito enfocado en resolver problemas de optimización de transporte y logística urbana. El sistema utiliza redes viales reales extraídas de **OpenStreetMap** para calcular caminos mínimos basados en topologías y restricciones físicas verdaderas, superando la limitación teórica de los cálculos abstractos sobre distancias euclidianas.

Como caso de estudio crítico, el motor está configurado y contextualizado en el distrito de **La Victoria (Lima, Perú)**, una zona caracterizada por su altísima densidad comercial (e.g., emporio de Gamarra, Mercado de Frutas) e intersecciones saturadas, representando un escenario real de alta complejidad para la ingeniería de software y la optimización algorítmica.

---

## 🏗️ Arquitectura del Sistema y Decisiones de Diseño

El proyecto implementa una arquitectura desacoplada moderna, dividiendo el dominio de negocio (Backend) de la capa de visualización e interacción (Frontend).Posiblemente el proyecto se pueda escalar con nuevas funciones.

```
fast-route-api/
├── backend/            # Lógica matemática, API asíncrona y procesamiento de grafos
│   ├── main.py
│   └── router.py
└── frontend/           # Interfaz gráfica de usuario y renderizado de mapas
    ├── index.html
    ├── css/
    │   └── style.css
    └── js/
        └── app.jS
```



## Configuracion del entorno del proyecto
Requisitos Previos
Python 3.10 o superior instalado.

1. Clonar el repositorio y configurar el entorno
git clone [https://github.com/TheEngineEdu/a-small-route.git](https://github.com/TheEngineEdu/a-small-route.git)
cd a-small-route
2. Configurar el Entorno Virtual (Virtualenv)
Crear y activar el entorno aislado para asegurar la portabilidad de las dependencias:


- En Windows
python -m venv .venv
.venv\Scripts\activate
<br>
- En Mac/Linux
python3 -m venv .venv
source .venv/bin/activate
<br>

3. Instalar Dependencias
Instalar los paquetes requeridos a través del gestor formal:
*pip install -r requirements.txt*
<br>

4. Ejecutar el Backend (Servidor ASGI)
Iniciar el servidor de desarrollo local usando Uvicorn:
*uvicorn backend.main:app --reload*
<br>
5. Lanzar el Frontend
Al ser una arquitectura estática ligera, simplemente abre el archivo *frontend/index.html* en tu navegador de preferencia