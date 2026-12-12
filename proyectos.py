"""Contenido del portafolio. Para sumar un proyecto, agregar un dict a PROYECTOS y correr build.py.

Regla: todo anonimo. Sin nombres de clientes ni de la empresa, y capturas con datos inventados.
"""

PERFIL = {
    "marca": "DGLab",
    "nombre": "Agustín Denicola",
    "rol": "Software y soluciones digitales personalizadas",
    "titulo": "Software a medida para negocios que quieren trabajar mejor.",
    "bajada": (
        "Convertimos ideas, procesos y problemas en soluciones digitales simples, útiles, productivas y hechas a medida: "
        "sistemas de gestión, turnos, pedidos online, webs y automatizaciones con IA, entre otras."
    ),
    "fundador": (
        "DGLab es la consultora liderada por Agustín Denicola. Trabajamos de manera personalizada con cada cliente "
        "desde la primera conversación hasta tener la solución en producción."
    ),
    "zona": "Estés donde estés, podemos trabajar juntos. Presencial o virtualmente.",
    "sobre_mi": (
        "Desarrollo sistemas a medida para negocios. Me ocupo de todo el "
        "proceso: entender cómo trabajás, diseñar, programar, publicar y acompañarte después. "
        "No hay intermediarios: hablás siempre conmigo."
    ),
    "email": "labdglab@gmail.com",
    "whatsapp": "5493487207561",  # formato wa.me: 549 + caracteristica + numero
    "instagram": "https://www.instagram.com/dglab.ar/",
    "linkedin": "",  # ej: "https://www.linkedin.com/in/usuario"
    "github": "",  # los repos de clientes son privados; sumar solo si hay proyectos publicos
}

PROYECTOS = [
    {
        "slug": "gestion-agencia-autos",
        "titulo": "Sistema de gestión para agencia de autos",
        "resumen": "Centralización de compras, gastos, socios inversores y liquidaciones automáticas, con un portal para que cada inversor vea solo lo suyo.",
        "rubro": "Automotriz",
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
        "imagenes": [
            ("agencia-panel.webp", "Panel operativo con autos que necesitan atención y estado de la cartera"),
            ("agencia-liquidacion.webp", "Ficha de un auto vendido con la liquidación de cada socio"),
            ("agencia-reportes.webp", "Reporte del período: ventas, resultado, gastos por categoría y pagos"),
            ("agencia-mobile-inversor.webp", "Portal del inversor desde el celular"),
            ("agencia-historial.webp", "Historial de cambios con el detalle de qué cambió"),
        ],
    },
    {
        "slug": "consumos-hoteles",
        "titulo": "Control de consumos para cadena de hoteles",
        "resumen": "Agua, luz y gas de varios hoteles en un solo lugar: consumo por huésped, alertas y comparación entre hoteles.",
        "rubro": "Hospitalidad y turismo",
        "portada": "hoteles-inicio.webp",
        "problema": (
            "Las facturas de agua, luz y gas de cada hotel llegaban en PDF y se pasaban a mano a planillas. "
            "No había forma rápida de saber si un hotel estaba consumiendo de más ni de comparar entre hoteles."
        ),
        "solucion": [
            "Lectura automática de las facturas en PDF: se arrastran y el sistema toma consumo, período e importe.",
            "Consumo por huésped de cada servicio, comparado con una referencia y con el año anterior.",
            "Comparación entre hoteles mes a mes, con gráficos y tablas.",
            "Informes en PDF y Excel listos para presentar a los dueños, armados con las secciones que se elijan.",
            "Alertas propias para vencimientos y pendientes, papelera y copias de seguridad automáticas.",
        ],
        "resultado": (
            "Una herramienta instalada en la computadora de la gestora que reemplaza las planillas, detecta consumos fuera "
            "de lo normal y arma los informes para los dueños en minutos."
        ),
        "imagenes": [
            ("hoteles-inicio.webp", "Inicio: consumo por huésped de cada hotel y alertas"),
            ("hoteles-servicio.webp", "Detalle de un servicio con consumo mensual y por huésped"),
            ("hoteles-comparar.webp", "Comparación entre hoteles frente a la referencia"),
        ],
    },
    {
        "slug": "turnos-online-barberia",
        "titulo": "Sistema de turnos para servicios de cuidado personal y estética",
        "resumen": "Los clientes reservan, modifican o cancelan sus turnos. El profesional gestiona y organiza su agenda desde el celular.",
        "rubro": "Cuidado personal y estética",
        "portada": "barberia-reserva.webp",
        "foco": "right top",
        "link": "https://barberia-mariano-martinez.com",
        "problema": (
            "La coordinación manual de turnos dificultaba la organización diaria, generaba reservas superpuestas y "
            "aumentaba las ausencias por olvidos o falta de recordatorios."
        ),
        "solucion": [
            "Reserva en tres pasos: servicio, horario libre y datos de contacto.",
            "Cada reserva ocupa el bloque según la duración del servicio, sin superposiciones.",
            "Link por mail para modificar o cancelar, y recordatorio automático 3 horas antes.",
            "Panel de administración: días y horarios, descansos, servicios, precios y agenda en vivo.",
        ],
        "resultado": (
            "La aplicación se publicó bajo un dominio propio y se configuró el envío automático de correos electrónicos "
            "desde la dirección institucional del negocio, reforzando su identidad y profesionalismo."
        ),
        "imagenes": [
            ("barberia-reserva.webp", "Pantalla de reserva con horarios disponibles"),
            ("barberia-mobile.webp", "Reserva desde el celular"),
        ],
    },
    {
        "slug": "landing-tienda-online",
        "titulo": "Landing 3D con tienda online",
        "resumen": "La página de un producto para mascotas con los envases en 3D, conectada a su tienda online: cada botón lleva directo al carrito.",
        "rubro": "Comercio",
        "portada": "tienda-portada.webp",
        "link": "https://pipifixoficial.com",
        "problema": (
            "Un emprendimiento que arrancaba con un absorbente de pis para perros y gatos necesitaba vender online, pero no "
            "tenía página, tienda ni dominio, y solo contaba con fotos caseras del producto."
        ),
        "solucion": [
            "Los envases modelados en 3D con la etiqueta real: giran, abren la tapa y se acomodan a medida que se recorre la página.",
            "Botones de compra que llevan directo al carrito de la tienda online, con el tamaño elegido.",
            "Tienda online armada y cargada: productos, fotos retocadas, logo, colores, envíos y medios de pago.",
            "Dominio propio con candado de seguridad, contacto por WhatsApp y pensada para verse bien en el celular.",
        ],
        "resultado": (
            "Una página propia con dominio, que muestra los dos tamaños del producto en 3D con su etiqueta real y lleva "
            "directo a pagar en su tienda online, sin costos fijos por mes."
        ),
        "imagenes": [
            ("tienda-portada.webp", "Portada con los dos tamaños del producto en 3D"),
            ("tienda-mobile.webp", "La página desde el celular"),
        ],
    },
    {
        "slug": "pedidos-online-farmacia",
        "titulo": "Web y pedidos online para farmacia",
        "resumen": "Promociones, turnos y un formulario que arma el pedido completo para enviarlo por WhatsApp.",
        "rubro": "Salud",
        "portada": "farmacia-inicio.webp",
        "problema": (
            "Los pedidos llegaban por WhatsApp con información incompleta: modalidad de entrega, forma de pago, obra social "
            "y requisitos de receta. Esto generaba intercambios adicionales y complicaba la organización."
        ),
        "solucion": [
            "Web con promociones, categorías, horarios y turnos.",
            "Formulario de pedido que arma un mensaje ordenado de WhatsApp con entrega, pago, obra social y receta.",
            "Panel interno para cargar productos, publicar promociones y actualizar turnos.",
            "Diseño pensado primero para el celular.",
        ],
        "resultado": "Una Web pública para recibir pedidos y un panel interno para centralizar la información y facilitar su gestión.",
        "imagenes": [
            ("farmacia-inicio.webp", "Portada de la web"),
            ("farmacia-pedido.webp", "Formulario de pedido online"),
            ("farmacia-admin.webp", "Panel interno para productos y promociones"),
            ("farmacia-mobile.webp", "Vista desde el celular"),
        ],
    },
    {
        "slug": "turnos-consultorio-odontologico",
        "titulo": "Web y turnos online para consultorio odontológico",
        "resumen": "Los pacientes piden turno solos a cualquier hora y el consultorio maneja agenda, consultas y recordatorios desde un panel.",
        "rubro": "Salud",
        "portada": "consultorio-inicio.webp",
        "problema": (
            "Los turnos se coordinaban por teléfono y WhatsApp en el horario de atención, las consultas quedaban "
            "repartidas en distintos chats y los pacientes se olvidaban de los turnos."
        ),
        "solucion": [
            "Web del consultorio con tratamientos, ubicación, horarios y formulario de consulta.",
            "Turnos online en tres pasos: día, horario libre y datos del paciente.",
            "Panel con la agenda, las consultas recibidas y los datos de la web, editables sin saber programar.",
            "Recordatorio por WhatsApp el día anterior, con un link para que el paciente cancele o cambie su turno.",
            "Horarios y días de atención configurables, y estadísticas de visitas.",
        ],
        "resultado": (
            "Una web con identidad propia donde el paciente reserva en un minuto y el consultorio tiene todos los turnos "
            "y consultas ordenados en un solo lugar."
        ),
        "imagenes": [
            ("consultorio-inicio.webp", "Portada de la web del consultorio"),
            ("consultorio-turnos.webp", "Turnos online: día, horario y datos"),
            ("consultorio-admin.webp", "Panel con la agenda y los recordatorios del día siguiente"),
            ("consultorio-mobile.webp", "La web desde el celular"),
        ],
    },
    {
        "slug": "mostrador-corralon",
        "titulo": "Mostrador, stock y presupuestos para comercio",
        "resumen": "Más de 1.300 productos con búsqueda por código o por cómo los pide el cliente, presupuestos, ventas y cierres de caja.",
        "rubro": "Comercio",
        "portada": "corralon-mostrador.webp",
        "problema": "Precios en listas de proveedores, stock de memoria y presupuestos a mano. En el mostrador se perdía tiempo buscando cada producto.",
        "solucion": [
            "Búsqueda por código propio, nombre, medida o la forma en que lo pide el cliente.",
            "Presupuestos y ventas con cálculo de totales, descuentos y datos fiscales cuando corresponde.",
            "Control y descuento de stock, ubicación de cada producto y tickets de cierre.",
            "Actualización de precios importando las listas de los proveedores.",
        ],
        "resultado": "Herramienta local para el mostrador: corre en la compu del negocio, sin depender de Internet.",
        "imagenes": [("corralon-mostrador.webp", "Mostrador: búsqueda de productos y armado de presupuesto")],
    },
    {
        "slug": "asistente-ia-documentacion",
        "titulo": "Asistente de IA sobre documentación técnica",
        "resumen": "Responde preguntas usando exclusivamente los manuales técnicos específicos de la organización.",
        "rubro": "Industria",
        "portada": "",
        "icono": "IA",
        "problema": (
            "Consultar manuales técnicos de cientos de páginas para encontrar un dato específico demandaba mucho tiempo "
            "y dificultaba el acceso ágil a la información."
        ),
        "solucion": [
            "Carga de los manuales en PDF y búsqueda por significado, no solo por palabras exactas.",
            "Respuestas basadas exclusivamente en la documentación cargada.",
            "Preguntas de prueba para medir y mejorar la calidad de las respuestas.",
            "Una Web simple donde el equipo pregunta como le preguntaría a un colega.",
        ],
        "resultado": (
            "Solución de consulta inteligente: un asistente Web donde el equipo hace su pregunta en lenguaje natural "
            "y recibe la respuesta basada en sus propios manuales."
        ),
        "imagenes": [],
    },
    {
        "slug": "cuentas-claras",
        "titulo": "App de finanzas para el hogar",
        "resumen": "Ingresos, egresos, gastos fijos y tarjetas en cuotas, con recordatorios en el celular y logros para sostener el hábito.",
        "rubro": "Finanzas personales",
        "portada": "cuentas-inicio.webp",
        "problema": (
            "Llevar las cuentas de la casa en un cuaderno o en una planilla se abandona rápido: cuesta anotar cada gasto, "
            "las cuotas de las tarjetas se pierden de vista y a fin de mes no queda claro en qué se fue el dinero."
        ),
        "solucion": [
            "«Anotá rápido»: se escribe «súper 45 mil» y el gasto queda cargado.",
            "Saldo disponible del mes y cuánto se puede gastar por día.",
            "Tarjetas de crédito con cuotas, cierres, vencimientos y lo comprometido en los próximos meses.",
            "Recordatorios en el celular, racha de días y logros para que anotar se vuelva costumbre.",
            "Se instala en el celular como una app, con cuentas privadas y suscripción con Mercado Pago.",
        ],
        "resultado": "Una aplicación Web instalable, cálida y fácil de usar, pensada para personas que nunca usaron una app de finanzas.",
        "imagenes": [
            ("cuentas-inicio.webp", "Inicio con el saldo del mes y la carga rápida"),
            ("cuentas-mobile.webp", "Vista desde el celular"),
            ("cuentas-tarjetas.webp", "Tarjetas y cuotas comprometidas"),
            ("cuentas-logros.webp", "Logros y racha de días"),
        ],
    },
    {
        "slug": "app-ahorro-promociones",
        "titulo": "App para ahorrar con promociones",
        "resumen": "Te dice con qué tarjeta o billetera conviene pagar en cada lugar, suma lo que ahorrás y te ayuda a dar el primer paso para invertir.",
        "rubro": "Finanzas personales",
        "portada": "bolsillo-portada.webp",
        "foco": "center top",
        "problema": (
            "Los descuentos de bancos y billeteras cambian todos los días y están repartidos en decenas de páginas. "
            "Casi nadie sabe con qué le conviene pagar, y la plata que se podría ahorrar se pierde."
        ),
        "solucion": [
            "Un robot que junta todos los días las promociones de bancos y billeteras virtuales, con revisión antes de publicarlas.",
            "«Antes de pagar»: ponés dónde y cuánto vas a gastar y te dice con qué medio de pago te conviene.",
            "Solo muestra las promos que podés usar con tus tarjetas y billeteras, filtradas por día y rubro.",
            "Cuánto ahorraste en total y por mes, con un objetivo de ahorro y avisos en el celular.",
            "Paneles para comercios y empresas que quieren sumar sus beneficios, y una sección para aprender a invertir.",
        ],
        "resultado": (
            "Una app que se instala en el celular desde el navegador, con promociones reales actualizadas y el ahorro "
            "del usuario a la vista para que pagar bien se vuelva costumbre."
        ),
        "imagenes": [
            ("bolsillo-inicio.webp", "Inicio con lo ahorrado y las promos del día"),
            ("bolsillo-promos.webp", "Promociones filtradas por día, rubro y medio de pago"),
        ],
    },
    {
        "slug": "app-finanzas-y-rutina",
        "titulo": "Productividad y gestión personal",
        "resumen": "Dinero, trabajo, estudio y hábitos saludables en un solo lugar, con cierres mensuales exportables a Excel.",
        "rubro": "Uso personal",
        "portada": "finanzas-plata.webp",
        "problema": (
            "Finanzas, horas de trabajo, objetivos de ahorro y actividades de estudio se gestionaban por separado, "
            "dificultando la organización y el seguimiento de los objetivos personales."
        ),
        "solucion": [
            "Ingresos y gastos por categoría, con cierre mensual exportable a Excel.",
            "Ahorros e inversiones con objetivos y avance.",
            "Registro de jornada con horas normales y extra, bloques de estudio y seguimiento del gimnasio.",
            "Recordatorios periódicos para no cortar la rutina.",
        ],
        "resultado": (
            "Una aplicación que integra toda la gestión personal en un solo lugar, funciona sin conexión a Internet "
            "y guarda la información localmente en el navegador."
        ),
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
    ("Datos e inteligencia artificial", "Tableros, reportes e IA para comprender mejor el negocio, optimizar procesos y decidir con información."),
    ("Webs y tiendas online", "Páginas, turnos y pedidos online para que tus clientes te encuentren y compren a cualquier hora."),
]

PROCESO = [
    ("Entendemos cómo trabajás", "Miramos tu Excel, tus mensajes y tu día a día antes de proponer nada."),
    ("Prototipo rápido", "Ves una primera versión funcionando con tus propios datos."),
    ("Ajustes con uso real", "La usás, nos contás qué falta y lo corregimos."),
    ("Online y con soporte", "Queda publicada, con copias de seguridad y soporte."),
]

# "Arma tu consulta": opciones que el cliente toca para armar el mensaje de WhatsApp.
RUBROS = [
    "Automotriz", "Comercio", "Gobierno", "Hospitalidad y turismo", "Industria",
    "Salud, cuidado personal y estética", "Otro",
]
NECESIDADES = [
    "Ordenar stock y ventas",
    "Turnos online",
    "Pedidos por WhatsApp",
    "Reemplazar un Excel",
    "Ver mis números claros",
    "Automatizar tareas",
    "Usar inteligencia artificial",
    "Una página Web",
]

PREGUNTAS = [
    ("¿Tengo que saber de computación?", "No. Diseñamos pensando en quien la va a usar todos los días, en la compu o en el celular."),
    ("Ya uso un Excel u otro sistema, ¿empiezo de cero?", "No. Partimos de lo que ya tenés e importamos tus datos para no perder nada."),
    ("¿Los datos son míos?", "Sí. La información es tuya, con copias de seguridad, y la podés descargar en Excel cuando quieras."),
    ("¿Hace falta reunirnos en persona?", "No. Podemos hacer todo por videollamada y WhatsApp, y si preferís, también en persona."),
]

# Paginas por solucion: una por cada cosa que la gente busca en Google.
# "proyectos" son slugs de PROYECTOS que se muestran como ejemplo.
SOLUCIONES = [
    {
        "slug": "sistema-de-turnos-online",
        "titulo": "Sistema de turnos online para tu negocio",
        "titulo_seo": "Sistema de turnos online a medida para barberías, consultorios y estética",
        "resumen": "Tus clientes reservan solos, a cualquier hora, y vos ves la agenda desde el celular. Sin turnos superpuestos y con recordatorios automáticos.",
        "para": "Barberías, peluquerías, centros de estética, consultorios, profesionales de la salud y cualquier negocio que trabaje con turnos.",
        "problemas": [
            "Coordinar cada turno por WhatsApp o teléfono, entre cliente y cliente.",
            "Dos personas a la misma hora porque el turno se anotó en dos lugares.",
            "Clientes que se olvidan y no avisan: un horario perdido que no vuelve.",
            "No poder dar turnos de noche o el fin de semana, cuando la gente tiene tiempo.",
        ],
        "incluye": [
            "Reserva en pocos pasos: servicio, horario libre y datos de contacto.",
            "Solo se muestran los horarios disponibles, según la duración de cada servicio.",
            "Recordatorio automático antes del turno y link para cambiarlo o cancelarlo.",
            "Panel para manejar días, horarios, descansos, servicios y precios.",
            "Tu propia página con dominio, sin comisiones por reserva.",
        ],
        "proyectos": ["turnos-online-barberia", "turnos-consultorio-odontologico"],
        "preguntas": [
            ("¿Tengo que pagar una comisión por cada turno?", "No. El sistema es tuyo: no cobramos por reserva ni por cliente."),
            ("¿Mis clientes tienen que descargar una app?", "No. Reservan desde un link, en el navegador del celular o la compu."),
            ("¿Sirve si trabajo con varios profesionales?", "Sí. Se adapta a uno o varios profesionales, cada uno con su agenda y sus servicios."),
        ],
    },
    {
        "slug": "sistema-de-gestion-a-medida",
        "titulo": "Sistema de gestión a medida para reemplazar el Excel",
        "titulo_seo": "Sistema de gestión a medida: stock, ventas, cuentas y reportes",
        "resumen": "Un sistema hecho para la forma en que trabaja tu negocio: stock, ventas, clientes, cuentas y reportes en un solo lugar, desde la compu o el celular.",
        "para": "Comercios, distribuidoras, corralones, agencias, hoteles y empresas que hoy se manejan con planillas, cuadernos o varios sistemas que no se hablan entre sí.",
        "problemas": [
            "Un Excel que solo entiende una persona y que se rompe si alguien toca una fórmula.",
            "El stock de la planilla no coincide con lo que hay en el depósito.",
            "Calcular liquidaciones, comisiones o cuentas lleva horas y es fácil equivocarse.",
            "No saber con certeza cuánto se vendió o cuánto se ganó en el mes.",
        ],
        "incluye": [
            "Pantallas pensadas para quien las usa todos los días, sin capacitaciones largas.",
            "Cálculos automáticos: totales, liquidaciones, comisiones y saldos.",
            "Usuarios con permisos: cada uno ve y toca solo lo que le corresponde.",
            "Reportes y descargas a Excel cuando los necesites.",
            "Importamos tus datos actuales para no empezar de cero, con copias de seguridad.",
        ],
        "proyectos": ["gestion-agencia-autos", "mostrador-corralon", "consumos-hoteles"],
        "preguntas": [
            ("¿Por qué a medida y no un sistema enlatado?", "Porque se adapta a cómo trabajás vos, y no al revés. Pagás por lo que usás, sin módulos de más."),
            ("¿Qué pasa con los datos que ya tengo?", "Los importamos desde tu Excel o tu sistema actual. Muchas veces, en ese paso, aparecen errores que no sabías que tenías."),
            ("¿Funciona en el celular?", "Sí. Se usa desde el navegador, en la compu o en el celular, sin instalar nada."),
        ],
    },
    {
        "slug": "pedidos-online-por-whatsapp",
        "titulo": "Pedidos online que llegan ordenados a tu WhatsApp",
        "titulo_seo": "Catálogo y pedidos online por WhatsApp para comercios",
        "resumen": "Un catálogo online donde tus clientes arman el pedido solos, y te llega completo y ordenado. Chau a mandar fotos una por una y a anotar pedidos a mano.",
        "para": "Farmacias, almacenes, distribuidoras, tiendas de ropa, emprendimientos y cualquier comercio que hoy recibe pedidos por mensaje.",
        "problemas": [
            "Mandar el catálogo foto por foto y contestar “¿precio?” todo el día.",
            "Pedidos que llegan incompletos o mezclados en distintos chats.",
            "Listas de precios desactualizadas que generan reclamos.",
            "Perder ventas por tardar en responder.",
        ],
        "incluye": [
            "Catálogo con buscador, fotos, precios y stock actualizados.",
            "Carrito: el cliente arma el pedido y lo envía con un toque.",
            "El pedido te llega por WhatsApp con el detalle completo y el total.",
            "Panel para cargar productos, cambiar precios y ver los pedidos.",
            "Opcional: pago online y tienda conectada.",
        ],
        "proyectos": ["pedidos-online-farmacia", "landing-tienda-online"],
        "preguntas": [
            ("¿Tengo que cambiar mi número de WhatsApp?", "No. Los pedidos te llegan al número que ya usás."),
            ("¿Puedo actualizar los precios yo?", "Sí. Desde el panel cambiás precios, stock y productos cuando quieras."),
            ("¿Cobra comisión por venta?", "No. Es tu catálogo, sin comisiones."),
        ],
    },
    {
        "slug": "automatizacion-e-inteligencia-artificial",
        "titulo": "Automatizaciones e inteligencia artificial para tu negocio",
        "titulo_seo": "Automatización de procesos e inteligencia artificial para pymes",
        "resumen": "Asistentes con IA que responden consultas al instante y automatizaciones que hacen solas las tareas repetitivas. Más tiempo para lo que importa.",
        "para": "Negocios y equipos que pierden horas contestando lo mismo, pasando datos de un lado a otro o buscando información en documentos y chats.",
        "problemas": [
            "Responder las mismas preguntas todos los días, a toda hora.",
            "Copiar datos a mano entre planillas, sistemas y mensajes.",
            "Información importante perdida en documentos, PDFs o chats viejos.",
            "Tareas que dependen de una sola persona y se frenan si no está.",
        ],
        "incluye": [
            "Asistentes con IA entrenados con la información de tu negocio.",
            "Respuestas automáticas a consultas frecuentes, a cualquier hora.",
            "Automatización de tareas repetitivas: carga de datos, avisos, reportes.",
            "Búsqueda inteligente en tus documentos: preguntás y te responde con la fuente.",
            "Integración con las herramientas que ya usás.",
        ],
        "proyectos": ["asistente-ia-documentacion", "app-ahorro-promociones"],
        "preguntas": [
            ("¿La IA puede decir cualquier cosa a mis clientes?", "No. Se configura para responder solo con la información de tu negocio, y deriva a una persona cuando hace falta."),
            ("¿Necesito un equipo técnico?", "No. Lo dejamos funcionando y te enseñamos a usarlo."),
            ("¿Por dónde conviene empezar?", "Por la tarea que más tiempo te lleva hoy. En la primera charla vemos cuál es."),
        ],
    },
    {
        "slug": "pagina-web-y-tienda-online",
        "titulo": "Páginas web y tiendas online que venden",
        "titulo_seo": "Diseño de páginas web y tiendas online para negocios y emprendimientos",
        "resumen": "Una web con identidad propia, rápida y pensada para que te escriban o te compren. Con dominio propio y lista para aparecer en Google.",
        "para": "Emprendimientos, profesionales y negocios que no tienen web, o tienen una que no les trae clientes.",
        "problemas": [
            "Depender solo de Instagram para que te encuentren.",
            "Una web vieja, lenta o que no se ve bien en el celular.",
            "Visitas que entran y se van sin consultar ni comprar.",
            "No aparecer cuando alguien busca lo que vendés.",
        ],
        "incluye": [
            "Diseño a medida, con tu marca y tus fotos.",
            "Pensada primero para el celular, rápida y clara.",
            "Botones directos a WhatsApp, turnos o carrito.",
            "Dominio propio y configuración para Google.",
            "Opcional: tienda online, turnos o catálogo integrado.",
        ],
        "proyectos": ["landing-tienda-online", "turnos-consultorio-odontologico"],
        "preguntas": [
            ("¿Puedo cambiar textos o fotos después?", "Sí. Te dejamos la forma de hacerlo, o lo hacemos nosotros cuando lo necesites."),
            ("¿Incluye el dominio?", "Te ayudamos a registrarlo a tu nombre, para que sea tuyo."),
            ("¿Cuánto tarda?", "Depende del proyecto, pero una web simple puede estar online en pocos días."),
        ],
    },
]
