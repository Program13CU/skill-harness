---
name: account-transfers
description: "Procesa y gestiona transferencias de cuentas entre entidades financieras y dentro de una misma entidad. Úsala cuando haya que tramitar 'ACAT transfers' totales o parciales entre bróker-dealers, resolver 'ACAT rejection codes' o los plazos de la Regla 11870 de FINRA, configurar transferencias no ACAT ('Fund/SERV', 'DTC free delivery', 'physical certificates'), procesar 'internal journal entries', gestionar 'retirement rollovers' o 'Roth conversions' con la información fiscal adecuada, transmitir la base de coste conforme a la Sección 6045A del IRC, mover los activos de una persona fallecida a sus beneficiarios con el 'date-of-death step-up', o conciliar 'residual credits' y 'fractional shares' una vez completada la transferencia."
---

# Transferencias de cuentas

## Conceptos fundamentales

### Sistema de transferencia ACAT
El Servicio Automatizado de Transferencia de Cuentas de Clientes (Automated Customer Account Transfer Service, ACATS) lo opera la National Securities Clearing Corporation (NSCC) de DTCC y ofrece un mecanismo normalizado y automatizado para transferir cuentas de clientes entre bróker-dealers y bancos. ACATS es el sistema principal para transferir cuentas de corretaje en Estados Unidos y se rige por la Regla 11870 de FINRA (Customer Account Transfer Contracts, contratos de transferencia de cuentas de clientes).

**Cómo funciona ACATS — el ciclo de vida de la transferencia:**

1. **Inicio de la transferencia (día 0)** — El cliente firma un Formulario de Inicio de Transferencia (Transfer Initiation Form, TIF) que autoriza la transferencia. La firma receptora presenta la solicitud de transferencia a través de ACATS, especificando si la transferencia es total o parcial y detallando los activos que se van a transferir.
2. **Validación (días 1-3)** — La firma entregadora recibe la solicitud de transferencia y dispone de 3 días hábiles para validar la información de la cuenta y las posiciones de los activos. La firma entregadora debe verificar la identidad del cliente, el número de cuenta, el SSN/TIN y los activos indicados en la solicitud. Si la información coincide, la firma entregadora valida la solicitud. Si hay discrepancias, la firma entregadora puede rechazar la solicitud con un código de rechazo específico.
3. **Transferencia de activos (días 4-6)** — Una vez validada, la firma entregadora debe transferir los activos de la cuenta en un plazo de 3 días hábiles (6 días hábiles en total desde el inicio). ACATS coordina la liquidación de los valores entre las firmas a través de NSCC. Los saldos de efectivo se transfieren mediante el sistema de transferencias de la Reserva Federal o la liquidación de NSCC.
4. **Tramitación de residuales (días 7 y siguientes)** — Una vez completada la transferencia principal, la firma entregadora tramita las partidas residuales: dividendos o intereses devengados pero aún no pagados, acciones fraccionarias (que normalmente se liquidan y se envían como crédito residual), productos de reorganizaciones societarias y cualquier otra partida que no pudiera transferirse en la fecha de liquidación principal.

**ACAT total frente a ACAT parcial:**
- Una **ACAT total** transfiere la cuenta completa: todas las posiciones, el efectivo y las características de la cuenta. La firma entregadora cierra la cuenta una vez completada la transferencia. Las ACAT totales son el tipo de transferencia más habitual y el que más se beneficia de la automatización.
- Una **ACAT parcial** transfiere únicamente posiciones y/o importes de efectivo determinados. La cuenta permanece abierta en la firma entregadora con las posiciones restantes. Las ACAT parciales exigen que la firma receptora especifique exactamente qué posiciones y qué cantidades se van a transferir. Se utilizan cuando un cliente quiere consolidar posiciones concretas, cuando algunos activos no son elegibles para ACAT o cuando el cliente mantiene cuentas en ambas firmas.

**Activos elegibles y no elegibles para ACAT:**
- **Elegibles:** renta variable (acciones ordinarias, acciones preferentes, ADR), renta fija (bonos corporativos, bonos municipales, valores del Tesoro), opciones (opciones cotizadas, que se transfieren con la asignación de la posición de la Options Clearing Corporation), fondos de inversión (si el fondo está disponible en la plataforma de la firma receptora), ETF, fondos de inversión de tipo unit investment trust y saldos de efectivo.
- **No elegibles o restringidos:** productos propios de la firma entregadora (fondos de inversión propios, notas estructuradas), sociedades comanditarias y programas de participación directa (que a menudo exigen transferencia manual), rentas vitalicias (que se transfieren directamente entre aseguradoras, no a través de ACATS), certificados físicos custodiados fuera de DTC, depósitos bancarios (CD y cuentas de depósito en el mercado monetario a nivel bancario), inversiones alternativas (fondos de cobertura y capital privado, que se transfieren por cesión o por reembolso y nueva suscripción), cuentas de planes 529 y determinados valores extranjeros no custodiados en DTC.

Cuando una ACAT total se topa con activos no elegibles, esos activos permanecen en la firma entregadora en una cuenta residual mientras se transfieren todos los elegibles. La firma receptora y el cliente deben coordinar entonces la transferencia manual de los activos no elegibles, o el cliente debe decidir si los liquida.

**Formulario de Inicio de Transferencia (TIF):**
El TIF es la autorización escrita del cliente para la transferencia. Debe incluir: nombre del cliente, SSN/TIN, número de cuenta en la firma entregadora, número de cuenta en la firma receptora, tipo de transferencia (total o parcial) y, en las transferencias parciales, los activos y cantidades concretos que se van a transferir. Se exige la firma del cliente en el TIF. Muchas firmas aceptan ya firmas electrónicas en los TIF. La firma receptora conserva el TIF como parte de los registros de la cuenta y debe exhibirlo ante requerimiento regulatorio.

**Responsabilidades de la firma receptora:**
- Obtener del cliente el TIF firmado
- Presentar la solicitud de transferencia ACATS dentro del día hábil siguiente a la recepción del TIF completo
- Asegurarse de que la cuenta está abierta y correctamente registrada en la firma receptora antes de presentar la solicitud de transferencia
- Vigilar el estado de la transferencia e informar del avance al cliente
- Conciliar los activos recibidos con la transferencia esperada e investigar las discrepancias
- Tramitar los créditos residuales a medida que llegan de la firma entregadora

**Responsabilidades de la firma entregadora (Regla 11870 de FINRA):**
- Validar o rechazar la solicitud de transferencia en un plazo de 3 días hábiles; la firma entregadora no puede retrasar ni denegar injustificadamente una solicitud de transferencia válida
- Completar la transferencia de los activos en los 3 días hábiles siguientes a la validación (6 días hábiles en total)
- Tramitar y remitir con prontitud las partidas residuales (dividendos, intereses, productos de acciones fraccionarias) después de la transferencia
- Facilitar la información de la base de coste de los valores transferidos según lo exigido por la normativa del IRS
- No cobrar comisiones injustificadas por las transferencias de cuentas (FINRA prohíbe las comisiones diseñadas para disuadir de transferir)

### Transferencias no ACAT
No todos los movimientos de activos entre firmas utilizan el sistema ACATS. Las transferencias no ACAT se emplean para activos no elegibles para ACATS, para transferencias entre entidades que no participan en ACATS y en situaciones en las que otros mecanismos de transferencia resultan más adecuados.

**Transferencias directas de fondos de inversión (NSCC Fund/SERV):**
Las participaciones de fondos de inversión pueden transferirse entre firmas a través del sistema Fund/SERV de NSCC sin pasar por ACATS. Se usa habitualmente cuando la firma receptora tiene una relación directa con la gestora del fondo. Las transferencias por Fund/SERV suelen liquidarse en 1-3 días hábiles y conservan la fecha de compra original, la base de coste y la información de los lotes de participaciones. La firma receptora presenta una solicitud de transferencia a través de Fund/SERV y la gestora del fondo registra de nuevo las participaciones a nombre de la firma receptora.

**Entrega libre de DTC:**
Una entrega libre de DTC (también llamada recepción libre/entrega libre o transferencia DTC) mueve valores entre cuentas de participantes de DTC sin un pago de efectivo correspondiente. Se utiliza para transferencias en especie en las que no hay venta, como donaciones de valores, movimientos de posiciones entre cuentas vinculadas de firmas distintas o donaciones benéficas de acciones revalorizadas. La firma entregadora inicia la entrega a través del sistema Deposit/Withdrawal at Custodian (DWAC) de DTC y la firma receptora debe confirmar la recepción. Las entregas de DTC suelen liquidarse el mismo día o al día siguiente.

**Transferencias de certificados físicos:**
Cuando los valores están en forma de certificado físico (cada vez menos frecuente, pero todavía se da), el proceso de transferencia exige: presentar el certificado al agente de transferencias con un poder de transmisión (stock power, formulario de cesión firmado) y una garantía de firma medallón. El agente de transferencias registra de nuevo las acciones a nombre del nuevo titular y emite un nuevo certificado o deposita las acciones en DTC en forma de anotación en cuenta. Los programas de Garantía de Firma Medallón (STAMP, SEMP, MSP) aportan la garantía y solo pueden prestarla entidades financieras elegibles (bancos, bróker-dealers, cooperativas de crédito). Las transferencias físicas pueden tardar de 2 a 4 semanas.

**Transferencias de inversiones alternativas:**
- **Sociedades comanditarias:** se transfieren por cesión; el socio general debe aprobar la transferencia. La firma receptora debe verificar que puede mantener la participación en la sociedad en sus libros (muchas firmas restringen qué inversiones alternativas aceptan custodiar). La transferencia puede tardar de 4 a 8 semanas debido a los requisitos de aprobación del socio general.
- **Fondos de cobertura:** normalmente no pueden transferirse en especie. El inversor reembolsa en el fondo (sujeto a los términos de reembolso, los periodos de bloqueo y las cláusulas de limitación) y vuelve a suscribir en la nueva firma. Como alternativa, algunos prime brokers pueden transferir posiciones de fondos de cobertura entre cuentas.
- **Colocaciones privadas:** se transfieren por cesión o novación y requieren el consentimiento del emisor. La documentación de la transferencia incluye contratos de cesión y documentos de suscripción actualizados.

**Transferencias internacionales:**
Las transferencias transfronterizas implican complejidad adicional: mensajería SWIFT para transferencias internacionales, relaciones de banca corresponsal, conversión de divisas, consideraciones regulatorias (cribado de la OFAC, retención por convenios fiscales) y, posiblemente, convenciones de liquidación distintas. Las transferencias internacionales de valores pueden utilizar Euroclear o Clearstream para valores europeos, o acuerdos bilaterales entre custodios para otros mercados.

**Transferencias de efectivo:**
Las transferencias de solo efectivo entre firmas se ejecutan normalmente por Fedwire (nacional) o SWIFT (internacional). Las transferencias se liquidan el mismo día en el caso de las nacionales iniciadas antes de la hora de corte. La firma receptora debe verificar las instrucciones de transferencia y autenticar el origen. En las transferencias de importe elevado, las firmas suelen exigir confirmación verbal y verificación mediante llamada de retorno.

### Transferencias parciales
Las transferencias parciales exigen una planificación adicional, porque el cliente mueve selectivamente posiciones concretas y deja otras en su sitio. Esto genera consideraciones sobre lotes fiscales, base de coste, impacto en el margen y documentación.

**Selección de posiciones concretas:**
La firma receptora debe especificar cada posición que se va a transferir, incluidos el CUSIP, la cantidad y, en el caso de la renta fija, el valor nominal. El cliente y el asesor deben revisar el conjunto de posiciones de la cuenta para determinar qué posiciones transferir y cuáles dejar. Motivos habituales de las transferencias parciales: consolidar posiciones duplicadas en varias firmas, trasladar clases de activos concretas a un gestor especializado, transferir posiciones revalorizadas para aprovechar la compensación de pérdidas en la nueva firma y conservar posiciones no elegibles para la transferencia.

**Implicaciones de la selección de lotes fiscales:**
Cuando se transfiere una posición parcial (algunas acciones de un valor, pero no todas), la firma entregadora debe determinar qué lotes fiscales se transfieren. Si la cuenta utiliza la identificación específica como método de lotes fiscales, el cliente debe indicar qué lotes mover. Si la cuenta utiliza FIFO, se transfieren primero los lotes adquiridos en primer lugar. La elección de qué lotes se transfieren puede influir notablemente en la situación fiscal del cliente: transferir los lotes con base de coste alta deja atrás los de base baja (y viceversa). El asesor debe evaluar las implicaciones fiscales antes de seleccionar posiciones para una transferencia parcial.

**Requisitos de transmisión de la base de coste:**
Según la normativa del IRS (Sección 6045A del IRC), la firma entregadora debe facilitar a la firma receptora la información de la base de coste de los valores transferidos. En el caso de los valores cubiertos (en general, los adquiridos después de 2011 para renta variable, 2012 para fondos de inversión y 2014 para renta fija), la firma entregadora debe transmitir electrónicamente la base de coste a la firma receptora en los 15 días siguientes a la liquidación de la transferencia. La firma receptora debe mantener la base de coste original, la fecha de adquisición y el periodo de tenencia de cada lote. Para los valores no cubiertos (adquiridos antes de las fechas aplicables), la transmisión de la base de coste es opcional, aunque recomendable. Los clientes deben verificar la exactitud de la base de coste una vez completada la transferencia, ya que las discrepancias son frecuentes y pueden dar lugar a una información fiscal incorrecta.

**Impacto de la transferencia parcial en las cuentas de margen:**
Transferir activos fuera de una cuenta de margen reduce el patrimonio de la cuenta y puede provocar una exigencia de margen en la firma entregadora. Antes de iniciar una transferencia parcial desde una cuenta de margen, el asesor debe: calcular el patrimonio y los requisitos de margen posteriores a la transferencia, asegurarse de que las posiciones restantes mantienen garantía de margen suficiente, plantearse si conviene amortizar el saldo deudor de margen antes o durante la transferencia y comunicar al cliente la posible exigencia de margen. Si la transferencia generara un déficit de margen, la firma entregadora podría rechazarla o exigir al cliente que aporte fondos adicionales.

**Transferencia en especie frente a liquidar y transferir:**
- **Transferencia en especie:** mueve los valores tal cual, conservando la base de coste y evitando un hecho imponible. Es la opción preferida para posiciones de largo plazo con plusvalías latentes significativas.
- **Liquidar y transferir:** consiste en vender las posiciones en la firma entregadora y transferir el efectivo obtenido. Genera un hecho imponible, pero puede ser preferible cuando los valores no están disponibles en la plataforma de la firma receptora, cuando el cliente quiere reestructurar la cartera de todos modos o cuando las posiciones son pequeñas y no merecen la complejidad de una transferencia en especie.

### Asientos internos de diario
Los asientos de diario mueven activos entre cuentas dentro de una misma firma. Como los activos no salen de la firma, los asientos de diario no utilizan ACATS y se tramitan internamente a través del sistema de gestión de cuentas de la firma. Los asientos son una de las operaciones más habituales en las firmas de corretaje.

**Tipos de asiento:**
- **Asiento libre (sin valoración):** mueve valores o efectivo entre cuentas sin un pago correspondiente. Se usa para donaciones, distribuciones de patrimonios, dotación de fideicomisos y rebalanceo del hogar. Un asiento libre de valores entre cuentas con registros distintos (por ejemplo, de persona física a fideicomiso) puede tener implicaciones fiscales y debe documentarse en consecuencia.
- **Asiento valorado:** mueve valores entre cuentas con un pago de efectivo correspondiente. Se usa para compraventas internas entre cuentas, normalmente a valor de mercado. Los asientos valorados son menos frecuentes y exigen documentación adicional para garantizar una valoración justa.

**Escenarios habituales de asientos:**
- **Rebalanceo del hogar:** mover valores entre las cuentas de los miembros de una familia para optimizar la asignación de activos del conjunto del hogar. Por ejemplo, concentrar bonos exentos de impuestos en una cuenta sujeta a tributación y acciones de crecimiento en una IRA. Nota: los asientos entre cuentas con titulares efectivos distintos (por ejemplo, del cónyuge A al cónyuge B) pueden constituir donaciones a efectos fiscales.
- **Dotación de fideicomisos:** transferir activos de una cuenta individual a una cuenta de fideicomiso. Es un acontecimiento habitual cuando un cliente constituye un fideicomiso y necesita cambiar la titularidad de los activos. El asiento documenta la transferencia a efectos de la contabilidad del fideicomiso.
- **Transmisiones por donación:** asentar valores de la cuenta de un donante a la cuenta de un receptor. La base de coste del donante se traslada al receptor (base por arrastre en las donaciones) y se aplica la exención anual del impuesto sobre donaciones. La firma debe documentar el valor de mercado en la fecha de la donación a efectos de información fiscal.
- **Consolidación de cuentas:** fusionar varias cuentas de un mismo cliente en una sola. La firma asienta todas las posiciones y el efectivo de las cuentas que se cierran a la cuenta que se mantiene.
- **Reestructuración de entidades:** mover activos cuando un cliente cambia el registro de la cuenta (por ejemplo, de persona física a LLC, de sociedad colectiva a sociedad comanditaria).

**Flujos de aprobación de los asientos:**
La mayoría de las firmas exigen aprobación de supervisión para los asientos, especialmente cuando:
- El asiento se realiza entre cuentas con registros o titulares efectivos distintos
- El importe del asiento supera un umbral determinado
- El asiento afecta a cuentas de jubilación (para asegurar el cumplimiento de las normas de distribución y aportación)
- El asiento lo inicia alguien distinto del titular de la cuenta

El flujo de aprobación suele incluir: el inicio de la solicitud por parte del asesor o de operaciones, la documentación del motivo del asiento, la revisión y aprobación de supervisión, la ejecución del asiento y el envío de una confirmación a ambos titulares de las cuentas.

**Implicaciones fiscales de los asientos entre registros distintos:**
- De persona física a fideicomiso revocable (mismo SSN): en general, no es un hecho imponible, porque el constituyente y el fideicomiso son la misma entidad fiscal
- De persona física a fideicomiso irrevocable: puede ser una donación sujeta a tributación; puede exigirse la declaración del impuesto sobre donaciones (Formulario 709); la base de coste se traslada por arrastre en las donaciones por debajo del valor de mercado
- De persona física a su cónyuge (estado de bienes gananciales): en general, no tributa, por tratarse de una transferencia entre cónyuges
- De persona física a su cónyuge (estado de bienes separados): puede ser una donación; no obstante, las transferencias entre cónyuges durante el matrimonio están generalmente exentas conforme a la Sección 1041 del IRC
- De cualquier cuenta a una cuenta del patrimonio: solo se produce por fallecimiento; activa un ajuste al alza (o a la baja) de la base de coste hasta el valor de mercado en la fecha de fallecimiento
- De cuenta de jubilación a cuenta no de jubilación: esto es una distribución, no un asiento; genera renta imponible y, posiblemente, penalizaciones por retirada anticipada

### Traspasos de cuentas de jubilación
Los traspasos de cuentas de jubilación mueven fondos entre planes de jubilación cualificados e IRA. Los traspasos están sujetos a normas específicas del IRS que varían según el tipo de traspaso, las cuentas de origen y destino y el método de transferencia. Los errores en la tramitación de un traspaso pueden provocar consecuencias fiscales no deseadas, penalizaciones y la descalificación del plan.

**Traspaso directo (trustee-to-trustee):**
En un traspaso directo, el plan o la IRA distribuidora transfiere los fondos directamente a la IRA o al plan receptor. Los fondos nunca están en poder del cliente. Los traspasos directos son el método preferido porque: no hay retención federal obligatoria del 20% (que se aplica a los traspasos indirectos desde planes del empleador), no hay un plazo de 60 días para completar el traspaso y la operación se declara como traspaso no sujeto a tributación en el Formulario 1099-R (código de distribución G para traspasos directos a planes de jubilación elegibles, o código H para traspasos directos a IRA Roth). La firma receptora inicia el traspaso directo presentando una solicitud de traspaso a la institución distribuidora, acompañada de la autorización de traspaso firmada por el cliente.

**Traspaso indirecto (regla de los 60 días):**
En un traspaso indirecto, el plan o la IRA distribuidora paga los fondos al cliente, que dispone entonces de 60 días naturales para depositarlos en un plan o una IRA receptores elegibles. Si el cliente no completa el traspaso en esos 60 días, la distribución tributa y puede estar sujeta a una penalización del 10% por retirada anticipada si el cliente es menor de 59 años y medio. En las distribuciones de planes del empleador, el plan debe retener el 20% para impuestos federales, lo que significa que el cliente recibe solo el 80% de la distribución y debe aportar el importe íntegro (incluido el 20% retenido) a la IRA receptora para evitar tributar por el importe que falta. El IRS puede conceder una dispensa del requisito de los 60 días por dificultades, error o circunstancias ajenas al control del cliente (el Revenue Procedure 2020-46 establece un procedimiento de autocertificación).

**Traspasos de planes del empleador a IRA:**
- **401(k), 403(b), 457(b) a IRA tradicional:** las aportaciones pretributarias y sus rendimientos se traspasan sin tributar. Las aportaciones después de impuestos (no Roth) pueden traspasarse a una IRA tradicional o separarse: la base después de impuestos se traspasa a una IRA Roth y los rendimientos a una IRA tradicional (traspaso dividido conforme al Aviso 2014-54).
- **401(k) Roth a IRA Roth:** las aportaciones Roth designadas y sus rendimientos procedentes de un plan del empleador pueden traspasarse directamente a una IRA Roth. El periodo de tenencia de 5 años para las distribuciones cualificadas vuelve a empezar en la IRA Roth.
- **Documentación necesaria:** formulario de solicitud de distribución del plan del empleador, formulario de elección de traspaso, solicitud de IRA de la firma receptora (si se constituye una IRA nueva) y carta de aceptación del custodio receptor.

**Traspasos de IRA a IRA (regla de uno por año):**
El IRS impone una regla de uno por año a los traspasos indirectos (de 60 días) de IRA a IRA: un contribuyente solo puede hacer un traspaso indirecto de una IRA a otra IRA (o a la misma IRA) en cualquier periodo de 12 meses. Esta regla se aplica de forma agregada a todas las IRA del contribuyente (tradicional, Roth, SEP, SIMPLE). Infringir la regla de uno por año hace que el segundo traspaso se trate como una distribución sujeta a tributación, más una penalización del 6% por aportación excesiva si se deposita en la IRA receptora. Las transferencias directas (trustee-to-trustee) no están sujetas a la regla de uno por año, razón por la cual las transferencias directas son muy preferibles para los movimientos de IRA a IRA.

**Conversiones a Roth:**
Una conversión a Roth mueve fondos de una IRA tradicional (o de un plan del empleador) a una IRA Roth. El importe convertido se incluye en la renta imponible del cliente del año de la conversión (salvo los importes atribuibles a aportaciones no deducibles, que ya han tributado). No hay límite de renta para las conversiones a Roth. El importe convertido no está sujeto a la penalización del 10% por retirada anticipada. Las conversiones a Roth se declaran en el Formulario 1099-R (distribución) y en el Formulario 5498 (aportación a la IRA Roth). Entre las estrategias de conversión figuran: convertir en años de renta baja para minimizar el impacto fiscal, hacer conversiones parciales repartidas en varios años para gestionar el salto de tramo y convertir antes de que empiecen las RMD —a los 73 años (SECURE 2.0; sube a 75 en 2033)— para reducir las obligaciones futuras de RMD.

**Información fiscal:**
- **Formulario 1099-R:** lo emite la institución distribuidora por el año natural de la distribución. Recoge la distribución bruta, el importe sujeto a tributación, las retenciones federales y estatales y el código de distribución. Códigos de distribución clave: 1 (distribución anticipada), 2 (distribución anticipada — se aplica una excepción), 7 (distribución normal), G (traspaso directo a un plan cualificado), H (traspaso directo a una IRA Roth).
- **Formulario 5498:** lo emite la institución receptora por el año natural de la aportación o del traspaso. Recoge las aportaciones por traspaso, las aportaciones ordinarias, el valor de mercado de la cuenta y los importes de las RMD. El Formulario 5498 debe presentarse ante el IRS antes del 31 de mayo del año siguiente al de la aportación.

### Transferencias por causa de fallecimiento
Las transferencias por causa de fallecimiento mueven activos de la cuenta de una persona fallecida a sus beneficiarios, a cuentas del patrimonio o a cuentas de fideicomisos constituidos conforme al testamento del fallecido. Son una de las operaciones más complejas, por la documentación legal que exigen, los ajustes de la base fiscal y la sensibilidad emocional de trabajar con familias en duelo.

**Notificación de fallecimiento, bloqueo de la cuenta y documentación del patrimonio:**
El flujo de trabajo de notificación de fallecimiento —restricción inmediata de la cuenta, verificación del certificado de defunción, cartas testamentarias o de administración, declaraciones juradas de patrimonios pequeños y tramitación del superviviente en cuentas JTWROS— se cubre en **account-maintenance** (plugin client-operations del catálogo original, no incluida en esta biblioteca). Esta skill retoma el proceso cuando la documentación ya está en mano y hay que mover los activos: ajuste al alza de la base, constitución de IRA heredadas y distribuciones a los beneficiarios.

**Tramitación del ajuste al alza de la base de coste:**
Al fallecer una persona, la base de coste de sus activos se ajusta por lo general al alza (o a la baja) hasta el valor de mercado en la fecha de fallecimiento (Sección 1014 del IRC). El albacea del patrimonio puede optar por la fecha de valoración alternativa (6 meses después del fallecimiento) en la declaración federal del impuesto sobre sucesiones (Formulario 706), pero solo si reduce el valor del caudal relicto bruto. La firma debe: determinar el valor de mercado de cada posición en la fecha de fallecimiento, actualizar los registros de base de coste para reflejar la base ajustada al alza y transferir esa base ajustada a la cuenta receptora (beneficiario, patrimonio o fideicomiso). En los estados de bienes gananciales, la mitad del cónyuge superviviente en los bienes gananciales también recibe un ajuste al alza de la base (ajuste total para ambas mitades), lo que supone un beneficio fiscal significativo.

**Constitución de IRA heredadas:**
Cuando el fallecido tenía una IRA, la designación de beneficiarios que consta en el expediente determina la distribución de los activos de la IRA; el testamento no prevalece sobre la designación de beneficiarios de la IRA. La tramitación depende del tipo de beneficiario:
- **Cónyuge beneficiario:** puede traspasar la IRA heredada a su propia IRA (tratándola como propia), transferirla a una IRA heredada a su nombre o tomar una distribución de una sola vez. El traspaso a su propia IRA permite seguir disfrutando del crecimiento con impuestos diferidos y retrasa las RMD hasta la fecha de inicio obligatoria del propio cónyuge.
- **Beneficiario persona física distinto del cónyuge (Ley SECURE):** conforme a la Ley SECURE de 2019, la mayoría de los beneficiarios que no son cónyuges deben distribuir la totalidad de la IRA en los 10 años siguientes al fallecimiento del titular (la regla de los 10 años). Excepciones (beneficiarios designados elegibles): hijos menores de edad del titular (hasta la mayoría de edad), personas con discapacidad, personas con enfermedad crónica y personas que no sean más de 10 años más jóvenes que el fallecido. La IRA heredada debe titularizarse a nombre del fallecido en beneficio del beneficiario (por ejemplo, «John Smith, Deceased, FBO Jane Smith, Beneficiary»).
- **Beneficiario entidad o patrimonio:** sujeto a la regla de los 5 años (todos los activos deben distribuirse en los 5 años siguientes al fallecimiento) si el titular falleció antes de la fecha de inicio obligatoria, o al método de la esperanza de vida restante si el fallecimiento se produjo en la fecha de inicio obligatoria o después.

**Asignación entre múltiples beneficiarios:**
Cuando una IRA o una cuenta de inversión designa a varios beneficiarios, la firma debe asignar los activos proporcionalmente según los porcentajes de la designación de beneficiarios. Cada beneficiario recibe su parte en una cuenta constituida por separado. En el caso de las IRA heredadas, constituir cuentas de IRA heredada separadas para cada beneficiario antes del 31 de diciembre del año siguiente al del fallecimiento permite que cada beneficiario utilice su propia esperanza de vida para calcular las RMD (si procede). Si no se separan las cuentas antes de ese plazo, todos los beneficiarios deben utilizar la esperanza de vida del beneficiario de más edad.

**Planificación de las distribuciones del patrimonio:**
El albacea o administrador determina cuándo y cómo distribuir los activos del patrimonio. La firma tramita las distribuciones siguiendo las instrucciones del albacea, que pueden incluir: distribución en especie de valores a los beneficiarios (conservando la base ajustada al alza), liquidación y distribución de efectivo, distribuciones parciales a lo largo del tiempo (habituales cuando la liquidación del patrimonio se prolonga meses o años) y legados específicos de determinados valores a beneficiarios designados. Cada distribución debe documentarse y conciliarse con el total del patrimonio.

### Seguimiento y conciliación de transferencias
El seguimiento de las transferencias es esencial para la eficiencia operativa y la satisfacción del cliente. Las transferencias implican múltiples sistemas, firmas y ciclos de liquidación, lo que genera oportunidades de error, retraso y falta de comunicación.

**Monitorización del estado de la transferencia:**
Las firmas deben mantener un sistema centralizado de seguimiento de transferencias que recoja: la fecha de la solicitud de transferencia, el tipo de transferencia (ACAT, no ACAT, asiento, traspaso), el estado actual (presentada, validada, en curso, completada, rechazada), la fecha prevista de finalización, la fecha real de finalización y cualquier excepción o retención. ACATS proporciona actualizaciones del estado en tiempo real a través de NSCC, que el sistema de back office de la firma debe capturar y mostrar. Los equipos de operaciones deben revisar a diario las transferencias pendientes y escalar las que superen los plazos previstos.

**Códigos de rechazo ACAT más frecuentes y su subsanación:**
- **Código 01 — Número de cuenta no registrado:** el número de cuenta facilitado no coincide con los registros de la firma entregadora. Subsanación: verificar el número de cuenta con el cliente y volver a presentar la solicitud.
- **Código 02 — Discrepancia de SSN/TIN:** el SSN o TIN de la solicitud de transferencia no coincide con los registros de la firma entregadora. Subsanación: confirmar con el cliente el SSN/TIN correcto; puede ser necesario que el cliente actualice sus datos en la firma entregadora antes de volver a presentar la solicitud.
- **Código 03 — Discrepancia en la titularidad de la cuenta:** el registro de la cuenta de la solicitud de transferencia no coincide con los registros de la firma entregadora (por ejemplo, «John A. Smith» frente a «John Smith»). Subsanación: ajustarse exactamente al registro de la firma entregadora o pedir al cliente que actualice su registro.
- **Código 04 — Tipo de transferencia no válido para esta cuenta:** el tipo de transferencia solicitado (total o parcial) no es válido para la cuenta. Subsanación: verificar el tipo de cuenta y corregir la solicitud de transferencia.
- **Código 05 — Solicitud duplicada:** ya hay una solicitud de transferencia en curso para esta cuenta. Subsanación: comprobar si existe una transferencia pendiente y cancelar la duplicada.
- **Código 07 — Cuenta en transferencia:** la cuenta ya está en proceso de transferencia. Subsanación: esperar a que finalice la transferencia existente antes de iniciar una nueva solicitud.
- **Código 08 — Cuenta restringida:** la cuenta tiene una restricción legal (gravamen, orden judicial, liquidación de margen) que impide la transferencia. Subsanación: trabajar con el cliente y con la firma entregadora para resolver la restricción.

**Procedimientos de escalado:**
Cuando una transferencia se retrasa más allá de los plazos previstos o acumula rechazos reiterados, los pasos de escalado incluyen: contactar directamente con el departamento de transferencias de la firma entregadora, presentar una reclamación ante FINRA si la firma entregadora está retrasando injustificadamente (la Regla 11870 de FINRA prohíbe los retrasos injustificados), implicar al cliente en la comunicación con la firma entregadora y escalar dentro de la cadena de dirección de operaciones de la firma receptora. FINRA exige a las firmas entregadoras completar las transferencias validadas en 3 días hábiles, y los patrones de retraso pueden dar lugar a actuaciones regulatorias.

**Comunicación con el cliente durante la transferencia:**
Una comunicación proactiva con el cliente reduce la inquietud y las consultas de soporte durante el proceso de transferencia. Buenas prácticas: fijar expectativas al iniciar la transferencia (explicar el calendario, la posibilidad de retrasos y qué cabe esperar), facilitar actualizaciones del estado en hitos clave (validación, movimiento de activos, finalización), avisar con prontitud al cliente de cualquier rechazo o incidencia que requiera su intervención, confirmar la finalización y facilitar un resumen de los activos transferidos, y hacer un seguimiento posterior para resolver cualquier discrepancia (posiciones que faltan, base de coste incorrecta).

**Conciliación de activos después de la transferencia:**
Una vez completada una transferencia, la firma receptora debe conciliar los activos recibidos con la transferencia esperada. Las comprobaciones de conciliación incluyen: verificar que todas las posiciones esperadas se recibieron en las cantidades correctas, confirmar que los saldos de efectivo coinciden con lo esperado, verificar que se recibió la información de base de coste y que es correcta, comprobar si hay posiciones que puedan haberse liquidado en la firma entregadora después de la fecha de transferencia (operaciones de liquidación tardía) e identificar cualquier ajuste por acciones societarias que se haya producido durante el periodo de transferencia (splits, dividendos, fusiones).

**Tramitación de regularizaciones:**
La regularización posterior a la transferencia se ocupa de las partidas residuales que no formaban parte de la transferencia principal:
- **Créditos residuales:** pequeños importes de efectivo (normalmente inferiores a 100 $) que la firma entregadora envía después de la transferencia principal, a menudo procedentes de pagos finales de dividendos, devengos de intereses o productos de la liquidación de acciones fraccionarias. La firma receptora debe abonar estos créditos en la cuenta del cliente y avisarle.
- **Acciones fraccionarias:** ACATS no puede transferir acciones fraccionarias. La firma entregadora liquida las acciones fraccionarias y envía el efectivo obtenido como crédito residual. Debe informarse al cliente de que las acciones fraccionarias se liquidarán.
- **Rentas devengadas:** intereses o dividendos devengados antes de la transferencia pero pagados después de la fecha de transferencia. La firma entregadora es responsable de remitirlos a la firma receptora o directamente al cliente.
- **Operaciones pendientes:** las operaciones ejecutadas antes de la transferencia pero que se liquidan después de la fecha de transferencia deben contabilizarse en la firma que corresponda según las convenciones de fecha de contratación frente a fecha de liquidación.

### Requisitos regulatorios
Las transferencias de cuentas se rigen por reglas específicas de FINRA, por los procedimientos operativos de ACATS y por la normativa del IRS aplicable a las cuentas de jubilación.

**Regla 11870 de FINRA — Customer Account Transfer Contracts:**
La Regla 11870 establece los requisitos para las transferencias de cuentas de clientes entre firmas miembro de FINRA. Disposiciones clave: la firma receptora debe presentar la solicitud de transferencia dentro del día hábil siguiente a la recepción del TIF firmado por el cliente; la firma entregadora debe validar la transferencia o formular una excepción en un plazo de 3 días hábiles; las transferencias validadas deben completarse en los 3 días hábiles siguientes a la validación (6 días hábiles en total); la firma entregadora debe resolver con prontitud cualquier excepción y no puede retrasar ni denegar injustificadamente una transferencia válida; y los saldos de crédito residuales deben remitirse a la firma receptora en los 5 días hábiles siguientes al siguiente ciclo de créditos de la firma entregadora.

**Normas operativas de ACATS:**
ACATS funciona conforme a las Reglas y Procedimientos de NSCC, que complementan la Regla 11870 de FINRA. Las normas de ACATS definen: el formato electrónico de las solicitudes y respuestas de transferencia, los códigos de rechazo válidos y su uso adecuado, los procedimientos de liquidación de los activos transferidos, los plazos de cada etapa del proceso de transferencia y los requisitos de información sobre la actividad de transferencia.

**Obligaciones de la firma entregadora:**
La firma entregadora tiene la obligación regulatoria de no obstaculizar las solicitudes de transferencia válidas. Prácticas prohibidas: rechazar transferencias por motivos pretextados, retrasar la validación para retener activos, imponer comisiones de transferencia injustificadas destinadas a disuadir de transferir e incumplir la tramitación puntual de las partidas residuales. Los exámenes de FINRA revisan específicamente las prácticas de transferencia de las firmas entregadoras, y los patrones de retraso u obstrucción pueden dar lugar a actuaciones de enforcement y multas.

**Requisitos de información de la base de coste:**
Conforme a la Sección 6045A del IRC y a los reglamentos del Tesoro asociados, la firma entregadora debe transmitir la información de base de coste de los valores cubiertos a la firma receptora. La transmisión debe ser electrónica (utilizando el CBRS — Cost Basis Reporting System) y debe producirse en los 15 días siguientes a la fecha de liquidación de la transferencia. La firma receptora debe mantener la base transmitida y utilizarla para la información fiscal posterior en el Formulario 1099-B. No transmitir la base de coste con exactitud puede dar lugar a información fiscal incorrecta, sanciones del IRS y reclamaciones de clientes.

**Consideraciones de ERISA en los traspasos de jubilación:**
Las transferencias que afectan a planes de jubilación regidos por ERISA (401(k), 403(b), planes de pensiones) exigen cumplir las normas fiduciarias de ERISA. El fiduciario del plan debe aprobar las distribuciones por traspaso, confirmar que la institución receptora es un plan de jubilación elegible y asegurarse de que el partícipe recibe las revelaciones exigidas (incluido un Aviso Fiscal Especial conforme a la Sección 402(f) del IRC). Los traspasos de plan a IRA deben tramitarse como traspasos directos o como distribuciones de traspaso elegibles con retención obligatoria del 20%.

**Validación de activos y diligencia debida:**
Tanto la firma receptora como la entregadora deben validar los activos que se transfieren. La firma receptora debe confirmar que puede mantener y dar servicio a cada tipo de activo (algunas firmas restringen determinadas inversiones alternativas, valores extranjeros o posiciones con poca liquidez). La firma entregadora debe verificar que las posiciones están libres de gravámenes, pignoraciones o retenciones legales antes de liberarlas. En las cuentas de margen, la firma entregadora debe confirmar que la transferencia no generará un saldo deudor sin garantía. Ambas firmas deben mantener una pista de auditoría del proceso de validación de la transferencia para los exámenes regulatorios.

## Ejemplos resueltos

Tres ejemplos resueltos —una migración ACAT de un hogar con cinco cuentas (participaciones en sociedades comanditarias, fondos propios y autorización UTMA), un traspaso dividido de 401(k) a IRA con análisis del tramo de la conversión a Roth (Aviso 2014-54) y una transferencia patrimonial con múltiples beneficiarios (JTWROS, proceso sucesorio e IRA heredadas conforme a la Ley SECURE)— están en [references/examples.md](references/examples.md); cárgalo cuando trabajes con una transferencia, un traspaso o una distribución patrimonial concretos.

## Errores frecuentes
- Presentar solicitudes de transferencia ACAT con discrepancias en la titularidad de la cuenta: incluso diferencias mínimas (inicial del segundo nombre, sufijo, variación del nombre del fideicomiso) provocan rechazos que retrasan la transferencia varios días
- No identificar los activos no elegibles para ACAT antes de iniciar una ACAT total, lo que deja posiciones residuales inesperadas en la firma entregadora y descoloca al cliente
- No verificar la disponibilidad de los fondos de inversión en la plataforma de la firma receptora antes de la transferencia: los fondos propios de la firma entregadora no pueden mantenerse en especie y deben liquidarse
- Tramitar un traspaso indirecto cuando se pretendía un traspaso directo, lo que activa la retención obligatoria del 20% y crea un plazo de cumplimiento de 60 días
- Infringir la regla de uno por año de los traspasos indirectos de IRA a IRA tramitando un segundo traspaso indirecto dentro de 12 meses: esto genera una distribución sujeta a tributación y una penalización por aportación excesiva
- No separar las cuentas de IRA heredada de varios beneficiarios antes del 31 de diciembre del año siguiente al del fallecimiento, lo que obliga a todos los beneficiarios a usar la esperanza de vida del beneficiario de más edad
- Iniciar una transferencia parcial desde una cuenta de margen sin calcular el impacto posterior en el margen, lo que provoca una exigencia de margen en la firma entregadora
- No hacer seguimiento de los créditos residuales de la firma entregadora: pequeños importes de dividendos, productos de acciones fraccionarias e intereses pueden quedar sin entregar durante meses si no se controlan
- Aceptar una fotocopia del certificado de defunción en lugar de una copia certificada, lo que provoca retrasos cuando el equipo de operaciones rechaza la documentación
- Confundir una conversión a Roth (hecho imponible) con una aportación a Roth (sujeta a límites de renta y de aportación): son operaciones distintas, con normas e información fiscal distintas
- No transmitir la base de coste de los valores cubiertos dentro de la ventana exigida de 15 días, lo que genera incidencias regulatorias e información fiscal incorrecta en la firma receptora
- Tramitar distribuciones del patrimonio sin las cartas testamentarias o cartas de administración pertinentes, lo que expone a la firma a responsabilidad si las distribuciones se impugnan después

## Referencias cruzadas
- **account-opening-workflow** (plugin client-operations del catálogo original, no incluida en esta biblioteca): las cuentas nuevas deben constituirse en la firma receptora antes de poder iniciar las transferencias; la tramitación de la transferencia depende de que la cuenta esté bien configurada y de que el registro coincida
- **account-maintenance** (plugin client-operations del catálogo original, no incluida en esta biblioteca): el nuevo registro de cuentas (cambios de nombre, cambio de titularidad a un fideicomiso) y las actualizaciones de beneficiarios son a menudo requisitos previos para que las transferencias salgan bien; los flujos de mantenimiento se ocupan de las tareas de regularización posteriores a la transferencia
- **Liquidación y compensación** (skill settlement-clearing, de esta biblioteca): las transferencias ACAT liquidan a través de la infraestructura de NSCC/DTCC; entender los ciclos de liquidación y los mecanismos de entrega de DTC es esencial para tramitar y conciliar transferencias
- **Inversión fiscalmente eficiente** (skill tax-efficiency, de esta biblioteca): las decisiones de transferencia (en especie o liquidando, selección de lotes fiscales, momento de la conversión a Roth) tienen implicaciones fiscales importantes; la skill de eficiencia fiscal orienta las estrategias óptimas de transferencia para cuentas sujetas a tributación
- **Libros y registros** (skill books-and-records, de esta biblioteca): la documentación de las transferencias (TIF, formularios de traspaso, certificados de defunción, cartas testamentarias) debe conservarse conforme a las normas de conservación de registros de la SEC y FINRA; los registros de transferencias se solicitan con frecuencia en los exámenes regulatorios
- **Alta de clientes** (skill client-onboarding, de esta biblioteca): las transferencias son un mecanismo principal de financiación durante el alta de clientes; el flujo de alta inicia y hace seguimiento de las transferencias ACAT como parte de la configuración del nuevo cliente
- **corporate-actions** (plugin client-operations del catálogo original, no incluida en esta biblioteca): las acciones societarias pendientes (dividendos, fusiones, splits) durante el periodo de transferencia exigen coordinación entre la firma entregadora y la receptora para asegurar su correcta tramitación y asignación
- **reconciliation** (plugin client-operations del catálogo original, no incluida en esta biblioteca): la conciliación de activos posterior a la transferencia verifica que todas las posiciones, los saldos de efectivo y la base de coste se transfirieron con exactitud; los procesos de conciliación detectan y resuelven las discrepancias de transferencia

> *El script incluido conserva sus mensajes internos en inglés: es código del autor original (Joel Lewis, MIT). El contenido de esta skill —explicaciones, fórmulas y ejemplos— está traducido al español.*
