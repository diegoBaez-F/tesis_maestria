# Propuesta científica del Bloque 4 de la sección 2.3

Investigación para revisión del autor. Punto de partida: Bloques 1–3 consolidados en 28f4f70fae553bd11fc27c624c34d9449904c5e5. Las selecciones, extensiones y figuras propuestas quedan sujetas a evaluación.

## Arquitectura

1. **De la flotabilidad y la cizalladura al transporte turbulento.** Retomar la estabilidad del Bloque 2 y la divergencia del flujo de momento del Bloque 3. Introducir la transferencia de energía desde el flujo medio por cizalladura y el aporte o consumo por flotabilidad según el signo de su flujo. Explicar el intervalo de escalas, la transferencia neta hacia las escalas disipativas en el cuadro usual de cascada tridimensional y el papel de la viscosidad molecular. Un número de Reynolds de escala $U_\ell\ell/\nu_{\rm a}$ permite motivar la comparación entre advección y viscosidad sin volver al Reynolds de partícula de la sección 2.2. Una separación espectral puede orientar la elección del promedio en ciertos casos. Dejar fuera el cálculo de espectros, las leyes de similitud y el presupuesto completo de energía cinética turbulenta.
2. **Promedio estadístico y ponderación por masa.** Introducir Reynolds como operador de referencia y Favre como ponderación por la densidad del portador. Distinguir promedio de conjunto, promedio temporal sobre un registro y promedio espacial. Esta unidad fija las convenciones para todos los balances que siguen.
3. **Balances y significado de sus flujos.** Integrar aquí las unidades preliminares sobre ecuaciones y sobre flujos. Seguir la continuidad del aire, el balance del aerosol seleccionado y la cantidad de movimiento. Usar el calor como ejemplo de la diferencia entre una covarianza cinemática y un flujo físico. Presentar una sola derivación conservativa a densidad variable y recuperar el caso de fluctuaciones de densidad despreciables como límite. Conectar el aerosol con (2.47)–(2.50) y el esfuerzo con (2.64).
4. **Cierre y alcance del transporte por gradiente.** Mostrar por qué los balances exactos introducen covarianzas desconocidas. Presentar la difusión turbulenta local como cierre de primer orden y contrastar sus predicciones con el transporte que realizan estructuras que recorren varios niveles. Esta distinción retoma la advertencia sobre estabilidad local del Bloque 2.
5. **Escalas resueltas y parametrizadas.** Distinguir el promedio estadístico del filtrado a escala finita, explicar por qué aparece un flujo residual y conectar esta elección con la interpretación de un campo meteorológico o de concentración. Las configuraciones efectivas de los modelos y la representatividad de sus salidas corresponden a Metodología.

## Fundamentos y extensiones al aerosol

### Operador de promedio

Para la derivación, elegir un promedio de conjunto a posición y tiempo fijos, con medida fija y momentos finitos. Los campos medios son deterministas respecto del conjunto. La propiedad multiplicativa $\overline{\bar A B}=\bar A\bar B$, junto con la linealidad y la conservación de constantes, implica idempotencia y permite obtener $\overline{A'}=0$, $\overline{\bar A B'}=0$ y $\overline{AB}=\bar A\bar B+\overline{A'B'}$ para $A'=A-\bar A$. Intercambiar el promedio y una derivada exige regularidad que permita derivar bajo la esperanza, o las condiciones análogas de integrabilidad en una formulación débil.

Una ventana temporal a posición fija y una media espacial sobre un volumen a tiempo fijo representan operaciones diferentes. Si se estiman estadísticas de conjunto a partir de una sola realización, se necesitan hipótesis ergódicas para la estadística y la dirección de muestreo pertinentes, además de una ventana adecuada. En una ventana deslizante de anchura fija la convolución ideal conmuta con la derivada temporal en ausencia de efectos de borde, aunque en general no es idempotente. Una ventana o un soporte variable puede introducir términos adicionales. En particular, el promedio de una derivada temporal en un intervalo fijo es la diferencia entre extremos dividida por su duración. El símbolo de promedio estadístico debe distinguirse del promedio vertical de capa del Bloque 3 y de las perturbaciones respecto de un perfil de referencia del Bloque 1.

### Densidad variable

El portador sigue siendo la mezcla gaseosa de aire seco y vapor de agua, sin condensado. $\mathbf u$ es su velocidad media másica a escala instantánea y $\varrho_{\rm a}$ su densidad. Para $\bar\varrho_{\rm a}>0$,

$$
\widetilde A=\frac{\overline{\varrho_{\rm a}A}}{\bar\varrho_{\rm a}},
\qquad A''=A-\widetilde A,
\qquad \overline{\varrho_{\rm a}A''}=0.
$$

En general $\overline{A''}\ne0$ y $\widetilde A-\bar A=\overline{\varrho_{\rm a}'A'}/\bar\varrho_{\rm a}$. La densidad es una ponderación de la medida base, por lo que Favre no constituye una cuarta modalidad de muestreo. En general, el operador ponderado no conmuta con las derivadas. Se promedian primero las ecuaciones conservativas con la barra y luego se reexpresan los productos con la tilde. Se recupera Reynolds cuando las fluctuaciones de densidad se anulan, incluso si la densidad media sigue estratificada. Altitud, humedad y baja compresibilidad acústica no autorizan por sí solas a ignorar toda covarianza de densidad.

### Continuidad y transporte seleccionado

De (2.43) con la generalización de (2.50) se obtiene exactamente

$$
\partial_t\bar\varrho_{\rm a}+\nabla\cdot(\bar\varrho_{\rm a}\widetilde{\mathbf u})
=\bar s_{\rm a}.
$$

La evaporación o condensación de agua puede contribuir a $s_{\rm a}$ al cruzar la frontera de la fase gaseosa. El caso establecido en (2.43) corresponde a $s_{\rm a}=0$. Desde (2.46) y (2.47), una **extensión propia** al aerosol seleccionado es

$$
\begin{aligned}
\bar\rho_f &=\bar\varrho_{\rm a}\widetilde q_f,\\
\overline{\rho_f\mathbf u} &=\bar\rho_f\widetilde{\mathbf u}+\mathbf J_f^{\rm turb},
\qquad
\mathbf J_f^{\rm turb}=\bar\varrho_{\rm a}\widetilde{q_f''\mathbf u''},\\
\partial_t\bar\rho_f+
\nabla\cdot(\bar\rho_f\widetilde{\mathbf u}+\overline{\mathbf j_f^{\,\rm rel}}+\mathbf J_f^{\rm turb})
&=\bar s_f,\\
\bar\varrho_{\rm a}(\partial_t+\widetilde{\mathbf u}\cdot\nabla)\widetilde q_f
&=\bar s_f-\widetilde q_f\,\bar s_{\rm a}
-\nabla\cdot(\overline{\mathbf j_f^{\,\rm rel}}+\mathbf J_f^{\rm turb}).
\end{aligned}
$$

El segundo renglón se obtiene expandiendo $q_f\mathbf u$ en medias y fluctuaciones ponderadas y usando la nulidad de las fluctuaciones ponderadas de primer orden. El último resulta al expandir el flujo medio y restar $\widetilde q_f$ por la continuidad media. El término $-\widetilde q_f\bar s_{\rm a}$ no supone una factorización de $\overline{q_f s_{\rm a}}$ en (2.50). Con fuente de aire nula, se recupera la estructura de (2.49) con los flujos correspondientes al promedio. $\bar\rho_f$ tiene unidades de masa por volumen, $\widetilde q_f$ de masa de aerosol por masa de aire y ambos flujos de $\mathrm{kg\,m^{-2}\,s^{-1}}$. Conviene mantener $\rho_f$ y $\varrho_{\rm a}$ tipográficamente distintos.

Como comprobación algebraica adicional,

$$
\mathbf J_f^{\rm turb}=
\overline{\rho_f'\mathbf u'}-\widetilde q_f\,\overline{\varrho_{\rm a}'\mathbf u'} .
$$

Si $q_f$ es constante en todas las realizaciones, $\mathbf J_f^{\rm turb}=\mathbf0$ aunque haya una covarianza entre concentración másica y velocidad debida a la densidad. La difusión browniana, la sedimentación y otras velocidades de las partículas respecto del gas pertenecen a $\mathbf j_f^{\,\rm rel}$ a escala instantánea. La covarianza surge de la advección por la velocidad del aire. Si se parte de un flujo dispersivo ya parametrizado a la misma escala, debe identificarse qué intercambio representa antes de añadir una covarianza. El intercambio en la superficie conserva el tratamiento de frontera del Bloque 1.

La selección está incluida en $\rho_f$, $\mathbf j_f^{\,\rm rel}$ y $s_f$ antes de promediar. En particular, $\bar\rho_f=\int_{\mathcal S}m\,\overline{W_fn}\,\mathrm d\boldsymbol\xi$ bajo integrabilidad de este momento, y los cambios de selección de (2.48) permanecen en $\bar s_f$. Con selección ambiental variable, promediar $W_fn$ implica su covarianza. Evaluar $W_f$ en una humedad media requiere una aproximación adicional. La deducción se formula a partir del balance instantáneo ya proyectado. Un cierre que opere primero en el espacio de estados requiere volver a aplicar la regla de ponderación de (2.48). Si el peso prescrito es determinista pero varía en el espacio, dicho cierre conserva el término proporcional a $\nabla W_f$ al atravesar ambientes de diferente selección.

### Momento y calor

Para promediar (2.64), escribir primero el balance conservativo de momento. Si se incluye intercambio de masa con el portador, debe especificarse el intercambio de momento por unidad de volumen $\mathbf m_{\rm a}$ de forma compatible. En el caso mecánico de referencia se propone prescindir tanto de la fuente de masa gaseosa como de la transferencia interfásica directa. Sea $\sigma^{\rm mol}_{ij}$ la tensión molecular y sea $\partial_j$ la derivada en la dirección $j$ en un marco cartesiano local. La forma promediada general se escribe

$$
\mathcal R_{ij}=\overline{\varrho_{\rm a}u_i''u_j''},
\qquad
\partial_t(\bar\varrho_{\rm a}\tilde u_i)
+\partial_j(\bar\varrho_{\rm a}\tilde u_i\tilde u_j)
=-\partial_i\bar p+\partial_j(\overline{\sigma^{\rm mol}_{ij}}-\mathcal R_{ij})
+\bar\varrho_{\rm a}[\mathbf g_{\rm ef}-2\boldsymbol\Omega_\oplus\times\widetilde{\mathbf u}]_i
+\bar m_{{\rm a},i}.
$$

Se contrajo el índice $j$ y se consideraron gravedad y rotación independientes de la realización. Al convertir a aceleración material media, la contribución de intercambio es $(\bar m_{{\rm a},i}-\tilde u_i\bar s_{\rm a})/\bar\varrho_{\rm a}$. Para omitirla si se conserva la fuente, debe justificarse que la combinación completa es pequeña, incluida su parte debida a la correlación velocidad–fuente. Mantener en el registro esta extensión de movimiento y especificar en el manuscrito el caso mecánico simplificado que se adopta. El balance general del aerosol conserva $s_{\rm a}$.

$\mathcal R_{ij}$ representa el flujo en dirección $j$ de la componente $i$ del momento. Sus unidades son $\mathrm{N\,m^{-2}}$. Si domina la divergencia vertical y se toma la normal hacia arriba, $\boldsymbol\tau=(\mathcal R_{xz},\mathcal R_{yz})$ y $\mathbf a_{\tau,h}=-\bar\varrho_{\rm a}^{-1}\partial_z\boldsymbol\tau$ para la contribución turbulenta. Con la tensión de Reynolds definida como el negativo del flujo, se invertiría el signo de su contribución en el balance. El balance con arrastre del Bloque 3 se recupera bajo sus hipótesis de capa, incluida $\boldsymbol\tau(h)=0$ y la condición superficial $\boldsymbol\tau_s=-\varrho_{\rm ref}C_d|\mathbf V|\mathbf V$. La dirección de transporte del flujo $\boldsymbol\tau$ es vertical y las componentes del momento transportado son horizontales.

El flujo advectivo turbulento vertical de entalpía gaseosa es $\bar\varrho_{\rm a}\widetilde{w''h_{\rm a}''}$, en $\mathrm{W\,m^{-2}}$. Si la composición es fija y $c_p$ constante, se reduce a $c_p\bar\varrho_{\rm a}\widetilde{w''T''}$. Con composición variable, su descomposición contiene covarianzas de humedad y de temperatura con humedad, detalladas en el retorno crítico. La covarianza cinemática $\widetilde{w''\theta''}$, en $\mathrm{K\,m\,s^{-1}}$, requiere el factor de Exner para convertirla si la presión es común en cada punto de promedio. Sustituir Favre por Reynolds y aproximar el factor de Exner por uno son pasos independientes. La flotabilidad requiere la variable de densidad apropiada, representada por $\theta_v$ a primer orden y bajo las hipótesis del diagnóstico húmedo sin condensado. El balance completo de energía húmeda queda para otros desarrollos.

### Aproximación local y límites

A modo de cierre vertical de primer orden pueden examinarse

$$
\boldsymbol\tau\approx-\bar\varrho_{\rm a}K_m\partial_z\widetilde{\mathbf u}_h,
\qquad
J^{\rm turb}_{f,z}\approx-\bar\varrho_{\rm a}K_f\partial_z\widetilde q_f .
$$

El cierre para el flujo cinemático de $\theta$ se escribe análogamente sin factor de densidad y con su propio coeficiente $K_\theta$. Cada $K$ tiene unidades $\mathrm{m^2\,s^{-1}}$. El cierre escalar positivo produce un flujo dirigido en contra del gradiente. Con un coeficiente variable se conserva la forma divergente. En la aproximación tensorial, un tensor simétrico semidefinido positivo garantiza flujo disipativo en la proyección sobre el gradiente. Los coeficientes turbulentos dependen del estado y de la escala de descripción del flujo, pueden ser anisótropos y difieren entre magnitudes transportadas.

Aplicado al aerosol, este es un cierre propuesto para un escalar mezclado por el aire. El grado de seguimiento de los remolinos, el cambio de selección y los procesos diferenciales de las partículas condicionan su utilidad. Incluso sin fluctuaciones de densidad, $\nabla\bar\rho_f=\bar\varrho_{\rm a}\nabla\widetilde q_f+\widetilde q_f\nabla\bar\varrho_{\rm a}$. Con un único valor constante de razón másica compartido por todas las realizaciones, una densidad media decreciente con la altura hace que un cierre sobre concentración prediga un flujo ascendente donde la covarianza de Favre se anula. La disminución de densidad es una condición de ese ejemplo. La interpretación como difusión local resulta más plausible si los desplazamientos de mezcla son pequeños frente a la escala de variación del gradiente medio y el flujo se ajusta con suficiente rapidez. La escala lagrangiana que aparece al derivar una difusividad constante y el cierre de fuentes reactivas plantean condiciones adicionales para esos problemas particulares.

Wallace y Hobbs (9.10)–(9.12) muestran la aparición de un momento de tercer orden al formular una ecuación para el flujo de calor y el recurso al cierre local. Holton, p. 125, indica que se puede mantener un flujo de calor positivo en una capa casi neutra. Stull, p. 210, considera el transporte de calor a favor del gradiente de temperatura potencial y, en §6.8, el intercambio no local. Conviene distinguir tres situaciones: transporte desde niveles alejados, flujo con gradiente local casi nulo y flujo con proyección positiva sobre el gradiente. Un transporte no local puede presentar cualquiera de esos signos. La evidencia leída se refiere al calor. Para el aerosol demuestra la necesidad de examinar el cierre, no el signo del flujo en un episodio concreto. No se recomienda interpretar un coeficiente negativo como una difusividad física general.

### Resolución y filtrado

Es suficiente separar tres conceptos. El promedio estadístico representa momentos del conjunto. Un filtro espacial a escala $\Delta$ retiene una banda de escalas según su núcleo. La malla y el esquema numérico condicionan qué movimientos se resuelven efectivamente. Para un filtro con núcleo fijo la descomposición algebraica exacta es

$$
\mathcal R_{ij,\Delta}
=\bar\varrho_{{\rm a},\Delta}
(\widetilde{u_i u_j}_{\Delta}-\widetilde u_{i,\Delta}\widetilde u_{j,\Delta}).
$$

El análogo para el aerosol usa $q_f$ y $\mathbf u$. Usar este momento en un balance con la misma estructura diferencial requiere que el filtro de base conmute con las derivadas, como en una convolución de anchura fija lejos de fronteras. La identificación con el producto filtrado de residuos punto a punto requiere la extracción de factores resueltos. La sola idempotencia no la garantiza: una proyección espectral abrupta puede retener aportes de productos cruzados de modos resueltos y no resueltos. Mencionar la diferencia entre ecuaciones promediadas y simulación de grandes remolinos. Dejar la relación entre filtro, malla, límite de representación de una onda y resolución efectiva al tratamiento metodológico.

## Fuentes y orden sugerido para la lectura directa

Páginas físicas del PDF contadas desde 1 en cada archivo cotejado. Los tramos indicados se examinaron selectivamente mediante el texto de las fuentes. Se señala aparte dónde se inspeccionó la figura original.

| Prioridad | Fuente y localización | Función |
|---|---|---|
| 1 | Roland B. Stull, *An Introduction to Boundary Layer Meteorology*, reimpresión de la 1.ª edición de 1988, Kluwer, §§2.4.1–2.4.3, pp. 35–41 / PDF 47–53, ecs. (2.4.1a–d), serie (2.4.2), (2.4.3a–c). Leer primero pp. 35–37 y 39–41 / PDF 47–49 y 51–53. | Tipos de promedio y reglas de Reynolds. Examinar con especial atención el enunciado de ergodicidad de p. 37 y el intercambio de operadores. |
| 2 | Mark Z. Jacobson (2005), *Fundamentals of Atmospheric Modeling*, 2.ª ed., Cambridge, §§3.3.1–3.3.2, pp. 69–74 / PDF 85–90, ecs. (3.33)–(3.55). Leer primero pp. 71–74 / PDF 87–90, ecs. (3.42)–(3.55). | Covarianzas, razón másica del gas húmedo, aproximación de densidad y cierre. El libro no da el balance exacto de Favre con fuente y selección que se propone arriba. |
| 2 | Hussein Aluie (2013), *Physica D* 247(1), pp. 54–65. Versión de autor v2, §2.2, pp. 4–5 / PDF 4–5, ecs. (6)–(7), y §§3.1–3.2, pp. 7–8 / PDF 7–8, ecs. (9)–(12), (19)–(20). Leer primero pp. 7–8 de la versión de autor. | Complemento primario para la ponderación de densidad y el momento central filtrado. La paginación interna citada corresponde a la versión de autor. El intervalo de páginas de revista procede de la ficha publicada. [Versión de autor](https://arxiv.org/pdf/1012.5877) · [Artículo](https://doi.org/10.1016/j.physd.2012.12.009) |
| 3 | Stull, §6.1, pp. 197–198 / PDF 207–208, y §6.4.1, pp. 203–204 / PDF 213–214, ecs. (6.4.1a–c), en particular (6.4.1b). James R. Holton (2004), *An Introduction to Dynamic Meteorology*, 4.ª ed., Elsevier Academic Press, §5.3.2, pp. 124–125 / PDF 137–138, en particular p. 125 / PDF 138. | Problema de cierre, unidades y signo de $K$, ejemplo atmosférico de sus límites. |
| 3 | John M. Wallace y Peter V. Hobbs (2006), *Atmospheric Science: An Introductory Survey*, 2.ª ed., Elsevier Academic Press, §§9.1.4–9.1.5, pp. 381–383 / PDF 398–400, ecs. (9.9)–(9.12). Fig. 9.8, p. 382 / PDF 399, cotejada visualmente. | Flujo cinemático y sensible, momentos y cierre. La Fig. 9.8 explica el signo para intercambios locales. La exposición sobre los grandes remolinos está en p. 383. |
| 4 | Stull, §§2.1–2.2, pp. 29–33 / PDF 41–45, especialmente pp. 32–33 / PDF 44–45 y Fig. 2.2, cotejada visualmente. Wallace y Hobbs, §9.1.3, pp. 379–380 / PDF 396–397, ecs. (9.6)–(9.8). | Espectro esquemático de frecuencia del viento, cascada, y producción de turbulencia. La Fig. 2.2 es un caso esquemático basado en Van der Hoven, con ejes de frecuencia y periodo, y el texto reconoce flujos sin un mínimo espectral marcado. |
| 4 | Stull, §§3.4.2–3.4.3, pp. 87–90 / PDF 99–102, y §§3.4.6 y 3.5.3, pp. 92 y 93–94 / PDF 104 y 105–106, ecs. (3.4.6a–b), (3.5.3c–g). Holton, §5.1.2, pp. 118–119 / PDF 131–132, ecs. (5.6)–(5.8). | Formas atmosféricas simplificadas y signo de la divergencia de las covarianzas. Para retomar la justificación física del Bloque 3 sirven las ecuaciones de Holton. |
| 5 | Jacobson, §3.3.4, pp. 75–76 / PDF 91–92, ecs. (3.57)–(3.59). Stull, §§6.4.4–6.4.5, pp. 206–210 / PDF 216–220, ecs. (6.4.4a–h), y §6.8, p. 225 / PDF 235. Wallace y Hobbs, §9.3.5, pp. 396–398 / PDF 413–415. | Jacobson distingue difusión turbulenta, sedimentación y procesos de captación y remoción en ecuaciones por número y volumen de componentes. Stull y Wallace–Hobbs fundamentan los límites del transporte local. Reservar los esquemas concretos de capa límite. |

## Precauciones bibliográficas y de notación

- Stull, p. 37, presenta la equivalencia de promedios junto a homogeneidad y estacionariedad. La igualdad de medias de conjunto bajo traslaciones y la convergencia de estimadores de una realización son propiedades diferentes. Por ejemplo, un campo igual en todo punto y tiempo a una variable aleatoria común es estacionario y homogéneo, pero cada realización tiene su propia media. Es una precisión de alcance del enunciado, no una errata tipográfica.
- Jacobson, p. 72 / PDF 88, sustituye primero $\varrho_{\rm a}$ por $\bar\varrho_{\rm a}$ para las ecs. (3.46)–(3.49). En §3.3.1 combina promedio temporal y de volumen de malla. Conviene declarar por separado la hipótesis de densidad y el operador estadístico adoptado. En (3.58)–(3.59) presenta sedimentación entre capas como tasas netas, consistente con una divergencia discretizada si se conserva el intercambio entre celdas. En la tesis se mantiene la formulación continua mediante flujo relativo. Evitar trasladar automáticamente los términos de sus bins al balance de masa seleccionada.
- Holton, §5.1.2, deriva sus ecuaciones de Reynolds con la continuidad simplificada de (5.5). Stull usa también ecuaciones simplificadas como caso atmosférico. La continuidad con fuente y el momento seleccionado de esta nota son extensiones de los balances aprobados de la tesis.
- Wallace y Hobbs, p. 280 / PDF 297, ec. (7.10) y texto después de (7.11), ya revisados en el Bloque 3. Si el símbolo de fuerza sigue designando aceleración y $\tau$ conserva unidades de esfuerzo, la expresión en el texto requiere el inverso de densidad que aparece en (7.10). Mantener la convención de flujo del Bloque 3. La Fig. 9.8 muestra una covarianza cinemática y se limita a desplazamientos de corta escala.
- Usar $s_{\rm a}$ para la fuente de masa gaseosa y $\bar s_f$ para el balance seleccionado completo. Reservar las primas simples para Reynolds y dobles para Favre tras definirlas, pues en el Bloque 1 las primas tenían un uso local respecto de un perfil de referencia. El símbolo $q_f$ conserva su base de masa húmeda gaseosa y $q_v$ sigue representando la humedad específica. Para disipación, si llegara a introducirse, usar $\varepsilon_{\rm turb}$ para distinguirla del cociente termodinámico $\epsilon$.

## Figura candidata y contenidos reservados

La primera opción es un esquema propio de dos corrientes de igual probabilidad a una misma altura, en una aproximación cinemática de Boussinesq con densidad de referencia común. Las velocidades son $w=\pm w_0$ y las temperaturas potenciales $\theta=\theta_0(z)\pm\delta\theta$, con signos emparejados. Así $\bar w=0$ y $\overline{w'\theta'}=w_0\delta\theta>0$, incluso para $\partial_z\theta_0=0$, mientras el cierre local da cero. Si se incluye un panel con gradiente positivo, la predicción local es negativa. La figura aísla la dependencia del flujo respecto de la correlación y puede acompañarse de un perfil que muestre el origen de las corrientes. Es un ejemplo cinemático idealizado. La segunda opción, de menor prioridad, ilustra el caso de $q_f$ uniforme con concentración variable por densidad, suficiente como ejemplo algebraico en el texto. Un espectro esquemático duplicaría la explicación de escalas.

- **Bloque 5:** estructura y evolución de la capa límite, estabilidad dinámica y Richardson, semejanza, calentamiento superficial, inversión, entrainment, modulación diurna y oscilación inercial. Aquí se deja planteado el motivo físico de cierres no locales y se reservan sus formulaciones concretas para cuando sean necesarias.
- **Bloque 6:** trayectorias, autocorrelaciones lagrangianas, difusividad en el marco lagrangiano, dispersión de partículas y modelos de pluma.
- **Bloque 7:** transporte regional, superposición vertical entre viento y aerosol, balances de columna y remoción. Conservar el planteamiento de frontera móvil y los regímenes regionales del registro del Bloque 3.
- **Metodología:** resolución efectiva y parametrizaciones de WRF y CHIMERE, escala de las salidas, datos superficiales y concordancia entre magnitudes observadas y simuladas.

La validación de la formulación central, las decisiones bibliográficas y la figura se documentan en el retorno crítico y en el cotejo final del investigador.

## Retorno crítico a la auditoría de Gemini 4 Carbon

Se revisaron las siete secciones del informe original conservado en /tmp/AUDITORIA_CARBON_BLOQUE4.md. El investigador respalda preliminarmente la arquitectura y el balance promediado de aerosol. Los resultados siguientes distinguen la reconstrucción matemática propia del cotejo puntual de los ejemplares. Se conservan como registro científico mientras se decide la redacción.

### Balances, promedio y filtrado

- **§§1 y 3.2 del informe.** Se confirman el portador gaseoso húmedo, el balance con fuente, las dos expresiones equivalentes de $\mathbf J_f^{\rm turb}$ y la cancelación exacta de $\overline{q_f''s_{\rm a}}$. En efecto, $(\partial_t+\mathbf u\cdot\nabla)(\varrho_{\rm a}q_f'')$ se pasa a forma de flujo con la continuidad y, al promediar, $\overline{\varrho_{\rm a}Dq_f''/Dt}=\nabla\cdot\mathbf J_f^{\rm turb}-\overline{q_f''s_{\rm a}}$. La última contribución coincide con la del miembro derecho de (2.50) y se cancela. Se prefiere la derivación conservativa más breve en el manuscrito. El mapa correcto es (2.42) derivada material, (2.43) continuidad sin fuente, (2.46) razón másica, (2.47) balance conservativo seleccionado, (2.48) ponderación del flujo relativo, (2.49) formas materiales sin fuente gaseosa y (2.50) forma material generalizada. La convención de esfuerzo se introduce en la prosa anterior a (2.71), que es el balance de capa con arrastre.
- **§§2.1 y 3.4.** Se acepta precisar la propiedad de extracción de factores medios. Con densidad constante, la proyección periódica $P_6$ es idempotente y $P_6\cos(7x)=0$, pero $P_6[\cos(5x)\cos(7x)]=\tfrac12\cos(2x)$. Incluso el producto de dos modos resueltos puede tener una componente eliminada. Una esperanza condicional sobre una partición fija sí satisface la propiedad multiplicativa dentro de cada celda, aunque eso no asegura conmutación con derivadas espaciales. En un filtro general, el momento central derivado de los productos conservativos es válido donde la densidad filtrada sea no nula. Una convolución positiva normalizada preserva positividad en el portador, propiedad que no se presupone para una proyección espectral abrupta.
- **Desarrollo reservado sobre filtrado.** La expansión de Carbon en un aporte de productos resueltos, dos productos cruzados y un producto de residuos, §3.4, es válida por linealidad en un solo nivel de filtrado. La propiedad multiplicativa garantiza que los primeros dos tipos de aportes se anulen para cualquier par de campos. Para campos particulares pueden anularse por otras razones. La identidad de Germano relaciona momentos a *dos niveles de filtrado* y es otro resultado. Para el bloque basta el momento central ponderado de Aluie, ecs. (9)–(12). Mantener la distinción entre anchura del filtro, espaciamiento, límite de representación y resolución efectiva en Metodología. [Germano, 1992, ecs. (12) y (33), pp. 327 y 330 / PDF 3 y 6](https://www.ams.jhu.edu/~eyink/Turbulence/classics/Germano92.pdf)

### Conmutador diferencial de Favre

En §§2.4.1 y 3.1 del informe, la falta de conmutación se debe a la correlación con la derivada de la densidad. Un gradiente o tendencia de densidad por sí solo es insuficiente. Se adopta la primera igualdad de Carbon y se corrige la segunda. Denotemos en este cálculo $\rho=\varrho_{\rm a}$, $C=\overline{\rho'A'}$ y $\partial_s$ una derivada que conmuta con el promedio base. Por regla del producto,

$$
\bar\rho\,\partial_s\widetilde A
=\overline{\rho\,\partial_s A}+\overline{A\,\partial_s\rho}
-\widetilde A\,\partial_s\bar\rho.
$$

Luego, usando $A''=A'-C/\bar\rho$ y $\partial_s\rho=\partial_s\bar\rho+\partial_s\rho'$,

$$
\partial_s\widetilde A-\widetilde{\partial_s A}
=\frac{\overline{A''\,\partial_s\rho}}{\bar\rho}
=\frac{\overline{A'\,\partial_s\rho'}}{\bar\rho}
-\frac{C}{\bar\rho^2}\,\partial_s\bar\rho.
$$

En la ruta alternativa, $\widetilde A=\bar A+C/\bar\rho$, el término $\overline{\rho'\partial_s A'}$ que aparece al derivar $C$ se cancela con el de $\widetilde{\partial_s A}$. La media $\overline{A''}=-C/\bar\rho$ se anula cuando $C=0$. Con las realizaciones equiprobables $(\rho,A)=(1,0),(2,t)$, se tiene $\widetilde A=2t/3$ y $\partial_t\widetilde A=\widetilde{\partial_t A}=2/3$. La expansión errónea daría $1/6$. Se comprobó la fórmula con aritmética exacta en este caso y también con densidades y derivadas de densidad distintas entre realizaciones. Conservar esta derivación en el registro y enunciar en el manuscrito la cautela de conmutación.

### Intercambio interfásico de momento y entalpía gaseosa

**§2.2.** Para un mecanismo de transferencia de masa, escribir $\mathbf m_{\rm a}=s_{\rm a}\mathbf u_\Gamma+\mathbf f_{\rm int}$. Si hay mecanismos simultáneos con distintas velocidades interfaciales, se suman los productos de cada tasa por su velocidad. Bajo un cambio uniforme de velocidad $\mathbf V_0$ la fuente conservativa se transforma en $\mathbf m_{\rm a}+s_{\rm a}\mathbf V_0$, mientras que $\mathbf m_{\rm a}-s_{\rm a}\mathbf u$ y $\bar{\mathbf m}_{\rm a}-\bar s_{\rm a}\widetilde{\mathbf u}$ son invariantes. Esto concierne al término de intercambio, evaluado en marcos inerciales, y no a aplicar sin transformación una traslación al balance completo en el marco terrestre rotatorio. El término medio es

$$
\bar{\mathbf m}_{\rm a}-\bar s_{\rm a}\widetilde{\mathbf u}
=\overline{s_{\rm a}(\mathbf u_\Gamma-\mathbf u)+\mathbf f_{\rm int}}
+\overline{s_{\rm a}\mathbf u''}.
$$

La ausencia de retroceso instantáneo anula el primer término. La anulación del segundo es una hipótesis distinta. La correlación $\overline{s_{\rm a}\mathbf u''}$ puede existir incluso si $\bar s_{\rm a}=0$. Si $s_{\rm a}$ es no nulo y constante entre realizaciones, aún puede contribuir a través de $\overline{\mathbf u''}=\bar{\mathbf u}-\widetilde{\mathbf u}$. Un ejemplo con densidades instantáneas $(1,2)$, velocidades $(0,3)$ y tasas $(1,0)$, equiprobables y en unidades coherentes, da $\widetilde u=2$, $\overline{m}=0$ y $\overline{m}-\widetilde u\bar s=-1$, pese al intercambio comóvil en cada realización. Para la versión principal se propone declarar explícitamente el caso mecánico sin fuente ni fuerza interfásica.

**§2.3.** La aproximación a composición fija de la propuesta era un caso particular. La expresión de Carbon para $h_{\rm a}''$ no reproduce el centrado de un producto. Para $H=h_v-h_d$ y $h_{\rm a}=h_d+q_v H$, bajo la misma ponderación en todas las tildes,

$$
\begin{aligned}
\widetilde{h_{\rm a}}&=\widetilde h_d+\widetilde q_v\widetilde H+\widetilde{q_v''H''},\\
h_{\rm a}''&=h_d''+\widetilde q_v H''+\widetilde H q_v''
+q_v''H''-\widetilde{q_v''H''},\\
\frac{J_h^{\rm turb}}{\bar\varrho_{\rm a}}
&=\widetilde{w''h_d''}
+\widetilde q_v\widetilde{w''H''}
+\widetilde H\widetilde{w''q_v''}
+\widetilde{w''q_v''H''}.
\end{aligned}
$$

La última covarianza del segundo renglón asegura que $\widetilde{h_{\rm a}''}=0$. En el flujo desaparece al multiplicar por $w''$ y promediar, mientras que permanece el momento triple. Si los calores específicos son constantes, $h_d''=c_{p,d}T''$ y $H''=(c_{p,v}-c_{p,d})T''$. Se verificaron estas identidades en un conjunto discreto con momento triple no nulo. $H$ es una diferencia entre las entalpías del vapor y del aire seco con referencias declaradas. Para identificar su término de referencia con $L_v(T_{\rm ref})$ se requiere alinear en esa temperatura las referencias de aire seco y agua líquida, pues $L_v=h_v-h_l$. La ec. (10.7.1c) de Stull, p. 428 / PDF 437, es una aproximación al flujo sensible que descarta términos superiores. Sirve para contrastar magnitudes, no como fuente de esta expansión exacta.

Con la definición de $\theta$ del Bloque 2, si la presión es común entre realizaciones en el punto considerado, $\widetilde{w''T''}=(p/p_{\rm ref})^{\kappa_d}\widetilde{w''\theta''}$. Si fluctúa, aparecen términos adicionales. Presión casi común y presión próxima a la de referencia son dos condiciones diferentes. La flotabilidad corresponde a $\overline{w'b'}$, aproximadamente $(g/\theta_{v,\rm ref})\overline{w'\theta_v'}$ en un balance de Boussinesq para aire no saturado sin carga de condensado, con linealización local a presión común. Stull (5.1a–b), p. 152 / PDF 163, y Holton, p. 120 / PDF 133, nota 2, sirven como respaldo bajo sus hipótesis. El bloque debe distinguir los tres flujos con estas condiciones. Mantener el presupuesto completo de energía cinética turbulenta, los términos de un presupuesto compresible y números de Richardson para cuando sean necesarios. La magnitud de las fluctuaciones de humedad y temperatura por sí sola no ordena los flujos, que dependen también de su covarianza con la velocidad vertical. Las afirmaciones sobre calor latente en Gran Asunción, horario de las transiciones y comportamiento de aerosoles locales quedan fuera sin evidencia específica.

### Estadística y alcance físico del cierre

- **§2.5.** Si $X$ es un proceso de segundo orden estacionario en sentido amplio, y $C_X$ es su autocovarianza, $\operatorname{Var}(P^{-1}\int_0^P X\,dt)=2P^{-1}\int_0^P(1-\tau/P)\,C_X(\tau)\,d\tau$. La integrabilidad absoluta de $C_X$ da una cota de orden $1/P$ y es suficiente para convergencia en media cuadrática a la esperanza. El decaimiento a cero de una autocovarianza acotada también basta para esa convergencia. Ninguna condición es necesaria. Por ejemplo, un coseno con fase uniforme tiene autocovarianza oscilatoria y su promedio temporal converge a cero. Esto trata la ergodicidad de la media, que es una propiedad más acotada que la ergodicidad del proceso. La analogía espacial exige justificar la estimación con sus propios dominios y dependencias. Ni la Fig. 2.2 de Stull ni una lectura horaria de PM₂,₅ establecen una separación espectral universal o una transición diurna concreta.
- **§3.3.** Para un trazador pasivo con el mismo valor constante de $q_f$ en todas las realizaciones y $\partial_z\bar\varrho_{\rm a}<0$, un cierre positivo sobre el gradiente de concentración da un flujo ascendente espurio. Si solamente es uniforme $\widetilde q_f$, el cierre por gradiente de razón másica predice cero, pero puede existir una covarianza real. En aire ideal hidrostático $\partial_z\ln\varrho_{\rm a}= -g/(R_dT_v)-\partial_z\ln T_v$. El signo depende del perfil térmico virtual. La hidrostática fija el signo del gradiente de presión. Las expresiones de Jacobson en concentración y en razón másica son elecciones de cierre diferentes en un medio estratificado. La distinción importa incluso cuando se desprecian las *fluctuaciones* de densidad.
- **§2.4.2.** Seinfeld y Pandis, §18.7, pp. 782–783 / PDF 810–811, ecs. (18.75)–(18.79), estudian el caso de Taylor con fluctuaciones estacionarias de velocidad lagrangiana. Para una componente, $\sigma^2(t)=2\int_0^t(t-\tau)C_L(\tau)\,d\tau$. Si $C_L$ es continua en cero, $\sigma^2(t)\sim C_L(0)t^2$ para $t\to0$ con $C_L(0)>0$. Si $C_L$ es absolutamente integrable y $K_\infty=\int_0^\infty C_L(\tau)\,d\tau>0$, surge $\sigma^2(t)\sim 2K_\infty t$ a tiempos largos. El criterio $t\gg T_L$ indica cuándo buscar ese límite en el problema de dispersión con una escala de decorrelación bien definida. Para una aplicabilidad cuantitativa se requiere que la integral acumulada de la autocovarianza lagrangiana haya convergido suficientemente. Reservar la deducción para el Bloque 6. En §18.4.1, pp. 768–769 / PDF 796–797, la reacción lenta y la separación de escalas respaldan el cierre particular de (18.12). $\mathrm{Da}_t=\tau_{\rm mezcla}/\tau_{\rm proceso}$ sirve como diagnóstico de competencia de escalas con un proceso especificado. Un valor grande permite plantear segregación y examinar el cierre de fuentes, pero no fija por sí solo el signo o magnitud de la covarianza. Un valor pequeño tampoco basta en presencia de otros mecanismos de segregación. Mantener en el bloque la observación de que una fuente no lineal promediada puede incluir covarianzas. Dejar la evaluación específica de regímenes para la aplicación correspondiente.
- **§§2.4.3 y 4.2.3.** La deriva relativa promediada puede contener covarianzas. En selección variable se promedia el momento ya definido de los flujos por estado y se mantienen los términos de cambio de selección. La expresión de Carbon con un único $D_B\nabla q_f$ necesita un cierre adicional para la fracción. Una tasa volumétrica de sedimentación es una representación conservativa válida si equivale a la divergencia del flujo o a su diferencia entre caras por unidad de volumen. Jacobson (3.58)–(3.59) define tasas de sedimentación a la superficie o entre niveles. Verificar la igualdad de intercambios y contabilizar una sola vez el flujo de frontera.

### Cotejos bibliográficos y decisiones editoriales

- **Signo del flujo de momento (§4.1).** Se confirmó visualmente la tensión $-\bar\rho\,\overline{u_i'u_j'}$ en Stull, p. 90 / PDF 102, después de (3.4.3c). Jacobson (8.1), p. 229 / PDF 245, también toma el negativo. **Holton sí coincide en signo con el manuscrito.** En p. 123 / PDF 136, nota 3, imprime $\tau_{ex}=\rho_0\overline{u'w'}$, tal como se ve en el ejemplar renderizado. Sus ecs. (5.16)–(5.19) tienen la divergencia negativa del flujo. Se conserva la definición del Bloque 3 y se aclara la diferencia cuando se adapten expresiones de Stull o Jacobson. La advertencia previa sobre el posible factor de densidad omitido después de Wallace y Hobbs (7.11) se mantiene.
- **Jacobson (§4.2).** El promedio móvil de (3.34) puede conmutar con derivadas para una ventana fija e interior, pero en general no permite las extracciones de (3.38)–(3.39). Una media sobre celdas fijas admite una formulación mediante flujos de cara. Se confirma visualmente en el Example 3.2, p. 71 / PDF 87, la falta de separación entre $\overline{u'N'}=4$ y $\bar u\bar N=6$. Se rechaza la objeción a (8.70), p. 251 / PDF 267. El ejemplar muestra explícitamente $\Delta\bar u/\Delta z$ y $\Delta\bar v/\Delta z$, que aproximan la cizalladura por diferencias finitas. En p. 252 / PDF 268, el texto usa «order 2.5». Conviene hablar de *Level 2.5* al identificar el esquema de Mellor y Yamada, y distinguirlo del orden 1,5 en la clasificación de Stull, p. 200 / PDF 210. Estas precisiones de modelos quedan en el registro.
- **Stull (§4.3).** Se confirma visualmente que (3.5.3a), p. 94 / PDF 106, usa el producto de medias en el conjunto de balances simplificados. Para el portador ideal del Bloque 2, $\bar p=R_d\bar\varrho_{\rm a}\widetilde{T_v}$ es exacta. En (2.4.2h), p. 39 / PDF 51, Stull indica $z_i^+$; la integral de una capa con salto necesita la traza interior de acuerdo con Leibniz o una formulación interfacial que incluya el salto. Reservar para la capa móvil del Bloque 5 o para los balances del Bloque 7. La Fig. 6.8 y (6.8.1), p. 226 / PDF 236, muestran un operador de redistribución entre cajas de igual tamaño. Para conservar masa con celdas de distinto contenido se necesitan pesos másicos compatibles con los intercambios. Un operador común puede representar la parte transportada por el aire, mientras que fuerzas de presión, deriva relativa y fuentes requieren términos propios. La fe de erratas del autor de enero de 1997 está al final del ejemplar, pp. 667–670 / PDF 668–671. Se conservan sus correcciones de pp. 65, 170, 180 y 202 como trazabilidad, fuera de la exposición principal.
- **Holton y Wallace–Hobbs (§4.4).** La $\theta$ de Holton (5.3)–(5.4) y (5.11)–(5.12) es una perturbación respecto de $\theta_0(z)$. Se mantiene la notación de temperatura potencial total de la tesis. Holton, p. 122 / PDF 135, presenta $R_f\approx0{,}25$ como umbral orientativo de observaciones, sin atribuirlo a un criterio teórico de estabilidad lineal. Wallace y Hobbs (9.8), p. 380 / PDF 397, introducen la relación por gradientes como aproximación, aunque la escritura encadena igualdades. Para relacionar $R_f$ con $\mathrm{Ri}_g$ se necesitan hipótesis de cierre para ambos flujos y sus difusividades. Se confirma el uso impreso de $\bar T_v$ junto al gradiente de $\bar\theta_v$. La forma habitual con $\theta_v$ requiere sus propias hipótesis, discutidas ya en el Bloque 2. Tratar ambas precisiones al preparar el Bloque 5.
- **Fuentes rectoras (§§4.5, 5.2 y 6).** Mantener Stull para promediado y cierres, Holton y Wallace–Hobbs para el ejemplo térmico y Jacobson para el contraste entre formulaciones de transporte. Se propone agregar **Seinfeld y Pandis (2016)**, §16.4, pp. 688–692 / PDF 716–720, como complemento sobre cierre y separación de escalas. También §18.4.1, pp. 765 y 768–769 / PDF 793 y 796–797, ecs. (18.4), (18.9) y (18.12), para el cierre de fuentes si se incluye esa conexión. Se comprobó que p. 768 refiere a (17.9) donde el contexto remite a (18.9). §18.7 va al Bloque 6 y §25.1 a Metodología. **Aluie (2013)** tiene función diferente al documentar la ponderación de densidad con un filtro general. Se recomienda conservarlo como complemento a partir de la versión de autor ya cotejada, pendiente de revisión y archivo en la biblioteca antes de la incorporación bibliográfica formal. El texto de AGENTS.md exige consulta verificable y prioriza la biblioteca local. Germano queda en el registro de filtrado.
- **Selección de ecuaciones, figura y alcance (§§5–7).** Se conserva la arquitectura de cinco unidades. Seleccionar ecuaciones por su función y por la necesidad de referencias cruzadas, sin prefijar su número. Definiciones de Reynolds y Favre, continuidad y balances de aerosol, momento, cierre y momento central filtrado tienen prioridad. El conmutador desarrollado, el presupuesto integral de energía cinética, la descomposición subfiltro y el esquema transiliente quedan en el registro. Se propone conservar el esquema cinemático de la covarianza con gradiente medio nulo, rotulando el perfil $\bar\theta(z)$. Se cotejó visualmente la Fig. 9.22 de Wallace y Hobbs, p. 399 / PDF 416. Es referencia para la capa convectiva completa, con flujo negativo de entrainment cerca del tope. Esa figura no establece un intervalo universal de altura con flujo contragradiente. Si el autor prefiere representar calentamiento superficial y entrainment, el lugar natural es el Bloque 5. **Bloque 5** conserva capa límite, Richardson y ciclo diurno. **Bloque 6** conserva dispersión y trayectorias. **Bloque 7** conserva transporte regional, intercambio vertical y remoción. Los esquemas WRF–CHIMERE y la comparación de salidas con observaciones se reservan para Metodología.

## Cotejo visual directo del investigador y cierre bibliográfico

Los dictámenes de esta sección proceden del cotejo personal del investigador y son posteriores a la inspección de Codex y al informe de Carbon. Se mantiene la arquitectura de cinco unidades y se aprueba la formulación científica central, incluidas las correcciones del retorno crítico. Los hallazgos secundarios sin confirmación personal conservan la atribución y el grado de cotejo del informe o del retorno anterior. Con esto se cierra la revisión bibliográfica general del bloque.

| Fuente y localización | Dictamen del investigador |
|---|---|
| Holton (2004), p. 123 / PDF 136, nota 3 | Se confirma visualmente $\tau_{ex}=\rho_0\overline{u'w'}$. El signo es compatible con la convención de flujo del manuscrito. El cotejo refuta la lectura de Carbon y ratifica el de Codex. |
| Jacobson (2005), p. 251 / PDF 267, ec. (8.70) | Se confirman $\Delta\bar u/\Delta z$ y $\Delta\bar v/\Delta z$. Se descarta la supuesta errata indicada por Carbon. |
| Jacobson (2005), p. 71 / PDF 87, Example 3.2 y ec. (3.43) | Se confirma la errata tipográfica de separación entre la covarianza $4$ y el producto de medias $6$. El valor final $10$ es correcto. La continuidad gaseosa sin fuente de (3.43) se apoya en una hipótesis física que Jacobson declara. |
| Stull (1988), p. 39 / PDF 51, ec. (2.4.2h) | Se confirma $z_i^+$ en el término móvil. Si hay salto y se usa la derivada temporal ordinaria del perfil interior, la regla de Leibniz usa la traza $z_i^-$. La traza exterior requiere continuidad, hipótesis adicionales o una formulación interfacial que incluya el salto. Se clasifica como imprecisión condicionada y se reserva para el Bloque 5. |
| Stull (1988), pp. 93–94 / PDF 105–106, §3.5.3 y ec. (3.5.3a) | Se confirma que la relación usa el producto de medias. La sección declara hidrostática y Boussinesq y desprecia difusión molecular y viscosidad. Es una formulación simplificada. Para el gas ideal, la identidad exacta es $\bar p/R_d=\bar\varrho_{\rm a}\bar T_v+\overline{\varrho_{\rm a}'T_v'}=\bar\varrho_{\rm a}\widetilde{T_v}$. |
| Holton (2004), p. 122 / PDF 135 | El valor aproximado $0{,}25$ de $R_f$ se presenta como resultado observacional sobre persistencia de la turbulencia estable. El pasaje no invoca Miles–Howard. Se conserva para el Bloque 5 la distinción entre $R_f$, $\mathrm{Ri}_g$ y el número de Prandtl turbulento. |
| Wallace y Hobbs (2006), p. 380 / PDF 397, ec. (9.8), y p. 89 / PDF 106, ec. (3.75) | El texto anuncia como aproximada la identificación de $-B/M$ con una razón de gradientes, sin explicitar las hipótesis de cierre para los flujos. En (9.8) aparece $\bar T_v$ en el denominador combinado con el gradiente de $\bar\theta_v$. La relación seca de (3.75), $N^2=(g/T)(\Gamma_d-\Gamma)=(g/\theta)\partial_z\theta$, es correcta bajo sus hipótesis. En la reducción húmeda no saturada del Bloque 2, la forma por gradiente usa $\theta_v$ también en el denominador. Se confirma una inconsistencia matemática respecto de la equivalencia invocada, sin atribuirle un origen editorial. Reservar Richardson para el Bloque 5. |
| Jacobson (2005), pp. 69–70 / PDF 85–86, ecs. (3.34), (3.38) y (3.39) | Se confirma la transición insuficientemente explicitada del promedio de celda y paso temporal al promediado de Reynolds y la conmutación. Un filtro móvil continuo puede conmutar con derivadas en el interior, pero en general falla la idempotencia. Una partición fija puede satisfacer las propiedades algebraicas, mientras que la forma conservativa requiere especificar los flujos de cara. El dictamen se limita a la transición entre promediado, filtrado y discretización. |

**Contraejemplo de frontera móvil.** Sea $r_{\rm int}=10\,\mathrm{g\,kg^{-1}}$ en $0<z<z_i(t)$ y $r_{\rm ext}=4\,\mathrm{g\,kg^{-1}}$ por encima, con $\dot z_i=0{,}1\,\mathrm{m\,s^{-1}}$. En el interior $\partial_t r_{\rm int}=0$. La derivada exacta de $\int_0^{z_i(t)}r_{\rm int}\,dz=10z_i(t)\,\mathrm{g\,kg^{-1}}$ es $1\,\mathrm{g\,m\,kg^{-1}\,s^{-1}}$. Evaluar solo el término de borde en $z_i^+$ da $0{,}4\,\mathrm{g\,m\,kg^{-1}\,s^{-1}}$.

**Contraejemplo de filtro móvil.** Para $F_\Delta[A](x)=\Delta^{-1}\int_x^{x+\Delta}A(s)\,ds$ con $\Delta>0$ y $A(x)=x$, se obtiene $F_\Delta[A]=x+\Delta/2$ y $F_\Delta^2[A]=x+\Delta$. La operación falla la idempotencia aun en un campo afín.

### Aluie (2013). Identificación, archivo y pertinencia

- **Artículo:** Hussein Aluie, «Scale decomposition in compressible turbulence», *Physica D: Nonlinear Phenomena* 247(1), 54–65, 15 de marzo de 2013. DOI 10.1016/j.physd.2012.12.009. [Ficha editorial](https://www.sciencedirect.com/science/article/pii/S0167278912003132)
- **Ejemplar archivado:** versión de autor arXiv:1012.5877v2, fechada el 22 de diciembre de 2012, con 31 páginas. Codex verificó el identificador impreso y los pasajes seleccionados en el PDF descargado. Su numeración impresa coincide con la física del PDF en los pasajes citados. Las pp. 54–65 corresponden al artículo editorial. [PDF original archivado](https://arxiv.org/pdf/1012.5877v2)
- **Archivo en la biblioteca del clúster:** /home/dbaez/biblioteca_tesis/ciencias_atmosfericas/Aluie_2013_Scale_decomposition_arXiv_1012.5877v2.pdf, 606288 bytes. La copia archivada coincide byte a byte con la descarga. SHA-256 27c7550f22411902b510dda00dae10829a9177449dee2d2a1a8bed9886817b6e. La verificación se limita al clúster.
- **Uso previsto:** versión de autor, §2.2, pp. 4–5 / PDF 4–5, ecs. (6)–(7), para el filtro espacial. §3.1, p. 7 / PDF 7, ecs. (9)–(12), para la definición ponderada por densidad y los balances filtrados. Ec. (19) y §3.2 con ec. (20), p. 8 / PDF 8, para los momentos centrales generalizados y el promedio de conjunto. Este respaldo complementa los textos de meteorología. La extensión al aerosol seleccionado y la continuidad con fuente pertenecen a la derivación propia. Queda documentado para la posterior incorporación bibliográfica.

### Figura 2.10 candidata

Ejemplo cinemático de dos estados equiprobables a una altura, con densidad de referencia común. Se prescribe una temperatura potencial media uniforme de $300\,\mathrm K$. El estado ascendente tiene $w'=+1\,\mathrm{m\,s^{-1}}$ y $\theta'=+0{,}5\,\mathrm K$. El descendente tiene las fluctuaciones opuestas. Ambas medias de fluctuación se anulan y cada producto $w'\theta'$ vale $+0{,}5\,\mathrm{K\,m\,s^{-1}}$. La covarianza es positiva, mientras que $-K_\theta\partial_z\bar\theta=0$ para cualquier difusividad local finita.

**Pie candidato.** Flujo cinemático vertical de temperatura potencial en un ejemplo idealizado. (a) Dos estados equiprobables con fluctuaciones de velocidad vertical de $\pm1\,\mathrm{m\,s^{-1}}$ y de temperatura potencial de $\pm0{,}5\,\mathrm K$, emparejadas por signo. (b) La covarianza es $+0{,}5\,\mathrm{K\,m\,s^{-1}}$. Con un perfil medio uniforme, el cierre local por gradiente predice flujo nulo. Elaboración propia.

El panel a representa los estados en el espacio de fluctuaciones y el panel b compara flujos cinemáticos en las mismas unidades. El ejemplo ilustra el efecto de la covarianza, con la estructura vertical y el ciclo de vida de la capa límite reservados para el Bloque 5. El [script](../scripts/generar_fig_flujo_turbulento.py) comprueba las medias, signos y productos con aritmética exacta y genera el [PDF vectorial](../figuras/fig_02_flujo_turbulento.pdf). Codex inspeccionó visualmente el PDF y verificó una segunda generación idéntica byte a byte con Python 3.11.16 y Matplotlib 3.11.1. SHA-256 b6c4b5a88df50d312803f2aa32c858616e2c8ea8629d81cf9ab73b06e5ae33f6. La figura queda pendiente de revisión del investigador.

### Aprobación de la figura candidata y borrador del bloque

El investigador aprobó la composición y el planteamiento de la figura candidata y autorizó la redacción. Solicitó añadir las expresiones bajo los rótulos del panel b. Se adoptó $K_h$ para el coeficiente del cierre cinemático de temperatura potencial, tanto en el gráfico como en la ec. (2.83). La comparación de rasterizaciones antes y después delimitó el cambio a esos rótulos. La versión ajustada se reprodujo byte a byte con Python 3.11.16 y Matplotlib 3.11.1 y tiene SHA-256 cdee0d295f87df2c2957d02460556aa28bc9c3ea842f5b594e6903c8b7714687. El pie integrado indica la densidad de referencia común, las fluctuaciones emparejadas, la temperatura potencial media uniforme y $K_h=1\,\mathrm{m^2\,s^{-1}}$ como valor ilustrativo. La covarianza es $+0{,}5\,\mathrm{K\,m\,s^{-1}}$ y el cierre local da cero para cualquier $K_h$ finito bajo ese perfil.

El borrador integra las cinco unidades dentro de la sección 2.3 y mantiene separado el caso mecánico, con fuente gaseosa y transferencia interfásica despreciables, del balance general del aerosol con $\bar s_{\mathrm a}$. Las verificaciones secundarias y las deducciones completas permanecen en esta nota. Aluie se incorpora a la bibliografía como artículo de 2013, con localizadores explícitos de la versión de autor cotejada en las citas del bloque. El párrafo de introducción al contraejemplo y la Figura 2.10 comparten la p. 62 impresa / PDF 63. El manuscrito compilado queda pendiente de revisión por el investigador.
