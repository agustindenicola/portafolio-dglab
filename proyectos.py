"""Contenido del portafolio. Para sumar un proyecto, agregar un dict a PROYECTOS y correr build.py.

Regla: todo anonimo. Sin nombres de clientes ni de la empresa, y capturas con datos inventados.
"""

PERFIL = {
    "marca": "DGLab",
    "nombre": "Agustín Denicola",
    "rol": "Software a medida para negocios",
    "titulo": "Software a medida para negocios que quieren trabajar mejor.",
    "bajada": (
        "Convertimos procesos, problemas e ideas en herramientas digitales simples, útiles y hechas a medida: "
        "sistemas de gestión, turnos y pedidos online, apps de campo y automatización con IA."
    ),
    "fundador": (
        "DGLab es el estudio de Agustín Denicola. Trabajo directo con cada cliente, desde la primera charla "
        "hasta tener la herramienta online y funcionando."
    ),
    "ciudad": "Zárate",
    "zona": "Desde Zárate, para negocios de cualquier zona: en persona o por videollamada.",
    "sobre_mi": (
        "Desarrollo sistemas a medida desde Zárate para negocios de cualquier zona. Me ocupo de todo el "
        "proceso: entender cómo trabajás, diseñar, programar, publicar y acompañarte después. "
        "No hay intermediarios: hablás siempre conmigo."
    ),
    "email": "labdglab@gmail.com",
    "whatsapp": "5493487207561",  # formato wa.me: 549 + caracteristica + numero
    "linkedin": "",  # ej: "https://www.linkedin.com/in/usuario"
    "github": "",  # los repos de clientes son privados; sumar solo si hay proyectos publicos
}

PROYECTOS = [
    {
        "slug": "gestion-agencia-autos",
        "titulo": "Sistema de gestión para agencia de autos",
        "resumen": "Compras, gastos, socios inversores y liquidaciones automáticas, con un portal para que cada inversor vea solo lo suyo.",
        "tipo": "Cliente · En producción",
        "portada": "agencia-panel.webp",
        "problema": (
            "La agencia llevaba todo en un Excel: qué auto compró cada socio, quién pagó cada gasto y cuánto le "
            "correspondía a cada uno al vender. Calcular una liquidación llevaba tiempo y era fácil equivocarse."
        ),
        "solucion": [
            "Ficha por auto con compra, gastos, venta y resultado.",
            "Liquidación automática por socio: aporte + gastos que pagó + parte del resultado, con estado pendiente, calculada o pagada.",
            "Consignaciones: los gastos se recuperan de la venta y la agencia cobra su comisión.",
            "Portal para inversores externos: cada uno entra con su usuario y ve solo sus autos.",
            "Historial de cambios con valor anterior y nuevo, comprobantes adjuntos (foto o PDF) y reportes mensuales con descarga.",
            "Usuarios por rol, recuperación de acceso por WhatsApp y copias de seguridad automáticas semanales.",
        ],
        "resultado": "Publicado con dominio propio. Al migrar, la app detectó gastos sin monto y un cálculo de consignaciones que en el Excel daba mal.",
        "stack": ["Python", "JavaScript", "PostgreSQL (Supabase)", "Render", "GitHub Actions"],
        "imagenes": [
            ("agencia-panel.webp", "Panel operativo con autos que necesitan atención y estado de la cartera"),
            ("agencia-liquidacion.webp", "Ficha de un auto vendido con la liquidación de cada socio"),
            ("agencia-reportes.webp", "Reporte del período: ventas, resultado, gastos por categoría y pagos"),
            ("agencia-mobile-inversor.webp", "Portal del inversor desde el celular"),
            ("agencia-historial.webp", "Historial de cambios con el detalle de qué cambió"),
        ],
    },
    {
        "slug": "turnos-online-barberia",
        "titulo": "Turnos online para barbería",
        "resumen": "Los clientes reservan, modifican y cancelan solos; el barbero organiza la agenda desde el celular.",
        "tipo": "Cliente · En producción",
        "portada": "barberia-reserva.webp",
        "foco": "right top",
        "problema": "Los turnos se coordinaban por mensajes, uno por uno. Había superposiciones y clientes que se olvidaban del turno.",
        "solucion": [
            "Reserva en tres pasos: servicio, horario libre y datos de contacto.",
            "Cada reserva ocupa el bloque según la duración del servicio, sin superposiciones.",
            "Link por mail para modificar o cancelar, y recordatorio automático 3 horas antes.",
            "Panel de administración: días y horarios, descansos, servicios, precios y agenda en vivo.",
        ],
        "resultado": "Publicado con dominio propio y mails enviados desde el dominio del negocio.",
        "stack": ["JavaScript", "Supabase", "Resend (emails)", "Netlify"],
        "imagenes": [
            ("barberia-reserva.webp", "Pantalla de reserva con horarios disponibles"),
            ("barberia-mobile.webp", "Reserva desde el celular"),
        ],
    },
    {
        "slug": "pedidos-online-farmacia",
        "titulo": "Web y pedidos online para farmacia",
        "resumen": "Promociones, turnos y un formulario que arma el pedido completo para enviarlo por WhatsApp.",
        "tipo": "Cliente · Demo",
        "portada": "farmacia-inicio.webp",
        "problema": "Los pedidos llegaban por WhatsApp sin datos clave: si era con envío, la forma de pago, la obra social o si tenía receta.",
        "solucion": [
            "Web con promociones, categorías, horarios y turnos.",
            "Formulario de pedido que arma un mensaje ordenado de WhatsApp con entrega, pago, obra social y receta.",
            "Panel interno para cargar productos, publicar promociones y actualizar turnos sin tocar código.",
            "Diseño pensado primero para el celular.",
        ],
        "resultado": "Demo funcional con web pública y panel interno.",
        "stack": ["HTML", "CSS", "JavaScript"],
        "imagenes": [
            ("farmacia-inicio.webp", "Portada de la web"),
            ("farmacia-pedido.webp", "Formulario de pedido online"),
            ("farmacia-admin.webp", "Panel interno para productos y promociones"),
            ("farmacia-mobile.webp", "Vista desde el celular"),
        ],
    },
    {
        "slug": "mostrador-corralon",
        "titulo": "Mostrador, stock y presupuestos para comercio",
        "resumen": "Más de 1.300 productos con búsqueda por código o por cómo los pide el cliente, presupuestos, ventas y cierres de caja.",
        "tipo": "Cliente",
        "portada": "corralon-mostrador.webp",
        "problema": "Precios en listas de proveedores, stock de memoria y presupuestos a mano. En el mostrador se perdía tiempo buscando cada producto.",
        "solucion": [
            "Búsqueda por código propio, nombre, medida o la forma en que lo pide el cliente.",
            "Presupuestos y ventas con cálculo de totales, descuentos y datos fiscales cuando corresponde.",
            "Control y descuento de stock, ubicación de cada producto y tickets de cierre.",
            "Actualización de precios importando las listas de los proveedores.",
        ],
        "resultado": "Herramienta local para el mostrador: corre en la compu del negocio, sin depender de internet.",
        "stack": ["Python", "JavaScript", "Importación de listas de proveedores"],
        "imagenes": [("corralon-mostrador.webp", "Mostrador: búsqueda de productos y armado de presupuesto")],
    },
    {
        "slug": "avisos-cortes-municipio",
        "titulo": "Avisos de cortes por WhatsApp para un municipio",
        "resumen": "Recibe los avisos de cortes desde grupos de WhatsApp, los interpreta con IA y los muestra en panel, dashboard e historial.",
        "tipo": "Proyecto de empresa · MVP",
        "portada": "municipio-dashboard.webp",
        "problema": "Los avisos de cortes de servicios llegaban por WhatsApp como texto o imagen, y no había un registro ordenado ni una vista general.",
        "solucion": [
            "Conector con grupos de WhatsApp autorizados.",
            "Interpretación de texto e imagen para clasificar el aviso: imprevisto, programado o restablecido.",
            "Detección de zona por texto o por calles, y cruce con instituciones sensibles (escuelas, centros de salud).",
            "Panel operativo, dashboard con tiempos de resolución, mapa, historial y exportación a Excel.",
        ],
        "resultado": "MVP operativo para demo y validación.",
        "stack": ["Python", "SQLite", "WhatsApp", "IA (texto e imagen)", "Leaflet"],
        "imagenes": [("municipio-dashboard.webp", "Dashboard de cortes con estados, tipos y tiempos de resolución")],
    },
    {
        "slug": "dashboard-monitoreo-operativo",
        "titulo": "Dashboard de monitoreo operativo",
        "resumen": "Una sola pantalla para ver eventos, riesgos, cumplimiento de SLA y alertas de una operación industrial.",
        "tipo": "Proyecto de empresa · Prototipo",
        "portada": "dashboard-monitoreo.webp",
        "problema": "Propuesta para reunir en una sola vista la información de la operación que llega por distintos canales: WhatsApp, sensores, formularios y mails.",
        "solucion": [
            "Indicadores clave: eventos detectados, riesgo alto, SLA, tiempo medio de respuesta e informes automatizados.",
            "Tendencia diaria de eventos por severidad y ranking de riesgo por área.",
            "Alertas recientes y mapa de criticidad por frecuencia e impacto.",
            "Estado de los canales integrados: WhatsApp, sensores, formularios y PDF/mails.",
        ],
        "resultado": "Prototipo visual de alta fidelidad para presentar a un cliente.",
        "stack": ["HTML", "CSS", "Visualización de datos"],
        "imagenes": [("dashboard-monitoreo.webp", "Vista general del dashboard de monitoreo")],
    },
    {
        "slug": "relevamiento-industrial",
        "titulo": "App de relevamiento industrial en campo",
        "resumen": "Guía al técnico equipo por equipo, con fotos obligatorias y datos, sin necesidad de internet.",
        "tipo": "Proyecto de empresa",
        "portada": "relevamiento-crear.webp",
        "problema": "Los relevamientos en planta se hacían con planillas y fotos sueltas en el celular. Ordenar todo después llevaba mucho tiempo.",
        "solucion": [
            "Carga de la lista de equipos desde un archivo, con detección automática de columnas.",
            "Recorrido tag por tag con campos configurables y fotos obligatorias (lejos, cerca, tag y placa).",
            "Funciona offline en tablet o celular y muestra el progreso del relevamiento.",
            "Exportación ordenada: carpeta y ZIP con resumen y fotos por equipo.",
        ],
        "resultado": "Disponible como web instalable (PWA) y como app Android offline.",
        "stack": ["JavaScript (PWA)", "Capacitor / Android", "Python"],
        "imagenes": [("relevamiento-crear.webp", "Creación de un relevamiento a partir de la lista de equipos")],
    },
    {
        "slug": "asistente-ia-documentacion",
        "titulo": "Asistente de IA sobre documentación técnica",
        "resumen": "Responde preguntas usando exclusivamente los manuales técnicos cargados en PDF.",
        "tipo": "Proyecto de empresa",
        "portada": "",
        "icono": "IA",
        "problema": "Encontrar un dato en cientos de páginas de manuales técnicos llevaba mucho tiempo.",
        "solucion": [
            "Ingesta de PDFs e índice de búsqueda semántica.",
            "Respuestas basadas exclusivamente en la documentación cargada.",
            "Set de preguntas de evaluación para medir la calidad de las respuestas.",
            "Interfaz web simple para el equipo.",
        ],
        "resultado": "Prototipo con un set de preguntas de evaluación para medir las respuestas.",
        "stack": ["Python", "Embeddings", "ChromaDB", "Streamlit"],
        "imagenes": [],
    },
    {
        "slug": "marca-de-agua-automatica",
        "titulo": "Marca de agua automática para documentos",
        "resumen": "Los documentos que se suben a una carpeta compartida salen con la marca de agua de la empresa, sin pasos manuales.",
        "tipo": "Proyecto de empresa",
        "portada": "",
        "icono": "MA",
        "problema": "Cada entrega a clientes requería agregar la marca de agua a mano, documento por documento.",
        "solucion": [
            "Procesamiento automático de imágenes y documentos.",
            "Integración con carpetas compartidas de SharePoint.",
            "Versión web para usar desde el navegador y servicio en servidor con Docker.",
        ],
        "resultado": "Preparado para correr en servidor con Docker.",
        "stack": ["Python", "Docker", "SharePoint"],
        "imagenes": [],
    },
    {
        "slug": "app-finanzas-y-rutina",
        "titulo": "App personal de finanzas y rutina",
        "resumen": "Plata, trabajo, estudio y hábitos en un solo lugar, con cierre mensual exportable a Excel.",
        "tipo": "Proyecto propio",
        "portada": "finanzas-plata.webp",
        "problema": "Gastos en una app, horas de trabajo en otra, objetivos de ahorro en una planilla y el estudio en la cabeza.",
        "solucion": [
            "Ingresos y gastos por categoría, con cierre mensual exportable a Excel.",
            "Ahorros e inversiones con objetivos y avance.",
            "Registro de jornada con horas normales y extra, bloques de estudio y seguimiento del gimnasio.",
            "Recordatorios periódicos para no cortar la rutina.",
        ],
        "resultado": "Funciona en la compu sin internet, con los datos guardados en el propio navegador.",
        "stack": ["HTML", "CSS", "JavaScript", "Python"],
        "imagenes": [
            ("finanzas-plata.webp", "Ingresos y gastos del mes"),
            ("finanzas-ahorros.webp", "Ahorros e inversiones con objetivos"),
            ("finanzas-mobile.webp", "Inicio desde el celular"),
        ],
    },
]

SERVICIOS = [
    ("Sistemas a medida", "Herramientas de gestión adaptadas a la forma real de trabajar de tu equipo."),
    ("Automatización", "Menos tareas repetitivas, menos errores y más tiempo para lo importante."),
    ("Datos e inteligencia artificial", "Tableros, reportes e IA aplicados a decisiones y procesos concretos."),
    ("Mapas y relevamientos", "Mapas interactivos, recorridos y visualización de información de campo."),
]

PROCESO = [
    ("Entendemos cómo trabajás", "Miramos tu Excel, tus mensajes y tu día a día antes de proponer nada."),
    ("Prototipo rápido", "Ves una primera versión funcionando con tus propios datos."),
    ("Ajustes con uso real", "La usás, nos contás qué falta y lo corregimos."),
    ("Online y con soporte", "Queda publicada, con copias de seguridad y soporte."),
]

# "Arma tu consulta": opciones que el cliente toca para armar el mensaje de WhatsApp.
RUBROS = ["Comercio", "Gastronomía", "Salud", "Autos", "Servicios", "Industria", "Institución", "Otro"]
NECESIDADES = [
    "Ordenar stock y ventas",
    "Turnos online",
    "Pedidos por WhatsApp",
    "Reemplazar un Excel",
    "Ver mis números claros",
    "Automatizar tareas",
    "Usar inteligencia artificial",
    "Una página web",
]

PREGUNTAS = [
    ("¿Cuánto cuesta?", "Depende de lo que necesites. Primero entendemos tu caso y después te pasamos una propuesta clara y por etapas, para que empieces por lo que más te sirve."),
    ("¿Cuánto tarda?", "Depende del alcance. Siempre buscamos que veas rápido una primera versión funcionando con tus datos, y la mejoramos con el uso real."),
    ("¿Tengo que saber de computación?", "No. Diseñamos pensando en quien la va a usar todos los días, en la compu o en el celular."),
    ("Ya uso un Excel u otro sistema, ¿empiezo de cero?", "No. Partimos de lo que ya tenés e importamos tus datos para no perder nada."),
    ("¿Los datos son míos?", "Sí. La información es tuya, con copias de seguridad, y la podés descargar en Excel cuando quieras."),
    ("¿Qué pasa si después quiero cambios?", "Se pueden sumar ajustes y funciones nuevas. Te acompañamos después de la entrega."),
    ("¿Trabajan solo en Zárate?", "No. Estamos en Zárate y trabajamos con negocios de cualquier zona, en persona o por videollamada."),
]
