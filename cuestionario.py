# -*- coding: utf-8 -*-
"""
Fase 1: Cuestionario (entradas del usuario).
Solo contiene datos: las preguntas, sus opciones y las modalidades VARK usadas.
"""

PREGUNTAS = [
    # ---------- Preguntas de estilo (suman puntos) ----------
    {
        "tipo": "estilo",
        "texto": "Cuando tienes que aprender un tema nuevo, prefieres:",
        "opciones": [
            ("Ver diagramas, esquemas o mapas conceptuales", "visual"),
            ("Escuchar la explicación de alguien", "auditivo"),
            ("Leer un texto o artículo sobre el tema", "lectoescritura"),
            ("Probarlo con ejercicios o ejemplos prácticos", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Para recordar información, normalmente:",
        "opciones": [
            ("Imagino cómo se veía en mi cuaderno o en la pizarra", "visual"),
            ("Me la repito en voz alta o la converso con alguien", "auditivo"),
            ("Recuerdo lo que escribí o leí sobre el tema", "lectoescritura"),
            ("Recuerdo lo que hice al practicarla", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Si no entiendes un concepto, lo que más te ayuda es:",
        "opciones": [
            ("Que me lo dibujen o me lo muestren en una gráfica", "visual"),
            ("Que me lo expliquen hablando", "auditivo"),
            ("Leer su definición o una explicación por escrito", "lectoescritura"),
            ("Resolver un problema donde se use", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "En una clase te sientes más cómodo cuando:",
        "opciones": [
            ("Hay presentaciones con imágenes y esquemas", "visual"),
            ("Se permite preguntar y debatir los temas", "auditivo"),
            ("Se entregan lecturas o apuntes para leer y tomar notas", "lectoescritura"),
            ("Hay laboratorios o actividades prácticas", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Al preparar apuntes prefieres:",
        "opciones": [
            ("Usar colores, flechas y cuadros", "visual"),
            ("Grabar la clase o estudiar con un compañero", "auditivo"),
            ("Escribir listas, definiciones y párrafos completos", "lectoescritura"),
            ("Hacer ejemplos y ejercicios resueltos", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Cuando armas algo nuevo (un mueble, un programa):",
        "opciones": [
            ("Miro primero el diagrama o las imágenes del instructivo", "visual"),
            ("Pido que alguien me explique los pasos", "auditivo"),
            ("Leo con calma el manual o la documentación", "lectoescritura"),
            ("Empiezo a armarlo y aprendo sobre la marcha", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Para entregar un trabajo o presentar un tema, prefieres:",
        "opciones": [
            ("Hacer una infografía o una presentación visual", "visual"),
            ("Exponerlo hablando frente a otras personas", "auditivo"),
            ("Redactar un informe o ensayo", "lectoescritura"),
            ("Mostrar una demostración o un prototipo funcionando", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Si tienes que buscar información, lo que más usas es:",
        "opciones": [
            ("Imágenes, gráficos o videos con esquemas", "visual"),
            ("Podcasts, audios o preguntar a alguien que sepa", "auditivo"),
            ("Artículos, libros o páginas con texto", "lectoescritura"),
            ("Tutoriales donde se haga el ejemplo paso a paso", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Al repasar un tema complejo antes de una evaluación:",
        "opciones": [
            ("Armo un mapa mental o cuadro sinóptico visual", "visual"),
            ("Lo repaso en voz alta o se lo explico a alguien", "auditivo"),
            ("Hago un resumen escrito o reescribo definiciones clave", "lectoescritura"),
            ("Resuelvo ejercicios tipo examen o simulacros prácticos", "kinestesico"),
        ],
    },
    {
        "tipo": "estilo",
        "texto": "Cuando estás en un equipo resolviendo un problema:",
        "opciones": [
            ("Propongo dibujarlo en pizarrón o hacer un esquema", "visual"),
            ("Prefiero hablarlo y comentar ideas en voz alta", "auditivo"),
            ("Me encargo de documentar, redactar o revisar notas", "lectoescritura"),
            ("Me gusta probar directamente la solución en la práctica", "kinestesico"),
        ],
    },
    # ---------- Preguntas de contexto (agregan hechos) ----------
    {
        "tipo": "contexto",
        "texto": "¿Tienes un examen próximo para el cual necesitas repasar?",
        "opciones": [
            ("Sí", "examen_proximo"),
            ("No", None),
        ],
    },
    {
        "tipo": "contexto",
        "texto": "¿Cuántos días tienes disponibles para estudiar?",
        "opciones": [
            ("Hoy o mañana (1 a 2 días)", None),
            ("Tres días o más", "varios_dias"),
        ],
    },
    {
        "tipo": "contexto",
        "texto": "¿Cómo sueles estudiar normalmente?",
        "opciones": [
            ("Releo y subrayo mis apuntes", "habito_releer_subrayar"),
            ("Hago preguntas, ejercicios o resúmenes con mis palabras", None),
        ],
    },
    {
        "tipo": "contexto",
        "texto": "¿Sientes que a veces estudias mucho tiempo pero olvidas los detalles al aplicarlos?",
        "opciones": [
            ("Sí, me pasa con frecuencia", "habito_releer_subrayar"),
            ("No, normalmente logro aplicar lo que estudio", None),
        ],
    },
    {
        "tipo": "contexto",
        "texto": "¿Planeas repartir tu repaso en bloques cortos en lugar de una sola jornada larga?",
        "opciones": [
            ("Sí, quiero distribuirlo en varios días", "varios_dias"),
            ("No, por ahora solo tengo poco tiempo", None),
        ],
    },
]

# Modalidades VARK que el sistema puntúa (V-A-R-K)
MODALIDADES = ("visual", "auditivo", "lectoescritura", "kinestesico")