import chromadb
from chromadb.utils import embedding_functions

# -----------------------------
# CONFIG
# -----------------------------
client = chromadb.PersistentClient(path="./chroma_db")

embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="cursos_epis",
    embedding_function=embedding_fn
)

# -----------------------------
# INSERTAR DATOS (solo si está vacío)
# -----------------------------
if collection.count() == 0:
    print("Insertando cursos por primera vez...")

    cursos = [
        ("Algoritmos", "Resolución de problemas", 4, 2, "basica", "Ninguno"),
        ("Estructuras de Datos", "Listas, pilas y colas", 4, 3, "basica", "Algoritmos"),
        ("Base de Datos", "Gestión de datos", 4, 4, "especialidad", "Estructuras de Datos"),
        ("Inteligencia Artificial", "IA y ML", 4, 6, "especialidad", "Matemática"),
        ("Redes", "Protocolos y redes", 4, 5, "especialidad", "SO"),
        ("Ciberseguridad", "Seguridad informática", 4, 7, "especialidad", "Redes"),
        ("Desarrollo Web", "Apps web", 4, 4, "especialidad", "Programación"),
        ("Ingeniería de Software", "Metodologías", 4, 5, "especialidad", "Programación"),
        ("Big Data", "Datos masivos", 4, 8, "electivo", "BD"),
        ("Cloud Computing", "Nube", 4, 8, "electivo", "Redes"),
        ("Minería de Datos", "Análisis de datos", 4, 7, "especialidad", "BD"),
        ("UX/UI", "Diseño interfaz", 3, 6, "electivo", "Ninguno"),
        ("Sistemas Operativos", "Recursos", 4, 4, "basica", "Programación"),
        ("Programación Avanzada", "Paradigmas", 4, 3, "basica", "Programación"),
        ("Matemática Discreta", "Base matemática", 4, 1, "basica", "Ninguno"),
        ("Arquitectura de Software", "Diseño sistemas", 4, 7, "especialidad", "Ing Software"),
        ("DevOps", "CI/CD", 3, 8, "electivo", "Cloud"),
        ("Machine Learning", "Modelos", 4, 7, "especialidad", "IA"),
        ("Seguridad Web", "Apps seguras", 3, 6, "especialidad", "Web"),
        ("Aplicaciones Móviles", "Apps móviles", 4, 6, "electivo", "Programación"),
    ]

    docs, metas, ids = [], [], []

    for i, c in enumerate(cursos):
        nombre, desc, cred, sem, area, pre = c

        docs.append(f"{nombre}. {desc}. Curso práctico y teórico.")
        metas.append({
            "nombre": nombre,
            "creditos": cred,
            "semestre": sem,   # 🔥 ahora es número
            "area": area,
            "prerequisitos": pre
        })
        ids.append(f"curso_{i+1:03d}")

    collection.add(documents=docs, metadatas=metas, ids=ids)

    print("Cursos insertados.\n")
else:
    print("Base de datos ya existente.\n")

# -----------------------------
# FUNCIONES
# -----------------------------

def recomendar_cursos(intereses, semestre_actual, top_k=5):
    res = collection.query(
        query_texts=[intereses],
        n_results=top_k,
        where={"semestre": {"$gte": semestre_actual}},
        include=["metadatas", "distances"]
    )

    print("\n📚 Recomendaciones:")
    if not res["metadatas"][0]:
        print("No se encontraron cursos.")
        return

    for meta, dist in zip(res["metadatas"][0], res["distances"][0]):
        print(meta["nombre"], "| Sim:", round(1 - dist, 3))


def cursos_similares(nombre, n=3):
    if not nombre.strip():
        print("Ingresa un nombre válido.")
        return

    res = collection.query(
        query_texts=[nombre],
        n_results=n,
        include=["metadatas"]
    )

    print("\n🔁 Cursos similares:")
    for meta in res["metadatas"][0]:
        print(meta["nombre"])


def buscar_por_perfil(habilidades, area="especialidad"):
    texto = " ".join(habilidades)

    res = collection.query(
        query_texts=[texto],
        n_results=5,
        where={"area": area},
        include=["metadatas"]
    )

    print("\n🎯 Cursos por perfil:")
    for meta in res["metadatas"][0]:
        print(meta["nombre"])

# -----------------------------
# MENÚ
# -----------------------------

def menu():
    while True:
        print("\n1. Recomendar cursos")
        print("2. Cursos similares")
        print("3. Buscar por perfil")
        print("4. Salir")

        op = input("Opción: ")

        if op == "1":
            intereses = input("Intereses: ")
            semestre = int(input("Semestre actual (1-10): "))  # 🔥 ahora número
            recomendar_cursos(intereses, semestre)

        elif op == "2":
            curso = input("Nombre del curso: ")
            cursos_similares(curso)

        elif op == "3":
            habilidades = input("Habilidades: ").split(",")
            buscar_por_perfil(habilidades)

        elif op == "4":
            break

menu()