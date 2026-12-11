"""Texto de las páginas legales de justdev.it: privacidad, cookies y términos de uso.

Versión 1.0, vigente desde el 11-12-2026. Redactado con la Ley 19.628 (vigente) y la Ley 21.719 (rige desde el
15-10-2027, Ley 21.855) a la vista: el art. 14 ter de la 21.719 fija lo que la política debe informar, el art. 11 el
plazo de respuesta y el art. 13 las bases de licitud. Lo revisa un abogado antes de darlo por cerrado.
"""

VERSION = "1.0"
VIGENCIA = "2026-12-11"
VIGENCIA_TEXTO = "11 de diciembre de 2026"
CORREO = "joaquin@justdev.it"
LEY_19628 = "https://www.bcn.cl/leychile/navegar?idNorma=141599"
LEY_21719 = "https://www.bcn.cl/leychile/navegar?idNorma=1209272"
LEY_21855 = "https://www.bcn.cl/leychile/navegar?idNorma=1230520"

PAGINAS = {
    "privacidad": {
        "title": "Política de privacidad y protección de datos | Just Dev It",
        "h1": "Política de privacidad y protección de datos",
        "desc": "Qué datos personales trata Just Dev It, para qué, con qué base legal, con quién los comparte, cuánto los guarda y cómo ejercer tus derechos.",
        "dek": "Qué datos personales tratamos, para qué y cómo ejercer tus derechos, en simple.",
        "secciones": [
            ("Quién es responsable de tus datos", f"""
<p>El responsable de los datos personales que se tratan a través de este sitio es <strong>Just Dev It SpA</strong>, RUT 77.868.183-8, con domicilio en Las Condes, Santiago, Chile. Sus representantes legales son Joaquín Espíldora y Matías Cánepa.</p>
<p>Para cualquier consulta o solicitud sobre tus datos personales, escríbenos a <a href="mailto:{CORREO}">{CORREO}</a>. Es el canal que usamos para recibir y responder las solicitudes de los titulares.</p>
<p>Esta política aplica a justdev.it y a la relación con nuestros clientes, proveedores y contactos. Data Inmobiliaria, nuestro producto, tiene su propia <a href="https://datainmobiliaria.cl/privacidad" target="_blank" rel="noopener">política de privacidad</a>.</p>"""),
            ("Qué datos tratamos y de dónde vienen", """
<p>Tratamos solo los datos que necesitamos para cada fin:</p>
<ul>
<li><strong>Formulario de contacto:</strong> nombre, correo, empresa y teléfono (estos dos son opcionales), el mensaje que escribas y si aceptas recibir novedades.</li>
<li><strong>Agenda de reuniones:</strong> si reservas una reunión, tu nombre, tu correo y lo que agregues al reservar. La reserva la procesa Google Calendar.</li>
<li><strong>Correo y WhatsApp:</strong> lo que nos escribas por esos medios, con tu correo o tu número.</li>
<li><strong>Navegación del sitio:</strong> las páginas que visitas, los botones que usas (por ejemplo, enviar el formulario o abrir la agenda), el tipo de dispositivo, el navegador, la ubicación aproximada y el sitio desde el que llegaste. Lo registra Google Analytics con cookies. Google, además, puede sumar datos aproximados de edad e intereses de quienes iniciaron sesión en su cuenta de Google y permitieron los anuncios personalizados, que vemos solo agregados; el detalle está en la <a href="/cookies/">política de cookies</a>.</li>
<li><strong>Datos técnicos de seguridad:</strong> la dirección IP y datos de la conexión, que procesa nuestro proveedor de red para entregar el sitio y protegerlo de ataques.</li>
<li><strong>Clientes y proveedores:</strong> los datos de contacto de las personas con las que trabajamos en cada proyecto, y los que exigen los contratos y la ley tributaria.</li>
</ul>
<p>Los datos de contacto nos los entregas tú. Los de navegación se generan al usar el sitio. No compramos bases de datos ni usamos fuentes de acceso público para contactarte.</p>
<p>No te pedimos datos sensibles. Te pedimos que no los incluyas en el formulario.</p>"""),
            ("Para qué los usamos y con qué base legal", f"""
<ul>
<li><strong>Responder tu consulta y preparar una propuesta.</strong> Base: la ejecución de medidas precontractuales que tú pides.</li>
<li><strong>Ejecutar los proyectos que contratas</strong> y mantener la relación con clientes y proveedores. Base: el contrato.</li>
<li><strong>Cumplir obligaciones legales</strong>, como las tributarias y contables. Base: la obligación legal.</li>
<li><strong>Medir cómo se usa el sitio y mejorarlo</strong>, con estadísticas agregadas. Base: nuestro interés legítimo en saber qué contenido sirve y qué no. Puedes oponerte, como explicamos en la política de cookies.</li>
<li><strong>Proteger el sitio</strong> frente a ataques y abusos. Base: nuestro interés legítimo en mantenerlo seguro y disponible.</li>
<li><strong>Enviarte novedades y ofertas de Just Dev It y de Data Inmobiliaria</strong> por correo, si lo aceptas en el formulario. A quienes ya son clientes también les podemos escribir sobre servicios parecidos a los que contrataron. Base: tu consentimiento y, con clientes, nuestro interés legítimo.</li>
<li><strong>Medir y mejorar nuestra publicidad y nuestro contenido</strong>, con las estadísticas agregadas del sitio, incluidos los datos de edad e intereses que entrega Google. Base: nuestro interés legítimo.</li>
</ul>
<p>Cada correo comercial dice quién lo envía y de qué trata, y trae cómo darte de baja. Desde que lo pides, no te escribimos más. Además, puedes oponerte en cualquier momento a que usemos tus datos para marketing, incluida la elaboración de perfiles, sin tener que dar razones.</p>
<p>Estas bases son las que reconoce la <a href="{LEY_21719}" target="_blank" rel="noopener">Ley 21.719</a> (artículo 13 de la Ley 19.628 modificada). No vendemos tus datos y no tomamos decisiones automatizadas que produzcan efectos jurídicos para ti o te afecten de forma significativa.</p>"""),
            ("Con quién los compartimos", """
<p>No vendemos ni cedemos tus datos. Para operar usamos proveedores que los procesan por encargo nuestro y solo para prestarnos su servicio:</p>
<ul>
<li><strong>Formspree</strong> (Estados Unidos): recibe el formulario de contacto y nos lo envía por correo.</li>
<li><strong>Google</strong> (Estados Unidos y otros países): correo de la empresa (Google Workspace), agenda (Google Calendar) y estadísticas del sitio (Google Analytics y Google Tag Manager).</li>
<li><strong>Cloudflare</strong> (Estados Unidos y su red global): entrega el sitio y lo protege.</li>
<li><strong>GitHub</strong> (Estados Unidos): aloja las páginas del sitio.</li>
<li><strong>WhatsApp</strong> (Meta, Estados Unidos): solo si eliges escribirnos por ese medio.</li>
</ul>
<p>También podemos comunicar datos a una autoridad cuando la ley lo exija.</p>"""),
            ("Transferencias fuera de Chile", """
<p>Como varios de esos proveedores están en Estados Unidos, tus datos pueden almacenarse o procesarse fuera de Chile. Para esas transferencias nos apoyamos en los términos contractuales de protección de datos que cada proveedor ofrece a sus clientes, que incluyen obligaciones de confidencialidad y seguridad.</p>
<p>A diciembre de 2026, la Agencia de Protección de Datos Personales todavía no ha publicado la lista de países con un nivel adecuado de protección. Cuando la publique, revisaremos esta sección.</p>"""),
            ("Cuánto tiempo los guardamos", """
<ul>
<li><strong>Novedades por correo:</strong> hasta que te des de baja o retires tu consentimiento.</li>
<li><strong>Consultas que no terminan en un proyecto:</strong> hasta 24 meses desde el último contacto. Después las eliminamos.</li>
<li><strong>Clientes y proveedores:</strong> mientras dure la relación y, después, el tiempo que exijan las leyes tributarias y contables, que en Chile suele ser de seis años.</li>
<li><strong>Estadísticas del sitio:</strong> como máximo 14 meses en Google Analytics. Las cookies vencen a los 13 meses.</li>
<li><strong>Datos técnicos de seguridad:</strong> el plazo que fija nuestro proveedor de red para sus registros.</li>
</ul>"""),
            ("Cómo protegemos tus datos", """
<p>Aplicamos medidas proporcionales a lo que tratamos: conexiones cifradas (HTTPS) en todo el sitio, acceso a los datos solo para quienes los necesitan para su trabajo, cuentas de la empresa protegidas y proveedores con estándares reconocidos de seguridad. Si ocurriera una vulneración de seguridad que afecte tus datos, la informaremos según lo que exija la ley.</p>"""),
            ("Tus derechos y cómo ejercerlos", f"""
<p>Puedes pedirnos, en cualquier momento:</p>
<ul>
<li><strong>Acceso:</strong> saber qué datos tuyos tratamos, para qué y de dónde vienen.</li>
<li><strong>Rectificación:</strong> corregir datos inexactos o incompletos.</li>
<li><strong>Supresión:</strong> que borremos tus datos cuando ya no corresponda tratarlos.</li>
<li><strong>Oposición:</strong> que dejemos de tratarlos para un fin. Si se trata de marketing, incluidos los perfiles, basta con pedirlo.</li>
<li><strong>Retirar tu consentimiento</strong>, por ejemplo para dejar de recibir novedades, en cualquier momento. Lo que hicimos antes con tu consentimiento sigue siendo válido.</li>
<li><strong>Portabilidad:</strong> recibir tus datos en un formato estructurado y de uso común.</li>
<li><strong>Bloqueo temporal:</strong> que suspendamos el tratamiento mientras resolvemos una solicitud de rectificación, supresión u oposición.</li>
</ul>
<p>Escríbenos a <a href="mailto:{CORREO}">{CORREO}</a> indicando tu nombre, el correo o domicilio donde quieres la respuesta, los datos o el tratamiento al que se refiere tu solicitud y, si corresponde, los antecedentes que la respalden. Podemos pedirte que acredites tu identidad. Acusaremos recibo y te responderemos dentro de 30 días corridos, plazo que podemos extender una sola vez por otros 30 días si la solicitud lo requiere. Ejercer estos derechos es gratuito.</p>
<p>Si rechazamos tu solicitud o no te respondemos a tiempo, desde el 15 de octubre de 2027 puedes reclamar ante la Agencia de Protección de Datos Personales. Hasta esa fecha rige la <a href="{LEY_19628}" target="_blank" rel="noopener">Ley 19.628</a>, que también te permite recurrir a los tribunales.</p>"""),
            ("Menores de edad", """
<p>Este sitio está pensado para empresas y profesionales. No está dirigido a menores de 14 años y no tratamos a sabiendas sus datos. Si crees que tenemos datos de un menor, escríbenos y los eliminaremos.</p>"""),
            ("Cambios a esta política", f"""
<p>Esta es la versión {VERSION}, vigente desde el {VIGENCIA_TEXTO}. Si la cambiamos, publicaremos aquí la versión nueva con su fecha. Si el cambio es relevante para un tratamiento basado en tu consentimiento, te lo avisaremos.</p>
<p>La redactamos de acuerdo con la Ley 19.628, vigente, y con la Ley 21.719, que la modifica y rige desde el 15 de octubre de 2027 según la <a href="{LEY_21855}" target="_blank" rel="noopener">Ley 21.855</a>.</p>"""),
        ],
    },
    "cookies": {
        "title": "Política de cookies | Just Dev It",
        "h1": "Política de cookies",
        "desc": "Qué cookies usa justdev.it, para qué sirven, cuánto duran y cómo desactivarlas: las de Google Analytics y una preferencia de idioma.",
        "dek": "Usamos pocas: las de Google Analytics, con sus funciones publicitarias, y una preferencia de idioma.",
        "secciones": [
            ("Qué es una cookie", """
<p>Una cookie es un archivo pequeño que un sitio guarda en tu navegador para recordar algo entre una visita y otra. También existen otras formas parecidas de guardar información en el navegador, como el almacenamiento local, que tratamos aquí de la misma forma.</p>"""),
            ("Qué cookies usamos", """
<table>
<thead><tr><th>Nombre</th><th>De quién</th><th>Para qué</th><th>Duración</th></tr></thead>
<tbody>
<tr><td><code>_ga</code></td><td>Google Analytics</td><td>Distinguir visitas para contar usuarios y sesiones.</td><td>13 meses</td></tr>
<tr><td><code>_ga_E47YX9JYCS</code></td><td>Google Analytics</td><td>Mantener el estado de la sesión en las estadísticas del sitio.</td><td>13 meses</td></tr>
<tr><td><code>preferredLanguage</code></td><td>Just Dev It (almacenamiento local)</td><td>Recordar el idioma, solo si lo cambias a inglés. No se envía a ningún servidor.</td><td>Hasta que lo borres</td></tr>
</tbody>
</table>
<p>Las cookies de Google Analytics recién se activan cuando interactúas con la página o pasan unos segundos desde que carga. Las usamos para estadísticas agregadas: qué páginas se leen, desde dónde llegan las visitas y si se usan el formulario o la agenda.</p>
<p>Tenemos activas las funciones publicitarias de Google Analytics (Google Signals). Con ellas, Google suma datos de edad, intereses y uso entre dispositivos de las personas que iniciaron sesión en su cuenta de Google y permitieron los anuncios personalizados, y puede formar públicos de visitantes para anuncios. Para eso, Google puede usar también sus propias cookies, por ejemplo en el dominio doubleclick.net. Nosotros vemos esos datos solo agregados, sin identificar a nadie.</p>
<p>Si abres la agenda de reuniones, se carga Google Calendar, que puede usar sus propias cookies según la <a href="https://policies.google.com/technologies/cookies" target="_blank" rel="noopener">política de Google</a>.</p>"""),
            ("Cookies de publicidad", """
<p>Hoy no usamos píxeles de anuncios de Google Ads, LinkedIn o Meta ni mostramos anuncios a quienes visitaron el sitio. Si más adelante lo hacemos, para anuncios de Just Dev It o de Data Inmobiliaria, te pediremos permiso antes con un aviso en el sitio y lo indicaremos en esta página.</p>"""),
            ("Cómo desactivarlas", """
<p>Puedes bloquear o borrar las cookies en la configuración de tu navegador. El sitio sigue funcionando igual sin ellas. Para dejar de enviar datos a Google Analytics en todos los sitios, puedes instalar el <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">complemento de inhabilitación de Google Analytics</a>. Para que Google no use tu actividad en anuncios personalizados, ajusta tu <a href="https://adssettings.google.com" target="_blank" rel="noopener">configuración de anuncios de Google</a>.</p>
<p>Las usamos en base a nuestro interés legítimo en medir y mejorar el sitio. Si prefieres que no las usemos contigo, también puedes escribirnos a <a href="mailto:joaquin@justdev.it">joaquin@justdev.it</a>.</p>"""),
            ("Más información", f"""
<p>El resto de lo que hacemos con datos personales está en la <a href="/privacidad/">política de privacidad</a>. Esta es la versión {VERSION} de la política de cookies, vigente desde el {VIGENCIA_TEXTO}.</p>"""),
        ],
    },
    "terminos": {
        "title": "Términos de uso del sitio | Just Dev It",
        "h1": "Términos de uso del sitio",
        "desc": "Condiciones de uso de justdev.it: titularidad, contenido informativo, propiedad intelectual, código del blog, marcas de clientes, enlaces y ley aplicable.",
        "dek": "Las reglas para usar este sitio. Los proyectos que contratas se rigen por su propuesta y su contrato.",
        "secciones": [
            ("Quién está detrás del sitio", f"""
<p>justdev.it es el sitio de <strong>Just Dev It SpA</strong>, RUT 77.868.183-8, con domicilio en Las Condes, Santiago, Chile. Puedes escribirnos a <a href="mailto:{CORREO}">{CORREO}</a>. Al usar el sitio aceptas estos términos.</p>"""),
            ("Para qué es este sitio", """
<p>Este sitio presenta nuestros servicios y publica artículos técnicos. Lo que contratas con nosotros se rige por la propuesta y el contrato de cada proyecto, que mandan sobre cualquier descripción general de este sitio.</p>
<p>Los artículos del blog son información general. No son asesoría legal, tributaria ni financiera: si un artículo toca una ley o una norma, revisa tu caso con un profesional antes de decidir.</p>"""),
            ("Propiedad intelectual", """
<p>Los textos, el diseño, las ilustraciones, los videos y la marca Just Dev It son de Just Dev It SpA o de quienes nos licenciaron su uso. Puedes citarlos con un enlace a la fuente.</p>
<p>Puedes copiar y adaptar los fragmentos de código publicados en el blog para tus propios proyectos, sin costo y sin garantía: pruébalos antes de usarlos en producción.</p>"""),
            ("Marcas de terceros", """
<p>Los nombres y logos de clientes, empresas y medios que aparecen en el sitio pertenecen a sus titulares y se muestran solo como referencia. Su presencia no implica que respalden este sitio más allá de la relación que se indica.</p>"""),
            ("Uso permitido", """
<p>No está permitido usar el sitio para fines ilícitos, intentar vulnerar su seguridad, sobrecargarlo con tráfico automatizado ni copiar su contenido de forma masiva para republicarlo como propio.</p>"""),
            ("Enlaces y disponibilidad", """
<p>El sitio enlaza a sitios de terceros, como fuentes oficiales y documentación. No controlamos su contenido ni respondemos por él.</p>
<p>Hacemos lo posible por mantener el sitio disponible y la información al día, pero puede tener interrupciones o contenidos desactualizados. En la medida que la ley lo permite, no respondemos por daños derivados del uso de la información general publicada aquí.</p>"""),
            ("Datos personales", """
<p>Lo que hacemos con tus datos está en la <a href="/privacidad/">política de privacidad</a> y en la <a href="/cookies/">política de cookies</a>.</p>"""),
            ("Ley aplicable y cambios", f"""
<p>Estos términos se rigen por las leyes de Chile. Cualquier controversia se somete a los tribunales ordinarios de justicia de Santiago.</p>
<p>Esta es la versión {VERSION}, vigente desde el {VIGENCIA_TEXTO}. Si los cambiamos, publicaremos aquí la versión nueva con su fecha.</p>"""),
        ],
    },
}
