# Vocabulario base del juego.
# Cuanto más grande y variado, mejor sensación de "ranking" (más granularidad).
# Puedes ampliar esta lista libremente con sustantivos, verbos y adjetivos comunes.

VOCABULARIO = [
    # animales
    "perro", "gato", "caballo", "vaca", "cerdo", "oveja", "cabra", "gallina", "pato",
    "pajaro", "leon", "tigre", "elefante", "jirafa", "mono", "oso", "lobo", "zorro",
    "conejo", "raton", "pez", "tiburon", "ballena", "delfin", "serpiente", "araña",
    "mosca", "abeja", "hormiga", "mariposa", "aguila", "buho", "tortuga", "rana",
    # comida
    "pan", "agua", "leche", "queso", "huevo", "carne", "pollo", "pescado", "arroz",
    "pasta", "sopa", "ensalada", "fruta", "manzana", "platano", "naranja", "limon",
    "fresa", "uva", "pera", "sandia", "tomate", "patata", "cebolla", "ajo", "aceite",
    "sal", "azucar", "cafe", "te", "vino", "cerveza", "chocolate", "helado", "tarta",
    "galleta", "miel", "mantequilla", "yogur",
    # casa y objetos
    "casa", "puerta", "ventana", "mesa", "silla", "cama", "sofa", "armario", "cocina",
    "baño", "espejo", "lampara", "reloj", "telefono", "ordenador", "television",
    "libro", "papel", "boligrafo", "lapiz", "cuchillo", "tenedor", "cuchara", "plato",
    "vaso", "taza", "llave", "coche", "bicicleta", "avion", "barco", "tren", "autobus",
    # naturaleza
    "sol", "luna", "estrella", "cielo", "nube", "lluvia", "nieve", "viento", "fuego",
    "tierra", "mar", "rio", "montaña", "bosque", "arbol", "flor", "hoja", "hierba",
    "piedra", "arena", "playa", "isla", "desierto", "volcan", "lago", "valle",
    # cuerpo y salud
    "cuerpo", "cabeza", "mano", "pie", "ojo", "oreja", "nariz", "boca", "diente",
    "corazon", "sangre", "hueso", "piel", "pelo", "brazo", "pierna", "dedo",
    "medico", "hospital", "medicina", "dolor", "salud", "enfermedad",
    # personas y sociedad
    "familia", "madre", "padre", "hijo", "hija", "hermano", "hermana", "amigo",
    "vecino", "profesor", "alumno", "niño", "niña", "hombre", "mujer", "rey", "reina",
    "policia", "soldado", "trabajador", "jefe", "presidente", "pueblo", "ciudad",
    "pais", "gobierno", "ley", "guerra", "paz",
    # emociones y abstractos
    "amor", "odio", "miedo", "alegria", "tristeza", "esperanza", "suerte", "sueño",
    "vida", "muerte", "tiempo", "verdad", "mentira", "libertad", "justicia", "belleza",
    "poder", "dinero", "trabajo", "arte", "musica", "cultura", "historia", "ciencia",
    "idea", "palabra", "idioma", "pregunta", "respuesta", "problema", "solucion",
    # acciones (verbos como sustantivo de uso frecuente en forma base se omiten;
    # se incluyen sustantivos derivados de acciones comunes)
    "juego", "deporte", "futbol", "baloncesto", "tenis", "carrera", "partido",
    "escuela", "universidad", "clase", "examen", "leccion", "estudio",
    "viaje", "vacaciones", "fiesta", "regalo", "cumpleaños", "boda",
    "ciudad", "calle", "plaza", "parque", "tienda", "mercado", "restaurante", "hotel",
    "playa", "campo", "fabrica", "oficina", "empresa", "banco", "dinero", "precio",
    # tecnologia
    "internet", "pagina", "correo", "mensaje", "video", "foto", "camara", "robot",
    "maquina", "energia", "electricidad", "luz", "sonido", "color",
]

# Elimina duplicados manteniendo el orden
VOCABULARIO = list(dict.fromkeys(VOCABULARIO))
