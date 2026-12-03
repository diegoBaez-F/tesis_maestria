# Propuesta científica del Bloque 5 de la sección 2.3

Capa límite atmosférica y ciclo diurno. Arquitectura de cinco unidades aprobada tras la auditoría de Carbon y el cotejo del investigador. Figuras candidatas para revisión visual. Punto de partida: Bloques 1–4 consolidados en 6cce717cf5297ddb71393127fcb91c3ff5696942. El registro distingue formulaciones publicadas, deducciones de Codex, aportes de Carbon y dictámenes del investigador.

## 1. Arquitectura y alcance

El hilo propuesto es cómo la superficie organiza el intercambio turbulento en una capa de espesor variable y cómo esa evolución modifica el contenido y la concentración del aerosol. Se conservan las cinco preguntas de la arquitectura preliminar, con dos cambios de énfasis. La dinámica nocturna se deriva como continuación del ciclo diurno, pues el mecanismo inercial parte del cambio de acoplamiento. El balance de aerosol se presenta como cierre de la argumentación y conserva prioridad sobre una descripción exhaustiva de regímenes y técnicas.

| Unidad propuesta | Función y selección |
|---|---|
| I. Estructura física y diagnóstico de alturas | Distinguir las capas activamente acopladas, la zona de entrainment, la inversión y el LCL. Separar la altura física de su diagnóstico por un perfil, un flujo o un trazador. Introducir las escalas verticales requeridas por las unidades siguientes. |
| II. Presupuesto turbulento y escalas | Recuperar la energía cinética turbulenta a partir del flujo de momento del Bloque 4. Distinguir los tres números de Richardson. Presentar las escalas superficiales $u_*$, $\theta_{v*}$ y $L$, y la escala convectiva $w_*$, sin desarrollar las funciones empíricas de semejanza. |
| III. Evolución sobre tierra y movimiento del tope | Relacionar forzamiento superficial, transporte por térmicas, salto y entrainment. Tratar el ciclo de un día de tiempo relativamente estable como referencia física y distinguir los mecanismos que pueden perturbarlo. |
| IV. Desacoplamiento y máximo nocturno de viento | Derivar la oscilación local para forzamiento constante y arrastre idealmente reducido. Explicar su significado para la cizalladura y el intercambio, separando mecanismo y observación. |
| V. Contenido y concentración de aerosol en una capa de altura variable | Construir el balance exacto con flujos relativos al tope. Recuperar la caja mezclada como reducción y comprobar los límites en que la altura modifica la concentración. |

Las unidades orientan la redacción futura en prosa continua. Conviene incluir en el cuerpo un balance de energía, definiciones de Richardson, la cinemática y el flujo del tope, la solución inercial y la reducción a caja. La demostración general de salto, la razón másica de columna y las comprobaciones numéricas deben conservar trazabilidad aun si parte de su álgebra queda en esta nota.

## 2. Capa límite y diagnósticos

La capa límite es la parte inferior de la troposfera que responde directamente a la superficie mediante esfuerzo, calor, humedad y otros intercambios. Stull §1.1 usa una respuesta de orden de una hora o menor para caracterizar ese acoplamiento. Se trata de una escala orientativa en su marco descriptivo. La capa superficial es el sector inferior donde los flujos pueden considerarse aproximadamente constantes con la altura bajo condiciones apropiadas. La capa mezclada convectiva ocupa gran parte de la capa activa durante el día en el caso terrestre idealizado. Sobre ella suele haber una región de transición de espesor finito, con penetración intermitente de térmicas e incorporación de aire. La inversión de tope suele limitar el crecimiento y puede persistir sobre la capa residual nocturna después de cambiar la altura de la capa activa.

| Magnitud física o diagnóstica | Interpretación |
|---|---|
| Tope de la capa límite activa | Límite aproximado de la región acoplada a la superficie en la escala de tiempo pertinente. Puede diagnosticarse mediante turbulencia, flujo o un criterio de perfil. Las capas residuales conservan la historia del acoplamiento y pueden dar señales de una capa más profunda. |
| Altura de mezcla $h$ | Espesor de la capa que se representa como mezclada en un problema de transporte. Depende de qué sustancia, escala temporal y tolerancia hacen razonable esa simplificación. En convección diurna puede aproximarse con un tope efectivo en la zona de entrainment. |
| Inversión y zona de entrainment | La inversión térmica se define por aumento de $T$ con altura. La estabilidad estática depende del desplazamiento de parcela y del perfil de temperatura potencial o virtual, conforme al Bloque 2. La zona de entrainment se identifica por intercambio y penetración de térmicas. Sus bordes, el mínimo del flujo y un salto idealizado son localizadores diferentes. |
| Nivel de condensación por ascenso | Altura donde una parcela dada llega a saturación bajo el ascenso especificado en el Bloque 2. Compararlo con el tope de mezcla informa si es posible alcanzar saturación desde la capa. Puede estar por encima, por debajo o cerca de ese tope, según el estado de la parcela y el ambiente. |

**Diagnóstico y representatividad.** Una sonda puede identificar una inversión o un cambio en $\theta_v$, humedad y viento. El método de parcela estima una intersección de una adiabática con el perfil ambiental mediante una elección de parcela y condiciones de ascenso. Vallero, p. 540 / PDF 565, usa un sondeo matutino y una adiabática seca de temperatura superficial posterior con advección despreciable. Un método de Richardson global usa diferencias de viento y estratificación entre niveles y un umbral especificado. Las medidas de flujos o varianzas buscan la región turbulenta. El mínimo de flujo de calor en convección es una elección descrita por Stull, p. 450 / PDF 459. En su Fig. 11.29 se distingue el tope de una penetración puntual del tope medio de la zona.

Un lidar puede marcar un contraste de aerosol y señalar una capa residual o elevada que no está acoplada a la superficie en ese momento. Es una inferencia física a partir del tipo de medida, de la estructura residual y de la dependencia de las propiedades del aerosol expuesta en la sección 2.2. La posición del gradiente de señal, la altura de la inversión, el umbral dinámico y la capa efectiva para mezclar no son intercambiables. Al usar una altura futura se deberá declarar variable, criterio, referencia vertical, ubicación, tiempo y resolución. La implementación de diagnósticos queda para Metodología.

## 3. Presupuesto de energía cinética turbulenta

**Formulación rectora.** Holton §5.2, ecs. (5.14)–(5.15), y Stull §5.1, ecs. (5.1a–b), identifican producción mecánica, flotabilidad, transporte y disipación. Se adopta el caso de Boussinesq en un marco local, con $\varrho_{\rm ref}$ constante en la inercia, $\nabla\cdot\mathbf u=0$, viscosidad cinemática constante $\nu_{\rm a}$, fuerzas de rotación comunes al conjunto y sin transferencia interfásica apreciable de momento. Si $p=p_{\rm hid,ref}(z)+p_{\rm d}$, $p_{\rm d}$ es la presión dinámica respecto del estado hidrostático de referencia y $p'=p_{\rm d}-\overline{p_{\rm d}}$ en el término de transporte. Al usar la densidad de referencia común a las realizaciones, el promedio de Favre para los términos inerciales se reduce al de Reynolds. Las fluctuaciones físicas de densidad se conservan en la flotabilidad. El presupuesto siguiente reconstruye la forma tensorial con la notación de la tesis.

$$
\begin{aligned}
k&=\tfrac12\overline{u_i'u_i'},\\
(\partial_t+\bar u_j\partial_j)k&=P+B-\partial_j\mathcal F_{k,j}-\varepsilon_{\rm turb},\\
P&=-\overline{u_i'u_j'}\,\partial_j\bar u_i,\qquad B=\overline{w'b'},\\
\mathcal F_{k,j}&=\tfrac12\overline{u_i'u_i'u_j'}
+\frac{\overline{p'u_j'}}{\varrho_{\rm ref}}-2\nu_{\rm a}\overline{u_i'S'_{ij}},\\
\varepsilon_{\rm turb}&=2\nu_{\rm a}\,\overline{S'_{ij}S'_{ij}}\ge0,\qquad
S'_{ij}=\tfrac12(\partial_i u_j'+\partial_j u_i').
\end{aligned}
$$

Los índices repetidos se suman. $\mathcal F_k$ incluye transporte por fluctuaciones, presión y viscosidad. La forma escrita usa la tensión viscosa simétrica tanto en el flujo como en la disipación. En la redacción bastará explicitar esos componentes o usar la forma simbólica por divergencia. $k$, $\mathcal F_k$ y $P,B,\varepsilon_{\rm turb}$ tienen unidades de $\mathrm{m^2\,s^{-2}}$, $\mathrm{m^3\,s^{-3}}$ y $\mathrm{m^2\,s^{-3}}$, respectivamente. El término de Coriolis no aporta energía al producto escalar. En homogeneidad horizontal, $P=-\boldsymbol\tau\cdot\partial_z\bar{\mathbf u}_h/\varrho_{\rm ref}$ con el signo de flujo del Bloque 4. La transferencia de energía hacia las fluctuaciones suele dar $P>0$, aunque su signo depende de la correlación. Para aire no saturado sin condensado, una linealización local a presión común da $b'\simeq g\theta_v'/\theta_{v,\rm ref}$, en continuidad con el diagnóstico del Bloque 2. $B$ mide un flujo efectivo. Un gradiente local por sí solo no determina su signo, en particular cuando interviene transporte desde otros niveles, como muestra la discusión de (2.83).

La clasificación de regímenes debe distinguir el signo de la estabilidad de parcela del presupuesto de turbulencia. En condiciones convectivas, $B$ aporta energía donde el flujo de flotabilidad es positivo, y la cizalladura puede aportar simultáneamente. En un régimen dinámicamente dominado por cizalladura, $P$ prevalece sobre $|B|$ en la región analizada. En una capa estable, el consumo por flotabilidad puede coexistir con producción por cizalladura y con energía que llega desde otros niveles. La turbulencia puede persistir, decaer o aparecer por episodios. El adjetivo «neutro» debe indicar si se refiere al perfil de estratificación o a la predicción de un régimen con flotabilidad despreciable.

### Richardson de flujo, de gradiente y global

- **De flujo** $R_f=-B/P$, pertinente como razón de consumo a producción cuando $P>0$ y $B<0$. Bajo esas condiciones, $R_f=1$ anula $P+B$. El balance completo todavía depende de transporte, disipación, advección y tendencia. Con $P=0$ el cociente queda indeterminado como indicador de competencia. Holton p. 122 / PDF 135 presenta $R_f\approx0{,}25$ como referencia observacional de persistencia en condiciones estables. Su contexto y alcance son diferentes del resultado de estabilidad lineal.
- **De gradiente** $\mathrm{Ri}_g=N^2/S^2$, con $S^2=|\partial_z\bar{\mathbf u}_h|^2>0$ y, en el régimen húmedo no saturado aproximado del Bloque 2, $N^2\simeq(g/\bar\theta_v)\partial_z\bar\theta_v$. Cuando $S^2$ es pequeño es preferible informar también gradiente y cizalladura. En el problema clásico de Miles–Howard de un flujo paralelo, estratificado e inviscido, la condición puntual $N^2-\tfrac14 S^2\ge 0$ en todo el dominio, dentro de sus hipótesis de flujo base y perturbaciones, excluye los modos exponencialmente crecientes. Un valor menor que $1/4$ en alguna parte es una condición necesaria para que exista un modo inestable en ese problema. El resultado tampoco predice la terminación de turbulencia ya presente. [Howard (1961), §2, pp. 509–510 / PDF 1–2, ecs. (2.1)–(2.4)](https://ocean.phys.msu.ru/courses/turb/1961%20Howard,%20Note%20on%20a%20paper%20of%20John%20W.%20Miles.pdf)
- **Global o de volumen** $\mathrm{Ri}_b=(g/\theta_{v,\rm ref})\,\Delta\bar\theta_v\,\Delta z/|\Delta\bar{\mathbf u}_h|^2$ en su forma de diferencias entre dos alturas, con $\Delta z>0$ y salto de viento no nulo. Depende de la elección de niveles, referencia y espesor. Se aproxima al local en el límite de diferencias pequeñas con perfiles suaves, referencia consistente y cizalladura no nula. Un intervalo grueso puede ocultar capas delgadas con gran cizalladura. El umbral operativo de un diagnóstico por diferencias finitas requiere justificarse para ese procedimiento.

**Reconstrucción de la relación.** Si se adopta difusión local de momento y de flotabilidad con $K_m>0$ y $K_b>0$, la hipótesis de homogeneidad horizontal y los cierres dan $P=K_m S^2$ y $B=-K_b N^2$. Resulta $R_f=\mathrm{Ri}_g/\mathrm{Pr}_t$, con $\mathrm{Pr}_t=K_m/K_b$. Aquí $K_b$ es el coeficiente para flotabilidad o temperatura potencial virtual. Su identificación con el $K_h$ de temperatura potencial en (2.83) requiere condiciones adicionales sobre humedad. La igualdad de los números exige además $\mathrm{Pr}_t=1$. Wallace y Hobbs (9.8) ofrecen una aproximación por gradientes y emplean $T_v$ junto con $\partial_z\theta_v$. Se conserva el criterio del Bloque 2 con $\theta_v$ en ambos lugares dentro de su régimen aproximado, conforme al cotejo anterior. No incorporar umbrales de inicio/terminación como constantes universales.

**Precisión del investigador sobre $K_b$.** Para la mezcla gaseosa sin condensado, la definición de $\theta_v$ con el exponente seco de la tesis da $\theta_v=\theta(1+\gamma q_v)$, con $\gamma=1/\epsilon-1$ y $q_v$ la humedad específica. La identidad exacta de Reynolds es

$$
\overline{w'\theta_v'}=(1+\gamma\bar q_v)\overline{w'\theta'}
+\gamma\bar\theta\,\overline{w'q_v'}+\gamma\overline{w'\theta'q_v'}.
$$

El último término es el momento triple que se conserva en el registro. La media de $\theta_v$ contiene además $\gamma\overline{\theta'q_v'}$. Si se descartan el momento triple y el gradiente de esa covarianza en una linealización local, y se usan cierres separados con difusividades $K_h$ y $K_q$ para $\theta$ y $q_v$, se obtiene

$$
(K_b-K_h)\,\partial_z\bar\theta_v
\simeq\gamma\bar\theta\,(K_q-K_h)\,\partial_z\bar q_v .
$$

Así, con $\partial_z\bar\theta_v\ne0$, que $K_h=K_q$ es suficiente en esa aproximación y también lo es $\partial_z\bar q_v=0$, aun con fluctuaciones instantáneas de humedad. Se descarta la equivalencia restrictiva propuesta por Carbon y se mantiene la distinción prudente de Codex entre $K_b$ y $K_h$.

### Semejanza y escalas seleccionadas

Para la capa superficial con flujos aproximadamente constantes, referidos al suelo,

$$
u_*=\left(\frac{|\boldsymbol\tau_s|}{\varrho_{\rm ref}}\right)^{1/2},\qquad
\theta_{v*}=-\frac{\overline{w'\theta_v'}_s}{u_*},\qquad
B_0\simeq\frac{g}{\theta_{v,\rm ref}}\overline{w'\theta_v'}_s,\qquad
L=-\frac{u_*^3}{\kappa_{\rm vK}B_0}.
$$

$\kappa_{\rm vK}$ designa la constante de von Kármán. En la linealización virtual, $L=u_*^2\theta_{v,\rm ref}/(\kappa_{\rm vK}g\theta_{v*})$. Las expresiones requieren $u_*>0$ y el límite neutro es $z/L\to0$ a esfuerzo no nulo. $L$ es negativo con producción convectiva y positivo con consumo estable. La semejanza de Monin–Obukhov relaciona perfiles adimensionales con $z/L$ en la capa superficial, bajo una aproximación de homogeneidad, estacionariedad y flujos aproximadamente constantes y representativos. Dentro de la subcapa de rugosidad urbana, las estelas y la heterogeneidad pueden invalidar la semejanza superficial. También merecen cautela las transiciones no estacionarias, la intermitencia y los flujos que no representen el área analizada.

**Reconstrucción de Carbon validada por el investigador.** Si los flujos son aproximadamente constantes, $B=B_0$, y el flujo de momento está alineado en sentido opuesto a la cizalladura del viento medio, $P=u_*^2 S$ con $S=|\partial_z\bar{\mathbf u}_H|$. Con $\zeta=z/L$ y $\phi_m(\zeta)=\kappa_{\rm vK} zS/u_*$, donde $z$ es la altura efectiva en la formulación superficial, resulta

$$
R_f=-\frac{B_0}{[u_*^3/(\kappa_{\rm vK}z)]\,\phi_m(\zeta)}
=\frac{\zeta}{\phi_m(\zeta)} .
$$

$z/L$ expresa el cociente respecto de la escala mecánica de referencia $u_*^3/(\kappa_{\rm vK}z)$. Cuando $\phi_m\ne1$, ese cociente difiere del cociente energético. $L$ es una longitud de escala local, cuya magnitud no fija una altura exacta de igualdad entre flotabilidad y cizalladura ni determina la altura de mezcla.

Para la capa convectiva en conjunto, la escala de Deardorff es $w_*=(B_0h)^{1/3}$ con $B_0>0$, y $h/w_*$ es una escala de giro de grandes remolinos. $u_*$ y $w_*$ tienen unidades de velocidad y organizan procesos a escalas distintas, como ya se distinguía en la propuesta de Codex. Los perfiles logarítmicos, las funciones ajustadas y el cálculo operacional quedan fuera del desarrollo principal.

## 4. Evolución diurna y movimiento del tope

**Caso de referencia de la bibliografía.** En un día de tiempo relativamente estable, sobre tierra, el calentamiento superficial puede generar flotabilidad positiva y térmicas. Estas transportan propiedades adquiridas cerca de la superficie incluso donde el gradiente local es débil. Al alcanzar una región estable, algunas térmicas penetran por inercia y parte del aire exterior se incorpora y mezcla. El entrainment es el intercambio neto de incorporación en la capa activa. Su zona física tiene espesor finito. Una caja la idealiza mediante un salto. En el ciclo vespertino disminuye el aporte superficial, decae la turbulencia convectiva y puede quedar una capa residual débilmente conectada a la superficie. Si el suelo se enfría, se desarrolla cerca de él una capa estable. La cizalladura puede mantener mezcla parcial o intermitente. Por la mañana, el calentamiento puede erosionar la inversión baja y reincorporar aire residual a la capa activa. Esta secuencia admite variaciones con nubosidad, viento, suelo, advección, relieve y subsidencia. En el mar y en capas con nubes, el origen de la turbulencia puede diferir del de este ejemplo terrestre.

**Cinemática.** Sea $z=h(\mathbf x_H,t)$ el tope efectivo sobre suelo plano, con $H$ como índice de las componentes horizontales. Las trazas $\pm$ corresponden a los límites exterior e interior, respectivamente. Con velocidades medias del portador en cada traza se define

$$
e_h^\pm=\partial_t h+\widetilde{\mathbf u}_H^\pm\cdot\nabla_H h-\widetilde w^\pm .
$$

$e_h^\pm$ mide la velocidad de avance del tope en relación con el aire de cada lado, expresada por unidad de área horizontal. Es positiva para incorporación neta de aire si la interfaz puede interpretarse como una frontera de la capa, y negativa para salida neta o abandono de material por la capa modelada. En la caja de tope horizontal, $\dot h=e_h^-+w_i$, con $w_i=\widetilde w^-$ positiva hacia arriba. Así, subsidencia con $w_i<0$ puede compensar una incorporación positiva. Si el aire desciende más rápido que el tope, hay incorporación incluso mientras este desciende. Durante el desacoplamiento vespertino cambia el espesor que permanece activamente mezclado. Parte del aire mezclado durante el día puede permanecer en altura en la capa residual. Una emisión nocturna en menor espesor puede aumentar la concentración cerca del suelo, junto con otros procesos que determinan el balance.

**Cierre térmico de salto.** Con densidad de referencia común, salto abrupto $\Delta\theta=\theta^+-\theta^-$ y flujo no advectivo exterior despreciable, el flujo cinemático vertical de temperatura potencial en la traza interior es $F_{\theta,i}^-=-w_e\Delta\theta$, donde $w_e=e_h>0$ en el caso de entrainment. Una inversión con $\Delta\theta>0$ da $F_{\theta,i}^-<0$. En la caja homogénea, con suelo horizontal, transporte horizontal despreciable y sin fuentes internas de calor, $h\,d\theta_m/dt=F_{\theta,s}-F_{\theta,i}^-$. El flujo negativo del tope calienta la capa por convergencia y el ascenso y la mezcla pueden incluir aire más cálido. Stull (11.2.3a–c) y Wallace y Hobbs (9.27), (9.29)–(9.32) documentan este esquema y su extensión a escalares.

El cociente de flujos $A_R=-F_{\theta_v,i}^-/F_{\theta_v,s}$ permite cerrar $w_e$ aproximadamente como $A_R F_{\theta_v,s}/\Delta\theta_v$ en convección con flujo superficial positivo, salto virtual positivo y las hipótesis de caja. Stull §11.4.2 da $A_R\sim0{,}2$ como valor orientativo para convección libre, no como ley independiente del viento, la flotabilidad superficial, la inversión o la elección de interfaz. Se propone citar el cierre para mostrar la dependencia física, con el valor numérico opcional. En una transición al amanecer con salto débil o en estratificación compleja puede ser preferible describir el avance de la mezcla mediante perfiles y calentamiento acumulado. La Fig. 9.23 de Wallace y Hobbs presenta ese último método bajo hipótesis propias. Los dos métodos no se deben sumar como si aportaran dos tasas de entrainment independientes.

## 5. Desacoplamiento nocturno y máximos de viento

**Mecanismo de Blackadar.** El establecimiento de una capa estable cerca del suelo puede debilitar el acoplamiento por esfuerzo en niveles situados por encima. El viento allí conserva inicialmente una componente ageostrófica sostenida antes de la transición por el balance con arrastre. Si se toma $f$ y $\mathbf u_g$ constantes, se desprecia advección y se retira idealmente el arrastre en el nivel estudiado, el balance del Bloque 3 da la siguiente reconstrucción:

$$
\begin{aligned}
\mathbf u_{\rm ag}&=\mathbf u_h-\mathbf u_g,\qquad J\mathbf a=\mathbf k\times\mathbf a,\\
\frac{d\mathbf u_{\rm ag}}{dt}&=-fJ\mathbf u_{\rm ag},\\
\mathbf u_{\rm ag}(t)&=
\bigl[I\cos(f(t-t_0))-J\sin(f(t-t_0))\bigr]\mathbf u_{\rm ag}(t_0).
\end{aligned}
$$

La hodógrafa de velocidad gira alrededor de $\mathbf u_g$, en sentido antihorario en el hemisferio sur, con desviación de magnitud constante. El período es $2\pi/|f|$, unos $28{,}32$ h a $25^\circ$ S como caso ideal. Una noche cubre solo una parte de la rotación. La fase y la desviación inicial determinan si la rapidez puede hacerse supergeostrófica. Formar un máximo vertical requiere contrastes de acoplamiento, estado inicial o forzamiento con altura. El tratamiento conserva la convención de Coriolis del Bloque 3 y reserva la trayectoria espacial para el Bloque 6. La formulación para la tesis se apoya en Stull §12.5.3.

**Ejemplo de Carbon recalculado por Codex.** Se usaron los parámetros originales de la Figura 2.9a, con $\Omega_\oplus=7{,}292115\times10^{-5}\,\mathrm{s^{-1}}$, latitud $-25^\circ$, $G=|\mathbf u_g|=10\,\mathrm{m\,s^{-1}}$ y giro diurno $\psi=25^\circ$. De $\mathbf u_h(0)=(G\cos^2\psi,-G\cos\psi\sin\psi)$ se obtienen $(8{,}21393805,-3{,}83022222)\,\mathrm{m\,s^{-1}}$, radio ageostrófico $r=G\sin\psi$ y fase inicial $-115^\circ$. El valor $f=-6{,}1635619314\times10^{-5}\,\mathrm{s^{-1}}$ da el período $28{,}31689324$ h. La rapidez al cabo de 6 h es $13{,}55752874\,\mathrm{m\,s^{-1}}$, y la máxima ideal $14{,}22618262\,\mathrm{m\,s^{-1}}$ se alcanza a las $9{,}04567423$ h. El primer cruce de $|\mathbf u_h|=G$ ocurre a las $1{,}00689510$ h, evaluando $\cos(\arg\mathbf u_{\rm ag})=-r/(2G)$ en la rama ascendente. Esto confirma la reconstrucción del investigador a la precisión indicada, frente a las $0{,}98$ h del informe de Carbon. El resultado se conserva como control del caso ideal de un nivel.

**Otros mecanismos y consecuencias posibles.** El ciclo térmico en terreno inclinado modifica el gradiente horizontal y el viento geostrófico, según Stull §12.5.2. La advección, los gradientes sinópticos, un frente, la orografía y el arrastre residual también pueden modificar o sostener un máximo de viento. La sola hodógrafa y el máximo en un perfil son evidencia insuficiente para separar esos aportes. El mecanismo local puede coexistir con el corredor regional presentado en el Bloque 3. Un máximo elevado puede advectar aerosol en una capa residual, y la cizalladura bajo el núcleo o en sus flancos puede favorecer intercambio vertical cuando las condiciones lo permiten. La estabilidad puede mantener desacoplada la superficie y la turbulencia puede ser intermitente. El signo del cambio superficial sigue dependiendo del contenido encima y debajo, del flujo efectivo y de los demás términos del balance. Se evita atribuir una noche de referencia o un mecanismo idealizado a episodios de la tesis.

## 6. Balance vertical de aerosol sobre una capa variable

### Balance continuo y frontera móvil

**Reconstrucción propia.** Se parte de (2.47) y se usa el balance medio (2.80) para separar explícitamente los flujos de (2.78)–(2.83). Definir $c=\bar\rho_f$, $s=\bar s_f$ y $\mathbf j=\overline{\mathbf j_f^{\,\mathrm{rel}}}+\mathbf J_f^{\,\mathrm{turb}}$. El flujo total es $\mathbf F_f=c\widetilde{\mathbf u}+\mathbf j$ y $\partial_t c+\nabla\cdot\mathbf F_f=s$. En el problema instantáneo se obtiene la misma estructura con los campos de (2.47). El tope $h(\mathbf x_H,t)>0$ se prescribe en los campos medios y es regular por tramos. La base se toma fija en $z=0$. Se requieren integrabilidad y trazas adecuadas. Para un tope instantáneo aleatorio dependiente de cada realización, promediar $\int_0^{h} \rho_f\,dz$ exige trabajar con la ocupación de la capa o sus correlaciones. En general ese promedio difiere de integrar $\bar\rho_f$ hasta $\bar h$.

$$
\begin{aligned}
I_f&=\int_0^h c\,dz,&
\mathbf G_f&=\int_0^h \mathbf F_{f,H}\,dz,&
\mathcal S_f&=\int_0^{h^-}s\,dz,\\
\partial_t I_f+\nabla_H\cdot\mathbf G_f
&=\mathcal S_f+F_{f,z}(0^+)-\Phi_{f,h}^-,\\
\Phi_{f,h}^{\pm}
&=F_{f,z}^{\pm}-\mathbf F_{f,H}^{\pm}\cdot\nabla_H h-c^\pm\partial_t h
=-e_h^\pm c^\pm+j_\perp^\pm,\\
j_\perp^\pm&=j_z^\pm-\mathbf j_H^\pm\cdot\nabla_H h .
\end{aligned}
$$

En las integrales, $h^-$ significa que las tasas de volumen se toman en el interior. $I_f$ es contenido por unidad de área horizontal, en $\mathrm{kg\,m^{-2}}$. $\mathbf G_f$ tiene unidades $\mathrm{kg\,m^{-1}\,s^{-1}}$. $\Phi_{f,h}^\pm$, $\mathcal S_f$ y el aporte de suelo tienen unidades $\mathrm{kg\,m^{-2}\,s^{-1}}$ y $\Phi_{f,h}^-$ se cuenta positivo al salir. Se usa la normal no unitaria $(-\nabla_H h,1)$ porque el flujo está expresado por unidad de área horizontal. La demostración aplica Leibniz a $\partial_t I_f$ y a $\nabla_H\cdot\mathbf G_f$. Los términos de las trazas aparecen con $c^-\partial_t h$ y $\mathbf F_{f,H}^-\cdot\nabla_H h$, y la divergencia vertical aporta $F_{f,z}(0^+)-F_{f,z}(h^-)$. El término de pendiente es necesario cuando se admite un tope inclinado. Si el suelo se representa con una frontera fija inclinada, su aporte también se proyecta sobre la normal pertinente. Su uso regional y la integración lateral detallada pertenecen al Bloque 7.

En el flujo no advectivo, $\overline{\mathbf j_f^{\,\text{rel}}}$ es el promedio del flujo relativo al aire instantáneo. El aporte de la superficie se puede expresar como $F_{f,z}(0^+)=E_f-D_f$ cuando emisiones y deposición se contabilizan allí como flujos, con $E_f,D_f\ge0$. Si una fuente o remoción se parametriza dentro del volumen, se incluye en $\mathcal S_f$ y se evita contarla dos veces. La sedimentación ya figura en el flujo relativo de (2.47) y (2.80). Su contribución al flujo de suelo se cuenta una vez. Se mantienen en $s$ las transferencias y transformaciones de la fracción seleccionada, incluidos cambios de selección que procedan de (2.48). Las hipótesis tienen que aclarar si la emisión se expresa como masa de PM seleccionado, incluida la condición ambiental o de referencia con que se selecciona.

### Salto, trazas y entrainment del escalar

Si no hay almacenamiento interfacial ni fuente singular, la conservación del portador y la del aerosol exigen $[\Phi_{{\rm a},h}]=[\Phi_{f,h}]=0$, con $[a]=a^+-a^-$. Corresponden al balance de una interfaz idealizada. De la extensión de Carbon para densidades distintas, aprobada por el investigador, resulta

$$
\begin{aligned}
m_e&=-\Phi_{{\rm a},h}^-=-\Phi_{{\rm a},h}^+
=\bar\varrho_{\rm a}^-e_h^-=\bar\varrho_{\rm a}^+e_h^+,\\
\Phi_{f,h}^\pm&=-m_e\widetilde q_f^\pm+j_\perp^\pm,\qquad
j_\perp^-=j_\perp^+-m_e(\widetilde q_f^+-\widetilde q_f^-).
\end{aligned}
$$

El flujo $m_e$ se expresa por unidad de área horizontal y es positivo al ingresar. Si la presión media coincide a ambos lados, la ecuación de estado promediada exacta $\bar p=R_d\bar\varrho_{\rm a}\widetilde T_v$ exige $\bar\varrho_{\rm a}^+/\bar\varrho_{\rm a}^-=\widetilde T_v^-/\widetilde T_v^+$. La relación de Carbon con temperaturas virtuales de Reynolds requeriría restricciones adicionales sobre las covarianzas $\overline{\varrho_{\rm a}'T_v'}$.

Para densidad y velocidad normales comunes, $e_h^-=e_h^+=e_h$ y la expresión se reduce a $j_\perp^-=j_\perp^+-e_h(c^+-c^-)$. El límite escrito por Codex ya declaraba esas hipótesis. Con $e_h>0$ y $j_\perp^+\simeq0$, $\Phi_{f,h}^-=-e_hc^+$. Si el aire exterior es más limpio, $j_\perp^-=e_h(c^- - c^+)>0$, mientras el flujo total relativo al tope es entrante si $c^+>0$. Los dos flujos usan referencias distintas. Antes de despreciar $j_\perp^+$ deben compararse su magnitud y los aportes conservados en el balance pertinente, en particular cuando hay cancelaciones. $v_t\ll e_h$ solo sirve como estimación si domina una sedimentación vertical, el tope es horizontal y hay incorporación positiva con concentración donante no nula. Los flujos turbulentos y otros flujos diferenciales requieren su propia comparación.

**Cotejo de Leibniz.** En Stull (2.4.2h), p. 39 / PDF 51, y en la reconstrucción de su §7.4.3 aparece $z_i^+$. Se conserva el dictamen aprobado del Bloque 4: al derivar la integral interior con derivada temporal ordinaria, la traza es $z_i^-$. Con $r^-=10\,\mathrm{g\,kg^{-1}}$, $r^+=4\,\mathrm{g\,kg^{-1}}$ interior y exterior constantes y $\dot h=0{,}1\,\mathrm{m\,s^{-1}}$, la variación exacta de la integral es $1\,\mathrm{g\,m\,kg^{-1}\,s^{-1}}$. Sustituir la traza exterior en Leibniz daría $0{,}4$ en las mismas unidades. Un balance interfacial permite expresar el flujo con el valor exterior bajo hipótesis explícitas y explica el signo de (7.4.3a). Eso es distinto de sustituir la traza interior en la mera derivada geométrica.

### Contenido, razón másica y aproximación mezclada

Con $\mathcal M_{\rm a}=\int_0^h\bar\varrho_{\rm a}\,dz$, definir la razón másica de columna $Q=I_f/\mathcal M_{\rm a}$, en $\mathrm{kg}$ de aerosol por $\mathrm{kg}$ de aire gaseoso húmedo. Es la media en altura de $\widetilde q_f$ ponderada por masa de aire. La concentración media por volumen es $\langle c\rangle_h=I_f/h$ y coincide con la concentración superficial solo en la aproximación de mezcla vertical suficientemente uniforme para ese escalar. Si $\widetilde q_f$ es uniforme pero la densidad varía, la concentración local sigue siendo $\bar\varrho_{\rm a}(z)Q$.

Integrar (2.78) con exactamente la misma frontera da el análogo del balance para $\mathcal M_{\rm a}$ con flujo $\bar\varrho_{\rm a}\widetilde{\mathbf u}$. Sea $\mathcal S_{\rm a}=\int_0^{h^-}\bar s_{\rm a}\,dz$. Restar $Q$ por ese balance de aire al de aerosol entrega

$$
\begin{aligned}
\mathcal M_{\rm a}\partial_t Q={}&\mathcal S_f-Q\mathcal S_{\rm a}
+F_{f,z}(0^+)-QF_{{\rm a},z}(0^+)\\
&-\Phi_{f,h}^-+Q\Phi_{{\rm a},h}^-
-\nabla_H\cdot\mathbf G_f+Q\nabla_H\cdot\mathbf G_{\rm a}.
\end{aligned}
$$

Este término de fuente y su signo son la extensión integrada de (2.50) y (2.81). En particular, $\mathcal S_f-Q\mathcal S_{\rm a}$ surge de la regla del cociente. Sustituir el producto local $\widetilde q_f\bar s_{\rm a}$ por el producto de medias verticales requiere hipótesis adicionales si se parte de (2.81). Si el gas se incorpora con flujo de masa $m_e>0$ y el aerosol entra con razón másica $q_e$ y sin transferencias adicionales en el tope, entonces $-\Phi_{f,h}^-+Q\Phi_{{\rm a},h}^-=m_e(q_e-Q)$. En general, intercambio neto de aire y flujo escalar adicional pueden coexistir y deben representarse sin doble contabilización.

**Descomposición horizontal de Carbon.** Definir $\langle a\rangle_{\mathcal M}=\mathcal M_{\rm a}^{-1}\int_0^h\bar\varrho_{\rm a}a\,dz$ y $\widehat{\mathbf u}_H=\langle\widetilde{\mathbf u}_H\rangle_{\mathcal M}$. Aquí $a^*=a-\langle a\rangle_{\mathcal M}$ es una desviación respecto de la media vertical de masa. Se obtiene

$$
\begin{aligned}
\mathbf G_f &= \mathcal M_{\rm a}Q\widehat{\mathbf u}_H
+\int_0^h\bigl(\bar\varrho_{\rm a}\widetilde q_f^*\widetilde{\mathbf u}_H^*+\mathbf j_H\bigr)\,dz,\\
-\nabla_H\cdot\mathbf G_f+Q\nabla_H\cdot\mathbf G_{\rm a}
&=-\mathcal M_{\rm a}\widehat{\mathbf u}_H\cdot\nabla_H Q
-\nabla_H\cdot\int_0^h\bigl(\bar\varrho_{\rm a}\widetilde q_f^*\widetilde{\mathbf u}_H^*+\mathbf j_H\bigr)\,dz .
\end{aligned}
$$

La covarianza vertical ponderada es una descomposición exacta del transporte por perfiles no uniformes. Interpretarla como una ley difusiva de dispersión por cizalladura requiere un cierre adicional. El investigador reserva su desarrollo ampliado para los Bloques 6 y 7.

**Caja con subsidencia, extensión de Carbon aprobada por el investigador.** Considérese densidad constante, $C_m$ homogénea en la capa y con gradiente horizontal despreciable, tope horizontal, suelo impermeable al aire, continuidad del portador sin fuente gaseosa y flujos horizontales diferenciales despreciables. Se permite $w_i=\widetilde w(h^-)\ne0$. Por continuidad y $\widetilde w(0)=0$, $\nabla_H\cdot\mathbf G_f=C_m\int_0^h\nabla_H\cdot\widetilde{\mathbf u}_H\,dz=-w_iC_m$. Este flujo lateral compensatorio debe mantenerse aunque el gradiente horizontal de concentración sea despreciable.

Con $e_h=\dot h-w_i>0$ entra aire exterior con concentración $C_e$ y flujo no advectivo exterior despreciable. Si $e_h<0$ sale aire interior con concentración $C_m$ y flujo no advectivo interior despreciable. En $e_h=0$ se supone despreciable el intercambio diferencial en el tope. Entonces

$$
\begin{aligned}
\frac{d(hC_m)}{dt}&=E_f-D_f+\mathcal S_f
+w_iC_m+\max(e_h,0)C_e+\min(e_h,0)C_m,\\
h\frac{dC_m}{dt}&=E_f-D_f+\mathcal S_f+\max(e_h,0)(C_e-C_m).
\end{aligned}
$$

La segunda ecuación resulta al desarrollar $d(hC_m)/dt$ y sustituir $\dot h=w_i+e_h$. El término de incorporación de Seinfeld y Pandis (25.10)–(25.14) se recupera para $w_i=0$. En el contraejemplo de Carbon, $h=500\,\mathrm m$, $e_h=+100\,\mathrm{m\,h^{-1}}$, $w_i=-150\,\mathrm{m\,h^{-1}}$, $C_m=80$ y $C_e=30\,\mu\mathrm{g\,m^{-3}}$. El cálculo da $\dot h=-50\,\mathrm{m\,h^{-1}}$ y, con los restantes aportes nulos, $dC_m/dt=-10\,\mu\mathrm{g\,m^{-3}\,h^{-1}}$. La divergencia horizontal integrada es $+12000\,\mu\mathrm{g\,m^{-2}\,h^{-1}}$ y el aporte en el tope es $+3000\,\mu\mathrm{g\,m^{-2}\,h^{-1}}$, de modo que $d(hC_m)/dt=-9000\,\mu\mathrm{g\,m^{-2}\,h^{-1}}$.

En el límite sin subsidencia ni otros aportes, un $C_e$ menor, igual o mayor que $C_m$ produce disminución, constancia o aumento durante el crecimiento. La relación inversa $C_m\propto h^{-1}$ exige $hC_m$ constante. Un caso físicamente compatible es crecimiento hacia aire sin ese aerosol y balance nulo de los restantes aportes. Si la frontera se retrae respecto al aire y este sale con la concentración interior, su salida no cambia por sí sola $C_m$ en esta caja idealizada. La plausibilidad de la reducción depende de que el tiempo de mezcla sea corto frente a las escalas de cambio del forzamiento, de $h$ y del trazador. Una capa estable o un penacho elevado pueden impedir que $I_f/h$ represente la concentración en el receptor.

## 7. Fuentes verificadas y orden de cotejo

La numeración PDF se cuenta desde 1. Se leyeron pasajes seleccionados de los ejemplares de la biblioteca. La relación impresa–PDF de Stull depende del capítulo. Se indica el cotejo visual de los pasajes y figuras decisivos, separándolo de la lectura de texto y del registro previo.

| Prioridad | Fuente, páginas impresas y PDF | Contenido que se propone cotejar |
|---|---|---|
| 1. Tope, salto y caja | **Stull (1988)**, §2.4.2, p. 39 / PDF 51, (2.4.2h), y §7.4.3, pp. 271–272 / PDF 281–282, (7.4.3a–c). **Seinfeld y Pandis (2016)**, §25.2.1, pp. 1015–1017 / PDF 1043–1045, (25.1)–(25.4) y (25.10)–(25.14). | Stull (2.4.2h) fue examinado visualmente y aprobado en el Bloque 4. Se cotejó el pasaje nuevo de §7.4.3 y se vio (7.4.3a) junto a su alusión a Leibniz. Seinfeld y Pandis permiten comprobar los signos de crecimiento y retracción de una caja. Cotejar primero pp. 1016–1017. |
| 2. Crecimiento y entrainment | **Stull**, §§11.2.2–11.2.3, pp. 451–458 / PDF 460–467, en particular pp. 453–454, 457 y (11.2.2a), (11.2.3a–d), Figs. 11.11 y 11.13. §11.4.2, p. 478 / PDF 487, (11.4.2a–b). **Wallace y Hobbs (2006)**, §§9.4.1–9.4.3, pp. 398–401 / PDF 415–418, Figs. 9.21–9.24, ecs. (9.27), (9.29)–(9.32). | Comparar avance geométrico, incorporación y flujo cinemático en un salto. Se vieron la Fig. 11.13, las Figs. 9.21 y 9.23 y (9.32). La Fig. 9.22 fue examinada en el Bloque 4. Cotejar primero (11.2.3a–c) y (9.27), (9.29)–(9.32). |
| 3. Presupuesto y Richardson | **Holton (2004)**, §§5.1.1 y 5.2, pp. 117, 120–122 / PDF 130, 133–135, (5.14)–(5.15) y nota 2 de p. 120. **Stull**, §§5.1, 5.2.4–5.2.7 y 5.6.1–5.6.3, pp. 151–152, 158–164 y 175–177 / PDF 162–163, 169–175 y 186–188, (5.1a–b), (5.6.1a–b), (5.6.2) y (5.6.3). **Wallace y Hobbs**, §9.1.3, p. 380 / PDF 397, (9.7)–(9.8), y §3.6.1, p. 89 / PDF 106, (3.75). | El dictamen anterior sobre $R_f$, $\mathrm{Ri}_g$ y (9.8) está en el registro del Bloque 4. Cotejar los denominadores, los signos y el alcance del valor 0,25. |
| 4. Estructura y diagnóstico | **Stull**, §§1.1 y 1.6.1–1.6.4 con preámbulo de 1.6, pp. 2–3 y 9–17 / PDF 15–16 y 22–30, Fig. 1.7, p. 11 / PDF 24. §§11.2.1 y 11.3.1, pp. 450 y 473–474 / PDF 459 y 482–483, Fig. 11.29. **Wallace y Hobbs**, §§9.3.2–9.3.5 y 9.4.1, pp. 392–398 / PDF 409–415, Figs. 9.16, 9.20 y 9.21. **Vallero (2008)**, 4.ª ed., cap. 20, p. 540 / PDF 565, método de sondeo matutino, y cap. 21, sección de instrumentación, p. 569 / PDF 594. | Se examinaron visualmente las Figs. 1.7, 11.29 y 9.21. El método de parcela y los sensores son complementarios. El ciclo de la Fig. 1.7 corresponde al caso de altas presiones sobre tierra. |
| 5. Escalas y semejanza | **Wallace y Hobbs**, §9.1.6, pp. 383–385 / PDF 400–402, (9.13)–(9.16). **Stull**, §5.7, pp. 180–181 / PDF 191–192, (5.7a–c). **Jacobson (2005)**, 2.ª ed., p. 231 / PDF 247, (8.8), y §§8.4.2.1–8.4.2.5, pp. 240–244 / PDF 256–260, (8.28), (8.32)–(8.33), (8.39) y (8.42). **Seinfeld y Pandis**, §16.5.3, pp. 695–697 / PDF 723–725, (16.122)–(16.130). | Usar Jacobson (8.8), (8.32)–(8.33) para escala virtual y referencia de densidad. Usar Wallace y Hobbs (9.13) y (9.16) para escalas de la capa convectiva, con la conversión virtual justificada. La forma de Richardson global de Jacobson (8.39) incorpora sus propias alturas de referencia y rugosidades. |
| 6. Noche y chorro | **Stull**, §12.1, pp. 499–500 / PDF 507–508, Fig. 12.1, y §12.3.1, pp. 516–517 / PDF 524–525, Fig. 12.12, (12.3.1a). §§12.5.1–12.5.4, pp. 520–526 / PDF 528–534, Figs. 12.15–12.18 y (12.5.2a–b), (12.5.3a–d). **Holton**, §5.3.1, pp. 123–125 / PDF 136–138, (5.19)–(5.23), para el estado previo idealizado. | El registro de transferencia del Bloque 3, §§8 y 12, conserva los cotejos de perfiles, el esquema de pendiente y la hodógrafa. Leer pp. 522–526 y revisar las dos discrepancias antes de adaptar la solución al hemisferio sur. |

**Fuentes primarias puntuales.** Para la atribución del mecanismo nocturno se verificaron ficha y resumen de A. K. Blackadar, *Bulletin of the American Meteorological Society* 38(5), 283–290 (1957), DOI 10.1175/1520-0477-38.5.283. El PDF editorial no fue accesible en este cotejo. La formulación y las figuras se sustentan directamente en Stull y en la reconstrucción del Bloque 3. Cotejar el PDF de Blackadar antes de atribuirle magnitudes o ecuaciones específicas. Para el alcance de $1/4$, se leyó L. N. Howard, *Journal of Fluid Mechanics* 10(4), 509–512 (1961), DOI 10.1017/S0022112061000317, §2, pp. 509–510 / PDF 1–2 de la copia consultada y ecs. (2.1)–(2.4). Basta citarlo si se conserva la mención explícita al teorema. [Blackadar, ficha y resumen](https://journals.ametsoc.org/view/journals/bams/38/5/1520-0477-38_5_283.xml) · [Howard, ficha editorial](https://doi.org/10.1017/S0022112061000317) · [Howard, copia consultada](https://ocean.phys.msu.ru/courses/turb/1961%20Howard,%20Note%20on%20a%20paper%20of%20John%20W.%20Miles.pdf)

## 8. Discrepancias y cautelas de interpretación

1. **Stull (2.4.2h) y §7.4.3.** Mantener el dictamen de imprecisión condicionada sobre la traza al aplicar Leibniz. La expresión de flujo de salto de (7.4.3a) se recupera independientemente y con el signo indicado en el libro.
2. **Wallace y Hobbs (9.8) y Holton p. 122.** El cociente de flujos y la razón de gradientes requieren cierres para relacionarse. Wallace y Hobbs (9.8) contiene además el cruce de $T_v$ y $\theta_v$ documentado en el Bloque 4. Los resultados de estabilidad lineal de Howard conciernen a un problema distinto de la referencia observacional de Holton para $R_f$. Los valores de inicio o terminación de Stull p. 176 son orientaciones dependientes del régimen.
3. **Escalas superficiales.** Seinfeld y Pandis (16.123)–(16.124) conecta $z/L$ con $R_f$ por medio del perfil logarítmico de referencia. Se conserva la definición de escala de Obukhov, evitando identificar $z/L$ con una medición general de $R_f$ o interpretar $|L|$ como una frontera. En Wallace y Hobbs (9.13) se conserva la estructura dimensional y se usa $B_0$ coherente con la linealización virtual de los Bloques 2 y 4.
4. **Stull, §12.5.3 y Tabla 12-1.** La transferencia del Bloque 3 documenta visualmente la falta del cuadrado de $f_c$ en la ecuación superior de p. 525 / PDF 533. Al derivar las componentes se obtiene $-f^2$ por álgebra y unidades. El encabezado $V_g$ de p. 526 / PDF 534 corresponde a los valores nocturnos de $\bar V$ en el ejemplo, cuyo geostrófico meridional es cero. La convención boreal del ejemplo es correcta. Usar las ecuaciones vectoriales de la tesis para el ejemplo austral.
5. **Seinfeld y Pandis (25.13)–(25.14).** $dH/dt$ representa la incorporación de aire en esa caja. La frontera general requiere velocidad relativa. Con subsidencia o pendiente, la misma separación por signo debe discutirse en función del intercambio de masa y del lado donante. La representación de la fase nocturna como retracción de una caja uniforme es una idealización y puede dejar de representar el perfil cerca del suelo.
6. **Uso del término altura de mezcla.** Vallero utiliza una definición termodinámica diurna para su método. Stull identifica un tope convectivo con el mínimo de un flujo y diferencia el tope medio de la observación puntual. Se proponen como métodos con sus hipótesis, no como definiciones físicas equivalentes.

## 9. Figuras propias propuestas

1. **Ciclo idealizado en coordenadas tiempo–altura.** Un esquema reproducible mediante Python distinguiría capa superficial, capa convectiva, zona de entrainment, capa residual, capa estable y erosión matutina. Inspiración física en Stull Fig. 1.7 y Wallace y Hobbs Fig. 9.21. Usar curvas prescritas o alturas normalizadas y tiempos relativos al calentamiento, con leyenda que identifique el caso de referencia sobre tierra. Perfiles pequeños de $\theta_v$ en momentos seleccionados serían opcionales si aclaran inversión y desacoplamiento. Omitir un LCL trazado arbitrariamente, o incluirlo solo como nivel calculado de una parcela con condiciones declaradas.
2. **Crecimiento y contenido de aerosol.** Solución reproducible de la caja, con $h_0=200$ m, $h_1=800$ m, $C_0=30\,\mu\mathrm{g\,m^{-3}}$, crecimiento común y $C_e=10,30,50\,\mu\mathrm{g\,m^{-3}}$. Comparar $C_m$ e $I_f=hC_m$ en paneles con las mismas condiciones. Con fuentes y pérdidas nulas, $C_m(h)=C_e+(C_0-C_e)h_0/h$. Los valores finales son 15, 30 y $45\,\mu\mathrm{g\,m^{-3}}$, y los contenidos 12000, 24000 y $36000\,\mu\mathrm{g\,m^{-2}}$. En el primer caso disminuye la concentración y aumenta el contenido. Una curva adicional de emisiones solo sería necesaria si aclara un balance importante. Como control, con $C_e=10$, $\dot h=100\,\mathrm{m\,h^{-1}}$ y $E_f=2000\,\mu\mathrm{g\,m^{-2}\,h^{-1}}$, la concentración permanece en $30\,\mu\mathrm{g\,m^{-3}}$ por compensación. Se comprobaron los balances del ejemplo con aritmética exacta. Las curvas describirían soluciones idealizadas y sus parámetros no se atribuirían a una estación.
3. **Oscilación inercial.** La evaluación del investigador conserva el ejemplo numérico en §5 y limita las figuras del bloque a las dos primeras propuestas.

## 10. Delimitación y validación independiente

- **Bloque 6.** Dispersión euleriana y lagrangiana, trayectorias, autocorrelaciones y escalas de dispersión. Mantener aquí solo el tiempo de mezcla como hipótesis de caja y la solución inercial como hodógrafa.
- **Bloque 7.** Transporte regional, intercambio vertical de mayor escala, fuentes y remoción. Este bloque establece el término general del tope y un modelo local. La integración de campos regionales, la evolución de penachos y la formulación de remoción conservan su alcance propio.
- **Metodología.** Selección de un diagnóstico de altura, tratamiento de referencia y umbrales, configuración WRF–CHIMERE, representatividad de variables y evaluación de predictores. La pertinencia física fundamenta una hipótesis que puede contrastarse con datos.

**Orden recomendado para Carbon y el investigador.** Primero reconstruir la regla de Leibniz y el salto a partir del flujo de (2.80), comprobar el signo con tope horizontal e inclinado y verificar el término de la fuente de gas en la razón de columna. Un control exacto usa $c=4\,\mathrm{kg\,m^{-3}}$, $F_x=6\,\mathrm{kg\,m^{-2}\,s^{-1}}$, $F_z=0$, $\partial_t h=0{,}1\,\mathrm{m\,s^{-1}}$ y $\partial_x h=0{,}2$ en unidades coherentes. Se obtiene $\partial_tI_f+\partial_xG_f=-\Phi_{f,h}=1{,}6\,\mathrm{kg\,m^{-2}\,s^{-1}}$. Segundo, revisar el presupuesto Boussinesq, el alcance de los tres Richardson y la convención virtual de $L$. Tercero, contrastar los criterios de altura, los supuestos diurnos y la interpretación de la solución austral. Cuarto, decidir si basta con dos figuras y si el cierre empírico de entrainment merece aparecer en el cuerpo. Verificar los parámetros de la caja y sus unidades antes de programar las figuras.

Este orden corresponde a la etapa previa a la evaluación independiente. La arquitectura y las decisiones científicas quedaron aprobadas en los términos de §11. La estimación de alturas, el acoplamiento nocturno y el signo de los cambios de concentración en episodios de la tesis requieren evidencia de esos episodios.

## 11. Cierre científico y cotejo directo del investigador

El investigador aprobó las cinco unidades tras contrastar la propuesta de Codex con el informe de Carbon, conservado en /tmp/AUDITORIA_CARBON_BLOQUE5.md. Se mantienen las cinco unidades y la delimitación de §10. La investigación bibliográfica general queda cerrada. El manuscrito se sustentará en las fuentes locales verificadas. Las fichas y los resúmenes de fuentes primarias quedan como trazabilidad de la indagación, sin incorporarse como referencias del bloque. Las observaciones secundarias de Carbon no cotejadas personalmente conservan ese carácter. Las discrepancias siguientes se documentan para evitar su traslado al manuscrito.

**Atribución de las resoluciones.** Codex propuso la forma de Boussinesq con el momento triple de velocidades escrito directamente. El investigador determinó que la objeción de Carbon sobre un $k'$ indefinido no correspondía a ese texto, y aprobó explicitar el estado hidrostático de referencia. También ratificó la separación original entre las escalas superficiales y la convectiva. Se adoptan de Carbon la forma interfacial a densidad variable, la caja con subsidencia, la descomposición horizontal y la relación superficial $R_f=\zeta/\phi_m$. Por indicación del investigador se corrigen la condición excesiva sobre $K_b$, la utilización de una temperatura de Reynolds en la ecuación de densidades y el alcance de la comparación $v_t/e_h$. La reducción a salto de concentración de Codex se conserva bajo sus hipótesis originales. Codex recalculó los tiempos y velocidades del caso inercial y verificó el contraejemplo con subsidencia y la continuidad interfacial con aritmética exacta.

| Cotejo visual directo del investigador | Dictamen y decisión |
|---|---|
| **Stull (1988), pp. 271–272 / PDF 281–282, §7.4.3** | La traza exterior $z_i^+$ en la deducción es una imprecisión condicionada por el tratamiento de la interfaz discontinua. La errata adicional identificada por Carbon en (7.4.3c) queda confirmada por el investigador y por una inspección puntual de Codex en PDF 282: aparece $+F_{\rm top}/z_i$. Comparar literalmente (7.4.3b) y (7.4.3c) daría el signo contrario a la conclusión anunciada. Con $-F_{\rm top}/z_i$ se recupera $F_{\rm top}=-w_e\Delta\bar r$, coherente con (7.4.3a) y con la reconstrucción conservativa. |
| **Stull (1988), p. 457 / PDF 466, (11.2.3a–c) y Fig. 11.13** | El balance contiene la diferencia entre flujo superficial y flujo superior, la cinemática $dz_i/dt=w_e+w_L$ y el signo negativo del producto entre incorporación y salto de temperatura. Son respaldo directo del límite de capa mezclada con sus hipótesis. |
| **Seinfeld y Pandis (2016), pp. 695–696 / PDF 723–724, (16.122)–(16.127)** | El pasaje identifica $R_f$ con $z/L$ a través de la escala mecánica del perfil neutro. Con la cizalladura corregida por estabilidad, el cociente es $\zeta/\phi_m$. La inconsistencia concierne a la identificación energética general. La definición de $L$ se conserva y su interpretación depende de la escala mecánica usada. La asociación entre signo de flujo térmico y signo de gradiente local requiere una hipótesis de cierre, como muestra la Figura 2.10. |
| **Wallace y Hobbs (2006), pp. 383–384 / PDF 400–401, (9.13)–(9.16)** | (9.13) y (9.15) combinan $T_v$ con la covarianza de $\theta$. Se registra como formulación híbrida aproximada, insuficientemente explicitada, sin atribuirle origen editorial. Se adopta la formulación con $\theta_v$ y su flujo en §3, incluida la identidad de Reynolds con el momento triple. (9.14) y (9.16) son consistentes. La p. 383 respalda flujo térmico positivo con gradiente medio casi nulo. |
| **Seinfeld y Pandis (2016), pp. 1016–1017 / PDF 1044–1045, (25.10)–(25.14)** | El tratamiento de la caja creciente y decreciente es correcto bajo sus hipótesis. El término de incorporación usa solo el crecimiento geométrico positivo. La extensión con $e_h$ distingue expresamente el movimiento vertical del aire del de la frontera y recupera su término publicado con $w_i=0$. Es una limitación del modelo original, no una errata. |
| **Jacobson (2005), pp. 241–243 / PDF 257–259, (8.32)–(8.39)** | (8.32)–(8.33) son consistentes en términos de $\theta_v$. (8.34) y (8.37) confirman el sentido virtual de $\theta_*$. En (8.39) se emplean escalas de longitud de diferencias distintas, como se detalla abajo. Jacobson se conserva como respaldo de Richardson global. Ni (8.36) ni esas parametrizaciones respaldan fijar universalmente $\mathrm{Pr}_t=1$. |
| **Stull (1988), p. 525 / PDF 533** | Errata tipográfica confirmada: la ecuación de segundo orden requiere $-f_c^2(\bar U-\bar U_g)$. Sin el cuadrado es dimensionalmente inconsistente. La solución sinusoidal posterior corresponde a la ecuación corregida. |
| **Stull (1988), p. 526 / PDF 534, Tabla 12-1** | Errata tipográfica confirmada del encabezado $V_g$ en ambas mitades. Los datos correctos representan la velocidad meridional nocturna, equivalente allí a la componente meridional ageostrófica porque $V_g=0$. Para el ejemplo boreal, $f_c=10^{-4}\,\mathrm{s^{-1}}$, $\mathbf u_g=(10,0)$ y $\mathbf u_h(0)=(7,3)\,\mathrm{m\,s^{-1}}$. La comprobación reproduce $17{,}45329$ h de período, $14{,}24264\,\mathrm{m\,s^{-1}}$ de máximo y $6{,}54498$ h hasta ese máximo. |
| **Vallero (2008), p. 569 / PDF 594** | El texto mezcla la altura de capa límite con alturas instrumentales en el caso de Richardson global. Se registra la ambigüedad sin dictaminar una errata matemática inequívoca. |
| **Vallero (2008), p. 540 / PDF 565** | El método de radiosondeo matutino y adiabática seca declara la hipótesis de advección no significativa desde el sondeo. Se conserva como respaldo complementario de la distinción entre altura física y diagnóstico. |

**Diferencias finitas de Jacobson.** Al tomar el gradiente térmico entre $z_{0,h}$ y $z_r$ y la cizalladura desde $z_{0,m}$ hasta $z_r$, con viento nulo en la referencia mecánica, el cociente de gradientes reproduce (8.39):

$$
\mathrm{Ri}_b^{(J)}
=\frac{g}{\bar\theta_v(z_{0,h})}
\frac{\bigl[\bar\theta_v(z_r)-\bar\theta_v(z_{0,h})\bigr]/(z_r-z_{0,h})}
     {|\bar{\mathbf u}_H(z_r)|^2/(z_r-z_{0,m})^2}.
$$

Esto explica la geometría de la formulación verificada por el investigador. Si ambas referencias coinciden se obtiene el cociente general de dos alturas de §3 con la elección correspondiente de viento en la base.

## 12. Figuras candidatas, parámetros y pies

### Figura 2.11. Ciclo diurno idealizado

PDF de $450\times255{,}6$ puntos. El sombreado cálido representa la capa mezclada convectiva y su banda superior de entrainment. El azul identifica la capa estable nocturna que sigue vinculada a la superficie y puede ser intermitente. El gris rayado distingue el aire residual débilmente acoplado y la franja gris oscura identifica la capa superficial. El tope residual se conserva mientras la nueva capa activa crece desde la superficie. Las líneas verticales marcan las transiciones en el esquema. No describen el movimiento de una superficie material. Los perfiles de temperatura potencial virtual se evaluaron y se omitieron para reducir la carga gráfica y evitar sugerir cotas diagnósticas adicionales. El esquema tampoco asigna un LCL ni identifica una altura de inversión con la altura efectiva de mezcla de aerosol.

Parámetros horarios ilustrativos: el eje abarca de mediodía a mediodía, con marcas de transición a las 18:00 y 06:00. El tope convectivo pasa de 1100 a 1450 m en la primera tarde. La capa estable esbozada crece de 60 a 260 m, y la nueva capa convectiva alcanza esos 260 m a las 07:15, el tope residual de 1450 m a las 09:30 y 1630 m al mediodía siguiente. Se interpola en forma monótona mediante PCHIP entre los puntos prescritos. La banda convectiva de entrainment tiene espesor ilustrativo de 10 % de la altura convectiva. La franja superficial se prescribe entre 35 y 85 m. El script comprueba las alturas de unión y la ausencia de cruces indebidos en las interfaces principales. [Script 2.11](../scripts/generar_fig_ciclo_capa_limite.py) · [PDF 2.11](../figuras/fig_02_ciclo_capa_limite.pdf)

**Pie candidato.** Ciclo diurno idealizado de la capa límite atmosférica sobre tierra. El sombreado cálido muestra la capa convectiva y su zona de entrainment. Al disminuir la actividad convectiva, queda una capa residual rayada sobre la capa estable nocturna, en azul. El calentamiento posterior favorece el crecimiento de una nueva capa convectiva desde la superficie. Horarios y alturas ilustrativos. Elaboración propia.

### Figura 2.12. Concentración y contenido durante el crecimiento

PDF de $450\times234$ puntos, con los tres casos principales en colores y patrones de línea distintos. El panel (a) muestra \(C_m\) en µg/m³ y el panel (b) muestra \(I_f=h C_m\) en mg/m². Para \(h_0=200\) m, \(h_1=800\) m y \(C_0=30\) µg/m³, el contenido parte de 6 mg/m² en los tres casos. Los \(C_e\) de 10, 30 y 50 µg/m³ producen respectivamente \(C_m=15,30,45\) µg/m³ e \(I_f=12,24,36\) mg/m² al llegar a 800 m. Se verificaron con aritmética exacta los extremos y se contrastó en todo el intervalo la identidad \(h C_m(h)=h_0C_0+(h-h_0)C_e\). La compensación exacta por emisión se explica en el pie, dado que \(C_e+E_f/\dot h=10+2000/100=30\) µg/m³ y ambas curvas coinciden. [Script 2.12](../scripts/generar_fig_caja_mezcla_aerosol.py) · [PDF 2.12](../figuras/fig_02_caja_mezcla_aerosol.pdf)

**Pie candidato.** Solución analítica para una caja de densidad constante que crece de 200 a 800 m sin subsidencia. La concentración inicial es 30 µg/m³ y las curvas principales tienen concentraciones exteriores de 10, 30 y 50 µg/m³, sin emisión ni pérdida. (a) Concentración volumétrica. (b) Contenido de aerosol por unidad de superficie. Con una concentración exterior de 10 µg/m³, un crecimiento de 100 m/h y una emisión de 2000 µg m⁻² h⁻¹, la solución coincide con la de concentración exterior de 30 µg/m³ sin emisiones. Elaboración propia.

### Regeneración y control

Desde la raíz del repositorio, en un entorno con Python, Matplotlib, NumPy y SciPy:

~~~bash
python scripts/generar_fig_ciclo_capa_limite.py
python scripts/generar_fig_caja_mezcla_aerosol.py
~~~

Ambos scripts admiten la opción --output. Usan el ancho de 6,25 pulgadas y la tipografía serif con matemáticas STIX de las Figuras 2.8–2.10. Codex inspeccionó las rasterizaciones para la revisión visual, comprobó que los PDF conservan sus trazados vectoriales y reprodujo ambos archivos byte a byte. SHA-256 de 2.11: 492d1734dfddd0f2c61de21ae37e11eb099407041298fa1253210655500e6a76. SHA-256 de 2.12: 62e54c6d85066970f33b57c5f0c03675f8e7f1af1772f7fe55d6c18ca286944b. Pendientes de aprobación visual por el investigador.

## 13. Aprobación de las figuras y redacción del borrador

El investigador aprobó visual y científicamente las Figuras 2.11 y 2.12, incluidos sus parámetros, y autorizó la redacción. Aprobó también la omisión de perfiles de temperatura potencial virtual en la Figura 2.11. Los PDF y scripts aprobados se conservan íntegros. Los pies de §12 corresponden a la entrega de las candidatas. El manuscrito precisa que los horarios y las alturas del ciclo fueron prescritos, las transiciones esquematizan un cambio gradual, la capa superficial pertenece a la capa límite y el tope residual constante es una simplificación. Parte del aire queda en altura durante el desacoplamiento vespertino. El pie de la Figura 2.12 conserva las condiciones y la equivalencia por emisiones. En el texto, $I_f$ se refiere únicamente al aerosol dentro de la capa considerada.

Se integraron las cinco unidades en prosa continua. El balance de Boussinesq, los Richardson y la semejanza superficial llevan al ciclo diurno, al desacoplamiento inercial y al balance integrado en una frontera inclinada. Se usaron exclusivamente Holton, Jacobson, Stull, Wallace y Hobbs, Seinfeld y Pandis y Vallero, ya incorporados a la bibliografía. En el manuscrito se conserva el período inercial ideal a 25° S y el contraejemplo con subsidencia. Los tiempos y velocidades de la hodógrafa completa, las discrepancias de las fuentes, la identidad de triple momento del flujo virtual y la descomposición de la covarianza vertical permanecen en esta nota. El cierre de entrainment se presenta mediante el cociente empírico y sus límites, sin fijar un valor constante.

El cálculo integrado distingue una frontera determinada para el campo medio de una frontera instantánea fluctuante. El promedio de la integral instantánea contiene el promedio del producto con el indicador de pertenencia, y sustituirlo por la integral hasta una altura media puede perder correlaciones. La forma de salto emplea el flujo másico del portador y permite densidades distintas. El modelo de caja se separa de ese balance general y usa la concentración de la traza donante, lo que justifica la parte positiva de $e_h$ en la tendencia de $C_m$. Se repitieron los controles exactos de Leibniz para un tope inclinado, continuidad de flujo a densidad variable, incorporación y abandono en la caja, tres concentraciones exteriores y compensación por emisión.

El texto integrado queda como borrador para revisión del investigador. La delimitación de los Bloques 6 y 7 y de Metodología sigue vigente.

**Verificación final del borrador.** Compilación completa mediante latexmk con XeLaTeX y Biber. El PDF de 79 páginas contiene el bloque en pp. impresas 64–72 / PDF 65–73, con ecuaciones (2.85)–(2.96). Los pies de las Figuras 2.11 y 2.12 se inspeccionaron en pp. 67 / PDF 68 y 72 / PDF 73, respectivamente. El inicio en página nueva conserva la ubicación aprobada de la Figura 2.10. La Figura 2.12 se colocó con la solución y su interpretación, con espacio en blanco al final de la página precedente. La revisión visual de las nueve páginas no detectó solapamientos. Se confirmaron los SHA-256 de §12 y la identidad de los dos generadores frente a las versiones aprobadas. Las referencias y citas se resolvieron sin advertencias nuevas. Persisten los avisos técnicos preexistentes documentados en ESTADO_TESIS.md.

## 14. Aprobación definitiva

El investigador aprobó el manuscrito compilado, las ecuaciones (2.85)–(2.96) y ambas figuras. En la relación entre Richardson de flujo y de gradiente, $\mathrm{Pr}_t=K_m/K_b$ se denomina explícitamente número de Prandtl turbulento referido a la flotabilidad. El número térmico convencional usa $K_m/K_h$. En la semejanza superficial, el signo de $L$ se interpreta a partir del flujo superficial de flotabilidad. El signo de ese flujo queda indeterminado a partir del gradiente térmico local por sí solo.

Se acepta provisionalmente el espacio en blanco de la p. 71 impresa para conservar la Figura 2.12 con la solución analítica en la p. 72. La decisión se reconsiderará en la revisión editorial global.

La recompilación de cierre con XeLaTeX y Biber conserva las 79 páginas y la numeración de ecuaciones y figuras. Se cotejaron visualmente las dos precisiones en las pp. impresas 65–66 / PDF 66–67. Los entornos matemáticos y los pies coinciden con los aprobados. Los SHA-256 de ambos PDF y sus generadores coinciden con los de la entrega revisada.
