// ===== SISTEMA DE TRADUCCIONES =====
// Español (es) e Inglés (en)
// IMPORTANTE: El bloque `es` es espejo EXACTO del contenido estático de index.html
// (fuente de verdad). El bloque `en` es la traducción fiel de ese copy.

const translations = {
  es: {
    // home5:inicio (lo escribe _src/home/construir_home.py)
    home5: {
      "skip": "Saltar al contenido",
      "nav": {
        "work": "Proyectos",
        "ctaMobile": "Cotizar"
      },
      "hero": {
        "pillTag": "Nuevo",
        "lead": "Construimos software a medida y la capa de contexto que conecta la IA con los datos de tu empresa. <strong>Trabajas directo con quienes lo programan.</strong>",
        "ctaSecondary": "Conoce Context Core"
      },
      "console": {
        "bar": "Claude · conectado a tu Context Core",
        "foot": "Solo lectura, con los permisos que cada persona ya tiene",
        "ej": "Ejemplo",
        "sP": "Planillas",
        "sC": "Correo",
        "e1q": "¿Qué contratos con proveedores vencen este trimestre?",
        "e1t1": "Consultando el ERP",
        "e1s1": "proveedores",
        "e1t2": "Leyendo contratos en Drive",
        "e1s2": "cláusulas",
        "e1a": "Vencen cuatro contratos este trimestre. Te dejo el responsable y la cláusula de renovación de cada uno.",
        "e1c1": "[1] Contrato marco · Drive",
        "e1c2": "[2] Maestro de proveedores · ERP",
        "e2q": "¿Cómo cerró el mes la sociedad 2 contra el presupuesto?",
        "e2t1": "Leyendo el cierre contable",
        "e2s1": "sociedad 2",
        "e2t2": "Cruzando con el presupuesto",
        "e2s2": "planillas",
        "e2a": "Las ventas quedaron sobre el presupuesto y los gastos bajo lo planificado. Te dejo el detalle por cuenta.",
        "e2c1": "[1] Cierre contable · ERP",
        "e2c2": "[2] Presupuesto anual · Planillas",
        "e3q": "¿Qué clientes no han respondido la última cotización?",
        "e3t1": "Revisando oportunidades abiertas",
        "e3s1": "CRM",
        "e3t2": "Buscando la última respuesta",
        "e3s2": "correo",
        "e3a": "Son seis clientes. Te los ordeno por monto y te dejo el último correo de cada uno.",
        "e3c1": "[1] Oportunidades · CRM",
        "e3c2": "[2] Correo de ventas"
      },
      "trust": "Clientes que usan nuestras soluciones",
      "man": {
        "kicker": "Por qué Context Core",
        "t1": "La IA no conoce tu empresa.",
        "t2": "Nosotros le damos el contexto.",
        "p1t": "Tus datos",
        "p1": "ERP, CRM, planillas y bases de datos, consultados cuando alguien pregunta.",
        "p2t": "Tus documentos",
        "p2": "Contratos, políticas, actas y correos. Cada respuesta dice de dónde sale.",
        "p3t": "Tus permisos",
        "p3": "Cada persona ve solo lo que ya puede ver, y nada se modifica en tus sistemas."
      },
      "vid": {
        "son": "Activar sonido",
        "cap": "Context Core en 38 segundos: de dónde salen las respuestas y qué no puede hacer la IA.",
        "ver": "Ver el texto del video",
        "t1": "Tu equipo ya usa IA.",
        "t2": "Pero la IA no conoce tu empresa.",
        "t3": "Tus datos están en tus sistemas.",
        "t4": "Context Core los conecta a la IA.",
        "t5": "Ahora responde con tus datos y cita la fuente.",
        "t6": "Solo lectura: no modifica tus sistemas.",
        "t7": "Cada persona ve solo lo que ya puede ver.",
        "t8": "Funciona dentro de Claude, ChatGPT o Gemini.",
        "t9": "A la IA no le falta inteligencia. Le falta contexto.",
        "t10": "Context Core by Just Dev It."
      },
      "services": {
        "kicker": "Qué hacemos",
        "title": "Software, datos e IA <span class=\"grad\">que se usan todos los días</span>",
        "sub": "Resolvemos problemas operativos concretos, con alcance y plazo cerrados. Cada pieza conversa con los sistemas que tu empresa ya tiene.",
        "swTitle": "Software a medida",
        "deTitle": "Ingeniería de datos",
        "rpaTitle": "Automatización RPA",
        "agTitle": "Agentes de IA",
        "iaTitle": "IA aplicada",
        "swipe": "Desliza para ver los seis servicios",
        "ccBody": "La capa que conecta Claude o ChatGPT con tus documentos, datos y procesos, con los permisos que cada persona ya tiene. Tu equipo pregunta en palabras simples y cada respuesta cita su fuente.",
        "ccChip1": "Solo lectura",
        "ccChip2": "Permisos de cada persona",
        "ccChip3": "Cada respuesta con su fuente",
        "ccLink": "Ver Context Core",
        "swBody": "Aplicaciones, APIs e integraciones hechas para tu proceso, no una plataforma genérica que hay que adaptar.",
        "swC1": "Aplicaciones web",
        "swC2": "APIs e integraciones",
        "swC3": "Código documentado",
        "more": "Ver más",
        "deBody": "Unificamos fuentes dispersas en una base consultable: pipelines, data warehouse y reportería.",
        "deC1": "Pipelines",
        "deC2": "Data warehouse",
        "deC3": "Reportería",
        "rpaBody": "Robots que hacen el trabajo manual repetitivo: portales, reportería y documentos.",
        "rpaC1": "Portales",
        "rpaC2": "Reportes recurrentes",
        "rpaC3": "Validación de datos",
        "agBody": "Asistentes que responden con los datos de tu empresa, de solo lectura y citando la fuente.",
        "agC1": "Preguntas en lenguaje natural",
        "agC2": "Solo lectura",
        "agC3": "Citan la fuente",
        "iaBody": "Modelos de lenguaje en procesos reales: clasificar, extraer y resumir documentos a escala.",
        "iaC1": "Clasificar",
        "iaC2": "Extraer datos",
        "iaC3": "Resumir"
      },
      "di": {
        "kicker": "Producto propio",
        "title": "Data Inmobiliaria, <span class=\"grad\">la prueba en producción</span>",
        "sub": "Nuestra plataforma de datos del mercado inmobiliario chileno. La diseñamos, la construimos y la operamos: es lo mismo que hacemos para tu empresa.",
        "tab_mapa": "Mapa",
        "tab_ficha": "Ficha de la propiedad",
        "tab_chat": "Chat e IA",
        "g_mapaT": "El mercado, sobre el mapa",
        "g_mapaP": "Marcas una isócrona y tienes al instante sus estadísticas y cada propiedad que cae dentro, con ventas, oferta y catastro.",
        "c8t": "Isócronas",
        "c8d": "Marcas lo que queda a 15 minutos caminando y al lado aparecen sus estadísticas.",
        "c10t": "Cada propiedad en la zona",
        "c10d": "Todo lo que cae dentro de la isócrona, marcado sobre el mapa con su precio.",
        "c9t": "Estadísticas al instante",
        "c9d": "Promedio, mediana, cuartiles y dispersión del UF/m² de la zona.",
        "c11t": "Sábana de datos",
        "c11d": "Las propiedades de la zona en una tabla, para revisarlas y descargarlas.",
        "g_fichaT": "Todo lo de una propiedad, en una ficha",
        "g_fichaP": "Buscas por dirección o por rol y ves lo que dicen el SII, los Conservadores y los portales sobre ella, junto al mercado de la zona.",
        "c1t": "Búsqueda por dirección o rol",
        "c1d": "Comuna, manzana y predio, o directamente la dirección.",
        "c2t": "Información general",
        "c2d": "Avalúo fiscal, contribuciones, superficie, año, material y la vista satelital.",
        "c3t": "Ventas históricas",
        "c3d": "Cada compraventa inscrita de la propiedad, con su precio y su UF/m².",
        "c4t": "Copropiedad",
        "c4d": "Todas las unidades del edificio, su distribución por destino y sus ventas.",
        "c5t": "Normativa del terreno",
        "c5d": "Zona, altura máxima, lo que se puede construir y lo que ya está construido.",
        "c6t": "Normas para tasar",
        "c6d": "Lo que pide un informe de tasación según la ordenanza, listo para copiar.",
        "c7t": "Mercado de la zona",
        "c7d": "Cómo se ha movido el UF/m² alrededor y las ventas recientes.",
        "g_chatT": "Pregúntale en tus palabras",
        "g_chatP": "El chat de la plataforma y el conector para Claude, ChatGPT o Gemini: un Context Core inmobiliario.",
        "c13t": "Chat de Data Inmobiliaria",
        "c13d": "Le escribes como a un colega y responde con las compraventas inscritas.",
        "c14t": "Conector de IA",
        "c14d": "Conectas Claude, ChatGPT o Gemini y le preguntas por tasaciones, precios y comparables.",
        "c15t": "Cada cifra con su fuente",
        "c15d": "Responde con los datos oficiales y dice de dónde salen.",
        "pista1": "Usa la rueda para recorrer",
        "pista2": "Rueda para avanzar o volver",
        "chatK": "Chat de Data Inmobiliaria",
        "chatQ": "¿Cuánto ha subido el m² de los departamentos en Providencia desde el 2000?",
        "chatP": "Revisando compraventas inscritas",
        "chatA": "en UF/m², o sea, descontada la inflación: la mediana pasó de <b>29,7 a 75,0 UF/m²</b> entre 2000 y 2025.",
        "chatF": "Departamentos vendidos en Providencia con compraventas inscritas: 323 ventas en 2000 y 1.929 en 2025.",
        "s1": "Roles del SII",
        "s2": "Comunas",
        "s3": "Compraventas",
        "s4": "Datos oficiales",
        "cta": "Visitar Data Inmobiliaria",
        "case": "Ver el caso técnico",
        "press": "Citada en la prensa"
      },
      "data": {
        "kicker": "Datos que dominamos",
        "title": "Fuentes públicas de Chile, <span class=\"grad\">ya trabajadas a escala</span>",
        "sub": "Las extraemos, las consolidamos y las dejamos consultables. Si tu negocio depende de alguna, partimos con ventaja.",
        "d1t": "Mercado financiero (CMF)",
        "d1": "Carteras de compañías de seguros y fondos: renta fija, acciones, fondos mutuos y derivados, con historia diaria.",
        "d2t": "Propiedades e inmobiliario",
        "d2": "Avalúos, contribuciones, inscripciones y compraventas de los Conservadores, geolocalizados por comuna y predio.",
        "d3t": "Diario Oficial",
        "d3": "Leyes, sociedades, concesiones y derechos de agua, estructurados y consultables según las condiciones de uso de la fuente.",
        "d4t": "Compras públicas",
        "d4": "Licitaciones y adquisiciones del Estado: organismos, montos, estados y adjudicaciones.",
        "d5t": "Energía y operación",
        "d5": "Costos marginales y generación del Coordinador Eléctrico Nacional, cruzados con la operación de las centrales.",
        "d6t": "Tus propias fuentes",
        "d6": "Tu ERP, tu CRM o una fuente pública que nadie ha ordenado: armamos el pipeline y lo dejamos en tu data warehouse."
      },
      "how": {
        "kicker": "Cómo trabajamos",
        "title": "Alcance cerrado, <span class=\"grad\">entregas que se usan</span>",
        "sub": "Propuesta a medida con alcance, precio y plazo cerrados. Trabajamos por etapas, con entregas incrementales.",
        "cta": "Conversemos tu caso",
        "s1t": "Diagnóstico",
        "s1": "Partimos por entender el proceso, los datos y a las personas que los usan. Ahí se define qué se automatiza primero.",
        "s2t": "Propuesta cerrada",
        "s2": "Alcance, precio y plazo por escrito antes de empezar. Sin horas abiertas ni sorpresas a fin de mes.",
        "s3t": "Construcción por etapas",
        "s3": "Entregas incrementales que tu equipo puede usar en cada etapa, sin esperar al final del proyecto.",
        "s4t": "Traspaso y operación",
        "s4": "Documentación, traspaso a tu equipo y acompañamiento después de la entrega."
      },
      "work": {
        "kicker": "Proyectos",
        "title": "Más de 20 proyectos <span class=\"grad\">en industrias exigentes</span>",
        "sub": "Trabajamos donde el dato es crítico y el error se paga caro. Cada industria tiene su página con casos y preguntas frecuentes.",
        "i1tag": "Energía",
        "i1": "Energía renovable",
        "i1d": "Reportería al Coordinador Eléctrico Nacional, medición y costos marginales para generadoras.",
        "see": "Ver industria",
        "i2": "Legal y cobranza",
        "i2d": "Automatización del Poder Judicial y del back-office legal: carga de causas y validación por RUT.",
        "i3tag": "Minería",
        "i3": "Minería",
        "i3d": "Datos de faena, automatización de reportes e integración de sistemas operativos.",
        "i4tag": "Finanzas",
        "i4": "Finanzas y fondos",
        "i4d": "Consolidación multi-sociedad, monitoreo de carteras y backtesting con datos reales.",
        "more": "También construimos:",
        "m1": "Integración ERP y CRM",
        "m2": "Infraestructura cloud",
        "m3": "Flujos de IA empresariales",
        "m4": "Encriptado zero-knowledge",
        "m5": "Apps financieras"
      },
      "team": {
        "title": "Hablas con <span class=\"grad\">quienes lo construyen</span>",
        "sub": "Just Dev It SpA nació en 2023 en Santiago. Sin capas de ventas ni intermediarios: cada proyecto lo llevamos nosotros."
      },
      "faq": {
        "kicker": "Preguntas frecuentes",
        "title": "Lo que nos preguntan <span class=\"grad\">antes de partir</span>",
        "sub": "Si la tuya no está, escríbenos y te responde quien lo va a construir.",
        "q1": "¿Qué hace Just Dev It?",
        "a1": "Somos una consultora chilena de software, datos e inteligencia artificial, fundada en 2023 en Santiago. Construimos software a medida, pipelines de datos, automatizaciones y Context Core, la capa que conecta la IA con los datos de tu empresa.",
        "q2": "¿Qué es Context Core?",
        "a2": "Es una capa de contexto, servida como servidor MCP, que conecta Claude, ChatGPT u otra IA compatible con los documentos, datos y procesos de tu empresa. Es de solo lectura, respeta los permisos que cada persona ya tiene y cada respuesta cita su fuente.",
        "q3": "¿La IA puede modificar mis sistemas o ver más de lo que corresponde?",
        "a3": "No. Context Core consulta tus sistemas, pero no escribe en ellos. Y cada persona ve solo lo que ya puede ver según los permisos de tu empresa.",
        "q4": "¿Con qué sistemas se conecta?",
        "a4": "Con los que ya usa tu empresa: ERP, CRM, planillas, bases de datos, Google Drive o correo, entre otros. En el diagnóstico definimos por cuáles partir.",
        "q5": "¿Cómo se cotiza un proyecto?",
        "a5": "Partimos con un diagnóstico del proceso y de los datos. Después te enviamos una propuesta con alcance, precio y plazo cerrados, y trabajamos por etapas, con entregas que tu equipo puede usar desde la primera.",
        "q6": "¿Qué es Data Inmobiliaria?",
        "a6": "Es nuestro producto propio: una plataforma con datos del mercado inmobiliario chileno (roles del SII, compraventas inscritas desde 1998, oferta publicada y normativa), con ficha por propiedad, mapa con isócronas y estadísticas, chat y conector para Claude, ChatGPT y Gemini.",
        "q7": "¿Con quién trabajo durante el proyecto?",
        "a7": "Directo con quienes lo programan. Los socios fundadores llevan cada proyecto, sin capas de ventas ni intermediarios.",
        "q8": "¿Dónde están y con qué industrias trabajan?",
        "a8": "Estamos en Las Condes, Santiago de Chile. Trabajamos con empresas de energía renovable, minería, finanzas, legal y cobranza, e inmobiliario."
      },
      "ct": {
        "who": "Hablas directo con los socios fundadores, <strong>Joaquín y Matías</strong>."
      }
    },
    // home5:fin
    // Meta tags y SEO - ESPAÑOL (Chile/LATAM)
    meta: {
      title: "Consultora de software, datos e IA en Chile | Just Dev It",
      description: "Consultora chilena de software a medida, datos e IA. Conectamos la IA a los datos de tu empresa con una capa de contexto. Cotiza con alcance y plazo cerrados.",
      keywords: "desarrollo software chile, programación empresarial chile, software a medida chile, automatización empresas chile, rpa chile, data engineering chile, inteligencia artificial chile, proptech chile, fintech chile, legaltech chile, agencia software santiago, nearshore development chile, empresas tecnología chile, soluciones digitales chile, etl y datos chile, integraciones erp crm chile, pipelines datos chile, procesamiento de datos a escala chile, software financiero chile, desarrollo cloud chile, aws azure gcp chile, web scraping chile, agentes ia chile, dashboards bi chile, medios de pago chile, ecommerce chile, transformación digital chile, consultora tecnológica chile, software empresarial chile, desarrolladores python santiago, desarrolladores javascript chile, business intelligence chile, machine learning chile",
      lang: "es-CL",
      language: "Spanish"
    },

    // Navegación
    nav: {
      home: "Inicio",
      ia: "IA",
      di: "Data Inmobiliaria",
      data: "Datos",
      services: "Servicios",
      portfolio: "Portafolio",
      about: "Nosotros",
      clients: "Clientes",
      contact: "Contacto",
      cta: "Cotizar Proyecto"
    },

    // Hero Section
    hero: {
      subtitle: "IA conectada a tus datos",
      title: "Consultora de software,",
      titleAccent: "datos e IA en Chile",
      description: "Data Engineering, Web Scraping, Agentes IA y Automatización RPA. <strong>Python, SQL, JavaScript</strong> para empresas en Santiago, Chile.",
      subtext: "• <strong>Energía, LegalTech, PropTech y Fintech</strong><br />• <strong>Garantía de 30 días</strong> post-entrega<br />• <strong>+20 proyectos</strong> ejecutados<br />",
      tagline: "El software que tu negocio necesita, <strong>justo a tiempo.</strong>",
      ctaPrimary: "Cotizar Proyecto",
      ctaSecondary: "Ver Proyectos",
      stats: {
        stat1Number: "20+",
        stat1Label: "Proyectos",
        stat2Number: "5+",
        stat2Label: "Años",
        stat3Number: "100%",
        stat3Label: "Satisfacción"
      }
    },

    // Intro Section 1 (entre Hero y Servicios)
    intro1: {
      badge: "Software a Medida en Chile",
      title: "Energía, LegalTech & PropTech",
      titleSuffix: "Soluciones",
      titleAccent: "que Funcionan",
      subtitle: "Automatización RPA. Data Engineering y procesamiento de datos a escala. Dashboards de BI. Web Scraping a escala. IA aplicada con modelos de IA generativa (LLMs). Cloud AWS.",
      stats: {
        stat1Number: "20+",
        stat1Label: "Proyectos<br />Exitosos",
        stat2Number: "30 días",
        stat2Label: "Garantía<br />Post-Entrega",
        stat3Number: "350+",
        stat3Label: "Clientes<br />Activos"
      }
    },

    // Services Section (Slider de 6 servicios)
    // Los tags de las cards están hardcodeados en el HTML (texto neutro entre idiomas)
    services: {
      title: "<span class=\"gradient-text\">Soluciones</span> que impulsan tu negocio",
      subtitle: "Automatización de procesos, ingeniería de datos e integraciones con tu ERP y CRM. Resolvemos problemas operativos concretos, con alcance y plazo cerrados.",
      cta: "Cotizar Proyecto",
      controls: {
        prev: "Anterior",
        next: "Siguiente"
      },

      service1: {
        category: "Desarrollo",
        title: "Software a Medida",
        description: "Apps web, APIs y RPA que reducen tiempos operativos y toma de decisiones para tu empresa."
      },

      service2: {
        category: "Cloud & Data",
        title: "Data Engineering",
        description: "Pipelines que unifican tus fuentes dispersas en una sola base. Procesamos millones de registros y los dejamos consultables con IA."
      },

      service3: {
        category: "IA",
        title: "Inteligencia Artificial",
        description: "Automatización inteligente con los principales LLM's del mercado. Reduce y eficienta el tiempo en tareas repetitivas."
      },

      service4: {
        category: "Industrias",
        title: "Fintech & PropTech",
        description: "Plataformas de inversión y dashboards ejecutivos con datos en tiempo real."
      },

      service5: {
        category: "ERP & CRM",
        title: "Integraciones Enterprise",
        description: "Conectamos tu ERP, tu CRM y tus sistemas con sincronización automática, sin doble digitación."
      },

      service6: {
        category: "Analytics",
        title: "Business Intelligence",
        description: "Dashboards con KPIs en tiempo real. Datos complejos convertidos en decisiones."
      }
    },

    // Intro Section 2 (entre Servicios y Portfolio)
    intro2: {
      badge: "Experiencia Comprobada",
      title: "PropTech, LegalTech & Fintech",
      titleSuffix: "Soluciones",
      titleAccent: "Empresariales",
      subtitle: "Web Scraping a escala, ETL y procesamiento de datos a escala, APIs escalables e integración de sistemas. Cloud en AWS y Azure para empresas en Santiago, Chile.",
      stats: {
        stat1Number: "Fintech",
        stat1Label: "Portafolios<br />Automatizados",
        stat2Number: "PropTech",
        stat2Label: "Líderes en<br />Data inmobiliaria en Chile",
        stat3Number: "LegalTech",
        stat3Label: "Automatización<br />De Documentos & Procesos"
      }
    },

    // Portfolio Section (Slider de 10 proyectos)
    // Los tags de las cards están hardcodeados en el HTML (texto neutro entre idiomas)
    portfolio: {
      filters: {
        all: "Todos",
        fintech: "Fintech",
        proptech: "PropTech",
        ia: "IA",
        data: "Data",
        legaltech: "LegalTech"
      },
      title: "<span class=\"gradient-text\">Proyectos</span> que Transforman",
      subtitle: "+20 proyectos ejecutados. Soluciones que escalan negocios.",
      cta: "Cotiza un proyecto como estos",
      controls: {
        prev: "Anterior",
        next: "Siguiente"
      },

      project1: {
        category: "IA/ML & Enterprise",
        title: "Agentes de IA",
        description: "Asistentes inteligentes con IA para automatización empresarial."
      },

      project2: {
        category: "Fintech & Automatización",
        title: "Apps Financieras",
        description: "Estados de resultados y reportes financieros automatizados en tiempo real."
      },

      project3: {
        category: "Integraciones & ERP",
        title: "Integración ERP & CRM",
        description: "Sincronización automática bidireccional entre sistemas ERP y CRM. Datos unificados multi-empresa en tiempo real."
      },

      project4: {
        category: "Cloud & Infraestructura",
        title: "Infraestructura Cloud",
        description: "Arquitecturas escalables multi-cloud con bases de datos distribuidas."
      },

      project5: {
        category: "IA & Integraciones",
        title: "Flujos IA Empresariales",
        description: "Integración de IA en workflows empresariales para decisiones automatizadas."
      },

      project6: {
        category: "LegalTech & RPA",
        title: "RPA Judicial",
        description: "Automatización de procesos legales. 1000+ documentos diarios."
      },

      project7: {
        category: "Fintech & Data",
        title: "Backtesting Portafolios",
        description: "Automatizaciones de Portafolio y Backtesting con Data Real."
      },

      project9: {
        category: "Energía & Automatización",
        title: "Automatización Sector Energético",
        description: "Sistema de medición automática y cálculo de costos marginales. SCADA en tiempo real para generación eléctrica."
      },

      project10: {
        category: "Seguridad & Blockchain",
        title: "Encriptado Zero-Knowledge",
        description: "Validaciones seguras sin exponer datos sensibles. Criptografía avanzada para plataforma de votación electrónica."
      }
    },

    // Intro Section 3 (Nearshore/About)
    intro3: {
      badge: "Equipo Senior en Santiago",
      title: "Tu Partner Tecnológico",
      titleSuffix: "en",
      titleAccent: "Chile",
      subtitle: "Propuesta a medida con alcance, precio y plazo cerrados. Entregas incrementales por etapas. Garantía de 30 días post-entrega. Python, datos e IA aplicada.",
      stats: {
        stat1Number: "Cerrado",
        stat1Label: "Alcance, Precio<br />y Plazo",
        stat2Number: "30 días",
        stat2Label: "Garantía<br />Post-Entrega",
        stat3Number: "20+",
        stat3Label: "Proyectos<br />Completados"
      }
    },

    // Clients Section
    clients: {
      title: "<span class=\"gradient-text\">Clientes</span> que Confían",
      subtitle: "Empresas de energía, legal y servicios que confían en nuestro desarrollo a medida"
    },

    // Team Section
    team: {
      title: "<span class=\"gradient-text\">Equipo</span> Fundador",
      subtitle: "Expertise en Energía, LegalTech, PropTech y Data",

      founder1: {
        name: "Joaquín Espildora M.",
        role: "Fundador & CEO",
        description: "Ingeniero Civil (U. de los Andes), ex Penta Vida. Especialista en gestión de inversiones, PropTech y Fintech."
      },

      founder2: {
        name: "Matías Cánepa G.",
        role: "CTO & Co-Fundador",
        description: "Ingeniero Civil, Magíster en Ciencias de la Ingeniería. Profesor Big Data UANDES. Experto en data engineering, IA aplicada y arquitectura cloud AWS/Azure."
      }
    },

    // Contact Section
    contact: {
      stats: {
        s1Number: "30 días",
        s1Label: "Garantía post-entrega",
        s2Number: "+20",
        s2Label: "Proyectos ejecutados"
      },
      title: "<span class=\"grad\">Cotiza</span> tu proyecto",
      subtitle: "Propuesta a medida con alcance, precio y plazo cerrados. Trabajamos por etapas, con entregas incrementales.",
      location: "Las Condes, Santiago, Chile",

      formCard: {
        title: "Envíanos un Mensaje",
        description: "Completa el formulario y te responderemos con una propuesta personalizada."
      },

      calendarCard: {
        title: "Agenda una reunión",
        description: "Reserva directamente una videollamada de 45 minutos con nuestro equipo. Sin compromiso.",
        feature1: "Videollamada de 45 minutos",
        feature2: "Hablamos de tu proyecto en detalle",
        feature3: "Recibes una propuesta personalizada",
        feature4: "Sin compromiso ni costos",
        cta: "Agendar reunión",
        note: "Selecciona el horario que mejor te acomode"
      },

      channels: {
        label: "¿Prefieres hablar directo con nosotros?",
        whatsapp: "WhatsApp directo",
        email: "Correo directo"
      },

      form: {
        nameLabel: "Nombre y apellido",
        companyLabel: "Empresa (opcional)",
        companyPlaceholder: "Nombre de tu empresa",
        namePlaceholder: "Tu nombre",
        lastnameLabel: "Apellido",
        lastnamePlaceholder: "Tu apellido",
        emailLabel: "Email",
        emailPlaceholder: "tu@email.com",
        phoneLabel: "Teléfono (opcional)",
        phonePlaceholder: "+56 9 1234 5678",
        messageLabel: "Mensaje",
        messagePlaceholder: "Cuéntanos sobre tu proyecto...",
        submitButton: "Enviar mensaje",
        note: "Usamos estos datos para responderte.",
        optin: "Quiero recibir novedades de Just Dev It y Data Inmobiliaria por correo (opcional).",
        privacy: "Política de privacidad",
        successTitle: "Recibimos tu mensaje",
        successBody: "Te escribimos al correo que dejaste. Si quieres adelantar la conversación, agenda una reunión.",
        messages: {
          nameError: "El nombre debe tener al menos 2 caracteres",
          emailError: "Por favor ingresa un email válido",
          messageError: "El mensaje debe tener al menos 10 caracteres",
          sending: "Enviando...",
          success: "¡Mensaje enviado con éxito! Te contactaremos pronto.",
          error: "Hubo un error al enviar el mensaje. Por favor intenta nuevamente.",
          connection: "Error de conexión. Por favor verifica tu internet."
        }
      }
    },

    // Footer
    footer: {
      tagline: "El software que tu negocio necesita, justo a tiempo. Desarrollo a medida desde Santiago de Chile.",
      services: {
        title: "Servicios",
        item1: "Desarrollo de Software a Medida",
        item2: "Web Scraping a Escala",
        item3: "Data Engineering",
        item4: "Dashboards de BI",
        item5: "Cloud AWS Azure GCP"
      },

      industries: {
        title: "Industrias",
        item1: "Finanzas",
        item3: "PropTech",
        item4: "LegalTech"
      },

      company: {
        title: "Empresa",
        item1: "Sobre Nosotros",
        item2: "Portfolio",
        item3: "Clientes",
        item4: "Contacto"
      },

      contactInfo: {
        title: "Contacto",
        location: "Las Condes, Santiago, Chile",
        email: "Correo"
      },

      // Enlaces internos a páginas de servicio/vertical (fase 1 SEO)
      links: {
        rpa: "Automatización RPA",
        energia: "Energía Renovable",
        casoDI: "Caso: Data Inmobiliaria",
        ia: "Inteligencia Artificial",
        agentesIa: "Agentes de IA",
        contextCore: "Capa de contexto para IA",
        mineria: "Minería"
      },

      bottom: {
        copyright: "&copy; 2026 Just Dev It SpA · Las Condes, Santiago, Chile. Todos los derechos reservados.",
        credits: "Hecho con 💜 en Chile"
      }
    },

    // Language Selector
    language: {
      switch: "Switch to English"
    },

    // Accesibilidad
    a11y: {
      close: "Cerrar",
      skip: "Saltar al contenido"
    },

    // Banda de resultados (design system handoff)
    band: {
      eyebrow: "Resultados, no promesas",
      title: "Tecnología que se traduce en",
      titleAccent: "eficiencia",
      stat1Number: "20+",
      stat1Label: "Proyectos exitosos",
      stat2Number: "9,6M",
      stat2Label: "Roles del SII",
      stat3Number: "30 días",
      stat3Label: "Garantía post-entrega"
    },

    // Sección destacada de Agentes & IA en el home
    aiSection: {
      eyebrow: "Inteligencia Artificial",
      title: 'Conversa con tu empresa y tus <span class="gradient-text">datos</span>',
      subtitle: "Agentes y asistentes de IA a medida para preguntarle a tu información en lenguaje natural, de forma trazable y segura, sin que tus datos salgan de tu entorno.",
      card1Title: "Pregúntale a tus datos",
      card1Body: "Tu equipo consulta en lenguaje natural y obtiene respuestas, tablas y gráficos. La IA conversa; los números salen de datos validados, no inventados.",
      card2Title: "Trazable y de solo lectura",
      card2Body: "Cada respuesta cita su fuente y el asistente nunca modifica tus sistemas. La decisión siempre es humana.",
      card3Title: "Sobre lo que ya tienes",
      card3Body: "Montamos una capa de IA sobre tu infraestructura actual con servidores MCP a medida. Empiezas acotado y creces por capas.",
      cta: "Ver Agentes de IA"
    },

    // Sección Data Inmobiliaria (showcase de producto propio)
    diSection: {
      eyebrow: "Producto propio · PropTech",
      title: '<span class="gradient-text">Data Inmobiliaria</span>',
      sub: "Nuestra plataforma propia de datos del mercado inmobiliario chileno: validada, en producción y citada por la prensa. La prueba viva de lo que construimos a medida para tu empresa.",
      statProps: "Roles del SII",
      statComunas: "Comunas",
      statYearsN: "Desde 1998",
      statYears: "Compraventas",
      statSources: "Datos oficiales",
      aiTitle: "Pregúntale a tus datos con IA, en lenguaje natural",
      aiBody: 'Data Inmobiliaria se conecta a <strong>Claude</strong> o <strong>ChatGPT</strong> y responde sobre cualquier propiedad —tasaciones, precios y comparables— sin planillas ni descargas. Es la misma tecnología de <a href="/servicios/agentes-ia/">agentes de IA a medida</a> que construimos para que tu empresa converse con sus propios datos.',
      ctaVisit: "Visitar Data Inmobiliaria",
      ctaCase: "Ver el caso técnico",
      pressLabel: "En los medios:",
      moreSummary: "Cómo se conecta con IA (Claude o ChatGPT)"
    },

    // Sección de datos que trabajamos (fuentes / dominios)
    dataSection: {
      eyebrow: "Datos · Ingeniería de datos",
      title: 'Datos y fuentes que <span class="gradient-text">dominamos</span>',
      sub: "Extraemos, consolidamos y dejamos consultables grandes volúmenes de datos públicos y de mercado de Chile. Estos son los dominios que ya trabajamos a escala.",
      card1Title: "Mercado financiero (CMF)",
      card1Body: "Carteras de inversión de compañías de seguros y fondos: renta fija, acciones, fondos mutuos, derivados y bienes raíces. Valores cuota, patrimonio y activos, con historia diaria.",
      card2Title: "Propiedades e inmobiliario",
      card2Body: "Avalúos y contribuciones, inscripciones y ventas de Conservadores de Bienes Raíces y publicaciones de portales, geolocalizados por comuna y predio. Es la base de Data Inmobiliaria: 9,6 millones de roles.",
      card3Title: "Diario Oficial",
      card3Body: "Sociedades y eventos societarios, leyes y actos normativos, concesiones (eléctricas, mineras, marítimas, telecom), información judicial, expropiaciones y derechos de agua, estructurados y consultables.",
      card4Title: "Compras públicas",
      card4Body: "Licitaciones y adquisiciones del Estado: organismos, montos, estados y adjudicaciones, listos para análisis de mercado, oportunidades y due diligence.",
      card5Title: "Energía y operación",
      card5Body: "Costos marginales y generación del Coordinador Eléctrico Nacional, consolidados con datos de operación de las centrales para reportería y dashboards.",
      card6Title: "A medida, sobre tus fuentes",
      card6Body: "¿Otra fuente pública o tus propios sistemas? Construimos el pipeline para los datos que tu negocio necesita y los dejamos consultables en tu data warehouse.",
      cta: "Ver ingeniería de datos"
    },

    // Sección de prensa (Data Inmobiliaria en los medios)
    press: {
      eyebrow: "En la prensa",
      title: '<span class="gradient-text">Data Inmobiliaria</span> en los medios',
      sub: "Nuestro producto y nuestros análisis del mercado inmobiliario, citados por la prensa nacional.",
      summary: "Cobertura en CNN Chile, La Tercera, T13, Publimetro y más",
      tier1: "Destacados",
      tier2: "Más cobertura"
    },

    // Rutas profundas (páginas de servicio / vertical / caso)
    routes: {
      eyebrow: "En profundidad",
      title: "Servicios e industrias en profundidad",
      subtitle: "Páginas dedicadas con casos reales, preguntas frecuentes y el detalle técnico completo.",
      cta: "Ver página",
      colServicios: "Servicios",
      colIndustrias: "Industrias",
      contextcore: {
        kicker: "Servicio",
        title: "Capa de contexto para IA",
        desc: "La IA de tu empresa conectada a tus sistemas y documentos con servidores MCP, en tu infraestructura."
      },
      pilar: {
        kicker: "Servicio",
        title: "Desarrollo de software a medida",
        desc: "Automatización, datos e integración de sistemas. El código y la documentación quedan en tu empresa."
      },
      rpa: {
        kicker: "Servicio",
        title: "Automatización RPA",
        desc: "Robots de software para reportería, integraciones ERP-CRM y procesos documentales."
      },
      dataeng: {
        title: "Ingeniería de datos",
        desc: "Pipelines, consolidación de fuentes dispersas y consulta de datos con IA."
      },
      ia: {
        title: "Inteligencia Artificial",
        desc: "IA aplicada a procesos: extracción y clasificación de documentos, detección de anomalías y ML."
      },
      agentes: {
        title: "Agentes de IA",
        desc: "Copilotos que dejan consultar los datos de tu empresa en lenguaje natural, de forma trazable y segura (MCP, RAG)."
      },
      energia: {
        kicker: "Industria",
        title: "Energía Renovable",
        desc: "Reportería operativa automática para generadoras de energía renovable. Casos reales en el sector."
      },
      legaltech: {
        title: "LegalTech",
        desc: "Automatización del Poder Judicial y back-office legal: carga de causas, exhortos y validación por RUT."
      },
      mineria: {
        title: "Minería",
        desc: "Reportería de producción, consolidación multi-faena, mantenimiento predictivo e IA."
      },
      finanzas: {
        title: "Finanzas, AGFs y fondos",
        desc: "Consolidación financiera multi-sociedad, monitoreo de carteras y copilotos financieros."
      },
      casoDI: {
        kicker: "Caso de éxito",
        title: "Data Inmobiliaria",
        desc: "9,6 millones de roles del SII. Nuestro producto propio, citado por la prensa."
      }
    },

    blogHome: {
      eyebrow: "Desde el blog",
      title: "Guías y artículos <span class=\"gradient-text\">técnicos</span>",
      subtitle: "Cómo automatizamos, ordenamos datos y aplicamos IA en empresas chilenas. Casos reales y guías.",
      cta: "Ver todo el blog",
      ctaContact: "¿Tu empresa tiene un caso así? Conversémoslo"
    },

    // Preloader
    preloader: {
      text: "Cargando experiencia"
    }
  },

  en: {
    // home5:inicio (lo escribe _src/home/construir_home.py)
    home5: {
      "skip": "Skip to content",
      "nav": {
        "work": "Projects",
        "ctaMobile": "Get a quote"
      },
      "hero": {
        "pillTag": "New",
        "lead": "We build custom software and the context layer that connects AI to your company's data. <strong>You work directly with the people who write the code.</strong>",
        "ctaSecondary": "Discover Context Core"
      },
      "console": {
        "bar": "Claude · connected to your Context Core",
        "foot": "Read-only, with the permissions each person already has",
        "ej": "Example",
        "sP": "Spreadsheets",
        "sC": "Email",
        "e1q": "Which supplier contracts expire this quarter?",
        "e1t1": "Querying the ERP",
        "e1s1": "suppliers",
        "e1t2": "Reading contracts in Drive",
        "e1s2": "clauses",
        "e1a": "Four contracts expire this quarter. Here is the owner and the renewal clause of each one.",
        "e1c1": "[1] Master agreement · Drive",
        "e1c2": "[2] Supplier master · ERP",
        "e2q": "How did company 2 close the month against budget?",
        "e2t1": "Reading the accounting close",
        "e2s1": "company 2",
        "e2t2": "Comparing with the budget",
        "e2s2": "spreadsheets",
        "e2a": "Sales came in above budget and expenses below plan. Here is the detail by account.",
        "e2c1": "[1] Accounting close · ERP",
        "e2c2": "[2] Annual budget · Spreadsheets",
        "e3q": "Which clients haven't answered our last quote?",
        "e3t1": "Reviewing open opportunities",
        "e3s1": "CRM",
        "e3t2": "Looking for the last reply",
        "e3s2": "email",
        "e3a": "Six clients. I sorted them by amount and added the last email from each one.",
        "e3c1": "[1] Opportunities · CRM",
        "e3c2": "[2] Sales inbox"
      },
      "trust": "Clients using our solutions",
      "services": {
        "kicker": "What we do",
        "title": "Software, data and AI <span class=\"grad\">used every single day</span>",
        "sub": "We solve concrete operational problems, with fixed scope and timeline. Every piece talks to the systems your company already has.",
        "ccBody": "The layer that connects Claude or ChatGPT to your documents, data and processes, with the permissions each person already has. Your team asks in plain words and every answer cites its source.",
        "ccLink": "See Context Core",
        "swTitle": "Custom software",
        "swBody": "Apps, APIs and integrations built for your process, not a generic platform you have to bend.",
        "more": "Learn more",
        "deTitle": "Data engineering",
        "deBody": "We unify scattered sources into one queryable base: pipelines, data warehouse and reporting.",
        "rpaTitle": "RPA automation",
        "rpaBody": "Robots that take over repetitive manual work: portals, reporting and documents.",
        "agTitle": "AI agents",
        "agBody": "Assistants that answer with your company's data, read-only and citing the source.",
        "iaTitle": "Applied AI",
        "iaBody": "Language models in real processes: classify, extract and summarize documents at scale.",
        "ccChip1": "Read-only",
        "ccChip2": "Each person's permissions",
        "ccChip3": "Every answer with its source",
        "swC1": "Web applications",
        "swC2": "APIs and integrations",
        "swC3": "Documented code",
        "deC1": "Pipelines",
        "deC2": "Data warehouse",
        "deC3": "Reporting",
        "rpaC1": "Portals",
        "rpaC2": "Recurring reports",
        "rpaC3": "Data validation",
        "agC1": "Plain-language questions",
        "agC2": "Read-only",
        "agC3": "They cite the source",
        "iaC1": "Classify",
        "iaC2": "Extract data",
        "iaC3": "Summarize",
        "swipe": "Swipe to see all six services"
      },
      "di": {
        "kicker": "Our own product",
        "title": "Data Inmobiliaria, <span class=\"grad\">proof in production</span>",
        "sub": "Our data platform for the Chilean real estate market. We designed it, built it and run it: it's the same work we do for your company.",
        "s1": "SII property records",
        "s2": "Districts",
        "s3": "Property sales",
        "s4": "Official data",
        "cta": "Visit Data Inmobiliaria",
        "case": "See the technical case",
        "press": "Featured in the press",
        "chatK": "Data Inmobiliaria chat",
        "chatQ": "How much has the m² of apartments in Providencia gone up since 2000?",
        "chatP": "Checking registered sales",
        "chatA": "in UF/m², that is, net of inflation: the median went from <b>29.7 to 75.0 UF/m²</b> between 2000 and 2025.",
        "chatF": "Apartments sold in Providencia with registered sales: 323 sales in 2000 and 1,929 in 2025.",
        "tab_ficha": "Property sheet",
        "tab_mapa": "Map",
        "tab_chat": "Chat and AI",
        "g_fichaT": "Everything about a property, in one sheet",
        "g_fichaP": "Search by address or by tax roll number and see what the SII, the land registries and the listing portals say about it, along with the local market.",
        "g_mapaT": "The market, on the map",
        "g_mapaP": "Mark an isochrone and instantly get its statistics and every property inside it, with sales, listings and cadastre.",
        "g_chatT": "Ask in your own words",
        "g_chatP": "The platform chat and the connector for Claude, ChatGPT or Gemini: a real estate Context Core.",
        "c1t": "Search by address or roll number",
        "c1d": "Commune, block and lot, or just the address.",
        "c2t": "General information",
        "c2d": "Tax appraisal, property tax, area, year, material and the satellite view.",
        "c3t": "Sales history",
        "c3d": "Every registered sale of the property, with its price and UF/m².",
        "c4t": "Condominium",
        "c4d": "Every unit in the building, its split by use and its sales.",
        "c5t": "Zoning for the lot",
        "c5d": "Zone, maximum height, what can be built and what is already built.",
        "c6t": "Rules for appraisals",
        "c6d": "What an appraisal report requires under the local zoning plan, ready to copy.",
        "c7t": "Local market",
        "c7d": "How UF/m² has moved around the property, and recent sales.",
        "c8t": "Isochrones",
        "c8d": "Mark what is within a 15-minute walk and its statistics appear right beside it.",
        "c9t": "Instant statistics",
        "c9d": "Average, median, quartiles and spread of UF/m² for the area.",
        "c10t": "Every property in the area",
        "c10d": "Everything inside the isochrone, marked on the map with its price.",
        "c11t": "Data sheet",
        "c11d": "The properties in the area in a table, to review and download.",
        "c13t": "Data Inmobiliaria chat",
        "c13d": "Write as you would to a colleague; it answers with registered sales.",
        "c14t": "AI connector",
        "c14d": "Connect Claude, ChatGPT or Gemini and ask about appraisals, prices and comparables.",
        "c15t": "Every figure with its source",
        "c15d": "It answers with official data and says where it comes from.",
        "pista1": "Use the scroll wheel to browse",
        "pista2": "Scroll to move forward or back"
      },
      "data": {
        "kicker": "Data we master",
        "title": "Chilean public sources, <span class=\"grad\">already handled at scale</span>",
        "sub": "We extract them, consolidate them and make them queryable. If your business depends on one of them, we start ahead.",
        "d1t": "Financial market (CMF)",
        "d1": "Insurance company and fund portfolios: fixed income, equities, mutual funds and derivatives, with daily history.",
        "d2t": "Property and real estate",
        "d2": "Tax appraisals, property taxes, registry deeds and sales, geolocated by district and parcel.",
        "d3t": "Official Gazette",
        "d3": "Laws, companies, concessions and water rights, structured and searchable under the source's terms of use.",
        "d4t": "Public procurement",
        "d4": "Government tenders and purchases: agencies, amounts, statuses and awards.",
        "d5t": "Energy and operations",
        "d5": "Marginal costs and generation from the National Electricity Coordinator, cross-checked with plant operations.",
        "d6t": "Your own sources",
        "d6": "Your ERP, your CRM or a public source nobody has organized: we build the pipeline and land it in your data warehouse."
      },
      "how": {
        "kicker": "How we work",
        "title": "Fixed scope, <span class=\"grad\">deliveries you can use</span>",
        "sub": "Tailored proposal with fixed scope, price and timeline. We work in stages, with incremental deliveries.",
        "cta": "Let's talk about your case",
        "s1t": "Discovery",
        "s1": "We start by understanding the process, the data and the people who use them. That is where we decide what to automate first.",
        "s2t": "Fixed proposal",
        "s2": "Scope, price and timeline in writing before we start. No open-ended hours, no surprises at the end of the month.",
        "s3t": "Built in stages",
        "s3": "Incremental deliveries your team can use at every stage, without waiting for the end of the project.",
        "s4t": "Handover and operation",
        "s4": "Documentation, handover to your team and support after delivery."
      },
      "work": {
        "kicker": "Projects",
        "title": "Over 20 projects <span class=\"grad\">in demanding industries</span>",
        "sub": "We work where data is critical and mistakes are expensive. Each industry has its own page with cases and FAQs.",
        "i1tag": "Energy",
        "i1": "Renewable energy",
        "i1d": "Reporting to the National Electricity Coordinator, metering and marginal costs for generators.",
        "see": "See industry",
        "i2": "Legal and collections",
        "i2d": "Automation of the Judiciary and legal back office: case filing and validation by tax ID.",
        "i3tag": "Mining",
        "i3": "Mining",
        "i3d": "Site data, report automation and integration of operational systems.",
        "i4tag": "Finance",
        "i4": "Finance and funds",
        "i4d": "Multi-entity consolidation, portfolio monitoring and backtesting with real data.",
        "more": "We also build:",
        "m1": "ERP and CRM integration",
        "m2": "Cloud infrastructure",
        "m3": "Enterprise AI workflows",
        "m4": "Zero-knowledge encryption",
        "m5": "Financial apps"
      },
      "team": {
        "title": "You talk to <span class=\"grad\">the people who build it</span>",
        "sub": "Just Dev It SpA was founded in 2023 in Santiago. No sales layers or middlemen: we run every project ourselves."
      },
      "man": {
        "kicker": "Why Context Core",
        "t1": "AI doesn't know your company.",
        "t2": "We give it the context.",
        "p1t": "Your data",
        "p1": "ERP, CRM, spreadsheets and databases, queried when someone asks.",
        "p2t": "Your documents",
        "p2": "Contracts, policies, minutes and email. Every answer says where it comes from.",
        "p3t": "Your permissions",
        "p3": "Each person sees only what they can already see, and nothing changes in your systems."
      },
      "ct": {
        "who": "You talk directly to the founding partners, <strong>Joaquín and Matías</strong>."
      },
      "faq": {
        "q1": "What does Just Dev It do?",
        "a1": "We are a Chilean software, data and AI consultancy founded in 2023 in Santiago. We build custom software, data pipelines, automations and Context Core, the layer that connects AI to your company's data.",
        "q2": "What is Context Core?",
        "a2": "It is a context layer, served as an MCP server, that connects Claude, ChatGPT or another compatible AI to your company's documents, data and processes. It is read-only, respects the permissions each person already has, and every answer cites its source.",
        "q3": "Can the AI change my systems or see more than it should?",
        "a3": "No. Context Core queries your systems but never writes to them. And each person only sees what they can already see under your company's permissions.",
        "q4": "Which systems does it connect to?",
        "a4": "The ones your company already uses: ERP, CRM, spreadsheets, databases, Google Drive or email, among others. The assessment defines where to start.",
        "q5": "How is a project quoted?",
        "a5": "We start with an assessment of the process and the data. Then we send a proposal with fixed scope, price and timeline, and we work in stages, with deliveries your team can use from the first one.",
        "q6": "What is Data Inmobiliaria?",
        "a6": "It is our own product: a platform with Chilean real estate market data (SII tax rolls, registered sales since 1998, listings and zoning), with a sheet per property, a map with isochrones and statistics, a chat and a connector for Claude, ChatGPT and Gemini.",
        "q7": "Who do I work with during the project?",
        "a7": "Directly with the people who write the code. The founding partners run every project, with no sales layers or intermediaries.",
        "q8": "Where are you and which industries do you work with?",
        "a8": "We are in Las Condes, Santiago, Chile. We work with companies in renewable energy, mining, finance, legal and collections, and real estate.",
        "kicker": "Frequently asked questions",
        "title": "What people ask us <span class=\"grad\">before starting</span>",
        "sub": "If yours isn't here, write to us and the people who will build it will answer."
      },
      "vid": {
        "t1": "Your team already uses AI.",
        "t2": "But AI doesn't know your company.",
        "t3": "Your data lives in your systems.",
        "t4": "Context Core connects them to AI.",
        "t5": "Now it answers with your data and cites the source.",
        "t6": "Read-only: it doesn't change your systems.",
        "t7": "Each person only sees what they can already see.",
        "t8": "It works inside Claude, ChatGPT or Gemini.",
        "t9": "AI doesn't lack intelligence. It lacks context.",
        "son": "Turn on sound",
        "cap": "Context Core in 38 seconds: where the answers come from and what the AI can't do.",
        "ver": "Read the video's text",
        "t10": "Context Core by Just Dev It."
      }
    },
    // home5:fin
    // Meta tags y SEO - ENGLISH (USA/International)
    meta: {
      title: "Software, Data and AI Consultancy in Chile | Just Dev It",
      description: "Chilean consultancy for custom software, data and AI. We connect AI to your company data with a context layer. Get a quote with fixed scope and timeline.",
      keywords: "software development chile, enterprise programming chile, custom software chile, business automation chile, rpa chile, data engineering chile, artificial intelligence chile, proptech chile, fintech chile, legaltech chile, software agency santiago, nearshore development chile, technology companies chile, digital solutions chile, etl and data chile, erp crm integrations chile, data pipelines chile, large-scale data processing chile, financial software chile, cloud development chile, aws azure gcp chile, web scraping chile, ai agents chile, bi dashboards chile, payment gateways chile, ecommerce chile, digital transformation chile, technology consulting chile, enterprise software chile, python developers santiago, javascript developers chile, business intelligence chile, machine learning chile",
      lang: "en-US",
      language: "English"
    },

    // Navigation
    nav: {
      home: "Home",
      ia: "AI",
      di: "Data Inmobiliaria",
      data: "Data",
      services: "Services",
      portfolio: "Portfolio",
      about: "About",
      clients: "Clients",
      contact: "Contact",
      cta: "Get a Quote"
    },

    // Hero Section
    hero: {
      subtitle: "AI connected to your data",
      title: "Software,",
      titleAccent: "data & AI consultancy in Chile",
      description: "Data Engineering, Web Scraping, AI Agents and RPA Automation. <strong>Python, SQL, JavaScript</strong> for companies in Santiago, Chile.",
      subtext: "• <strong>Energy, LegalTech, PropTech and Fintech</strong><br />• <strong>30-day warranty</strong> post-delivery<br />• <strong>+20 projects</strong> delivered<br />",
      tagline: "The software your business needs, <strong>just in time.</strong>",
      ctaPrimary: "Get a Quote",
      ctaSecondary: "View Projects",
      stats: {
        stat1Number: "20+",
        stat1Label: "Projects",
        stat2Number: "5+",
        stat2Label: "Years",
        stat3Number: "100%",
        stat3Label: "Satisfaction"
      }
    },

    // Intro Section 1
    intro1: {
      badge: "Custom Software in Chile",
      title: "Energy, LegalTech & PropTech",
      titleSuffix: "Solutions",
      titleAccent: "that Work",
      subtitle: "RPA automation. Data engineering and large-scale data processing. BI dashboards. Web scraping at scale. Applied AI with generative AI models (LLMs). AWS cloud.",
      stats: {
        stat1Number: "20+",
        stat1Label: "Successful<br />Projects",
        stat2Number: "30 days",
        stat2Label: "Post-Delivery<br />Warranty",
        stat3Number: "350+",
        stat3Label: "Active<br />Clients"
      }
    },

    // Services Section
    // Los tags de las cards están hardcodeados en el HTML (texto neutro entre idiomas)
    services: {
      title: "<span class=\"gradient-text\">Solutions</span> that drive your business",
      subtitle: "Process automation, data engineering and integrations with your ERP and CRM. We solve concrete operational problems, with fixed scope and timeline.",
      cta: "Get a Quote",
      controls: {
        prev: "Previous",
        next: "Next"
      },

      service1: {
        category: "Development",
        title: "Custom Software",
        description: "Web apps, APIs and RPA that cut operating times and speed up decision-making for your company."
      },

      service2: {
        category: "Cloud & Data",
        title: "Data Engineering",
        description: "Pipelines that unify your scattered sources into a single base. We process millions of records and make them queryable with AI."
      },

      service3: {
        category: "AI",
        title: "Artificial Intelligence",
        description: "Intelligent automation with the market's leading LLMs. Reduce and streamline time spent on repetitive tasks."
      },

      service4: {
        category: "Industries",
        title: "Fintech & PropTech",
        description: "Investment platforms and executive dashboards with real-time data."
      },

      service5: {
        category: "ERP & CRM",
        title: "Enterprise Integrations",
        description: "We connect your ERP, CRM and systems with automatic synchronization, no double data entry."
      },

      service6: {
        category: "Analytics",
        title: "Business Intelligence",
        description: "Dashboards with real-time KPIs. Complex data turned into decisions."
      }
    },

    // Intro Section 2
    intro2: {
      badge: "Proven Track Record",
      title: "PropTech, LegalTech & Fintech",
      titleSuffix: "Enterprise",
      titleAccent: "Solutions",
      subtitle: "Web scraping at scale, ETL and large-scale data processing, scalable APIs and system integration. Cloud on AWS and Azure for companies in Santiago, Chile.",
      stats: {
        stat1Number: "Fintech",
        stat1Label: "Automated<br />Portfolios",
        stat2Number: "PropTech",
        stat2Label: "Leaders in<br />Real Estate Data in Chile",
        stat3Number: "LegalTech",
        stat3Label: "Document & Process<br />Automation"
      }
    },

    // Portfolio Section
    // Los tags de las cards están hardcodeados en el HTML (texto neutro entre idiomas)
    portfolio: {
      filters: {
        all: "All",
        fintech: "Fintech",
        proptech: "PropTech",
        ia: "AI",
        data: "Data",
        legaltech: "LegalTech"
      },
      title: "<span class=\"gradient-text\">Projects</span> that Transform",
      subtitle: "+20 projects delivered. Solutions that scale businesses.",
      cta: "Get a project like these",
      controls: {
        prev: "Previous",
        next: "Next"
      },

      project1: {
        category: "AI/ML & Enterprise",
        title: "AI Agents",
        description: "Intelligent AI assistants for enterprise automation."
      },

      project2: {
        category: "Fintech & Automation",
        title: "Financial Apps",
        description: "Automated income statements and financial reports in real time."
      },

      project3: {
        category: "Integrations & ERP",
        title: "ERP & CRM Integration",
        description: "Automatic bidirectional synchronization between ERP and CRM systems. Unified multi-company data in real time."
      },

      project4: {
        category: "Cloud & Infrastructure",
        title: "Cloud Infrastructure",
        description: "Scalable multi-cloud architectures with distributed databases."
      },

      project5: {
        category: "AI & Integrations",
        title: "Enterprise AI Workflows",
        description: "AI integration into business workflows for automated decisions."
      },

      project6: {
        category: "LegalTech & RPA",
        title: "Judicial RPA",
        description: "Legal process automation. 1,000+ documents per day."
      },

      project7: {
        category: "Fintech & Data",
        title: "Portfolio Backtesting",
        description: "Portfolio automation and backtesting with real data."
      },

      project9: {
        category: "Energy & Automation",
        title: "Energy Sector Automation",
        description: "Automatic metering system and marginal cost calculation. Real-time SCADA for power generation."
      },

      project10: {
        category: "Security & Blockchain",
        title: "Zero-Knowledge Encryption",
        description: "Secure validations without exposing sensitive data. Advanced cryptography for an electronic voting platform."
      }
    },

    // Intro Section 3 (Nearshore/About)
    intro3: {
      badge: "Senior Team in Santiago",
      title: "Your Technology Partner",
      titleSuffix: "in",
      titleAccent: "Chile",
      subtitle: "Tailored proposal with fixed scope, price and timeline. Incremental deliveries by stages. 30-day post-delivery warranty. Python, data and applied AI.",
      stats: {
        stat1Number: "Fixed",
        stat1Label: "Scope, Price<br />and Timeline",
        stat2Number: "30 days",
        stat2Label: "Post-Delivery<br />Warranty",
        stat3Number: "20+",
        stat3Label: "Completed<br />Projects"
      }
    },

    // Clients Section
    clients: {
      title: "<span class=\"gradient-text\">Clients</span> Who Trust Us",
      subtitle: "Energy, legal and services companies that rely on our custom development"
    },

    // Team Section
    team: {
      title: "<span class=\"gradient-text\">Founding</span> Team",
      subtitle: "Expertise in Energy, LegalTech, PropTech and Data",

      founder1: {
        name: "Joaquín Espildora M.",
        role: "Founder & CEO",
        description: "Civil Engineer (U. de los Andes), formerly at Penta Vida. Specialist in investment management, PropTech and Fintech."
      },

      founder2: {
        name: "Matías Cánepa G.",
        role: "CTO & Co-Founder",
        description: "Civil Engineer, MSc in Engineering Sciences. Big Data Professor at UANDES. Expert in data engineering, applied AI and AWS/Azure cloud architecture."
      }
    },

    // Contact Section
    contact: {
      stats: {
        s1Number: "30 days",
        s1Label: "Post-delivery warranty",
        s2Number: "+20",
        s2Label: "Projects delivered"
      },
      title: "<span class=\"grad\">Quote</span> your project",
      subtitle: "Tailored proposal with fixed scope, price and timeline. We work in stages, with incremental deliveries.",
      location: "Las Condes, Santiago, Chile",

      formCard: {
        title: "Send Us a Message",
        description: "Fill out the form and we'll get back to you with a personalized proposal."
      },

      calendarCard: {
        title: "Schedule a meeting",
        description: "Book a 45-minute video call directly with our team. No commitment required.",
        feature1: "45-minute video call",
        feature2: "We discuss your project in detail",
        feature3: "You receive a personalized proposal",
        feature4: "No commitment or costs",
        cta: "Schedule a meeting",
        note: "Choose the time that works best for you"
      },

      channels: {
        label: "Prefer to talk to us directly?",
        whatsapp: "Direct WhatsApp",
        email: "Email"
      },

      form: {
        nameLabel: "Full name",
        companyLabel: "Company (optional)",
        companyPlaceholder: "Your company",
        namePlaceholder: "Your name",
        lastnameLabel: "Last Name",
        lastnamePlaceholder: "Your last name",
        emailLabel: "Email",
        emailPlaceholder: "your@email.com",
        phoneLabel: "Phone (optional)",
        phonePlaceholder: "+1 234 567 8900",
        messageLabel: "Message",
        messagePlaceholder: "Tell us about your project...",
        submitButton: "Send message",
        note: "We use this information to reply to you.",
        optin: "I'd like to receive news from Just Dev It and Data Inmobiliaria by email (optional).",
        privacy: "Privacy policy",
        successTitle: "We got your message",
        successBody: "We will write to the email you left. If you want to move faster, book a meeting.",
        messages: {
          nameError: "Name must be at least 2 characters",
          emailError: "Please enter a valid email",
          messageError: "Message must be at least 10 characters",
          sending: "Sending...",
          success: "Message sent! We'll get back to you soon.",
          error: "There was an error sending your message. Please try again.",
          connection: "Connection error. Please check your internet."
        }
      }
    },

    // Footer
    footer: {
      tagline: "The software your business needs, just in time. Custom software development from Santiago, Chile.",
      services: {
        title: "Services",
        item1: "Custom Software Development",
        item2: "Web Scraping at Scale",
        item3: "Data Engineering",
        item4: "BI Dashboards",
        item5: "Cloud AWS Azure GCP"
      },

      industries: {
        title: "Industries",
        item1: "Finance",
        item3: "PropTech",
        item4: "LegalTech"
      },

      company: {
        title: "Company",
        item1: "About Us",
        item2: "Portfolio",
        item3: "Clients",
        item4: "Contact"
      },

      contactInfo: {
        title: "Contact",
        location: "Las Condes, Santiago, Chile",
        email: "Email"
      },

      // Enlaces internos a páginas de servicio/vertical (fase 1 SEO)
      links: {
        rpa: "RPA Automation",
        energia: "Renewable Energy",
        casoDI: "Case Study: Data Inmobiliaria",
        ia: "Artificial Intelligence",
        agentesIa: "AI Agents",
        contextCore: "AI Context Layer",
        mineria: "Mining"
      },

      bottom: {
        copyright: "&copy; 2026 Just Dev It SpA · Las Condes, Santiago, Chile. All rights reserved.",
        credits: "Made with 💜 in Chile"
      }
    },

    // Language Selector
    language: {
      switch: "Cambiar a Español"
    },

    // Accesibilidad
    a11y: {
      close: "Close",
      skip: "Skip to content"
    },

    // Banda de resultados (design system handoff)
    band: {
      eyebrow: "Results, not promises",
      title: "Technology that translates into",
      titleAccent: "efficiency",
      stat1Number: "20+",
      stat1Label: "Successful projects",
      stat2Number: "9.6M",
      stat2Label: "SII property records",
      stat3Number: "30 days",
      stat3Label: "Post-delivery warranty"
    },

    // Sección destacada de Agentes & IA en el home
    aiSection: {
      eyebrow: "Artificial Intelligence",
      title: 'Talk to your company and your <span class="gradient-text">data</span>',
      subtitle: "Custom AI agents and assistants to ask your information in natural language, traceably and securely, without your data ever leaving your environment.",
      card1Title: "Ask your data",
      card1Body: "Your team asks in natural language and gets answers, tables and charts. The AI converses; the numbers come from validated data, not made up.",
      card2Title: "Traceable and read-only",
      card2Body: "Every answer cites its source and the assistant never modifies your systems. The decision is always human.",
      card3Title: "On top of what you have",
      card3Body: "We add an AI layer over your existing infrastructure with custom MCP servers. Start small and grow in layers.",
      cta: "See AI Agents"
    },

    // Data Inmobiliaria section (own-product showcase)
    diSection: {
      eyebrow: "Our own product · PropTech",
      title: '<span class="gradient-text">Data Inmobiliaria</span>',
      sub: "Our own real-estate data platform for Chile: validated, in production and cited by the press. Living proof of what we build, tailor-made, for your company.",
      statProps: "SII property records",
      statComunas: "Districts",
      statYearsN: "Since 1998",
      statYears: "Property sales",
      statSources: "Official data",
      aiTitle: "Ask your data with AI, in natural language",
      aiBody: 'Data Inmobiliaria connects to <strong>Claude</strong> or <strong>ChatGPT</strong> and answers about any property —valuations, prices and comparables— with no spreadsheets or downloads. It is the same custom <a href="/servicios/agentes-ia/">AI agents</a> technology we build so your company can talk to its own data.',
      ctaVisit: "Visit Data Inmobiliaria",
      ctaCase: "See the technical case",
      pressLabel: "In the news:",
      moreSummary: "How it connects with AI (Claude or ChatGPT)"
    },

    // Data sources we work with (sources / domains)
    dataSection: {
      eyebrow: "Data · Data engineering",
      title: 'Data sources we <span class="gradient-text">master</span>',
      sub: "We extract, consolidate and make queryable large volumes of public and market data from Chile. These are the domains we already work with at scale.",
      card1Title: "Financial market (CMF)",
      card1Body: "Investment portfolios of insurers and funds: fixed income, equities, mutual funds, derivatives and real estate. Unit values, net assets and holdings, with daily history.",
      card2Title: "Property & real estate",
      card2Body: "Tax appraisals and property taxes, Real Estate Registry deeds and sales, and portal listings, geolocated by district and parcel. It's the foundation of Data Inmobiliaria: 9.6 million property records.",
      card3Title: "Official Gazette",
      card3Body: "Companies and corporate events, laws and regulations, concessions (power, mining, maritime, telecom), judicial records, expropriations and water rights, structured and queryable.",
      card4Title: "Public procurement",
      card4Body: "State tenders and purchases: agencies, amounts, statuses and awards, ready for market analysis, lead generation and due diligence.",
      card5Title: "Energy & operations",
      card5Body: "Marginal costs and generation from Chile's National Electric Coordinator, consolidated with plant operations data for reporting and dashboards.",
      card6Title: "Custom, on your sources",
      card6Body: "Another public source or your own systems? We build the pipeline for the data your business needs and make it queryable in your data warehouse.",
      cta: "See data engineering"
    },

    // Press section (Data Inmobiliaria in the news)
    press: {
      eyebrow: "In the press",
      title: '<span class="gradient-text">Data Inmobiliaria</span> in the news',
      sub: "Our product and our real-estate market analysis, cited by the national press.",
      summary: "Coverage in CNN Chile, La Tercera, T13, Publimetro and more",
      tier1: "Featured",
      tier2: "More coverage"
    },

    // Rutas profundas (páginas de servicio / vertical / caso)
    routes: {
      eyebrow: "In depth",
      title: "Services and industries in depth",
      subtitle: "Dedicated pages with real cases, FAQs and the full technical detail.",
      cta: "View page",
      colServicios: "Services",
      colIndustrias: "Industries",
      contextcore: {
        kicker: "Service",
        title: "AI context layer",
        desc: "Your company's AI connected to your systems and documents through MCP servers, on your infrastructure."
      },
      pilar: {
        kicker: "Service",
        title: "Custom software development",
        desc: "Automation, data and system integration. Code and documentation stay with your company."
      },
      rpa: {
        kicker: "Service",
        title: "RPA Automation",
        desc: "Software robots for reporting, ERP-CRM integrations and document workflows."
      },
      dataeng: {
        title: "Data engineering",
        desc: "Pipelines, consolidation of scattered sources and data querying with AI."
      },
      ia: {
        title: "Artificial Intelligence",
        desc: "AI applied to processes: document extraction and classification, anomaly detection and ML."
      },
      agentes: {
        title: "AI agents",
        desc: "Copilots that let you query your company data in natural language, traceable and secure (MCP, RAG)."
      },
      energia: {
        kicker: "Industry",
        title: "Renewable Energy",
        desc: "Automated operational reporting for renewable energy generators. Real cases in the sector."
      },
      legaltech: {
        title: "LegalTech",
        desc: "Judiciary and legal back-office automation: case filing, letters rogatory and ID validation."
      },
      mineria: {
        title: "Mining",
        desc: "Production reporting, multi-site consolidation, predictive maintenance and AI."
      },
      finanzas: {
        title: "Finance, AMCs and funds",
        desc: "Multi-entity financial consolidation, portfolio monitoring and financial copilots."
      },
      casoDI: {
        kicker: "Case study",
        title: "Data Inmobiliaria",
        desc: "9.6 million SII property records. Our own product, cited by the press."
      }
    },

    blogHome: {
      eyebrow: "From the blog",
      title: "Technical guides and <span class=\"gradient-text\">articles</span>",
      subtitle: "How we automate, organize data and apply AI at Chilean companies. Real cases and guides.",
      cta: "View all posts",
      ctaContact: "Got a case like this? Let's talk"
    },

    // Preloader
    preloader: {
      text: "Loading experience"
    }
  }
};

export default translations;
