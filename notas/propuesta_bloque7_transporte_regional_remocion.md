# Bloque 7 — Transporte regional, intercambio vertical y remoción

Propuesta científica aprobada por el investigador tras la auditoría independiente de Carbon y el cotejo directo de las fuentes prioritarias. Base local de los Bloques 1–6 en el clúster: a38dfcf56ce5f2c6cf22205a50828b128966624f. El investigador aprobó la Figura 2.15 y su pie, y revisó y aprobó el manuscrito compilado con las dos precisiones de cierre registradas en §10.

## 1. Arquitectura científica definitiva

| Unidad | Pregunta que resuelve | Decisión editorial |
|---|---|---|
| 1. Circulación regional y corredores atmosféricos | ¿Qué circulación puede conectar la región emisora con la receptora durante el intervalo pertinente? | Retomar los resultados de los Bloques 3 y 6 sin repetir la dinámica sinóptica. Usar el SALLJ como circulación documentada y distinguir intensidad, destino, persistencia y variación vertical del viento. |
| 2. Solapamiento vertical entre viento y aerosol | ¿Cuánto aerosol atraviesa una sección y en qué sentido? | Dar prioridad al flujo integrado, a su relación con (2.106) y a la Figura 2.15, con masa y viento fijos. |
| 3. Inyección e intercambio vertical | ¿En qué niveles empieza el transporte y cómo puede alcanzar la capa del receptor? | Distinguir el ascenso inicial, el reparto conservativo de la emisión efectiva y el intercambio posterior entre estratos. |
| 4. Deposición seca y remoción húmeda | ¿Cuándo sale masa del aerosol suspendido y cuándo sale de la atmósfera? | Presentar el flujo seco de frontera y el espesor efectivo, junto con el balance de aerosol e hidrometeoros y la captura ponderada por masa. |
| 5. Permanencia, supervivencia y llegada al receptor | ¿Qué fracción de la masa puede permanecer disponible y qué falta para estimar la concentración superficial? | Resolver la pérdida lineal variable en el tiempo, incorporar la desigualdad de Jensen, distinguir escalas temporales y sintetizar los siete bloques. |

Las cinco unidades se desarrollarán en prosa continua. El solapamiento vertical será el núcleo matemático. El argumento pasa de la circulación al transporte de masa, al acceso a la capa receptora y a la observación cerca del suelo. La saturación, estabilidad y flotabilidad del Bloque 2, los flujos del Bloque 4 y la cinemática del Bloque 5 intervienen donde explican un mecanismo, mediante referencias cruzadas.

## 2. Circulación, flujo regional y solapamiento vertical

### 2.1. Respaldo regional y alcance de la evidencia

El Bloque 3 respalda una mención breve al corredor al este de los Andes y a su modulación sinóptica y topográfica. Vera et al. aportan observaciones de perfiles y de un núcleo diurno en SALLJEX. Wang y Fu aportan compuestos y regresiones de reanálisis que relacionan eventos intensos con el campo de presión y la vaguada de sotavento. Insel et al. aíslan la sensibilidad al relieve en su modelo. La observación de un máximo en un perfil, la persistencia de un corredor y el transporte de aerosol son tres diagnósticos distintos. El forzamiento sinóptico puede reorganizar dirección, duración y conectividad, incluso durante el tránsito de una misma pluma. El paso de un sistema meteorológico, la velocidad del aire y el movimiento del máximo o del centro de una pluma requieren mediciones o diagnósticos diferentes. Una trayectoria retrospectiva aporta un camino compatible con el viento, en los términos del Bloque 6.

La distinción CJE/NCJE de Vera et al. tiene interés para contextualizar el alcance meridional de ciertos eventos. Queda en esta nota salvo que se necesite describir una hipótesis regional explícita. Sus categorías caracterizan la circulación y se establecieron con criterios ajenos a una clasificación de episodios de contaminación. La clasificación operativa, la comparación de umbrales y el análisis de emisiones y campos simulados pertenecen a Metodología y Resultados. El antecedente de Ulke et al. queda como reserva para el estado del arte, tal como se documentó en la ficha de transferencia. Fue un caso con PM₂,₅ modelado en un nivel elevado y espesor óptico, sin demostración de la contribución superficial en Paraguay. La versión cotejada permanece en un archivo temporal y se requerirá archivo permanente si se incorpora más adelante.

### 2.2. Flujo advectivo y transporte a través de una sección

**Reconstrucción propia a partir de (2.80), (2.91)–(2.94) y (2.106), con la precisión notacional de Carbon.** Para \(\mathcal Z=[z_1,z_2]\), con \(z_1<z_2\), se conservan la densidad media de aerosol seleccionado \(\bar\rho_f\geq0\), el viento de Favre del portador \(\widetilde{\mathbf u}_h\) y el flujo no advectivo \(\mathbf j_f^{\,\mathrm{na}}\).

\[
 I_{f,\mathcal Z}=\int_{z_1}^{z_2}\bar\rho_f\,\mathrm dz,\qquad
 \mathcal M_{\rm a,\mathcal Z}=\int_{z_1}^{z_2}\bar\varrho_{\rm a}\,\mathrm dz,\qquad
 Q_{\mathcal Z}=\frac{I_{f,\mathcal Z}}{\mathcal M_{\rm a,\mathcal Z}}
 \quad (\mathcal M_{\rm a,\mathcal Z}>0).
\]
\[
 \mathbf G_{f,\mathcal Z}^{\,\mathrm{adv}}
 =\int_{z_1}^{z_2}\bar\rho_f\widetilde{\mathbf u}_h\,\mathrm dz,\qquad
 \mathbf G_{f,\mathcal Z}=\mathbf G_{f,\mathcal Z}^{\,\mathrm{adv}}
 +\int_{z_1}^{z_2}\mathbf j_{f,h}^{\,\mathrm{na}}\,\mathrm dz .
\]

\(I_{f,\mathcal Z}\) y \(\mathcal M_{\rm a,\mathcal Z}\) son contenidos por unidad de área horizontal (\(\mathrm{kg\,m^{-2}}\)), \(Q_{\mathcal Z}\) es una razón másica (\(\mathrm{kg\,kg^{-1}}\)) y \(\mathbf G_{f,\mathcal Z}\) se expresa por unidad de anchura (\(\mathrm{kg\,m^{-1}\,s^{-1}}\)). Para \(\mathcal Z=[0,h]\) se recupera la notación consolidada. Una sección fija sobre una curva horizontal \(\Gamma\) tiene normal unitaria orientada \(\mathbf n_\Gamma(s)\). Para \(a_n=\bar\rho_f\widetilde{\mathbf u}_h\cdot\mathbf n_\Gamma\), separar los signos antes de integrar. Con \([a]_+=\max(a,0)\),

\[
 G_\pm=\int_{z_1}^{z_2}[\pm a_n]_+\,\mathrm dz,\qquad
 G_{\rm net}=G_+-G_-=\mathbf G_{f,\mathcal Z}^{\,\mathrm{adv}}\cdot\mathbf n_\Gamma,
 \qquad G_{\rm bruto}=G_++G_-.
\]
\[
 \mathcal T_\pm=\int_\Gamma G_\pm\,\mathrm ds,\qquad
 \mathcal T_{\rm net}=\mathcal T_+-\mathcal T_-,\qquad
 \mathcal T_{\rm bruto}=\mathcal T_++\mathcal T_- .
\]

\(G\) corresponde a flujos por unidad de anchura y \(\mathcal T\) a tasas másicas en toda la sección (\(\mathrm{kg\,s^{-1}}\)). Integrar en tiempo da masas en kg. El mismo procedimiento se aplica al flujo total con la proyección de \(\mathbf F_{f,h}\). Una sección móvil requiere el flujo relativo a su frontera. Tomar el módulo después de integrar en altura oculta las contribuciones que se compensan. El bruto obtenido con campos medios y el promedio del bruto instantáneo pueden diferir porque separar signos es una operación no lineal. La desigualdad \(|\overline a_n|\leq\overline{|a_n|}\) compara el promedio de una misma densidad de flujo. El flujo advectivo construido con el viento de Favre omite además la covarianza turbulenta contenida en \(\mathbf j_f^{\,\mathrm{na}}\).

Para \(I_{f,\mathcal Z}>0\) y flujo advectivo absolutamente integrable, la velocidad efectiva ponderada por masa de aerosol es

\[
 \mathbf U_{f,\mathrm{ef}}=\frac{\mathbf G_{f,\mathcal Z}^{\,\mathrm{adv}}}{I_{f,\mathcal Z}}
 =\langle\widetilde{\mathbf u}_h\rangle_{\mathcal M,\mathcal Z}+
 \frac{\langle\widetilde q_f^*\,\widetilde{\mathbf u}_h^*\rangle_{\mathcal M,\mathcal Z}}{Q_{\mathcal Z}}.
\]

La segunda igualdad recupera la parte advectiva de (2.106) sin aproximación. La media \(\langle\cdot\rangle_{\mathcal M,\mathcal Z}\) pondera por \(\bar\varrho_{\rm a}\) en el mismo intervalo y \(^*\) designa anomalías de esa media. Su segundo término es una covarianza **entre perfiles verticales**. La covarianza turbulenta local de (2.79) pertenece a \(\mathbf j_f^{\,\mathrm{na}}\), que se excluye de \(\mathbf U_{f,\mathrm{ef}}\). Con contenido nulo la advección se anula y el cociente queda indefinido. Con contenido positivo, \(\bar\rho_f\,\mathrm dz/I_{f,\mathcal Z}\) es una medida de probabilidad. La media vectorial pertenece a la envoltura convexa cerrada de los valores esenciales del viento respecto de esa medida. Cada proyección queda entre los extremos esenciales correspondientes sobre el soporte de masa. Este diagnóstico euleriano local puede cambiar cuando varían los perfiles, las fuentes, la mezcla o los límites de integración. Una trayectoria material exige información cinemática propia. La evolución del centro de masa de una pluma depende también de la distribución espacial de los flujos, de los intercambios de frontera y de las fuentes y pérdidas diferenciales.

Con viento fijo y masa distribuida en niveles rápidos o con dirección favorable se puede obtener mayor flujo en esa dirección. El efecto sobre \(I_f\) depende de la **divergencia** del flujo y de los demás términos de (2.92). Un flujo intenso y horizontalmente uniforme tiene divergencia horizontal nula. Tampoco una salida de chorro o una confluencia geométrica determina por sí sola la tendencia de la concentración superficial. El solapamiento admite, entre otros orígenes, advección previa en una capa elevada, inyección local en altura o intercambio vertical durante el tránsito.

**Comprobación discreta de la Figura 2.15.** Se prescriben los estratos 0–500 m y 500–1000 m, densidad del aire \(1{,}15\,\mathrm{kg\,m^{-3}}\) y velocidades normales \((-4,+12)\,\mathrm{m\,s^{-1}}\), con sentido positivo hacia el receptor hipotético. Se considera únicamente advección. Los cuatro perfiles tienen \(I_f=20\,\mathrm{mg\,m^{-2}}\) y velocidad de aire media \(+4\,\mathrm{m\,s^{-1}}\). Los flujos de la tabla son por unidad de anchura.

| Concentración inferior / superior (\(\mathrm{\mu g\,m^{-3}}\)) | Flujo inferior / superior (\(\mathrm{mg\,m^{-1}\,s^{-1}}\)) | Neto (\(\mathrm{mg\,m^{-1}\,s^{-1}}\)) | Bruto (\(\mathrm{mg\,m^{-1}\,s^{-1}}\)) | \(U_{f,\rm ef}\) (\(\mathrm{m\,s^{-1}}\)) |
|---|---:|---:|---:|---:|
| 36 / 4 | −72 / +24 | −48 | 96 | −2,4 |
| 30 / 10 | −60 / +60 | 0 | 120 | 0 |
| 20 / 20 | −40 / +120 | 80 | 160 | +4,0 |
| 4 / 36 | −8 / +216 | 208 | 224 | +10,4 |

Los valores se comprobaron por suma de productos espesor × concentración × velocidad. A contenido y circulación fijos, el transporte neto puede invertirse o anularse aun con intercambios brutos considerables. El perfil uniforme recupera el primer término de (2.106) sin covarianza. El ejemplo es cinemático y los valores no caracterizan un SALLJ ni un episodio real.

**Sensibilidad barométrica, solo para la nota.** Con \(\bar\varrho_{\rm a}(z)=\varrho_0 e^{-z/H_\rho}\), \(H_\rho=8500\,\mathrm m\) y \(d=500\,\mathrm m\), las masas gaseosas de los dos estratos tienen razón superior/inferior \(r=e^{-d/H_\rho}\). La media del viento se obtiene como \((-4+12r)/(1+r)=4-8\tanh[d/(2H_\rho)]=3{,}764773706\,\mathrm{m\,s^{-1}}\). Se corrige \(+3{,}8824\,\mathrm{m\,s^{-1}}\) del informe de Carbon para estos parámetros. Con las concentraciones volumétricas y el viento prescritos, \(I_f\), los flujos neto y bruto y \(U_{f,\rm ef}\) conservan sus valores. Cambian la razón másica y la covarianza vertical ponderada, que compensan el cambio de la media del viento en (2.106). La figura mantiene la densidad constante aprobada.

**Magnitudes observables, precisión de la nota.** La carga másica \(I_f\) depende de los límites elegidos y del criterio de selección. La concentración superficial se evalúa cerca de la toma y representa masa por volumen en las condiciones de la medición. La profundidad óptica del aerosol, \(\mathrm{AOD}(\lambda_{\rm opt})=\int\beta_{\rm ext,aer}(\lambda_{\rm opt},z)\,\mathrm dz\), es adimensional. Tamaño, composición, estado de hidratación y longitud de onda afectan su relación con la masa. Seinfeld y Pandis, §24.5, p. 981 / PDF 1009, (24.24)–(24.25), ilustran esa relación para una capa de sulfato con una eficiencia másica dependiente de la humedad. El tratamiento óptico queda como antecedente auxiliar.

## 3. Inyección e intercambio entre capas

**Respaldo físico.** Freitas et al. (2007), §§2–3, pp. 3386–3390 / PDF 2–6, vinculan el ascenso de plumas de incendios con el aporte de calor, el tamaño del área activa, la dilución por incorporación lateral, la estratificación y, si se alcanza condensación, la contribución térmica de los cambios de fase. La carga de condensado puede también reducir la flotabilidad efectiva. Su umbral de velocidad para localizar el ascenso final y la distribución uniforme entre límites son decisiones de aquel modelo, no definiciones universales. La Fig. 7 muestra para una celda de la simulación el efecto de redistribuir verticalmente la fuente de **CO**. Los dos trazadores de la comparación tienen igual masa total emitida prescrita. La Fig. 8 ofrece un corte de tasas de emisión de CO por nivel. Esos resultados permiten distinguir la distribución de fuente de la concentración posterior. La flotabilidad de la pluma se debe a su contraste de densidad con el ambiente. \(w_*\) representa la escala de velocidad convectiva ambiental del Bloque 5.

**Convención editorial aprobada.** La altura física de emisión es la ubicación inicial de la liberación. La elevación de la pluma es el incremento de altura durante su ascenso inicial. Los límites de la capa de inyección acotan los niveles de entrada al transporte regional. La distribución efectiva \(g_f(z)\) describe la proporción de masa que entra en cada nivel. Indicar el datum vertical (altura sobre el terreno o altitud referida al nivel del mar) y el criterio de selección de \(f\).

**Partición conservativa, formulación propia.** Las tres tasas efectivas \(E_{f,\rm tot}\), \(E_{f,\rm sup}\) y \(E_{f,\rm vol}\) se expresan en \(\mathrm{kg\,m^{-2}\,s^{-1}}\) por unidad de área horizontal y se refieren a la misma selección. Para el intervalo completo \(J_{\rm iny}\),

\[
 E_{f,\rm tot}=E_{f,\rm sup}+E_{f,\rm vol},\qquad
 s_{\rm iny,f}(z)=E_{f,\rm vol}\,g_f(z),\qquad
 g_f\ge0,\quad \int_{J_{\rm iny}}g_f\,\mathrm dz=1 .
\]

El perfil tiene unidades de \(\mathrm m^{-1}\) y vale cero fuera de \(J_{\rm iny}\). La fuente volumétrica tiene unidades de \(\mathrm{kg\,m^{-3}\,s^{-1}}\). La fuente superficial se cuenta en la frontera y corresponde a \(E_f\) bajo las hipótesis del modelo de caja de (2.95). La integral completa de \(s_{\rm iny,f}\) recupera \(E_{f,\rm vol}\). Si el balance se limita a \([0,h]\), la entrada directa es \(E_{f,\rm sup}+E_{f,\rm vol}\int_{[0,h]\cap J_{\rm iny}}g_f\,\mathrm dz\), para una capa con base en el suelo. La masa inyectada por encima puede ingresar posteriormente mediante intercambio. Las pérdidas, transformaciones y cambios de clasificación durante el ascenso exigen un balance adicional para pasar de la emisión física a la efectiva. El máximo geométrico de la pluma solo acota su alcance. Por ejemplo, una inyección uniforme en 300–800 m, con tope de mezcla a 500 m, aporta \(0{,}4E_{f,\rm vol}\) directamente a la capa.

**Intercambio posterior.** Estabilidad y cizalladura controlan el acceso turbulento a niveles adyacentes. La convección puede elevar y redistribuir aerosol con el aire que sale de las corrientes ascendentes. La subsidencia puede cambiar la altura material de una capa y el movimiento relativo respecto de su tope. La convección ambiental posterior tiene un papel distinto de la flotabilidad inicial de una pluma. Una capa residual o elevada puede conservar y transportar aerosol y suministrarlo a la capa activa cuando hay incorporación, mezcla o movimiento descendente favorables. La incorporación cambia la razón másica de la capa según \(m_e(q_e-Q)\) bajo las hipótesis de (2.94). Como muestra (2.95), su signo depende del contraste de concentración en el caso homogéneo, y del avance del tope respecto del aire. Puede existir una contribución de flujo no advectivo aun cuando la parte advectiva relativa al tope se anule. También es posible el paso de una pluma sobre el receptor sin mezcla apreciable hacia la superficie.

**Recuperación de la integración regional reservada.** Para \(z_1(x,y,t)<z_2(x,y,t)\) diferenciables, aplicar Leibniz a (2.80). Usando las trazas interiores de cada frontera y \(\mathbf F_f=\bar\rho_f\widetilde{\mathbf u}+\mathbf j_f^{\,\mathrm{na}}\), resulta

\[
 \partial_t I_{f,\mathcal Z}+\nabla_h\cdot\mathbf G_{f,\mathcal Z}
 =\int_{z_1}^{z_2}\bar s_f\,\mathrm dz+B_1-B_2,\qquad
 B_i=F_{f,z}|_{z_i}-\mathbf F_{f,h}|_{z_i}\cdot\nabla_h z_i-
       \bar\rho_f|_{z_i}\partial_tz_i .
\]

Aquí \(B_i\) es positivo hacia arriba y se expresa por unidad de área horizontal. La base aporta \(B_1\) con traza \(z_1^+\) y el techo resta \(B_2\) con traza \(z_2^-\). Para una base fija y plana se recupera (2.92). Si \(z_i\) sigue al aire, se anula la contribución advectiva relativa a esa frontera. Al sumar dos estratos contiguos, las dos trazas del flujo relativo a la interfaz se cancelan bajo la condición de salto de (2.93), sin almacenamiento ni fuentes singulares allí. Para una región horizontal fija, el teorema de la divergencia agrega el transporte neto por su perímetro con normal exterior. La Figura 2.15 examina únicamente el flujo advectivo horizontal.

Esta extensión usa la misma hipótesis de frontera definida para los campos medios que el Bloque 5. Si el tope diagnóstico fluctúa entre realizaciones, el promedio puede involucrar correlaciones con el indicador de pertenencia a la capa. La velocidad de desplazamiento de la frontera, la velocidad del aire y el flujo de masa relativo a la interfaz son magnitudes distintas.

**Trazabilidad polinómica, solo para la nota.** Para \(c=5+2t+x+z\), \(F_x=x(3+z)\), \(F_z=4z+z^2\) y \(s=9+3z\), se integró cada polinomio y se evaluaron las derivadas y trazas con aritmética racional en \(x=0{,}7,\ t=0{,}6\). Los dos miembros son exactamente \(20{,}527744\) con \(z_1=1+0{,}15x-0{,}2t\) y \(z_2=3-0{,}07x+0{,}4t\). Con los mismos campos y las fronteras que describe el informe de Carbon, \(z_1=0{,}2+0{,}15x+0{,}1t\) y \(z_2=1{,}4+0{,}25x^2+0{,}2t\), ambos miembros son exactamente \(9{,}435878125\). Coincide con la comprobación del investigador.

El script accesible indicado en el informe, verify_b7_math.py dentro de scratch/ de la auditoría, inspeccionado y ejecutado, usa los campos **y las fronteras de Codex**. En esta ejecución devolvió \(20{,}5277440002\) por diferencias centradas y \(20{,}5277440000\) por integración y trazas. La huella SHA-256 del script consultado es 1dbec905e89b3cfb1b29d2b48ba7b883f35661f963a0104d90c82417045101b2. El informe no especifica campos completos para su par alternativo. Queda identificada la discrepancia entre su descripción y el archivo ejecutado, sin postular cómo se produjo. La identidad de Leibniz vale para ambos pares de fronteras.

## 4. Remoción seca y húmeda

### 4.1. Depósito seco y referencia del flujo

El viento y la turbulencia suministran partículas a la región próxima a la superficie. Allí la difusión browniana, la intercepción y la impactación pueden contribuir al contacto. La sedimentación por gravedad aporta un flujo dirigido hacia abajo aun con aire en reposo y puede actuar conjuntamente con esos mecanismos. La captura y retención dependen de las partículas y de la superficie. El rebote o la resuspensión modifican el intercambio neto. Se recomienda distinguir **velocidad terminal** \(v_{\rm t}\) de una partícula relativa al aire, de **velocidad de deposición** \(v_d\), vinculada al flujo hacia la superficie y a una concentración de referencia. Seinfeld y Pandis, §§19.1–19.2 y §19.4.2, justifican esta separación. El modelo de resistencias del ejemplo (19.5)–(19.7) incorpora sedimentación y supone retención perfecta al contacto. Para el manuscrito basta el significado físico de los pasos.

Se adopta \(D_f\geq0\) como magnitud del depósito. Con \(z\) creciente hacia arriba y suelo plano, fijo e impermeable al aire, \(F_{f,z}(0^+)=E_{f,\rm sup}-D_f\), incluyendo en el aporte ascendente la resuspensión si corresponde. Para \(C_{f,\rm ref}>0\), el cociente \(D_f/C_{f,\rm ref}\) define \(v_{d,f}\). Aplicar \(D_f=v_{d,f}C_{f,\rm ref}\ge0\) como cierre requiere especificar la altura \(z_{\rm ref}\), los tamaños, la superficie representativa y las condiciones de transferencia aerodinámica y próxima al suelo. Para identificar el flujo al nivel de referencia con el de superficie se necesita flujo aproximadamente constante entre ambos. Si \(v_{d,f}\) incluye sedimentación, representa el depósito total en la frontera. La sedimentación sigue en la divergencia del flujo relativo interior cuando corresponda.

**Espesor efectivo y decaimiento, reducción propia.** Para \(I_f>0\) y \(C_{f,\rm ref}>0\), definir \(H_{\rm ef}=I_f/C_{f,\rm ref}\). En ausencia de otros aportes, pérdidas e intercambios,

\[
 \frac{\mathrm d I_f}{\mathrm dt}=-D_f
 =-\frac{v_{d,f}}{H_{\rm ef}}I_f.
\]

Si \(C_{f,\rm ref}=0\) con contenido positivo, usar directamente el flujo de frontera. El límite \(H_{\rm ef}\to\infty\) reproduce \(D_f\to0\) bajo el cierre lineal con \(v_{d,f}\) acotado. Para masa inicialmente positiva y evolución absolutamente continua, el decaimiento exponencial con tasa constante positiva equivale a que \(v_{d,f}/H_{\rm ef}\) se mantenga igual a esa tasa casi en todo tiempo. Una caja con concentración uniforme, \(H\) fijo y \(v_{d,f}\) fijo es un caso suficiente. También son posibles perfiles no uniformes y parámetros variables con cociente constante. Para \(C_m=I_f/H\), la tasa logarítmica incluye además \(-\mathrm d\ln H/\mathrm dt\) cuando \(H\) varía, bajo el mismo balance de \(I_f\). Incluso con razón másica uniforme, \(C_{f,\rm ref}\) puede diferir de \(C_m\) si cambia la densidad con la altura.

Con \(H=1000\,\mathrm m\) y \(v_d=0{,}003\,\mathrm{m\,s^{-1}}\) (Seinfeld y Pandis, p. 1026 / PDF 1054), la escala de caja es \(\tau_d=3{,}858025\) días y la semivida \(2{,}674179\) días. El cálculo es ilustrativo. \(H/v_{\rm t}\) tendría, bajo aire inmóvil en la vertical y velocidad terminal constante, el significado de tiempo de caída de una partícula.

**Sensibilidad y resistencias, solo para la nota.** Con razón másica uniforme, densidad exponencial y referencia en la base, \(H_{\rm ef}/H=(H_\rho/H)(1-e^{-H/H_\rho})=0{,}9434169941\) para \(H_\rho=8500\,\mathrm m\) y \(H=1000\,\mathrm m\). A \(v_d\) fijo, el tiempo característico disminuye un \(5{,}6583\,\%\). Para reconstruir (19.6)–(19.7), usar la magnitud descendente \(D=(C_3-C_2)/r_a+v_s C_3=C_2/r_b+v_s C_2\), con \(C_1=0\) por retención perfecta. Al eliminar \(C_2\) se obtiene \(D/C_3=(1+r_a v_s)(1+r_b v_s)/(r_a+r_b+r_a r_b v_s)\), equivalente a

\[
 v_d=v_s+\frac{1}{r_a+r_b+r_a r_b v_s}.
\]

Las resistencias tienen unidades de \(\mathrm{s\,m^{-1}}\). En el límite \(v_s=0\) queda \(1/(r_a+r_b)\). Se trata del modelo de partículas con sedimentación y adhesión perfecta, con flujo aproximadamente constante en las subcapas.

### 4.2. Captura, retorno y pérdida húmeda

Seinfeld y Pandis, §§20.1, 20.3 y 20.4, sustentan la distinción entre activación de núcleos de condensación y captura de aerosol intersticial dentro de la nube, captura por hidrometeoros en caída por debajo de la nube, transporte de material incorporado, precipitación al suelo y eventual devolución por evaporación. La captura dentro de nubes puede ocurrir también por colisión. La terminología bibliográfica varía. Para la exposición conviene dar prioridad a «captura dentro de nubes», «captura bajo nubes» y «deposición húmeda en superficie» con sus procesos respectivos. El retorno por evaporación puede dejar residuos con composición y diámetro diferentes de los del aerosol capturado.

La nota de balance por fracciones ya separa los reservorios. Para un mismo constituyente \(s\), sean \(\rho_{s,A}\) y \(\rho_{s,H}\) las densidades de masa en aerosol suspendido e hidrometeoros por unidad de volumen de aire. Con las tasas volumétricas positivas \(\mathcal A_s\) de captura y \(\mathcal R_s\) de devolución, sus contribuciones conservativas son

\[
 \partial_t\rho_{s,A}+\nabla\cdot\mathbf F_{s,A}=-\mathcal A_s+\mathcal R_s,\qquad
 \partial_t\rho_{s,H}+\nabla\cdot\mathbf F_{s,H}=+\mathcal A_s-\mathcal R_s .
\]

Se han omitido aportes externos y conversiones químicas netas para aislar el intercambio. La suma cancela captura y devolución. Al integrar sobre un dominio atmosférico cerrado salvo por la salida hidrometeorológica a superficie, la masa conjunta decrece a razón de esa salida. El agua que adquiere el hidrometeoro del vapor pertenece al balance de agua. Los hidrometeoros quedan fuera de la selección PM₂,₅. Al devolver material al aerosol libre se evalúa \(W_f\) en el estado resultante, cuya composición y tamaño pueden cambiar debido a la coalescencia y a las reacciones en fase acuosa. La conservación de un constituyente en las transferencias permite, por tanto, cambios en la masa de \(f\). El portador gaseoso húmedo conserva la definición de los Bloques 1–2.

**Cierre de primer orden.** Para una captura local lineal por estado interno, con población de hidrometeoros y eficiencias dadas, \(s_{\rm capt,f}=-\Lambda_f\rho_f\) representa la transferencia desde el aerosol libre. La devolución puede intervenir como término separado. Una pérdida terminal efectiva exige condiciones adicionales sobre retorno, almacenamiento y entrega a superficie, o una parametrización neta unidireccional validada a la escala del balance. La ecuación (20.2) escribe una tasa de transferencia positiva hacia la lluvia bajo las condiciones declaradas en la fuente. (20.49), (20.51) y (20.61) llevan el signo negativo para la fase aerosol. Si se representa la misma pérdida mediante un sumidero volumétrico terminal, la salida en superficie ya está contabilizada.

Bajo las aproximaciones de (20.48)–(20.50), diámetro de gota \(D\) mucho mayor que el de partícula y rapidez terminal de la gota \(U_t(D)\) dominante en la velocidad relativa, el coeficiente local de captura se obtiene de \(\int (\pi D^2/4) U_t(D)\,E(D,\boldsymbol\xi)N_{\rm lluvia}(D)\,\mathrm dD\), con \(E\) eficiencia adimensional de colección respecto del barrido geométrico y \(N_{\rm lluvia}\mathrm dD\) número de gotas por volumen de aire. El integrando tiene unidades de \(\mathrm{s^{-1}}\) después de integrar los diámetros. \(E\) puede depender del tamaño, de la difusión browniana, de intercepción e inercia y de otras propiedades de la partícula y la gota. El caudal de precipitación líquido se relaciona con el momento \(\int (\pi D^3/6)U_t(D)N_{\rm lluvia}(D)\,\mathrm dD\), en \(\mathrm{m\,s^{-1}}\) en SI. Dos espectros con el mismo caudal pueden tener tasas de captura diferentes. La intensidad y el acumulado en superficie tampoco prescriben dónde ni cuánto tiempo se superpusieron las gotas y el aerosol.

**Extensión propia al estado interno y al corte.** Si \(\Lambda(\boldsymbol\xi)\geq0\) es la tasa local para cada estado y \(W_f\) se evalúa en las condiciones de captura del aerosol, entonces

\[
 s_{\rm capt,f}
 =-\int_{\mathcal S}W_f m n\,\Lambda(\boldsymbol\xi)\,\mathrm d\boldsymbol\xi
 =-\rho_f\Lambda_f,\qquad
 \Lambda_f=\frac{\int_{\mathcal S}W_f m n \Lambda(\boldsymbol\xi)\,\mathrm d\boldsymbol\xi}{\rho_f}
 \quad(\rho_f>0).
\]

Para \(\rho_f=0\) la contribución de captura es nula, aunque el cociente no se define. Los pesos \(W_f\) y \(W_{f^\complement}\) son complementarios. Sus tasas suman la captura de la masa particulada total, sin imponer el mismo \(\Lambda_f\) a ambas fracciones. Los términos de redistribución aprobados en (2.26)–(2.30) y (2.48) permanecen cuando cambian tamaño, composición o clasificación. El coeficiente resultante puede cambiar aunque el espectro de gotas sea fijo, porque evoluciona la distribución de aerosol. Seinfeld y Pandis (20.59)–(20.61) respaldan el principio de ponderación por masa, bajo su hipótesis de densidad particulada constante. El uso de \(m(\boldsymbol\xi)\) y \(W_f\) es una extensión de la tesis.

La captación integrada de la columna es \(\int \rho_f\Lambda_f\,\mathrm dz\), en \(\mathrm{kg\,m^{-2}\,s^{-1}}\). Dividirla por un contenido positivo da una tasa efectiva de capa. La definición local de \(\Lambda_f(t)\) admite una distribución de tamaños cambiante y devolución modelada por separado. El signo de su tendencia depende de la evolución de las tasas por clase y de la distribución de la masa.

**Captura diferencial con tasas constantes, deducción del investigador reservada a la nota.** Para clases de masa \(m_j\ge0\) con \(\dot m_j=-\Lambda_jm_j\) y \(\Lambda_j\ge0\) constantes, sea \(M=\sum_j m_j>0\) y \(\Lambda_f=\sum_j\Lambda_jm_j/M\). Con momentos ponderados finitos hasta orden dos y derivación admisible bajo la suma, la regla del cociente da

\[
 \frac{\mathrm d\Lambda_f}{\mathrm dt}
 =-\frac{\sum_j\Lambda_j^2m_j}{M}
   +\left(\frac{\sum_j\Lambda_jm_j}{M}\right)^2
 =-\operatorname{Var}_m(\Lambda_j)\le0.
\]

Para un número finito de clases basta que las tasas sean finitas y la masa inicial total positiva. Para infinitas clases, un segundo momento inicial finito permite dominar las sumas para tiempos posteriores. Hay igualdad cuando las clases con masa positiva tienen la misma tasa. Con precipitación variable o procesos adicionales, como fuentes, retorno, química o redistribución entre clases, la derivada incluye sus aportes y puede tener cualquier signo.

**Promedio de Favre.** Con \(q_f=\rho_f/\varrho_{\rm a}\) y las fluctuaciones de Favre del Bloque 4,

\[
 \overline{\Lambda_f\rho_f}
 =\bar\varrho_{\rm a}
   \left(\widetilde{\Lambda_f}\,\widetilde q_f+
         \widetilde{\Lambda_f'' q_f''}\right).
\]

Se presupone existencia de esos promedios. Donde falta aerosol seleccionado, extender \(\Lambda_f\) por cero para efectuar la descomposición, conservando nulo el producto físico. Definir \(\overline{\Lambda_f\rho_f}/\bar\rho_f\) para \(\bar\rho_f>0\) conserva exactamente la tasa media. Prescribir el producto de medias como cierre exige justificar qué se hace con la covarianza. Para dos realizaciones equiprobables y densidad común, \((\Lambda_1,\Lambda_2)=(\lambda_0,3\lambda_0)\) y \((q_1,q_2)=(q_0,3q_0)\) con \(\lambda_0,q_0>0\) dan covarianza \(+\lambda_0 q_0\). El orden inverso de \(q\) da \(-\lambda_0q_0\). El ejemplo y el caso de covarianza nula quedan en la nota. En el balance de razón másica (2.81) se mantiene el término \(-\widetilde q_f\,\bar s_{\rm a}\) cuando hay una fuente o pérdida de masa del portador gaseoso húmedo.

## 5. Escalas temporales, supervivencia y concentración

**Reconstrucción propia.** Se sigue una cantidad etiquetada de aerosol de la misma fracción con masa \(m_f^{\rm seg}(t)\) en un sistema que acompaña su movimiento. El cierre reduce el problema a pérdidas terminales lineales prescritas, sin fuentes posteriores de la etiqueta, sin intercambio de masa con otros conjuntos salvo esas pérdidas y con una selección fija o cuya evolución ya esté contabilizada por el modelo. Sean \(\lambda_f(t)\geq0\) integrable localmente y \(\mathcal E_f(t_0,t)=\int_{t_0}^{t}\lambda_f(r)\,\mathrm dr\) la exposición adimensional a las pérdidas. Entonces

\[
 \frac{\mathrm dm_f^{\rm seg}}{\mathrm dt}=-\lambda_f(t)m_f^{\rm seg},
 \qquad
 \frac{m_f^{\rm seg}(t)}{m_f^{\rm seg}(t_0)}
   =\exp[-\mathcal E_f(t_0,t)]
   \quad (m_f^{\rm seg}(t_0)>0).
\]

La evaluación de una tasa local a lo largo de una trayectoria exige que esta represente el recorrido del material y que la historia de sus exposiciones sea conocida. La notación \(\mathcal E_f\) identifica la exposición adimensional y distingue esta cantidad de las emisiones \(E_{f,\rm sup}\) y \(E_{f,\rm vol}\). Se suman tasas de pérdidas terminales distintas de la misma masa disponible si los cierres son compatibles y cada término se cuenta una sola vez. La suma se plantea condicionada al estado o la historia pertinente, con independencia de que los campos meteorológicos estén correlacionados. Captura y precipitación posterior del mismo material se representan como etapas del balance de reservorios. El flujo seco de frontera entra como tasa efectiva tras una reducción de caja u otra ponderación justificada.

**Supervivencia de una pluma con exposiciones distintas.** Con pesos \(w\) dados por las fracciones iniciales de masa del material seguido, la supervivencia de la pluma es \(\mathbb E_w[e^{-\mathcal E}]\). Por convexidad estricta,

\[
 \mathbb E_w[\exp(-\mathcal E)]\geq
 \exp[-\mathbb E_w(\mathcal E)] .
\]

Para exposición media finita hay igualdad exactamente cuando \(\mathcal E\) es constante casi seguramente respecto de esos pesos. Para una distribución no degenerada la desigualdad es estricta, sin exigir varianza finita. El resultado compara el cálculo por porciones con su **media real ponderada**. Una trayectoria particular puede sobreestimar o subestimar la supervivencia según su exposición. El sesgo de la concentración superficial requiere además el transporte y la mezcla en el receptor.

**Ejemplo de Carbon comprobado independientemente.** Dos ramas con igual masa inicial y exposiciones \(0{,}162\) y \(1{,}458\) dan una exposición media de \(0{,}810\). La media de las dos supervivencias es \(0{,}5415712083\) y la supervivencia calculada con la exposición media es \(0{,}4448580662\). La diferencia relativa a esta última es \(21{,}740224\,\%\). Las supervivencias por rama son \(e^{-0{,}162}\) y \(e^{-1{,}458}\), a ambos lados de la media de supervivencia, lo cual explicita el límite de usar una sola curva.

| Cantidad | Interpretación |
|---|---|
| Tiempo de transporte | Intervalo entre salida y llegada por un recorrido o, para una pluma, una distribución de tiempos de tránsito. \(L/U\) vale como estimación para un tramo representativo de longitud \(L\) y rapidez aproximadamente constante a lo largo de él. |
| Edad del aerosol | Tiempo desde la emisión de la partícula primaria o desde el origen definido para una masa marcada. La formación secundaria, los cambios de fase y la mezcla producen distribuciones de edades, dependientes de la definición de origen. |
| Tiempo característico de remoción | \(1/\lambda_f\) para una tasa constante positiva. Para tasa variable, el tiempo de reducción al factor \(e^{-1}\) desde \(t_0\) es el primer intervalo con exposición acumulada igual a 1, si se alcanza. |
| Tiempo de residencia | Duración de permanencia hasta salir del reservorio definido por uno de los procesos de salida incluidos. El cociente contenido/tasa de (2.4) interpreta la residencia media bajo renovación estacionaria, con todos los egresos pertinentes. Una edad al observar la pluma y una duración de residencia de una cohorte son estadísticas distintas. |
| Vida media o semivida | En el uso de esta propuesta, tiempo para que permanezca la mitad de la masa inicial, \(\ln 2/\lambda_f\) para tasa constante o exposición \(\ln 2\) en el caso variable, si se alcanza. Escribir «semivida» y «residencia media» evita la ambigüedad de «vida media». |
| Fracción de masa remanente | \(e^{-\mathcal E_f}\) en el modelo lineal, con valor 1 a exposición cero y 0 en el límite de exposición infinita. |

Con tasa constante, \(\mathcal E_f=T_{\rm tr}/\tau_f\). Esta comparación permite distinguir pérdidas débiles (\(\mathcal E_f\ll1\), supervivencia aproximada \(1-\mathcal E_f\)) de pérdidas importantes (\(\mathcal E_f\) del orden de uno o mayor). Una exposición que converge a un valor finito deja una fracción remanente positiva. Como comprobación propia, \(432\,\mathrm{km}\) a \(8\,\mathrm{m\,s^{-1}}\) dan \(15\,\mathrm h\). Una tasa seca **efectiva de caja** de \(3\times10^{-6}\,\mathrm{s^{-1}}\) durante 15 h y una pérdida húmeda terminal de \(6\times10^{-5}\,\mathrm{s^{-1}}\) durante un total de 3 h dan exposiciones \(0{,}162\) y \(0{,}648\). Con exposición total \(0{,}810\), la supervivencia es \(0{,}4448580662\). Con solo la pérdida húmeda es \(0{,}523090913\). Distribuir esas 3 h en tramos conserva el resultado si las tasas prescritas acumulan la misma exposición. Los parámetros son ilustrativos. La lluvia acumulada y la altura geométrica por sí solas dejan indeterminadas ambas tasas.

**Recuperación de la distinción masa–concentración.** Para un volumen material homogéneo de tamaño \(V(t)\), sujeto al cierre anterior y sin intercambios diferenciales, la concentración volumétrica cumple

\[
 \frac{C(t)}{C(t_0)}
 =\frac{V(t_0)}{V(t)}\,e^{-\mathcal E_f},\qquad
 \frac{\mathrm d C}{\mathrm dt}=-\left(\lambda_f+\frac{\mathrm d\ln V}{\mathrm dt}\right)C .
\]

La regla del cociente recupera (2.2)–(2.3) y, para evolución material local, (2.49). Si el volumen contiene toda la masa trazada y duplica su tamaño, la razón de concentraciones es \(0{,}2224290331\) en el ejemplo. La expansión diluye la concentración y conserva la masa remanente. La mezcla con aire vecino, la dispersión entre volúmenes, los cambios de clasificación, las emisiones adicionales y la producción secundaria requieren sus propios términos. La concentración medida cerca del suelo también depende de cuánto material ingresa a la capa y de cómo se distribuye en ella. El factor de supervivencia describe la masa remanente bajo su cierre y por sí solo carece de la información espacial que requiere la concentración en el receptor.

## 6. Fuentes verificadas y localizadores

PDF indica página física, contada desde 1. Se distingue el cotejo anterior del investigador y Codex, la lectura puntual para esta propuesta y la inspección visual de figuras. Las lecturas de libros se limitan a los pasajes indicados. El PDF de Freitas et al. se verificó íntegro y se leyó su desarrollo sobre ascenso e inyección y los pasajes pertinentes de sus resultados. Su bibliografía y las comparaciones cuantitativas restantes no se auditaron exhaustivamente.

| Uso | Localizador verificable | Procedencia del cotejo y alcance |
|---|---|---|
| 1. Depósito húmedo, captura y devolución | Seinfeld y Pandis (2016), 3.ª ed., cap. 20, §§20.1, 20.3–20.4, pp. 856–858 / PDF 884–886, Fig. 20.1 y (20.1)–(20.3); pp. 868–870 / PDF 896–898, (20.45)–(20.52); pp. 872–874 / PDF 900–902, Figs. 20.6–20.7, (20.59)–(20.61) y párrafo final de §20.4. | Lectura directa de Codex y cotejo prioritario del investigador. Codex inspeccionó Fig. 20.1, Fig. 20.7 y los signos de pp. 869–870 y 873. El dictamen completo está en §7.1. |
| 2. Depósito seco y escala \(H/v_d\) | Seinfeld y Pandis (2016), 3.ª ed., §§19.1–19.2, pp. 829–832 / PDF 857–860, (19.1), (19.5)–(19.7), Fig. 19.1; §19.4.2, pp. 836–837 / PDF 864–865, (19.18)–(19.21); §19.7, pp. 851–852 / PDF 879–880; §25.4, p. 1026 / PDF 1054, expresión posterior a (25.47). | Lectura directa de Codex y cotejo del investigador de pp. 829–832 y 1026. Fig. 19.1 y signo de (19.1) verificados visualmente también por Codex. |
| 3. Inyección de incendios | Freitas et al. (2007), versión publicada, §§2–3, pp. 3386–3390 / PDF 2–6, (1)–(5) en p. 3387 y Fig. 4 en p. 3390; §5, pp. 3392–3395 / PDF 8–11, Figs. 7–8 y (10). | Lectura directa de Codex y cotejo del investigador. Codex inspeccionó las Figs. 4, 7 y 8. Se distinguen la distribución de la fuente y la concentración posterior. La Fig. 4 es una sensibilidad de modelo y las comparaciones de §5 corresponden a CO. |
| 4. Corredor y variabilidad sinóptica | Vera et al. (2006), versión publicada, pp. 65–66 / PDF 3–4 y pp. 70–71 / PDF 8–9, Figs. 8–9 y Tabla 1 p. 75 / PDF 13; Wang y Fu (2004), versión publicada, §§3–4, pp. 1251, 1252 y 1255 / PDF 5, 6 y 9, Figs. 4, 5 y 9; Insel, Poulsen y Ehlers (2010), §§4.1–4.2, PDF 6–8 de publicación anticipada sin folios impresos, Figs. 4–7. | Cotejo directo previo del investigador y Codex para los resultados prioritarios. Se recuperó el registro y la lectura textual de Vera sobre CJE/NCJE para su eventual delimitación. Fig. 8 de Vera y Fig. 5 de Wang y Fu bastan para la mención breve. Insel aporta un contraste condicionado al modelo, sin usar las unidades ambiguas de su Fig. 6. |
| 5. Intercambio, escalas y trazabilidad con bloques anteriores | Stull (1988), §11.2.3, p. 457 / PDF 466, (11.2.3a–c) y Fig. 11.13; Wallace y Hobbs (2006), 2.ª ed., §9.3, pp. 398–399 / PDF 415–416, Fig. 9.21 y §8.1.4, pp. 334–335 / PDF 351–352, Figs. 8.29–8.30; Holton (2004), 4.ª ed., pp. 68–71 / PDF 81–84, (3.18)–(3.24), Figs. 3.6–3.7. | Cotejos anteriores consolidados. Recuperar Stull para distinguir movimiento del tope y del aire, Wallace y Hobbs para la capa residual y el alcance de las trayectorias, y Holton para el contraste entre movimiento de sistema y parcelas. No se requiere citar nuevamente todos los pasajes en la versión final. |
| 6. Residencia y óptica | Seinfeld y Pandis (2016), 3.ª ed., §2.1, pp. 19–22 / PDF 47–50, (2.1)–(2.9) y (2.13)–(2.15); §24.5, p. 981 / PDF 1009, (24.24)–(24.25). | Lectura directa. Residencia contrastada con las condiciones de (2.4) de la tesis y tasa constante con la exposición variable propia. El pasaje óptico ilustra el caso particular de sulfato. |

**Complementos de consulta directa.** Jacobson (2005), 2.ª ed., §3.3.4, pp. 75–76 / PDF 91–92, (3.57)–(3.59), separa sedimentación, deposición y captación en el balance por intervalos de tamaño. §18.8.9, pp. 634–635 / PDF 650–651, (18.76)–(18.79), distingue activación y captura por hidrometeoros y usa un operador discreto por clases. §§20.2–20.3, pp. 665 y 670–671 / PDF 681 y 686–687, Fig. 20.3, ofrece un contraste de sedimentación y deposición. Se leyó el texto y se localizó el pie de la figura, sin usar valores del gráfico. Hanna, Briggs y Hosker (1982), DOE/TIC-11223, cap. 10, §§10-2–10-3, pp. 67–68 y 71–72 / PDF 75–76 y 79–80, (10.9)–(10.10), describe la caída, la pérdida exponencial, su integración y la limitación para aerosoles polidispersos. Vallero (2008), 4.ª ed., cap. 22, §I.A–D, pp. 582–584 / PDF 607–609, proporciona una distinción complementaria entre altura física y altura efectiva para chimeneas. Se leyó el pasaje y se reserva su formulación de fuente puntual industrial. Para alturas diagnósticas basta el respaldo de pp. 539–540 / PDF 564–565 ya cotejado en el Bloque 5. Estos complementos no requieren acumular citas si las fuentes rectoras sostienen el argumento.

**Referencia aprobada para futura incorporación y ya archivada.** S. R. Freitas, K. M. Longo, R. Chatfield, D. Latham, M. A. F. Silva Dias, M. O. Andreae, E. Prins, J. C. Santos, R. Gielow y J. A. Carvalho Jr. (2007). *Including the sub-grid scale plume rise of vegetation fires in low resolution atmospheric transport models*. *Atmospheric Chemistry and Physics* 7, 3385–3398. DOI 10.5194/acp-7-3385-2007. Versión editorial publicada de 14 páginas y 826 153 bytes, cotejada byte a byte con la copia archivada. Carbon confirmó tamaño y huella y el investigador verificó el ejemplar también desde Termux. SHA-256 9af7cc3283f907c2ca7ad9e46247a3cba675d15b82606c01f36a5474d8d1fa87. Archivo en /home/dbaez/biblioteca_tesis/ciencias_atmosfericas/circulacion_regional/Freitas_et_al_2007_Plume_rise_vegetation_fires.pdf. Referencia incorporada a referencias.bib al redactar el bloque, con la clave freitas2007plumerise. [Ficha editorial y versión publicada](https://acp.copernicus.org/articles/7/3385/2007/)

## 7. Dictámenes bibliográficos definitivos

Los siguientes dictámenes registran el cotejo directo del investigador posterior al informe /tmp/AUDITORIA_CARBON_BLOQUE7.md. Corrigen sus atribuciones y delimitan las reconstrucciones de la tesis. Las observaciones documentales quedan en esta nota.

### 7.1. Seinfeld y Pandis

El ejemplar verificado es *Atmospheric Chemistry and Physics*, **tercera edición, 2016**. La segunda edición de 2006 identificada por Carbon no corresponde al ejemplar ni a estos localizadores.

| Localización | Dictamen del investigador |
|---|---|
| Pp. 856–858 / PDF 884–886 | La Fig. 20.1 muestra transferencias reversibles y deposición terminal. La forma advectiva de (20.1) equivale al término en divergencia cuando \(C_{im}\nabla\cdot\mathbf v_m\) es nulo o se compensa en la formulación. Su equivalencia requiere examinar hipótesis, en particular para una fase con velocidad de caída. (20.2) lleva signo positivo porque cuantifica la transferencia hacia la lluvia y declara irreversibilidad e independencia de la captación previa. |
| Pp. 868–870 / PDF 896–898 | En la p. 869, antes de (20.49), *rainout* se aplica a captura bajo nube, en discordancia con pp. 856 y 858. Usar «captura dentro de nubes», «captura bajo nubes» y «deposición húmeda». (20.45)–(20.50) son correctas bajo sus aproximaciones. El signo negativo de (20.49) es correcto. (20.51) integra la tasa sobre todos los diámetros. (20.52) usa un momento distinto del espectro de gotas para la intensidad, expresada en \(\mathrm{m\,s^{-1}}\) con datos SI y convertible a \(\mathrm{mm\,h^{-1}}\). |
| Pp. 872–874 / PDF 900–902 | La Fig. 20.6 usa radio de partícula en abscisas y la Fig. 20.7 usa diámetro. En la Fig. 20.7 se comparan gotas de 0,2 y 2 mm con intensidad de 1 mm/h. El mínimo de Greenfield ilustra selectividad. Los intervalos aproximados dependen de las condiciones y se refieren a tamaño físico. (20.59)–(20.61) son correctas en el planteamiento del libro, que explicita la hipótesis de densidad de partícula y cuya formulación admite \(\Lambda_m\) variable. Introducir \(W_f\) y la masa dependiente del estado interno es una extensión propia. (20.62)–(20.63) corresponden a gases. La p. 874 distingue la activación de la captura de aerosol intersticial dentro de nubes. |
| Pp. 829–832 / PDF 857–860 | (19.1), impresa en p. 829 y explicada en p. 830, lleva signo negativo para flujo descendente con eje ascendente. El texto especifica altura de referencia y flujo aproximadamente constante. La Fig. 19.1 y (19.2) exponen el modelo conceptual para gases. (19.3)–(19.5) pasan a magnitudes positivas descendentes. (19.6)–(19.7) son correctas bajo sus hipótesis. La reconstrucción de resistencias se conserva en §4.1. |
| P. 1026 / PDF 1054 | \(H/v_d\) es una estimación característica válida en el contexto de una columna lagrangiana. \(H_{\rm ef}\) explicita la relación entre el perfil, la concentración de referencia y la escala seca, como extensión propia. |

### 7.2. Freitas et al. (2007)

| Localización | Dictamen del investigador |
|---|---|
| P. 3387 / PDF 3 | (1)–(5) incluyen flotabilidad, incorporación lateral de aire, difusión y microfísica. \(\gamma=0{,}5\) es una decisión de cierre. Se discute físicamente la influencia del viento horizontal en la incorporación lateral, pero las ecuaciones presentadas carecen de esa dependencia explícita. La p. 3396 carece del reconocimiento explícito de esta omisión que le atribuyó Carbon. |
| P. 3388 / PDF 4, Tabla 1 | 45 %, 75 % y 97 % son fracciones de biomasa consumida en la fase de llama. La fracción de masa emitida requiere factores de emisión por constituyente y fase. Los valores de la tabla quedan fuera de la futura parametrización de la tesis. |
| Pp. 3388–3390 / PDF 4–6, Figs. 2–4 | El umbral de 1 m/s de velocidad vertical y el reparto uniforme entre límites de inyección son decisiones de ese modelo. La sensibilidad física se relaciona con estructura termodinámica, estabilidad, condensación, tamaño e intensidad del incendio. Los intervalos de altura son resultados de experimentos de modelización y su alcance corresponde a las condiciones ensayadas. |
| Pp. 3392–3393 / PDF 8–9, Figs. 7–8 | La Fig. 7 distingue las fuentes verticales de CO y las concentraciones posteriores. En la comparación se mantuvieron la masa total emitida y los valores iniciales de fondo. La Fig. 8 muestra un corte de tasas de emisión de CO. Un reparto inicial con contribuciones superficiales y elevadas admite perfiles posteriores de concentración diversos. |
| Pp. 3393–3395 / PDF 9–11, (10) | Las comparaciones observacionales y los experimentos de transporte corresponden a CO. (10) carece de los términos explícitos de deposición y transformación de aerosol necesarios para PM₂,₅. En p. 3394 los autores advierten que parte de la concordancia a baja altura se debe a errores compensados: sobrestimaciones del espesor de capa límite y de la fracción de humo inyectada en ella. Se usa el artículo para el mecanismo, sin extrapolar cuantitativamente la permanencia o las concentraciones superficiales de CO al aerosol. |

**Conversión de fracciones de biomasa a contaminante, reconstrucción propia reservada a la nota.** Si \(\beta\) es la fracción de biomasa consumida en fase de llama y \(EF_{f,\rm llama}\), \(EF_{f,\rm latente}\) son las masas de contaminante \(f\) emitidas por masa de biomasa consumida en cada fase, para una partición en esas dos fases con emisión total positiva la fracción emitida en fase de llama es

\[
 \beta_f=\frac{\beta\,EF_{f,\rm llama}}
 {\beta\,EF_{f,\rm llama}+(1-\beta)\,EF_{f,\rm latente}}.
\]

Para \(0<\beta<1\), \(\beta_f=\beta\) exige igualdad de ambos factores de emisión. En los extremos, toda la emisión corresponde a la única fase activa si su factor es positivo. Esta reconstrucción no se atribuye al artículo.

Los cotejos regionales anteriores siguen vigentes. Se conservan como incidencias reservadas la remisión discordante a Fig. 4c para julio en Wang y Fu p. 1252 / PDF 6 y la incompatibilidad dimensional de la Fig. 6 de Insel, PDF 7. El pie de Fig. 5 de Wang y Fu y los perfiles de Fig. 7 de Insel respaldan la lectura regional usada aquí.

## 8. Figura 2.15 y selección editorial definitiva

**Figura única aprobada.** El panel (a) separa los tres perfiles de aerosol para mantener visible cada escalón. Comparte el eje de altura y la escala de concentración, con el viento común en su propia escala y una referencia punteada en \(+4\,\mathrm{m\,s^{-1}}\). El panel (b) usa una escala horizontal común y una referencia de flujo cero. Las barras sólidas muestran las contribuciones firmadas por estrato, el rombo identifica el neto y la barra tramada representa la magnitud bruta en los tres escenarios. Las etiquetas se leen por posición y forma en escala de grises. Las velocidades efectivas se dan en el pie. El control uniforme figura únicamente en la tabla de §2.2 y en las comprobaciones del script. La aprobación visual del investigador abarca la composición y el pie.

**Reproducción.** Ejecutar desde la raíz con Python y Matplotlib mediante el comando «python scripts/generar_fig_solapamiento_vertical.py». El script infiere la ruta de salida y admite --output para regenerar en otro destino. Con Matplotlib 3.11.1, NumPy 2.4.6, DejaVu Serif y STIX, la regeneración en el clúster coincidió byte a byte. El PDF tiene una página de \(450\times334{,}8\) puntos, fuentes incrustadas y contenido vectorial. Se inspeccionó en color y escala de grises. El script verifica los valores de §2.2, las cotas de la velocidad efectiva y la identidad con (2.106).

| Archivo | SHA-256 |
|---|---|
| [fig_02_solapamiento_vertical.pdf](../figuras/fig_02_solapamiento_vertical.pdf) | b8431ac91e7c52055e23e04d587c52a6c29de14cc3c914b7d0c45cffa36d0aac |
| [generar_fig_solapamiento_vertical.py](../scripts/generar_fig_solapamiento_vertical.py) | 30518c097739af3caf87892b62b85b7b3ac6fe0bac5dbf78147743bebb927be4 |

**Pie aprobado e incorporado.** Solapamiento vertical entre viento y aerosol en un corte diagnóstico instantáneo por unidad de anchura transversal. (a) Dos estratos de 0–500 m y 500–1000 m con densidad del aire de \(1{,}15\,\mathrm{kg\,m^{-3}}\) y vientos normales de \(-4\) y \(+12\,\mathrm{m\,s^{-1}}\), respectivamente. El signo positivo apunta hacia un receptor hipotético. La media del viento ponderada por masa de aire es \(+4\,\mathrm{m\,s^{-1}}\). Los pares de concentraciones inferior/superior son \(36/4\), \(30/10\) y \(4/36\,\mathrm{\mu g\,m^{-3}}\), con \(I_f=20\,\mathrm{mg\,m^{-2}}\) en cada caso. (b) Las barras sólidas muestran las contribuciones advectivas firmadas. El rombo marca el flujo neto, suma algebraica de ambas contribuciones, y la barra tramada, el flujo bruto, suma de sus magnitudes. Las velocidades efectivas del aerosol son \(-2{,}4\), \(0\) y \(+10{,}4\,\mathrm{m\,s^{-1}}\), respectivamente. En la compensación exacta, dos flujos de sentidos opuestos dan un neto nulo y un bruto positivo. Ejemplo cinemático idealizado que considera únicamente la advección.

**Contenido del manuscrito.** Circulación regional, flujo integrado y velocidad efectiva, transporte neto y bruto, partición conservativa de emisiones, intercambio entre estratos, deposición seca y espesor efectivo, balance de aerosol libre e hidrometeoros, captura ponderada por masa, una precisión breve sobre promedios y covarianzas, supervivencia y desigualdad de Jensen, distinción de escalas temporales y síntesis de los siete bloques. La estructura y el número de ecuaciones responderán a su función y a las referencias cruzadas.

**Contenido reservado a la nota.** Sensibilidad barométrica, pruebas polinómicas, derivación de resistencias, integrales microfísicas, deducción de la tendencia de \(\Lambda_f\), contraejemplos de covarianza, relación entre biomasa consumida y contaminante emitido, discrepancias de las fuentes y comprobaciones numéricas completas. La supervivencia se apoya en ecuaciones y cálculos. El intercambio vertical se apoya en las Figuras 2.11 y 2.12 y en los balances (2.92)–(2.95).

**Cierre propuesto, en forma de guía argumental.** La conservación fija qué entra, sale, se transforma y se acumula. La termodinámica y la estabilidad condicionan el acceso a otras alturas. La organización del viento establece direcciones y recorridos posibles. La turbulencia y la evolución de la capa límite modulan el intercambio entre niveles, mientras la dispersión afecta dónde y durante cuánto tiempo se distribuye una pluma. El flujo regional depende del solapamiento entre esa masa y el viento. La deposición y las transferencias de fase modifican la masa disponible, y las transformaciones y la selección pueden cambiar \(f\) aunque otras definiciones de masa se conserven. El paso de la pluma, su incorporación a la capa del receptor y el procedimiento de medición de la sección 2.2 deben vincularse para interpretar un registro superficial.

Los fundamentos permiten plantear grupos de información exógena físicamente pertinentes: extensión y persistencia del viento a distintos niveles, estructura térmica y húmeda, estratificación y diagnósticos de mezcla, movimientos verticales, precipitación coincidente con el transporte e indicios de emisión o aerosol aguas arriba con representación de altura. La disponibilidad y resolución de los datos determinan qué puede evaluarse. Su valor predictivo incremental requiere validación empírica dentro del diseño temporal. Se reservan WRF–CHIMERE y sus cierres, el tratamiento de CAMS y GFAS, la configuración de inyección y remoción, el análisis de E01–E15, los diagnósticos de simulaciones y la selección de predictores. No se atribuyen los episodios a una circulación o fuente particular.

## 9. Integración en el manuscrito y verificación

El bloque se incorporó en prosa continua en pp. impresas 81–89 / PDF 82–90. Comienza en la misma p. 81 que cierra el Bloque 6. La Figura 2.15 quedó en p. 83 / PDF 84, con su pie íntegro y tras el párrafo de interpretación cuantitativa. La síntesis atmosférica y la transición predictiva quedaron juntas en p. 89 / PDF 90. El marco teórico ocupa pp. impresas 4–89 / PDF 5–90 y el manuscrito completo tiene 96 páginas PDF.

| Desarrollo | Ecuaciones | Páginas impresas / PDF |
|---|---|---|
| Contenido, velocidad efectiva y transporte seccional | (2.108)–(2.110) | 81–82 / 82–83 |
| Partición de emisiones e intercambio entre estratos | (2.111)–(2.112) | 84–85 / 85–86 |
| Deposición seca y espesor efectivo | (2.113)–(2.114) | 85–86 / 86–87 |
| Reservorios, captura ponderada y promedio de Favre | (2.115)–(2.117) | 86–87 / 87–88 |
| Supervivencia de masa y Jensen | (2.118)–(2.119) | 88 / 89 |

Se emplearon Vera et al. (2006), Wang y Fu (2004), Insel et al. (2010), Seinfeld y Pandis (2016) y Freitas et al. (2007), con los localizadores aprobados. La última referencia es [17] en p. 95 / PDF 96, con los diez autores registrados en el archivo bibliográfico.

XeLaTeX y Biber produjeron el PDF completo con numeración continua, citas y referencias cruzadas resueltas. Se revisaron visualmente las páginas del bloque y la bibliografía nueva. Se comprobó el prefijo consolidado del capítulo y de la bibliografía, el texto maquetado de los Bloques 1–6 y los SHA-256 del PDF y el script aprobados. Persistieron únicamente los dos avisos Perl preexistentes de Biber y el de xdvipdfmx.

## 10. Aprobación y cierre atmosférico

El investigador aprobó el contenido científico y la composición del Bloque 7, incluidas las ecuaciones (2.108)–(2.119), la Figura 2.15, la síntesis y la referencia [17]. Se aplicaron dos precisiones textuales.

- En la p. 85, la contribución advectiva relativa se anula cuando la velocidad normal de la frontera coincide con la componente normal de la velocidad media de Favre del aire portador. Puede subsistir intercambio no advectivo.
- En la p. 86, el balance de reservorios de (2.115) se establece en ausencia de fuentes adicionales, transformaciones netas e intercambios con el exterior distintos de la deposición terminal \(P\).

La aprobación cierra los siete bloques de fundamentación atmosférica tras la investigación bibliográfica, la validación independiente, las reconstrucciones matemáticas y el cotejo visual de fuentes originales. Los dos párrafos finales aprobados distinguen la pertinencia física de una variable de su capacidad predictiva incremental. Podrá aprovecharse el espacio de la p. 89 según la futura arquitectura y composición de la sección siguiente.

La recompilación conserva la extensión y la paginación aprobadas. Las 119 ecuaciones y las 15 figuras mantienen su numeración consecutiva. Se verificaron los diez autores de la referencia [17], las citas y referencias cruzadas, la integridad del contenido aprobado y los SHA-256 de la figura y su generador. Las diferencias en el texto maquetado se limitan a las pp. impresas 85–86 / PDF 86–87, inspeccionadas visualmente. Persisten únicamente los avisos técnicos ya registrados, sin desbordamientos.

Quedan pendientes la sincronización Debian–clúster, la revisión integral de la Sección 2.3, la evaluación de la propuesta de Carbon, el cotejo independiente de Codex y la aprobación de la arquitectura de los fundamentos matemáticos y computacionales. Los cambios que pudieran resultar de la revisión integral de la Sección 2.3 requieren justificación y aprobación del investigador.
