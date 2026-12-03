---
name: advice-standards
description: "Determina cuándo un producto, una plataforma o una comunicación cruza la línea regulatoria que separa la educación del asesoramiento de inversión que exige el registro como asesor de inversiones. Úsala cuando el usuario pregunte por la definición de asesoramiento de inversión conforme a la Sección 202(a)(11) de la Advisers Act, por si una función fintech o un chatbot de IA constituyen asesoramiento, por la exclusión del editor para boletines o carteras modelo, por la exclusión de lo «solely incidental» del bróker-dealer, por los umbrales y las exenciones de registro de asesores, o por los puertos seguros del DOL de educación frente a asesoramiento. Actívala también cuando los usuarios pregunten 'do I need to register as an investment adviser', 'does this app give investment advice', 'is this tool just education or advice', 'robo-adviser registration' o 'disclaimer language for financial content'. (Para lo que activa una 'recommendation' conforme a la Reg BI, usa reg-bi (plugin reg-bi del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance).)"
---

# Estándares del asesoramiento de inversión y límites regulatorios

Situación regulatoria vigente a junio de 2026 — verifica las fechas de entrada en vigor, los umbrales en dólares y las normas pendientes de tramitación contra fuentes actuales de la SEC/FINRA/FinCEN antes de asesorar.

## Conceptos fundamentales

### La definición legal: Sección 202(a)(11) de la Ley de Asesores de Inversión
Conforme a la Sección 202(a)(11) de la Ley de Asesores de Inversión de 1940 (Investment Advisers Act of 1940) (15 U.S.C. Sección 80b-2(a)(11)), un «asesor de inversiones» es toda persona que, a cambio de una remuneración, se dedica al negocio de asesorar a otros, ya sea directamente o mediante publicaciones o escritos, sobre el valor de los valores negociables o sobre la conveniencia de invertir en ellos, comprarlos o venderlos. La SEC aplica un test de tres condiciones, y todas ellas deben cumplirse:

1. **Condición del asesoramiento (advice prong):** la persona proporciona asesoramiento, consejo, análisis o informes relativos a valores negociables. Se interpreta de forma amplia. Incluye recomendaciones sobre valores concretos, clases de activos, construcción de carteras y la conveniencia de invertir en valores negociables en general.

2. **Condición del negocio (business prong):** el asesoramiento se presta como parte de una actividad empresarial habitual. No exige que asesorar sea la actividad principal de la persona — basta con que sea una actividad habitual y no aislada. La SEC ha declarado que incluso una única instancia de asesoramiento puede satisfacer esta condición si la persona se presenta públicamente como prestadora de servicios de asesoramiento. Véase el Comunicado de la SEC IA-1092 (1987).

3. **Condición de la remuneración (compensation prong):** la persona recibe una remuneración por el asesoramiento. La remuneración se interpreta de forma amplia y no tiene que ser una comisión independiente y directa por los servicios de asesoramiento. Puede incluir comisiones, remuneración basada en transacciones, soft dollars o cualquier beneficio económico recibido en relación con la actividad de asesoramiento. Recibir una remuneración por un servicio empaquetado que incluya asesoramiento satisface esta condición.

Las tres condiciones deben cumplirse. Sin embargo, la SEC aplica cada condición de forma amplia, lo que hace que las exclusiones y los puertos seguros sean críticamente importantes en la práctica.

### El test funcional de la SEC: la sustancia por encima de la forma
La SEC evalúa la cuestión del asesoramiento de forma funcional, no formal. Lo que importa es lo que una persona o una plataforma hace realmente, no cómo etiqueta sus servicios. Llamar a un servicio «educación», «información» o «herramientas» no lo inmuniza frente a su calificación como asesoramiento de inversión si el contenido de la comunicación es de naturaleza asesora. Véase SEC v. Capital Gains Research Bureau, Inc., 375 U.S. 180 (1963) (que establece el propósito amplio y remedial de la Advisers Act).

Indicadores clave que considera la SEC:
- Si la comunicación está adaptada a la situación financiera concreta del individuo
- Si incluye una recomendación o sugerencia de adoptar una acción concreta
- Si un destinatario razonable la entendería como una llamada a la acción respecto de una transacción con valores negociables
- Si el prestador ejerce discrecionalidad o juicio en nombre del cliente
- El grado de personalización existente

### La exclusión de lo «solely incidental» para los bróker-dealers: Sección 202(a)(11)(C)
Los bróker-dealers quedan excluidos de la definición de asesor de inversiones conforme a la Sección 202(a)(11)(C) si sus servicios de asesoramiento son «solely incidental» (meramente accesorios) al desarrollo de su actividad de corretaje y no reciben «special compensation» (remuneración especial) por el asesoramiento. Deben cumplirse ambas condiciones.

**Solely incidental** significa que el asesoramiento se presta en relación con la actividad principal del bróker-dealer —la ejecución de transacciones con valores negociables— y razonablemente vinculado a ella. Si un bróker-dealer se presenta públicamente como prestador de planificación financiera, servicios de asesoramiento de inversión o gestión de activos como servicio diferenciado, es probable que el asesoramiento no sea solely incidental.

**Special compensation** significa una remuneración separada e identificable por el componente de asesoramiento, distinta de las comisiones de corretaje estándar. Las comisiones basadas en el patrimonio, las comisiones globales (wrap fees), las comisiones de planificación financiera y los cargos de asesoramiento separados constituyen todos ellos remuneración especial.

**Interacción con la Regulation Best Interest:** la adopción de la Reg BI en 2019 (Regla 15l-1 de la SEC, 17 CFR 240.15l-1) no eliminó la exclusión de lo solely incidental, pero elevó significativamente el estándar de conducta aplicable a las recomendaciones de los bróker-dealers. Incluso cuando el asesoramiento es solely incidental, los bróker-dealers deben ahora satisfacer la Obligación de Cuidado (Care Obligation), la Obligación de Revelación (Disclosure Obligation), la Obligación de Conflictos de Interés (Conflict of Interest Obligation) y la Obligación de Cumplimiento (Compliance Obligation) de la Reg BI al formular recomendaciones. El efecto práctico es que la exclusión de lo solely incidental ofrece menos refugio regulatorio del que ofrecía bajo el anterior estándar de idoneidad.

### La exclusión del editor: Sección 202(a)(11)(D)
La Sección 202(a)(11)(D) excluye de la definición de asesor de inversiones al «editor de cualquier periódico auténtico, revista de noticias o publicación empresarial o financiera de circulación general y regular». La SEC y los tribunales han interpretado esta exclusión a través del marco de Lowe v. SEC, 472 U.S. 181 (1985):

- La publicación debe ser de **circulación general y regular** — está disponible para el público en general (o para una amplia base de suscriptores), no adaptada a clientes individuales.
- El asesoramiento debe ser **impersonal** — no pretende adaptar el asesoramiento de inversión a las necesidades, los objetivos o las circunstancias concretas de destinatarios específicos.
- La publicación debe ser **auténtica (bona fide)** — no es una publicación ficticia utilizada como vehículo para prestar servicios de asesoramiento personalizados.

Las carteras modelo, los boletines, los comentarios de mercado y la investigación de inversión publicados para un público general sin adaptación individual suelen cumplir los requisitos. No obstante, si el editor también presta asesoramiento personalizado de seguimiento, revisiones individuales de carteras o recomendaciones adaptadas a suscriptores concretos, la exclusión se pierde para esas comunicaciones.

### El detonante de la «recomendación» conforme a la Regulation Best Interest
(La skill **reg-bi** —plugin reg-bi del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance— es la que desarrolla por completo qué activa una recomendación; este resumen se incluye únicamente porque el límite de la recomendación es paralelo al límite del asesoramiento.) Conforme a la Reg BI, las obligaciones de un bróker-dealer se activan cuando formula una «recomendación» a un cliente minorista. La SEC declinó definir «recomendación» con una regla taxativa y en su lugar aplica un test de hechos y circunstancias derivado de la guía previa de FINRA (en particular, la Nota Regulatoria 11-02 de FINRA y el marco de la antigua regla de idoneidad).

Una comunicación es una recomendación si, atendiendo a su contenido, su contexto y su forma de presentación, una persona razonable en la posición del cliente la vería como una **vía de actuación sugerida** o una **llamada a la acción**. Entre los factores se incluyen:
- Si la comunicación está **razonablemente individualizada** respecto del cliente en lugar de ser de naturaleza general
- Si recomienda un **valor negociable o una estrategia de inversión concreta** que implique valores negociables
- Si la comunicación es una **sugerencia explícita o implícita** de comprar, vender, mantener o adoptar una estrategia determinada
- El **grado de adaptación** — cuanto mayor sea la adaptación, más probable es que exista una recomendación
- Si el bróker-dealer ha **señalado específicamente** determinados valores o estrategias dentro de un conjunto más amplio

Las comunicaciones puramente educativas, los comentarios generales de mercado o las respuestas a órdenes no solicitadas generalmente no constituyen recomendaciones. No obstante, incluso las comunicaciones generales pueden convertirse en recomendaciones según el contexto — por ejemplo, si se envían a un subconjunto específico de clientes en función de los perfiles de sus cuentas.

### La planificación financiera y la línea del asesoramiento
La planificación financiera —incluida la planificación de la jubilación, la planificación patrimonial, la planificación fiscal y el análisis de flujos de caja— puede cruzar la línea hacia el asesoramiento de inversión cuando incluye recomendaciones sobre la inversión en valores negociables. La SEC ha declarado que un planificador financiero que recomienda valores negociables concretos, asignaciones de activos que impliquen valores negociables o estrategias para invertir en valores negociables está prestando asesoramiento de inversión en el sentido de la Sección 202(a)(11). Véase el Comunicado de la SEC IA-1092.

La distinción crítica:
- **La planificación financiera que no implica asesoramiento sobre valores negociables** (por ejemplo, elaboración de presupuestos, gestión de deudas, análisis de seguros, preparación de declaraciones de la renta) no exige, por sí misma, el registro como asesor de inversiones.
- **La planificación financiera que incluye recomendaciones sobre valores negociables** — aunque el asesoramiento sobre valores negociables sea un componente pequeño de un plan financiero más amplio — activa la definición de la Advisers Act.

Muchos estados exigen que los planificadores financieros se registren como asesores de inversiones si se presentan públicamente como prestadores de servicios de planificación financiera, incluso sin recomendaciones específicas sobre valores negociables, sobre la base de que el público espera razonablemente que los planificadores financieros asesoren sobre valores negociables.

### El asesoramiento automatizado (robo-advice) y las herramientas digitales
La SEC ha abordado los programas digitales de asesoramiento de inversión en varios comunicados, en particular en la actualización de guía de febrero de 2017 «Robo-Advisers» (IM Guidance Update n.º 2017-02). Principios clave:

- **La construcción y la gestión algorítmica de carteras constituyen asesoramiento de inversión.** Si una herramienta digital recopila información sobre la situación financiera, los objetivos y la tolerancia al riesgo de un inversor y, a continuación, proporciona una asignación de cartera recomendada o recomendaciones sobre valores concretos, está prestando asesoramiento de inversión conforme a la Sección 202(a)(11). El hecho de que el asesoramiento lo genere un algoritmo en lugar de una persona no altera el análisis.

- **Se exige registro.** Los robo-advisers deben registrarse como asesores de inversiones (u operar bajo el paraguas de un asesor de inversiones registrado) y cumplir todas las obligaciones fiduciarias de la Advisers Act.

- **Obligaciones de revelación.** Los robo-advisers deben revelar con claridad las limitaciones de sus algoritmos, el alcance de sus servicios de asesoramiento, los conflictos de interés (por ejemplo, fondos propios, reparto de ingresos) y el hecho de que el asesoramiento se genera algorítmicamente.

- **Idoneidad de los algoritmos.** El asesor debe asegurarse de que su algoritmo produce un asesoramiento idóneo y que redunda en el mejor interés del cliente, y debe supervisar de forma continua el rendimiento y los resultados del algoritmo.

- **Simples herramientas frente a servicios de asesoramiento:** una herramienta que ofrece contenido educativo general —como una calculadora de ahorro para la jubilación, un ilustrador del interés compuesto o un cuestionario general de asignación de activos que no recomienda valores concretos— puede no constituir asesoramiento de inversión. Pero en cuanto la herramienta genera recomendaciones personalizadas vinculadas a los datos introducidos por el usuario, es probable que cruce la línea.

### Puertos seguros de educación frente a asesoramiento (Boletín Interpretativo 96-1 del DOL)
El Boletín Interpretativo 96-1 del Departamento de Trabajo (29 CFR 2509.96-1) establece puertos seguros para la educación en materia de inversión en el contexto de los planes de jubilación de ERISA. Aunque este boletín se refiere a la condición fiduciaria conforme a ERISA y no a la Advisers Act, su marco se cita ampliamente y ejerce influencia. El boletín identifica cuatro categorías de educación que no constituyen «asesoramiento de inversión» conforme a la Sección 3(21)(A)(ii) de ERISA:

1. **Información sobre el plan:** información general sobre el plan, sus opciones de inversión, las ventajas de participar y los efectos de los cambios en las aportaciones.

2. **Conceptos financieros y de inversión generales:** información sobre principios generales de inversión como riesgo y rentabilidad, diversificación, promedio del coste en dólares (dollar cost averaging), interés compuesto e inversión con ventajas fiscales. Esta educación no constituye asesoramiento siempre que no esté vinculada a alternativas de inversión concretas disponibles en el plan.

3. **Modelos de asignación de activos:** modelos hipotéticos de asignación de activos —incluidos gráficos circulares y carteras modelo basados en supuestos sobre tolerancia al riesgo, horizonte temporal y objetivos de inversión— que se presentan como ejemplos educativos y no como recomendaciones individualizadas. Los modelos deben ir acompañados de revelaciones que indiquen que son hipotéticos, que los partícipes deben considerar sus circunstancias individuales y que existen otras opciones de inversión disponibles.

4. **Materiales de inversión interactivos:** cuestionarios, hojas de trabajo, programas informáticos y herramientas similares que permitan a los partícipes estimar los ingresos futuros de jubilación, evaluar su tolerancia al riesgo o modelizar escenarios hipotéticos de inversión, siempre que los materiales se basen en teorías de inversión generalmente aceptadas y no recomienden opciones de inversión concretas del plan.

El límite crítico: en cuanto una comunicación pasa de la educación general a una **recomendación concreta para una persona concreta** basada en sus circunstancias particulares, se convierte en asesoramiento.

### Asesoramiento impersonal frente a asesoramiento personal
Varios marcos regulatorios distinguen entre asesoramiento impersonal (asesoramiento no adaptado a circunstancias individuales) y asesoramiento personal (asesoramiento adaptado a una persona concreta):

- **Federal:** la exclusión del editor conforme a la Sección 202(a)(11)(D) es la principal excepción federal para el asesoramiento impersonal. Además, la Sección 203A(b) y las reglas relacionadas disponen que determinados asesores que prestan asesoramiento impersonal mediante publicaciones pueden quedar exentos de los requisitos de registro estatal.

- **Estatal:** muchos estados tienen excepciones o cargas regulatorias reducidas para el asesoramiento impersonal. Por ejemplo, algunos estados eximen del registro a las personas cuyo asesoramiento se limita a asesoramiento impersonal difundido mediante publicaciones de circulación general, siempre que no mantengan relaciones con clientes individuales.

- **Carteras modelo y boletines:** una cartera modelo publicada para todos los suscriptores sin adaptación individual es, en general, asesoramiento impersonal. Pero una cartera modelo que se ajusta a la tolerancia al riesgo, la situación fiscal o los objetivos financieros de un suscriptor concreto se convierte en asesoramiento personal.

La línea se desplaza cuando existe **cualquier individualización** — responder a la pregunta concreta de una persona sobre su cartera, adaptar un modelo a sus circunstancias o prestar orientación de seguimiento basada en su situación financiera.

### El contenido generado por IA y el límite del asesoramiento
La SEC y FINRA se han centrado cada vez más en el contenido generado por IA en el contexto de los servicios financieros:

- **Alertas y declaraciones de la SEC sobre riesgos de la IA (emitidas entre 2023 y 2025; vigentes a junio de 2026):** la SEC ha advertido de que las herramientas de IA que ofrecen sugerencias de inversión personalizadas a inversores minoristas pueden constituir asesoramiento de inversión, con independencia de los avisos legales, y su División de Exámenes ha identificado el asesoramiento impulsado por IA como prioridad de examen. Ten en cuenta que la propuesta de la SEC de julio de 2023 sobre analítica de datos predictivos se retiró en junio de 2025 sin llegar a adoptarse, por lo que rige el test funcional de la Sección 202(a)(11) —y no una regla específica sobre IA—; verifica la agenda normativa vigente. Los avisos que declaran «esto no es asesoramiento de inversión» no prevalecen sobre el test funcional: si el contenido es funcionalmente asesor, es asesor.

- **Nota Regulatoria 24-09 de FINRA (2024):** FINRA abordó el uso de la IA en las comunicaciones de los bróker-dealers, señalando que el contenido generado por IA y distribuido a clientes está sujeto a los mismos requisitos de supervisión y cumplimiento que el contenido generado por personas. Si una herramienta de IA genera una comunicación que constituye una recomendación, la firma debe garantizar el cumplimiento de la Reg BI.

- **La conducta por encima de los avisos legales:** tanto la SEC como FINRA han subrayado que los avisos legales no determinan la condición regulatoria. Si un chatbot de IA analiza la situación financiera de un usuario y sugiere acciones de inversión concretas, declarar «esto es solo a efectos informativos» no impide que la comunicación se califique como asesoramiento o recomendación. Rige el test funcional.

- **Obligaciones de supervisión:** las firmas que utilizan herramientas de IA deben disponer de sistemas de supervisión razonablemente diseñados para garantizar que los resultados generados por IA cumplen las leyes de valores aplicables, incluida la Advisers Act y la Reg BI. Las firmas no pueden delegar sus obligaciones de cumplimiento en un algoritmo.

### Detonantes del registro estatal
El registro de asesores de inversiones opera tanto a nivel federal como estatal:

- **Registro federal:** exigido a los asesores con 100 millones de dólares o más en activos regulados bajo gestión (AUM), o a los asesores de sociedades de inversión registradas, entre otras categorías. Véanse la Sección 203A de la Advisers Act y la Regla 203A-1 de la SEC.

- **Registro estatal:** exigido a los asesores con menos de 100 millones de dólares de AUM que no cumplan los requisitos para el registro federal. El registro estatal se rige por las leyes de valores de cada estado (a menudo inspiradas en la Uniform Securities Act).

- **Exenciones de registro (posteriores a Dodd-Frank):** la antigua exención para asesores privados de la Sección 203(b)(3) «menos de 15 clientes» fue derogada por la Ley Dodd-Frank en 2010. El marco federal vigente establece en su lugar: la **exención para asesores de fondos privados** (Sección 203(m) y Regla 203(m)-1 — los asesores que asesoran exclusivamente a fondos privados con menos de 150 millones de dólares de AUM de fondos privados estadounidenses son «asesores de informes exentos» (exempt reporting advisers) que aun así deben presentar un Formulario ADV reducido); la **exención para asesores de fondos de capital riesgo** (Sección 203(l), también con condición de informes exentos); y la **exención para asesores privados extranjeros** (Sección 202(a)(30) — sin lugar de negocio en EE. UU., menos de 15 clientes estadounidenses e inversores de fondos privados, menos de 25 millones de dólares atribuibles a ellos y sin presentarse públicamente como asesor). Muchos estados mantienen sus propias exenciones de minimis (habitualmente 5 clientes o menos en el estado), pero los umbrales varían.

- **El test del «lugar de negocio» (place of business):** conforme a la NASAA y a la mayoría de las leyes estatales, las obligaciones de registro de un asesor se determinan por dónde tiene un «lugar de negocio» y dónde se encuentran sus clientes. Un asesor con un lugar de negocio en un estado generalmente debe registrarse en ese estado. Un asesor sin lugar de negocio en un estado puede quedar exento conforme a las reglas de minimis del estado si tiene menos de un número determinado de clientes en ese estado (habitualmente 5 o 6 en un periodo de 12 meses).

- **Presencia en internet y digital:** las cartas de no objeción (no-action letters) de la SEC sobre asesores de inversión en internet (por ejemplo, la carta del personal de la SEC de 2002 a la NASAA) ofrecen alguna orientación sobre cuándo un sitio web o una herramienta digital crea un «lugar de negocio» en un estado, pero esta área sigue sin resolverse, sobre todo para las herramientas impulsadas por IA que pueden interactuar con usuarios en los 50 estados.

## Ejemplos resueltos

### Ejemplo 1: aplicación fintech que ofrece sugerencias de cartera personalizadas sin registro como asesor de inversiones
**Supuesto:** una startup fintech lanza una aplicación móvil llamada «InvestSmart». Los usuarios completan un cuestionario sobre su edad, ingresos, tolerancia al riesgo, objetivos de inversión y cartera actual. El algoritmo de la aplicación genera entonces una asignación de cartera recomendada concreta — por ejemplo, «Según tu perfil, recomendamos un 60 % en fondos índice de renta variable estadounidense, un 25 % en bonos de grado de inversión, un 10 % en renta variable internacional y un 5 % en alternativos» — junto con tickers de fondos concretos (por ejemplo, VTI, BND, VXUS). La aplicación no cobra una comisión de asesoramiento, sino que monetiza mediante el pago por flujo de órdenes (payment for order flow) y el reparto de ingresos con las gestoras de fondos. Las condiciones de servicio de la aplicación declaran: «InvestSmart no presta asesoramiento de inversión».

**Problemas de cumplimiento:**
1. **Condición del asesoramiento — cumplida.** La aplicación ofrece recomendaciones personalizadas sobre valores concretos (fondos índice identificados por su ticker) adaptadas a la situación financiera, los objetivos y la tolerancia al riesgo del individuo. Esto es asesoramiento sobre la «conveniencia de invertir en valores negociables» conforme a la Sección 202(a)(11).
2. **Condición del negocio — cumplida.** La aplicación se ofrece como un servicio habitual y continuo al público. No es un caso aislado.
3. **Condición de la remuneración — cumplida.** Aunque la aplicación no cobra una comisión de asesoramiento directa, recibe beneficios económicos (pago por flujo de órdenes, reparto de ingresos) en relación con la actividad de asesoramiento. La condición de la remuneración se satisface.
4. **El aviso legal es irrelevante.** El aviso legal de las condiciones de servicio no prevalece sobre el análisis funcional. La SEC aplica un test de sustancia sobre forma.
5. **Exclusión del editor — no disponible.** El asesoramiento está personalizado para cada usuario, no es asesoramiento impersonal de circulación general.

**Análisis:** InvestSmart opera como un asesor de inversiones no registrado, en infracción de la Sección 203(a) de la Advisers Act. La aplicación debe registrarse como asesor de inversiones (o asociarse con un asesor registrado), adoptar políticas de cumplimiento conforme a la Regla 206(4)-7, entregar el Formulario ADV a los usuarios, satisfacer los deberes fiduciarios y revelar sus conflictos de interés (en particular, los acuerdos de pago por flujo de órdenes y de reparto de ingresos, que crean incentivos para recomendar unos fondos frente a otros). La empresa también se enfrenta a posibles requisitos de registro estatal en todos los estados donde se encuentren sus usuarios.

### Ejemplo 2: plataforma de contenidos que cruza de la educación al asesoramiento
**Supuesto:** un sitio web de educación financiera, «MoneyLearn», publica artículos, vídeos y cursos sobre conceptos de inversión —diversificación, interés compuesto, cómo leer estados financieros y explicaciones generales de distintas clases de activos—. El contenido está disponible para todos los usuarios sin personalización. Con el tiempo, MoneyLearn añade una función de «Revisión de cartera»: los usuarios pueden introducir sus posiciones actuales y la plataforma ofrece un análisis personalizado que identifica «huecos» en su asignación y sugiere clases de activos o fondos concretos que añadir. MoneyLearn también lanza un nivel premium en el que los suscriptores pueden enviar preguntas y recibir respuestas individualizadas del equipo editorial sobre sus carteras concretas.

**Problemas de cumplimiento:**
1. **El contenido educativo original — no es asesoramiento.** Los artículos y cursos generales sobre conceptos de inversión, disponibles para todos los usuarios, constituyen educación financiera. Son impersonales, no están adaptados y encajan tanto en la exclusión del editor como en los puertos seguros del Boletín Interpretativo 96-1 del DOL para conceptos financieros y de inversión generales.
2. **La función de Revisión de cartera — probablemente asesoramiento.** La función recopila información individualizada (las posiciones del usuario) y ofrece recomendaciones personalizadas (huecos concretos que cubrir, fondos concretos que considerar). Esto es funcionalmente idéntico a lo que hace un asesor de inversiones humano y satisface las tres condiciones del test de la Sección 202(a)(11) si MoneyLearn recibe cualquier forma de remuneración (por ejemplo, cuotas de suscripción, ingresos publicitarios, comisiones de afiliación por recomendar fondos).
3. **Las preguntas y respuestas premium — asesoramiento.** Las respuestas individualizadas a preguntas concretas sobre la cartera de un suscriptor son asesoramiento de inversión paradigmático. No pueden acogerse a la exclusión del editor porque son personales, no impersonales.

**Análisis:** MoneyLearn cruzó la línea de la educación al asesoramiento cuando introdujo las funciones de Revisión de cartera y de preguntas y respuestas premium. La empresa debería (a) registrarse como asesor de inversiones y cumplir la Advisers Act, (b) reestructurar las funciones para eliminar la individualización (por ejemplo, ofrecer solo modelos generales de asignación de activos con los avisos oportunos conforme al puerto seguro del Boletín Interpretativo 96-1 del DOL) o (c) asociarse con un asesor de inversiones registrado que asuma la función de asesoramiento y las obligaciones fiduciarias. El contenido educativo puede continuar sin registro, pero debe separarse claramente de las funciones de asesoramiento.

### Ejemplo 3: bróker-dealer que utiliza puntos de conversación generados por IA y que constituyen recomendaciones
**Supuesto:** un bróker-dealer registrado despliega una herramienta interna de IA que genera «temas para iniciar la conversación» de cara al cliente para sus representantes registrados. Antes de una reunión con el cliente, el representante introduce el perfil de la cuenta del cliente (posiciones, puntuación de riesgo, actividad reciente, objetivos declarados). La herramienta de IA produce un conjunto de puntos de conversación adaptados, como: «Dada la tolerancia al riesgo moderada del cliente y su fecha de jubilación próxima, considera hablar de un giro desde renta variable de crecimiento hacia acciones que pagan dividendos y fondos de bonos de grado de inversión. Opciones concretas: DVY, SCHD, AGG». El departamento de cumplimiento de la firma ha revisado la metodología general de la herramienta de IA, pero no revisa previamente los resultados individuales. La firma clasifica la herramienta como «ayuda a la productividad» y no como motor de recomendaciones.

**Problemas de cumplimiento:**
1. **Recomendación conforme a la Reg BI — sí.** Los puntos de conversación generados por IA están adaptados al perfil del cliente concreto y sugieren valores concretos. Si el representante registrado comunica estas sugerencias al cliente, la comunicación constituye una recomendación conforme al test de hechos y circunstancias de la Reg BI. Una persona razonable en la posición del cliente vería «considera cambiar a DVY, SCHD, AGG» como una llamada a la acción.
2. **La clasificación de la firma es irrelevante.** Llamar a la herramienta «ayuda a la productividad» no altera el análisis regulatorio. La SEC aplica un test funcional. Si el resultado de la herramienta es una recomendación, está sujeto a la Reg BI.
3. **Fallo de supervisión.** Conforme a la Obligación de Cumplimiento de la Reg BI y a las Reglas 3110 y 3120 de FINRA, la firma debe establecer y mantener un sistema de supervisión razonablemente diseñado para garantizar el cumplimiento. No revisar previamente los resultados generados por IA que se utilizan en comunicaciones con clientes es una deficiencia de supervisión. La firma es responsable del contenido de los resultados de la IA igual que lo sería de las recomendaciones de un analista humano.
4. **Obligación de Cuidado.** Conforme a la Obligación de Cuidado de la Reg BI, la firma y sus representantes deben tener una base razonable para la recomendación, considerar el perfil de inversión del cliente y asegurarse de que la recomendación redunda en el mejor interés del cliente. La firma debe validar que las recomendaciones de la IA cumplen este estándar, lo que exige una revisión sustantiva de la lógica y los resultados del algoritmo.
5. **Obligación de Conflictos de Interés.** Si la herramienta de IA tiene más probabilidades de recomendar productos propios, socios de reparto de ingresos o productos con comisiones más altas, la firma tiene un conflicto de interés que debe identificar, revelar y mitigar o eliminar conforme a la Reg BI.

**Análisis:** la firma debe tratar los resultados de la herramienta de IA como recomendaciones sujetas a todos los requisitos de la Reg BI. Esto significa: (a) implantar una revisión de supervisión previa o simultánea de los puntos de conversación generados por IA antes de que lleguen a los clientes, (b) validar el algoritmo de IA frente a los estándares de base razonable, especificidad al cliente y cuantitativo de la Obligación de Cuidado, (c) identificar y abordar los conflictos incorporados al diseño del algoritmo, (d) formar a los representantes registrados en que las sugerencias generadas por IA son recomendaciones que exigen el cumplimiento de la Reg BI y (e) mantener registros de los resultados de la IA y del proceso de revisión de supervisión conforme a la Regla 17a-4 de la SEC y a los requisitos de conservación de registros de FINRA.

## Errores frecuentes
- **Confiar en los avisos legales para evitar la condición de asesor.** «Esto no es asesoramiento de inversión» no prevalece sobre el test funcional. Si el fondo es asesor, el aviso carece de sentido a efectos regulatorios.
- **Suponer que «gratis» significa que no hay remuneración.** La condición de la remuneración se satisface con cualquier beneficio económico, incluida la remuneración indirecta como los ingresos publicitarios, las comisiones de afiliación, el pago por flujo de órdenes, la monetización de datos o los ingresos basados en comisiones.
- **Tratar el asesoramiento algorítmico de forma distinta al asesoramiento humano.** La SEC ha dejado claro que el medio de prestación (persona, algoritmo o IA) no altera el análisis. Si una máquina proporciona recomendaciones personalizadas sobre valores negociables, es asesoramiento de inversión.
- **Confundir educación con asesoramiento.** La educación se convierte en asesoramiento en el momento en que se individualiza — cuando pasa de «estos son los principios generales de la diversificación» a «según tu situación, deberías tener más bonos».
- **Ignorar el registro estatal.** El registro federal no desplaza los requisitos estatales de presentación de avisos, y los asesores por debajo del umbral federal de AUM deben registrarse a nivel estatal. Las plataformas digitales que atienden a usuarios de todo el país pueden activar el registro en varios estados.
- **Suponer que la exclusión de lo solely incidental es una exención general para los bróker-dealers.** La exclusión exige tanto que el asesoramiento sea solely incidental respecto del corretaje COMO que no exista remuneración especial. Los bróker-dealers que ofrecen planificación financiera, cuentas de asesoramiento o programas wrap normalmente no cumplen los requisitos.
- **No supervisar los resultados de la IA.** Las firmas no pueden desplegar herramientas de IA que generen contenido de cara al cliente sin procedimientos de revisión de supervisión. La responsabilidad regulatoria no se transfiere al algoritmo.
- **Pasar por alto el estándar de «presentarse públicamente» (holding out).** Aunque una persona aún no haya prestado asesoramiento, presentarse públicamente como asesor de inversiones (mediante marketing, cargos o descripciones de servicios) puede activar los requisitos de registro y la condición del negocio.
- **Confundir los puertos seguros educativos de ERISA con el análisis de la Advisers Act.** El Boletín Interpretativo 96-1 del DOL rige la condición fiduciaria conforme a ERISA, no el registro conforme a la Advisers Act. Los marcos se solapan conceptualmente, pero son jurídicamente distintos.
- **Considerar que las carteras modelo siempre son seguras.** Las carteras modelo publicadas para un público general pueden acogerse a la exclusión del editor, pero las carteras modelo adaptadas a clientes individuales o ajustadas en función de datos específicos del cliente son asesoramiento personal.

## Referencias cruzadas
- **fiduciary-standards** (Estándares fiduciarios, incluida en esta biblioteca): los deberes fiduciarios que se activan una vez establecida la condición de asesor
- **reg-bi** (plugin reg-bi del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): las obligaciones de la Regulation Best Interest (Reg BI) aplicables a las recomendaciones de los bróker-dealers
- **investment-suitability** (plugin investment-suitability del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): el marco de análisis de idoneidad que subyace tanto al asesoramiento como a las recomendaciones
- **advertising-compliance** (plugin advertising-compliance del catálogo original, no incluida en esta biblioteca; originalmente en el plugin compliance): las reglas que rigen cómo se comercializan los servicios de asesoramiento y de corretaje
- **conflicts-of-interest** (Conflictos de interés, incluida en esta biblioteca): la identificación y la gestión de los conflictos que surgen en las relaciones de asesoramiento y de corretaje
- **private-placements** (Colocaciones privadas y ofertas exentas, incluida en esta biblioteca): las ofertas exentas y las estructuras de fondos privados (3(c)(1)/3(c)(7)) que gestionan los asesores de fondos privados y los asesores de informes exentos

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
