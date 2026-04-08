# tabd_01_ej4
Sistema de Recomendación de Cursos - EPIS

Descripción:
Sistema que recomienda cursos universitarios usando búsqueda semántica con ChromaDB.

Requisitos:
- Python 3.10+
- chromadb
- sentence-transformers

Instalación:
pip install chromadb sentence-transformers

Ejecución:
python main.py

Funciones:
1. Recomendar cursos según intereses
2. Buscar cursos similares
3. Buscar cursos por perfil de habilidades

Persistencia:
Los datos se guardan en la carpeta chroma_db, por lo que no se vuelven a insertar.

Limitaciones:
- Resultados dependen de la calidad del texto
- No hay validación estricta de semestre
- Dataset pequeño

Mejoras:
- Agregar más cursos
- Mejorar filtros
- Interfaz gráfica