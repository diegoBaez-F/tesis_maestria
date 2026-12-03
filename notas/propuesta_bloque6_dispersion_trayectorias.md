# Bloque 6 de la sección 2.3 — Dispersión euleriana y lagrangiana, trayectorias y escalas características

Registro científico del Bloque 6 sobre la base consolidada 30b0e21f0c245b3c01e018623542e51e33d3a881. El investigador aprobó la arquitectura, las decisiones científicas y la selección editorial consignadas aquí. Carbon dejó en /tmp/AUDITORIA_CARBON_BLOQUE6.md una auditoría parcial con reconstrucciones algebraicas y comprobaciones propias. El investigador completó el cotejo visual de los nueve grupos bibliográficos. Después de aprobar visualmente ambas figuras, autorizó el borrador del bloque para revisión.

## 1. Arquitectura y continuidad

Se aprueban cinco unidades en exposición continua, con la teoría de Taylor como desarrollo matemático central. La cinemática de trayectorias abre y cierra el bloque con funciones diferentes. Primero establece cómo se describen el mismo movimiento y los desplazamientos relativos. Al final permite interpretar trayectorias calculadas con un viento incompletamente conocido. Entre ambos extremos, los balances eulerianos y la estadística lagrangiana explican qué significa dispersar un aerosol, y la cizalladura muestra cómo la mezcla vertical puede modificar el alcance horizontal.

| Unidad aprobada | Función científica |
|---|---|
| 1. Descripciones cinemáticas y curvas del flujo | Recuperar (2.42) mediante el mapa de flujo. Distinguir líneas de corriente, trayectorias y líneas de emisión, además de la velocidad del aire y la de las partículas. |
| 2. Balance euleriano y significado de la dispersión | Partir de (2.47), (2.50) y (2.78)–(2.83). Distinguir mecanismos relativos al aire, covarianza turbulenta y cambio de escala de descripción. Derivar el caso de difusión tensorial y definir un Péclet condicionado a la escala. |
| 3. Memoria lagrangiana y dispersión de Taylor | Deducir la covarianza general del desplazamiento y los límites balístico y difusivo. Separar las estadísticas de una partícula de las separaciones entre partículas y de la anchura de una pluma. |
| 4. Anisotropía y dispersión por cizalladura | Recuperar el término de transporte integrado del Bloque 5. Presentar un ejemplo cinemático de cizalladura y un límite difusivo solo cuando la mezcla transversal permite obtenerlo. |
| 5. Trayectorias atmosféricas e inferencia | Formular la integración directa e inversa, el uso de $w$ u $\omega$ y los efectos de la incertidumbre. Delimitar qué evidencia aporta una trayectoria retrospectiva para interpretar la concentración de un receptor. |

Las escalas de la sección 2.1 ya separan distancia de transporte y permanencia. Los procesos microfísicos y la selección de la sección 2.2 determinan cuándo una fracción conserva su masa mientras se desplaza. El Bloque 1 aporta la derivada material, la continuidad de la mezcla gaseosa húmeda y el flujo relativo al aire. Del Bloque 2 se recuperan la elección de coordenadas y el hecho de que la estratificación afecta a los desplazamientos verticales. Del Bloque 3 se retoman la distinción entre movimiento de parcelas y desplazamiento de patrones, el §3.3 de Holton y (2.73)–(2.75) para la coordenada de presión. El Bloque 4 aporta la covarianza de Favre y las limitaciones de la teoría $K$. El Bloque 5 aporta el transporte integrado, la importancia del tiempo de mezcla y la distinción entre hodógrafa y trayectoria espacial.

## 2. Cinemática y balances en las dos descripciones

### Campos y curvas

**Formulación bibliográfica.** Holton (2004), 4.ª ed., §2.1, pp. 29–30 / PDF 42–43, ec. (2.1), y Jacobson (2005), 2.ª ed., §3.1, pp. 63–65 / PDF 79–81, ecs. (3.5), (3.12) y (3.13), respaldan la derivada material ya consolidada. Holton §3.3, pp. 68–71 / PDF 81–84, ecs. (3.18)–(3.24) y Figs. 3.6–3.7, distingue la dirección instantánea del seguimiento de la parcela. Se recupera la precisión del registro del Bloque 3 sobre la coincidencia geométrica. La ficha de transferencia original está en /tmp/TRANSFERENCIA_BLOQUE3.md y el resultado se reconstruye aquí de forma autocontenida.

**Reconstrucción propia.** Para una velocidad suficientemente regular, localmente Lipschitz en posición e integrable en tiempo con las cotas correspondientes, el mapa $\mathcal X_{t,t_0}(\mathbf a)$ se obtiene de $\dot{\mathbf X}=\mathbf u(\mathbf X,t)$ con $\mathbf X(t_0)=\mathbf a$. Existe un inverso $\mathcal X_{t_0,t}$ mientras la solución permanezca en el dominio común y el flujo sea único. En ese dominio $A_L(\mathbf a,t)=A_E(\mathcal X_{t,t_0}(\mathbf a),t)$ y $A_E(\mathbf x,t)=A_L(\mathcal X_{t_0,t}(\mathbf x),t)$. La derivación respecto de $t$ a etiqueta fija da (2.42). Para un flujo espacialmente diferenciable, el jacobiano de volumen $J_{\mathcal X}$ satisface $\dot J_{\mathcal X}=J_{\mathcal X}\nabla\cdot\mathbf u$. En particular, una concentración transportada sin flujo relativo ni fuente cumple $\rho_f(\mathcal X_{t,t_0}(\mathbf a),t)J_{\mathcal X}=\rho_f(\mathbf a,t_0)$. Con portador conservado también se conserva $q_f$. Esto precisa por qué una transformación de posiciones no basta para transformar densidades por volumen en un flujo compresible.

**Demostración matricial reservada, verificada independientemente por Carbon.** Si el campo admite diferenciación respecto a la etiqueta, $F_{ij}=\partial X_i/\partial a_j$ satisface $\dot{\mathbf F}=(\nabla\mathbf u)(\mathbf X,t)\mathbf F$, con $(\nabla\mathbf u)_{ik}=\partial_k u_i$ y $\mathbf F(t_0)=\mathbf I$. Por la fórmula de Jacobi, $\frac{d}{dt}\det\mathbf F=(\det\mathbf F)\operatorname{tr}(\mathbf F^{-1}\dot{\mathbf F})=(\det\mathbf F)\nabla\cdot\mathbf u$. El jacobiano es la exponencial de la integral de la divergencia, positiva en el intervalo de regularidad. Si $\partial_t c+\nabla\cdot(c\mathbf u)=0$, entonces $d(cJ_{\mathcal X})/dt=J_{\mathcal X}(Dc/Dt+c\nabla\cdot\mathbf u)=0$. Aplicar a $\rho_f$ y a $\varrho_{\text a}$ y dividir recupera $q_f$ conservada cuando $\varrho_{\text a}>0$. Esta identidad exige conservación de ambas masas con el mismo movimiento. Una fuente del gas o un flujo relativo de aerosol rompe en general la hipótesis.

- **Línea de corriente a tiempo fijo $t_*$.** Es una curva integral de $\mathbf u(\mathbf x,t_*)$. Usar ecuación vectorial en vez de $dy/dx=v/u$ cuando $u=0$. Su parametrización es geométrica.
- **Trayectoria.** $\{\mathcal X_{t,t_0}(\mathbf a):t\in[t_0,t_*]\}$ recoge posiciones sucesivas de la misma parcela.
- **Línea de emisión.** $\{\mathcal X_{t_*,s}(\mathbf a):s\in[t_0,t_*]\}$ reúne, en el mismo instante $t_*$, parcelas que pasaron por un punto fijo $\mathbf a$ en tiempos distintos $s$. Es la curva de trazadores cinemáticos emitidos de forma continua por ese punto en una realización, con la idealización de seguimiento pasivo. Las dos primeras definiciones se apoyan en Holton. La tercera se reconstruye con el mismo mapa y con la distinción de Seinfeld y Pandis entre liberaciones instantáneas y continuas, §§18.6.1 y 18.7.1, pp. 772 y 778–780 / PDF 800 y 806–808.

En flujo estacionario y regular, lejos de puntos de estancamiento, las tres curvas pertenecen a la misma línea geométrica si se comparan respecto a un punto común, con segmentos y parametrizaciones determinados por los intervalos elegidos. Una condición suficiente más general es $\mathbf u(\mathbf x,t)=a(\mathbf x,t)\mathbf e(\mathbf x)$ con $a>0$ y campo de direcciones fijo $\mathbf e$. Las tres curvas siguen entonces una misma curva integral de $\mathbf e$. Una igualdad puntual de curvaturas o la coincidencia de proyecciones horizontales no prueba igualdad global tridimensional. El patrón sinóptico puede desplazarse con una velocidad diferente de la de las parcelas.

**Curvaturas tridimensionales de Carbon, reservadas a la nota.** Con $\widehat{\mathbf u}=\mathbf u/\|\mathbf u\|$ y regularidad en un punto sin estancamiento, la curvatura vectorial de la trayectoria es la derivada material del vector tangente dividida por la rapidez. La de la línea de corriente usa la derivada a tiempo fijo a lo largo de $\widehat{\mathbf u}$. Evaluadas en la misma posición e instante dan

$$
\boldsymbol\kappa_{\rm tray}=(\partial_t+\mathbf u\cdot\nabla)\widehat{\mathbf u}/\|\mathbf u\|,
\qquad \boldsymbol\kappa_{\rm corr}=(\widehat{\mathbf u}\cdot\nabla)\widehat{\mathbf u},
\qquad \boldsymbol\kappa_{\rm tray}-\boldsymbol\kappa_{\rm corr}
=\partial_t\widehat{\mathbf u}/\|\mathbf u\|.
$$

En el plano, $\widehat{\mathbf u}=(\cos\beta,\sin\beta)$ y $\partial_t\widehat{\mathbf u}=(\partial_t\beta)\mathbf n$, con normal izquierda $\mathbf n$. La proyección recupera $\partial_t\beta=\|\mathbf u\|(1/R_t-1/R_s)$ de Holton (3.23). La igualdad local al anularse $\partial_t\widehat{\mathbf u}$ en un punto tiene un alcance distinto de imponer dirección fija en todo el dominio recorrido. Incluso si las curvas siguen la misma línea geométrica, debe especificarse qué segmentos e intervalos se comparan.

**Aire y aerosol.** Para una partícula con inercia, $\dot{\mathbf X}_{p}=\mathbf v_p$ y la velocidad requiere su propia dinámica. En el régimen de arrastre lineal aprobado en la sección 2.2, $\tau_{\text{rel}}/\tau_{\text{flujo}}\ll1$ apoya el ajuste rápido, sin eliminar la deriva por sedimentación. Si además $v_{\text t}t$ es pequeño respecto a la escala vertical pertinente y, para difusión browniana homogénea, $\sqrt{2D_{\text B}t}$ es pequeño respecto a la escala de desplazamiento que se quiere resolver, resulta razonable probar una aproximación de trazador pasivo. El tamaño de estas correcciones depende del estado de la partícula y del régimen de flujo. Una estimación de trayectoria con viento medio o de malla deja además sin resolver parte de la dispersión turbulenta. El cambio de masa o de pertenencia a la fracción granulométrica sigue representado mediante los balances de selección, aunque el seguimiento cinemático sea bueno.

### Ecuación de advección-difusión como modelo

**Punto de partida aprobado.** Las ecs. (2.47) y (2.50) conservan $\mathbf j_f^{\text{rel}}$ y la fuente gaseosa $s_{\text a}$ antes del promedio. En (2.80)–(2.81), el flujo medio está formado por $\bar\rho_f\widetilde{\mathbf u}$, el flujo relativo promediado $\overline{\mathbf j_f^{\text{rel}}}$ y $\mathbf J_f^{\text{turb}}$ de (2.79). El portador es la mezcla gaseosa húmeda de densidad $\varrho_{\text a}$. La relación $\bar\rho_f=\bar\varrho_{\text a}\widetilde q_f$ queda vigente.

La advección uniforme traslada una distribución y conserva sus momentos centrados en ausencia de procesos adicionales. La advección no uniforme puede deformarla y cambiar esos momentos aun sin difusión. La dispersión estadística mide la extensión de posiciones respecto de una referencia especificada. El adjetivo difusivo designa el flujo constitutivo de un modelo o un régimen estadístico con varianza lineal, según el contexto. Usarlo en ambos sentidos exige justificar el paso entre ellos.

**Cierre propuesto.** La extensión tensorial local de (2.83) es $\mathbf J_f^{\text{turb}}\simeq-\bar\varrho_{\text a}\mathbf K_f\nabla\widetilde q_f$. El cierre supone que los desplazamientos que contribuyen al flujo son pequeños frente a la escala de variación del campo medio y que el flujo puede aproximarse mediante el gradiente contemporáneo local. Para un modelo difusivo se adopta un tensor simétrico semidefinido positivo $\mathbf K_f$ con unidades $\mathrm{m^2\,s^{-1}}$. Sus ejes principales pueden variar con posición y tiempo. En ejes fijos respecto de la geografía, los términos cruzados pueden persistir. Un tensor diagonal con coeficientes distintos ya es anisótropo. La forma escalar $K_f\mathbf I$ requiere isotropía del cierre. Estas hipótesis se distinguen de las ecuaciones de balance y de la restricción adicional de coeficientes constantes.

**Parte antisimétrica, deducción de Carbon.** Sea $\varrho=\bar\varrho_{\text a}$, $q=\widetilde q_f$ y $\mathbf A=(\mathbf K_f-\mathbf K_f^{\mathsf T})/2$ en una extensión que admite asimetría. Para campos suaves, $A_{ij}\partial_{ij}q=0$ por simetría del hessiano. Así,

$$
\partial_i(\varrho A_{ij}\partial_jq)=-\varrho u_{A,j}\partial_jq,
\qquad \varrho u_{A,j}=-\partial_i(\varrho A_{ij}),
\qquad \partial_j(\varrho u_{A,j})=0 .
$$

En un presupuesto cuadrático para $q$, la contribución interior $-\varrho(\partial_iq)A_{ij}(\partial_jq)$ se anula. Al integrar $q\,\nabla\cdot(\varrho\mathbf A\nabla q)$ queda la integral de frontera $\int_{\partial\Omega}q\,\varrho(\mathbf A\nabla q)\cdot\mathbf n\,dS$, que debe tratarse según las condiciones de flujo. La deriva puede redistribuir el aerosol y afectar sus momentos espaciales. Conservar una precisión breve en el manuscrito sobre la distinción entre deriva y disipación. El cotejo de p. 768 confirma que Seinfeld y Pandis sí explicita la simetría. Esta reconstrucción extiende el modelo a una hipótesis diferente.

Si se separa el flujo físico restante $\overline{\mathbf j_f^{\text{rel}}}$, la reconstrucción a partir de (2.81) da

$$
\bar\varrho_{\text a}(\partial_t+\widetilde{\mathbf u}\cdot\nabla)\widetilde q_f
=\nabla\cdot(\bar\varrho_{\text a}\mathbf K_f\nabla\widetilde q_f)
-\nabla\cdot\overline{\mathbf j_f^{\text{rel}}}
+\bar s_f-\widetilde q_f\bar s_{\text a}.
$$

El flujo relativo puede incluir sedimentación como deriva. Los flujos físicos y los correspondientes a movimientos no resueltos han de contabilizarse una sola vez. En cada estado interno se puede representar la difusión browniana mediante un flujo de Fick. Con difusividad común y constante $D_{\text B}$, se escribe $\mathbf j_{N,\text B}=-D_{\text B}\nabla_{\mathbf x}n$, con el gradiente a estado interno fijo. Para simplificar el flujo de toda la fracción se requieren tanto una masa individual determinada por el estado interno como una selección espacialmente fija.

**Reconstrucción independiente del investigador.** Con $\rho_f=\int_{\mathcal S}mW_f n\,\mathrm d\boldsymbol\xi$ y $m=m(\boldsymbol\xi)$, la regla del producto separa el gradiente de la densidad numérica del gradiente de la selección. A difusividad browniana común y constante,

$$
\mathbf j_{\text B,f}
=-D_{\text B}\int_{\mathcal S}mW_f\,\nabla_{\mathbf x}n\,\mathrm d\boldsymbol\xi
=-D_{\text B}\nabla_{\mathbf x}\rho_f
+D_{\text B}\int_{\mathcal S}m n\,\nabla_{\mathbf x}W_f\,\mathrm d\boldsymbol\xi .
$$

Ambos términos de la última expresión tienen unidades de $\mathrm{kg\,m^{-2}\,s^{-1}}$. El segundo corrige la expresión del flujo que se obtendría usando solo el gradiente de la concentración seleccionada. El término fuente de (2.48) asociado a $\mathbf j_N^{\,\text{rel}}\cdot\nabla_{\mathbf x}W_f$ procede, en cambio, de ponderar la divergencia del flujo numérico.

**Contraejemplo del investigador.** En una dimensión, se prescribe la función de selección suave e idealizada $W_f(x)=1/2+(1/4)\cos(kx)$, común a la población, con $k>0$ de unidades $\mathrm{m^{-1}}$. Para una población espacialmente uniforme en cada estado y de concentración másica total $c_0>0$ se obtiene $\rho_f(x)=c_0W_f(x)$. El flujo browniano real es nulo, puesto que $\partial_x n=0$. Usar solo $-D_{\text B}\partial_x\rho_f$ daría el flujo ficticio $(D_{\text B}c_0k/4)\sin(kx)$. La contribución $D_{\text B}c_0\partial_xW_f$ tiene exactamente el signo opuesto y anula ese flujo. En este ejemplo también se anula el término fuente de (2.48) porque $\mathbf j_N^{\,\text{rel}}=0$.

Si la densidad del portador es constante y $\bar s_{\text a}=0$, la continuidad da advección solenoidal. Si la difusión browniana es el único flujo relativo, $D_{\text B}$ es común y constante, $\nabla_{\mathbf x}W_f=0$ a cada instante y $m=m(\boldsymbol\xi)$, se recupera (2.100) para $c=\bar\rho_f$. La selección espacialmente fija admite dependencia temporal y su contribución, si existe, sigue incluida en $\bar s_f$. Para selección espacialmente variable o difusividad dependiente del estado interno se usa (2.99) con el flujo seleccionado de (2.48).

$$
(\partial_t+\widetilde{\mathbf u}\cdot\nabla)c
=\nabla\cdot[(\mathbf K_f+D_{\text B}\mathbf I)\nabla c]+\bar s_f .
$$

Los coeficientes se suman aquí porque describen procesos diferenciados. Si se conserva además una deriva de sedimentación $\mathbf v_s$ común y prescrita, se añade $-\nabla\cdot(c\mathbf v_s)$ al miembro derecho. Con coeficientes variables debe mantenerse la divergencia. La combinación escalar y espacialmente uniforme da un coeficiente por el laplaciano. Seinfeld y Pandis, §18.4.1, pp. 767–769 / PDF 795–797, ecs. (18.9)–(18.12), proporciona el cierre en concentración bajo incompresibilidad, descarte de difusión molecular y, para (18.11), ejes de difusión principales. La forma con densidad variable, razón másica de Favre y fuente del portador es una adaptación de la tesis. Jacobson §3.3, p. 68 / PDF 84, ecs. (3.30)–(3.32), aporta el límite molecular constante. Seinfeld y Pandis §25.5.1, pp. 1026–1029 / PDF 1054–1057, ecs. (25.48)–(25.73), apoya cerrar sobre una razón de mezcla conservada en un ejemplo gaseoso estratificado. Su reducción a (25.72)–(25.73) emplea aproximaciones para las correlaciones con densidad y desprecia la contribución explícita del flujo turbulento de aire dentro de ese desarrollo. Se conserva el promedio exacto de Favre antes de formular el cierre.

**Péclet.** Para una escala común $\ell$ y velocidad $U>0$, $t_{\text{adv}}\sim\ell/U$ y $t_{\text{dif}}\sim\ell^2/K$ dan $\mathrm{Pe}=U\ell/K$. Usar $D_{\text B}$ para el Péclet browniano de una población físicamente definida, o bien un $K_{\text{ef}}$ justificado para el Péclet de un modelo de mezcla. En un medio anisótropo puede usarse $K_{\mathbf e}=\mathbf e^{\mathsf T}\mathbf K\mathbf e>0$ para un gradiente de dirección $\mathbf e$ y escalar $U$ apropiado. Para advección longitudinal en longitud $L_x$ y mezcla transversal en ancho $L_y$, la razón de tiempos es $UL_y^2/(K_yL_x)$, distinta de $UL_x/K_y$ en geometría anisótropa. Poner un Péclet alto junto a la escala y el mecanismo comparados. La insignificancia del flujo browniano a una escala resulta compatible con un transporte turbulento relevante a esa misma escala.

**Puente probabilístico para un trazador pasivo.** Seinfeld y Pandis §§18.2–18.3, pp. 766–767 / PDF 794–795, ecs. (18.5)–(18.8), construye la concentración a partir de un núcleo de transición. Con masa inicial o emisiones en volumen conocidas, un núcleo $G(\mathbf x,t\mid\mathbf a,s)$ normalizado para un trazador conservativo transforma la masa liberada en una densidad de masa en el receptor. En un flujo determinista $G$ es la delta centrada en $\mathcal X_{t,s}(\mathbf a)$ y la integración sobre posiciones iniciales recupera el jacobiano. Con mezcla estocástica, $G$ describe una distribución de posiciones. Un modelo lineal permite superponer contribuciones de distintas liberaciones. Para una fracción reactiva, la masa transportada y el peso de selección pueden variar con la historia. Emisiones correlacionadas con el viento y procesos no lineales requieren estadísticas adicionales. Proponer, como máximo, una ecuación breve de núcleo para un pulso conservativo en el manuscrito. El formalismo de dispersión inversa y sus implementaciones queda para otras secciones.

**Normalización directa y retrospectiva, precisión de Carbon.** $\int G(\mathbf x,t\mid\mathbf a,s)\,d\mathbf x=1$ expresa conservación para un origen fijado. En el caso determinista, si $\mathbf a_*=\mathcal X_{s,t}(\mathbf x)$, el cambio de variables da $\int G(\mathbf x,t\mid\mathbf a,s)\,d\mathbf a=J_{\mathcal X}(\mathbf a_*,t;s)^{-1}$ en el interior de la imagen del mapa. Contra una concentración inicial $c_s$ se obtiene $c_s(\mathbf a_*)/J_{\mathcal X}(\mathbf a_*,t;s)$. La lectura retrospectiva condicionada al receptor usa en cambio

$$
p_{\rm retr}(\mathbf a,s\mid\mathbf x,t)=
\frac{\bar\varrho_{\text a}(\mathbf a,s)G_{\text a}(\mathbf x,t\mid\mathbf a,s)}
{\bar\varrho_{\text a}(\mathbf x,t)} .
$$

Integra a uno si $\bar\varrho_{\text a}(\mathbf x,t)>0$ resulta exactamente de propagar la masa de aire en $s$ con $G_{\text a}$, sin fuentes, pérdidas ni aportes posteriores ajenos a esa representación. Si también $c_s=\bar\varrho_{\text a}(\cdot,s)\widetilde q_f(\cdot,s)$ se propaga con ese mismo núcleo conservativo, al dividir por la densidad receptora se obtiene $\widetilde q_f(\mathbf x,t)=\int p_{\rm retr}\widetilde q_f(\mathbf a,s)\,d\mathbf a$. Deriva relativa, remoción, producción o cambios de selección impiden trasladar automáticamente esa identidad al aerosol. El manuscrito mantiene solo el núcleo directo con su significado físico. El núcleo retrospectivo y Fokker–Planck quedan en el registro.

**Reserva matemática.** En un dominio sin fronteras y con campos suaves, la ecuación de densidad de masa $\partial_t c+\nabla\cdot(\mathbf Vc)=\nabla\cdot[\varrho\mathbf K\nabla(c/\varrho)]$, con $\mathbf K$ simétrica, se recupera de una difusión de Itô con covarianza local por tiempo $2\mathbf K$ y deriva $\mathbf V+\nabla\cdot\mathbf K+\mathbf K\nabla\ln\varrho$, donde $(\nabla\cdot\mathbf K)_i=\partial_j K_{ij}$. Se verifica expandiendo el flujo de Fokker–Planck $b_i c-\partial_j(K_{ij}c)$. La deriva adicional importa con densidad o coeficientes variables. Este control algebraico no prescribe la física de un cierre ni identifica un proceso de velocidad con memoria con un paseo browniano en posición. Conservarlo en la nota, fuera del desarrollo principal.

## 3. Dispersión de Taylor y memoria lagrangiana

**Fundamento bibliográfico.** Seinfeld y Pandis (2016), 3.ª ed., §18.7.2, pp. 780–783 / PDF 808–811, ecs. (18.66)–(18.81), desarrolla la dispersión de una partícula fluida marcada en turbulencia estacionaria y homogénea. §§18.4.2 y 18.5, pp. 769–772 / PDF 797–800, ecs. (18.15), (18.23)–(18.27) y (18.28)–(18.33), construyen el ejemplo exponencial y lo comparan con la difusión euleriana en condiciones simplificadas. Hanna, Briggs y Hosker (1982), §5-2, pp. 36–38 / PDF 44–46, ecs. (5.2)–(5.8) y Fig. 5.3, da la versión con autocorrelación normalizada. La deducción que sigue recupera los resultados válidos y precisa las hipótesis de los límites.

### Covarianza general y reducción estacionaria

Fijar la liberación $t_0=0$ y considerar una población de realizaciones con la misma condición inicial, o trabajar directamente con incrementos. Sea $V_i(t)=u_i(\mathbf X(t),t)$ la velocidad de una parcela fluida en el caso original. Puede reemplazarse por una velocidad de partícula bien definida en un modelo con deriva o inercia. En ese caso las estadísticas corresponden a esa población, que puede muestrear el campo de aire de otra forma. Definir $v_i(t)=V_i(t)-\mathbb E[V_i(t)]$ y $Y_i(t)=X_i(t)-X_i(0)-\mathbb E[X_i(t)-X_i(0)]=\int_0^t v_i(s)\,ds$. La media sigue al conjunto de partículas liberadas. Una fluctuación euleriana evaluada en la posición aleatoria $\mathbf X(t)$ puede tener media distinta de cero.

Con segundos momentos y $\int_0^t(\mathbb E v_i^2(s))^{1/2}ds<\infty$ para las componentes usadas, Cauchy–Schwarz y Fubini permiten obtener la reconstrucción general

$$
P_{ij}(t)=\mathbb E[Y_i(t)Y_j(t)]
=\int_0^t\int_0^t \mathbb E[v_i(s)v_j(r)]\,ds\,dr .
$$

Si interesa la covarianza de las posiciones con liberación de anchura finita, hay que sumar la covarianza de las posiciones iniciales y los términos cruzados entre posición inicial e incremento. La expresión anterior sigue siendo la covarianza de los desplazamientos centrados.

Basta que la velocidad de la población seguida sea estacionaria en segundo orden para que $C_{ij}(\tau)=\mathbb E[v_i(s+\tau)v_j(s)]$ dependa del desfase. La homogeneidad y estacionariedad de la turbulencia y una preparación estadísticamente representativa de la liberación son las hipótesis habituales del problema ideal. En una capa heterogénea, con una liberación condicionada o con evolución diurna, debe comprobarse la estacionariedad del proceso muestreado. La integral doble general permite conservar la dependencia en ambos tiempos. Separando los dos triángulos $s\geq r$ y $s\leq r$ y usando $C_{ij}(-\tau)=C_{ji}(\tau)$ se obtiene

$$
P_{ij}(t)=\int_0^t(t-\tau)\,[C_{ij}(\tau)+C_{ji}(\tau)]\,d\tau,
\qquad
\sigma_i^2(t)=2\int_0^t(t-\tau)C_{ii}(\tau)\,d\tau.
$$

$C_{ij}$ tiene unidades $\mathrm{m^2\,s^{-2}}$ y $P_{ij}$ unidades $\mathrm{m^2}$. En cada componente con $C_{ii}(0)>0$ se define la autocorrelación adimensional $R_{L,i}(\tau)=C_{ii}(\tau)/C_{ii}(0)$. Seinfeld y Pandis usa $R_{ij}$ para la cantidad dimensional y toma en (18.79) el máximo de los tiempos direccionales. Se propone la notación diferenciada $C_{ij}$ y $R_{L,i}$, con tiempos por componente

$$
T_{L,i}=\int_0^\infty R_{L,i}(\tau)\,d\tau,\qquad
K_{L,i}(t)=\tfrac12\,\frac{d\sigma_i^2}{dt}
=\int_0^t C_{ii}(\tau)\,d\tau .
$$

$T_{L,i}$ se define si la integral impropia converge y compara memoria de correlación, con contribuciones de signo opuesto. Si $T_{L,i}=0$, usar $t/T_{L,i}$ como escala carece de sentido. $K_{L,i}(t)$ mide la pendiente de la varianza y no debe confundirse con $\sigma_i^2/(2t)$, que es su promedio desde la liberación. En una componente oscilatoria $K_{L,i}(t)$ puede ser negativo en un intervalo aun con varianza positiva. Su uso como coeficiente positivo de un cierre local exige condiciones adicionales.

### Límites y alcance

- **Tiempos cortos.** Si $C_{ii}$ es continua en cero, $\sigma_i^2(t)=C_{ii}(0)t^2+o(t^2)$ y $K_{L,i}(t)=C_{ii}(0)t+o(t)$. El desplazamiento típico crece como $t$. La hipótesis se refiere a una velocidad fluctuante con varianza finita. Una componente browniana ya idealizada como proceso en posición añade $2D_{\text B}t$ si es independiente en el ejemplo. Su derivada temporal no es una velocidad ordinaria a la que se pueda aplicar esta continuidad en cero.
- **Tiempos largos.** Si $C_{ii}$ es absolutamente integrable, $K_{L,i}(t)\to K_{\infty,i}=C_{ii}(0)T_{L,i}$. La convergencia impropia de $\int_0^\infty C_{ii}$ también basta para este límite de la pendiente. Puesto que $\sigma_i^2(t)=2\int_0^t K_{L,i}(s)\,ds$, el promedio de Cesàro da $\sigma_i^2(t)/(2t)\to K_{\infty,i}\geq0$. Para $K_{\infty,i}>0$ resulta $\sigma_i^2(t)\sim2K_{\infty,i}t$ y la desviación típica crece como $\sqrt t$. Un $K_{\infty,i}$ nulo solo implica crecimiento sublineal de la varianza en esta deducción. La aproximación con un intercepto constante además del término lineal, como en (18.74), se obtiene si $\int_0^\infty \tau |C_{ii}(\tau)|d\tau<\infty$. Esa hipótesis es más fuerte que la exigida para la pendiente.
- **Sin un límite difusivo positivo.** Una cola positiva proporcional a $\tau^{-\alpha}$, con $0<\alpha<1$, tiende a cero pero su integral diverge y da varianza de orden $t^{2-\alpha}$, al escalar la integral de Taylor. Para $\alpha=1$ el crecimiento es del orden de $t\log t$. Si $C_{ii}(\tau)=C_{ii}(0)\cos(\Omega\tau)$, como en una oscilación con fase aleatoria, $\sigma_i^2(t)=2C_{ii}(0)(1-\cos\Omega t)/\Omega^2$ está acotada y la pendiente oscila. El confinamiento vertical, la cizalladura, la inhomogeneidad y los cambios en el régimen meteorológico también pueden invalidar la extrapolación de un único $T_L$.

En tres dimensiones, la mitad de la derivada de $\mathbf P$ es la integral de la parte simétrica de $\mathbf C$. Si converge el tensor, su límite es simétrico semidefinido positivo, pues es el límite de $\mathbf P/(2t)$. Homogeneidad no implica isotropía. El crecimiento lineal de segundos momentos tampoco demuestra que los desplazamientos sean gaussianos ni que exista una ecuación local de difusión válida para toda distribución o fuente. Para aproximar con un $K$ constante conviene verificar la convergencia de la integral acumulada y la escala espacial en que se cierra el flujo. $t\gg T_L$ orienta el análisis en perfiles con memoria bien caracterizada. En un caso de pluma delgada, con advección longitudinal aproximadamente uniforme y dispersión longitudinal despreciable para esa conversión, $t\simeq x/U$ permite trasladar una pendiente temporal a una espacial. Esta es la condición que acompaña el uso de (18.64) y (18.126) de Seinfeld y Pandis, pp. 777 y 803 / PDF 805 y 831.

**Confinamiento, corrección del investigador a Carbon.** Si $0\le Z(t)\le H$, la varianza de posición es a lo sumo $H^2/4$. Con $Z(0)$ determinista se conserva esta cota al restar la posición inicial. Si $Z(0)$ es aleatoria, $Z(t)-Z(0)\in[-H,H]$ y su varianza tiene cota general $H^2$. En cada caso se aplica la cota de varianza dada por el cuadrado de la semiamplitud del intervalo. El cociente $\operatorname{Var}(Z(t)-Z(0))/(2t)$ tiende a cero. Solo si se satisfacen las hipótesis estacionarias de Taylor, $C_{zz}(0)>0$ es finita y converge la integral impropia de $R_{L,z}$, se deduce que esa integral vale cero. Como contraejemplo, $Z(t)=H/2+A\sin(\nu t+\Theta)$ con $0<A\le H/2$, $\nu>0$ y fase $\Theta$ uniforme tiene velocidad estacionaria de varianza $A^2\nu^2/2$, autocorrelación $\cos(\nu\tau)$ e incremento de varianza $A^2(1-\cos\nu t)$. La integral impropia no converge. El confinamiento idealizado tampoco representa condiciones de frontera permanentes de la capa límite atmosférica.

**Representación espectral, reservada a la nota.** Si existe una densidad espectral unilateral de velocidad $F_L(f)$ en frecuencia de ciclos por unidad de tiempo, con $\int_0^\infty F_L(f)df=C_{ii}(0)$, la integración temporal multiplica cada modo por $\int_0^t e^{2\pi i f s}ds$. Se obtiene $\sigma_i^2(t)=t^2\int_0^\infty F_L(f)[\sin(\pi ft)/(\pi ft)]^2df$, en la convención correspondiente a Hanna et al. (5.13). Permite distinguir el filtrado por edad de viaje de cualquier filtrado por ventana de observación.

### Caso exponencial reproducible

Para una componente, prescribir $C_L(\tau)=\sigma_V^2\exp(-|\tau|/T_L)$, con $T_L>0$ y $\sigma_V$ velocidad fluctuante cuadrática media. Al integrar

$$
\sigma_X^2(t)=2\sigma_V^2T_L^2\bigl(\xi-1+e^{-\xi}\bigr),
\qquad
K_L(t)=\sigma_V^2T_L(1-e^{-\xi}),\qquad \xi=t/T_L .
$$

El primer resultado coincide con Seinfeld y Pandis (18.81) y Hanna et al. (5.8). Expandiendo $e^{-\xi}$ cerca de cero se obtiene $\sigma_X^2=\sigma_V^2t^2[1-\xi/3+O(\xi^2)]$ y $K_L=\sigma_V^2 t[1-\xi/2+O(\xi^2)]$. A tiempos largos, $K_L\to K_\infty=\sigma_V^2T_L$ y $\sigma_X^2=2K_\infty(t-T_L)+O(e^{-\xi}\sigma_V^2T_L^2)$. El intercepto explica que la pendiente se aproxime al límite antes que la varianza a la recta sin intercepto.

**Control numérico propio.** Con $\sigma_V=1\,\mathrm{m\,s^{-1}}$ y $T_L=60\,\mathrm s$ como parámetros ilustrativos, $K_\infty=60\,\mathrm{m^2\,s^{-1}}$. La cuadratura de la integral de Taylor coincidió con la solución en nueve tiempos entre $0{,}01T_L$ y $100T_L$, con tolerancia relativa $10^{-12}$. Para regenerar una gráfica cerca de cero, usar $\xi+\operatorname{expm1}(-\xi)$ y la expansión local donde la resta pierda precisión. La pendiente logarítmica de la varianza es $\xi(1-e^{-\xi})/(\xi-1+e^{-\xi})$.

| $t/T_L$ | $\sigma_X^2$ (m²) | $K_L(t)$ (m²/s) | $\sigma_X^2/(2K_\infty t)$ |
|---:|---:|---:|---:|
| 0,1 | 34,82941 | 5,70975 | 0,04837 |
| 1 | 2648,73198 | 37,92723 | 0,36788 |
| 2 | 8174,41404 | 51,87988 | 0,56767 |
| 10 | 64800,32688 | 59,99728 | 0,90000 |
| 100 | 712800,00000 | 60,00000 | 0,99000 |

Las rectas asintóticas $\sigma_V^2t^2$ y $2K_\infty t$ se intersectan en $t=2T_L$. Allí la varianza exacta es aproximadamente el 56,8 % del valor de esas rectas y la pendiente logarítmica es aproximadamente 1,523. El cruce gráfico no constituye un cambio de régimen instantáneo. Por ejemplo, a $10T_L$ la difusividad pendiente está a cerca de 0,0045 % del límite, mientras que la recta difusiva que pasa por el origen todavía excede la varianza exacta en cerca del 10 % de su propio valor.

**Gaussiana como caso especial.** En un dominio infinito, una liberación puntual bajo viento uniforme y tensor de difusión constante simétrico positivo definido tiene un núcleo gaussiano con centro $\mathbf x_0+\mathbf U t$, covarianza $2\mathbf K t$ y normalización por unidad de masa. Es también gaussiano el desplazamiento si las velocidades son conjuntamente gaussianas y se integran en tiempo con media y covarianza prescritas. La covarianza exponencial por sí sola es insuficiente. Un proceso telegráfico estacionario espacialmente uniforme que toma valores $\pm\sigma_V$ y cambia de signo con tasa $1/(2T_L)$ tiene la misma covarianza. Su desplazamiento tiene probabilidad positiva en los extremos $\pm\sigma_Vt$, correspondiente a realizaciones sin cambio de signo. Es una refutación del paso de estacionariedad y homogeneidad a gaussianidad en §18.9.1. La gaussianidad marginal en cada instante tampoco asegura una integral gaussiana. Basta multiplicar el proceso de signos por una amplitud gaussiana fija aleatoria e independiente, con varianza $\sigma_V^2$. Las marginales son gaussianas, mientras el desplazamiento es una mezcla de gaussianas con varianzas diferentes según la integral de los signos.

**Momentos superiores verificados por Carbon y reservados a la nota.** Sea $S(r)$ el proceso de signos en tiempo normalizado, con estados equiprobables y cambios a tasa $1/2$. La paridad del número de cambios en un intervalo de longitud $\tau$ tiene esperanza $e^{-|\tau|}$, de modo que el proceso físico conserva la autocovarianza exponencial. Cada extremo del desplazamiento telegráfico tiene masa $e^{-\xi/2}/2$. Para $I_\xi=\int_0^\xi S(r)\,dr$, $\mathbb E I_\xi^2=2(\xi-1+e^{-\xi})$. En cuatro tiempos ordenados $r_1\le r_2\le r_3\le r_4$, el momento de cuatro signos es $e^{-(r_2-r_1)-(r_4-r_3)}$. Integrar en el simplex, multiplicar por $4!$ y agrupar la suma $u$ de los dos desfases que aparecen en el exponente da

$$
\mathbb E I_\xi^4=12\int_0^\xi u(\xi-u)^2e^{-u}du
=12[\xi^2-4\xi+6-(2\xi+6)e^{-\xi}] .
$$

La curtosis (momento cuarto dividido por la varianza al cuadrado) de $I_\xi$ es menor que 3 para $\xi>0$ finito. En la integral del momento cuarto gaussiano con la misma covarianza, las tres parejas ordenadas aportan el término telegráfico más dos términos positivos. La curtosis telegráfica también excede 1 porque $I_\xi^2$ no es constante, y tiende a 3 cuando $\xi\to\infty$. Si la velocidad es $G S(t/T_L)$ con $G$ gaussiana centrada, independiente y fija en cada realización, el desplazamiento $G T_L I_\xi$ tiene curtosis igual a tres veces la telegráfica y tiende a 9. La amplitud fija hace no ergódica esta mezcla. En el manuscrito basta la comparación entre un proceso conjuntamente gaussiano y el telegráfico acotado de igual autocovarianza.

### Referencia fija, pares y plumas

- **Euleriano frente a lagrangiano.** Un anemómetro fijo mide $C_E(\tau)$ a posición fija. $C_L(\tau)$ se evalúa siguiendo parcelas. Las estadísticas son de muestreos diferentes incluso en turbulencia homogénea. Hanna et al., §5-4, p. 39 / PDF 47, ec. (5.17), Fig. 5.5, introduce un cociente de tiempos con relaciones empíricas para determinados experimentos. Su valor no se adopta aquí. Stull (1988), §1.4, pp. 5–7 / PDF 18–20, ecs. (1.4a–d), Fig. 1.4, desarrolla la hipótesis de turbulencia congelada de Taylor para traducir retardos temporales en separaciones espaciales bajo advección apropiada. Es una hipótesis distinta de la teoría de dispersión de 1921. La estimación del promedio de conjunto mediante una serie temporal requiere además las condiciones revisadas en el Bloque 4.
- **Dispersión absoluta y relativa.** $\mathbf P$ queda reservada para la covarianza de desplazamientos centrados. Para $\mathbf r=\mathbf X_1-\mathbf X_2$, con $\boldsymbol\Sigma_{ij}=\operatorname{Cov}(\mathbf X_i,\mathbf X_j)$ la covarianza de posiciones, $\operatorname{Cov}(\mathbf r)=\boldsymbol\Sigma_{11}+\boldsymbol\Sigma_{22}-\boldsymbol\Sigma_{12}-\boldsymbol\Sigma_{21}$. La separación cuadrática media es $\mathbb E\|\mathbf r\|^2=\|\mathbb E\mathbf r\|^2+\operatorname{tr}\operatorname{Cov}(\mathbf r)$. La primera contribución responde a la separación sistemática y la segunda mide dispersión. Un movimiento común puede desplazar colectivamente la nube y dejar intactas las separaciones. Si se escribe $\mathbf r=\mathbf r_0+\Delta\mathbf r$, deben conservarse los términos cruzados de $\mathbf r_0$ con el incremento salvo que se justifique su anulación. Seinfeld y Pandis §18.7.1, pp. 778–780 / PDF 806–808, Figs. 18.1–18.3, ilustra esta diferencia y el efecto del período de promedio. Hanna et al. §§6-1 y 6-2, pp. 41–42 / PDF 49–50, ec. (6.1), Fig. 6.1 y Tabla 6.1, trata el problema de pares.
- **Anchura de una pluma.** Definirla para un corte, un período de promedio, una historia de emisión y, si corresponde, un centro común o un centro que siga el movimiento de la nube. Con advección uniforme y una pluma estacionaria y delgada, el segundo momento transversal de una liberación puede aproximar la anchura bajo hipótesis específicas de edad de viaje y muestreo. El meandro y la dispersión interna pueden contribuir de forma distinta. La relación $t=x/U$ carece de validez general en un flujo con cizalladura, cambios de dirección o edades de transporte diferentes. Conviene omitir la familia de modelos de pluma gaussianos del cuerpo principal.

## 4. Anisotropía y dispersión por cizalladura

**Apoyo bibliográfico.** Seinfeld y Pandis, §18.13.1, pp. 803–804 / PDF 831–832, ecs. (18.130)–(18.133), conserva el perfil de viento $U(z)$ al resolver un transporte de fuente puntual con coeficientes de difusión. El objetivo de ese pasaje es distinto de deducir un coeficiente horizontal por promediado vertical. En §25.4, pp. 1024–1026 / PDF 1052–1054, Fig. 25.7, ecs. (25.39)–(25.47), se subraya la limitación de suponer que una columna lagrangiana conserva su integridad al despreciar la cizalladura, en particular durante trayectos largos. Vallero, 4.ª ed., cap. 22, §II.D, p. 587 / PDF 612, describe cómo un perfil cambia la orientación de una columna. Hanna et al., cap. 1, p. 6 / PDF 14, examina la diferencia en dirección de desplazamiento entre base y tope. Las siguientes soluciones matemáticas son reconstrucciones propias bajo hipótesis diferentes de las aplicadas a episodios reales.

### Recuperación del transporte de capa

Con la notación del Bloque 5, $\langle a\rangle_{\mathcal M}=\mathcal M_{\text a}^{-1}\int_0^h\bar\varrho_{\text a}a\,dz$, $Q=\langle\widetilde q_f\rangle_{\mathcal M}$, y un asterisco denota la desviación respecto de $\langle\cdot\rangle_{\mathcal M}$. El flujo horizontal integrado de (2.91) admite la identidad

$$
\mathbf G_f=\mathcal M_{\text a}Q\,\langle\widetilde{\mathbf u}_h\rangle_{\mathcal M}
+\mathcal M_{\text a}\langle\widetilde q_f^*\,\widetilde{\mathbf u}_h^*\rangle_{\mathcal M}
+\int_0^h\mathbf j_{f,h}^{\text{na}}\,dz .
$$

El segundo término recoge covariación a lo largo del perfil vertical a una posición y tiempo dados. Es distinto de la covarianza turbulenta de Favre en cada punto, incluida en $\mathbf j_f^{\text{na}}$. Tiene unidades de flujo integrado $\mathrm{kg\,m^{-1}\,s^{-1}}$ al multiplicarlo por $\mathcal M_{\text a}$. Su signo y magnitud dependen del perfil de concentración y del viento. Para interpretarlo como difusión horizontal efectiva se necesita una relación dinámica que ligue las anomalías de concentración con el gradiente horizontal de $Q$.

### Ejemplo controlado de cizalladura lineal

Tomar densidad constante, una componente horizontal $U(z)=U_0+S(z-H/2)$ con cizalladura constante $S=\partial_z U$, ausencia de viento vertical medio y una mezcla transversal idealizada con $K_z>0$. En el ejemplo local sin paredes, una liberación en $z_0$ y una difusión vertical constante dan $Z(t)=z_0+\sqrt{2K_z}W_z(t)$, con movimiento browniano estándar $W_z$. Si la difusión horizontal independiente es $K_x$, la parte del desplazamiento horizontal debida a la altura aleatoria es $S\sqrt{2K_z}\int_0^t W_z(s)\,ds$. De $\mathbb E[W_z(s)W_z(r)]=\min(s,r)$ resulta

$$
\operatorname{Var}X=2K_x t+\tfrac23 S^2K_z t^3,\qquad
\operatorname{Var}Z=2K_z t,\qquad
\operatorname{Cov}(X,Z)= S K_z t^2.
$$

La cizalladura convierte diferencias de altura en diferencias acumuladas de velocidad horizontal. Incluso para $K_x=K_z$ aparecen anisotropía y covarianza cruzada. Este modelo sin fronteras da un ejemplo de crecimiento más rápido que el difusivo porque la velocidad debida a la altura no es estacionaria. Puede ilustrar escalas en que es admisible ignorar las paredes. Su prolongación indefinida implicaría un perfil lineal de extensión ilimitada.

Al normalizar la covarianza con las desviaciones típicas, la correlación del modelo libre tiende formalmente a $\operatorname{sgn}(S)\sqrt3/2$ para $S\ne0$ y $K_z>0$. El signo sigue al de la cizalladura. El crecimiento cúbico de $\operatorname{Var}X$ surge aquí de integrar un desplazamiento vertical browniano en un perfil lineal. En los regímenes de dispersión relativa de Richardson, el crecimiento cúbico se refiere a la separación entre partículas y se origina en una dependencia con la escala de separación (Hanna et al., pp. 41–42). El exponente común no establece equivalencia física.

**Límite confinado, para justificar un coeficiente.** Considerar ahora una capa horizontal fija, con fronteras reflectantes en $z=0$ y $z=H$, $K_x,K_z$ constantes y ausencia de fuentes y pérdidas. Sea $U'=S(z-H/2)$. Para evolución horizontal y temporal lenta frente a la mezcla transversal, la ecuación de advección-difusión implica que la anomalía local de razón másica se ajusta como $\widetilde q_f^*\simeq-\chi(z)\partial_x Q$ a primer orden. El balance de la anomalía es $U'\partial_x Q\simeq K_z\partial_{zz}\widetilde q_f^*$, de donde

$$
-K_z\chi''=U',\qquad \chi'(0)=\chi'(H)=0,\quad
\int_0^H\chi(z)\,dz=0 .
$$

Aquí $\chi$ tiene unidades de longitud. Se obtiene $\chi'(z)=Sz(H-z)/(2K_z)$, y el término vertical de covarianza se convierte en $-\mathcal M_{\text a}\langle U'\chi\rangle_{\mathcal M}\partial_x Q$. Integrando por partes y usando densidad constante se llega a

$$
K_{\text{cis}}=\langle U'\chi\rangle_{\mathcal M}
=\frac{K_z}{H}\int_0^H[\chi'(z)]^2\,dz
=\frac{S^2H^4}{120K_z},\qquad
K_{\text{ef},x}=K_x+K_{\text{cis}} .
$$

La igualdad se obtiene para el modelo ideal en el límite de separación de escalas. A una escala horizontal muy corta, con mezcla vertical insuficiente o con fronteras de intercambio y perfiles meteorológicos cambiantes, hace falta conservar toda la distribución vertical o reformular la aproximación. Al tomar primero $t\to\infty$ para cada $K_z>0$ se obtiene $K_{\text{cis}}\propto K_z^{-1}$. Si se toma primero $K_z\to0$ a tiempo fijo desaparece la mezcla transversal. Sin ella, una liberación en varias alturas puede dar dispersión balística por velocidades persistentes y una liberación a una sola altura viaja a la rapidez de esa altura. Se conserva la advertencia de Carbon sobre la demora del ajuste al reducir $K_z$. Sus magnitudes ilustrativas y la afirmación sobre el régimen predominante bajo chorros nocturnos carecen de cotejo observacional específico. El cuerpo del bloque desarrollará el modelo libre y dará el resultado confinado como contraste breve.

**Controles independientes.** La solución del problema vertical puede cotejarse lagrangianamente con un $Z$ difusivo y reflectante iniciado con distribución uniforme. La base $\sqrt2\cos(n\pi z/H)$ da coeficientes $\gamma_n=-2\sqrt2 SH/(n\pi)^2$ para $n$ impar, nulos para $n$ par. La autocovarianza dimensional de $U'(Z)$ es $\sum_n\gamma_n^2e^{-K_z(n\pi/H)^2\tau}$ para $\tau\geq0$. La integral recupera $K_{\text{cis}}$ por $\sum_{n\ \rm impar}n^{-6}=\pi^6/960$. Con $H=100$ m, $S=0{,}02$ s⁻¹, $K_z=2$ m²/s y $K_x=5$ m²/s, la evaluación exacta da $K_{\text{cis}}=500/3$ y $K_{\text{ef},x}=515/3$ m²/s. La cuadratura de $(\chi')^2$ y la suma de 500 modos impares coinciden con $K_{\text{cis}}$ a tolerancia relativa de $10^{-13}$. Carbon confirmó el factor $1/120$ de forma independiente. El tiempo de decaimiento del primer modo es $H^2/(\pi^2K_z)\simeq506{,}61$ s en este ejemplo y crece al disminuir $K_z$. Las cifras son ilustrativas y las demostraciones del problema auxiliar y de la verificación espectral quedan en la nota.

## 5. Trayectorias atmosféricas e inferencia de transporte

**Fuente rectora.** Wallace y Hobbs (2006), 2.ª ed., §8.1.4, pp. 334–335 / PDF 351–352, Figs. 8.29–8.30, separa integraciones directa y retrospectiva de un viento tridimensional y advierte sobre la convección no representada en campos sinópticos. La Fig. 8.29 corresponde a un caso extratropical específico en un sistema de coordenadas que acompaña al ciclón. El ancho de sus flechas codifica altura, no concentración ni incertidumbre. Seinfeld y Pandis, §25.4, pp. 1024–1026 / PDF 1052–1054, ecs. (25.39)–(25.47) y Fig. 25.7, proporciona un ejemplo retrospectivo y la distinción entre calcular una curva y acumular emisiones y procesos en un modelo de columna. Jacobson §21.1.3, p. 682 / PDF 698, y Vallero cap. 22, §II.D, p. 587 / PDF 612, presentan esta última idealización. Sus hipótesis de mezcla, emisiones y deformación deben separarse de la ecuación cinemática.

**Integración.** La trayectoria directa prescribe $\mathbf X(t_0)=\mathbf x_0$. La retrospectiva prescribe $\mathbf X(t_f)=\mathbf x_f$ e integra $\dot{\mathbf X}=\mathbf u(\mathbf X,t)$ hacia tiempos anteriores. Si se emplea tiempo de retroceso positivo $s=t_f-t$, entonces $\mathbf Y(s)=\mathbf X(t_f-s)$ satisface $\dot{\mathbf Y}=-\mathbf u(\mathbf Y,t_f-s)$. Se evalúan los campos en los tiempos físicos que corresponde recorrer. Con un mapa determinista único, la inversión exacta recupera el punto previo bajo las condiciones de existencia de §2. Una estimación de esa curva con un viento incompleto no revierte mezcla, sedimentación, remoción ni cambios de masa y selección. Un proceso estocástico inverso condicionado al receptor requiere una formulación propia.

En coordenadas geométricas locales se integra $(\dot x,\dot y,\dot z)=(u,v,w)$, con métricas horizontales adecuadas si se usan latitud y longitud. En coordenadas de presión, $(\dot x,\dot y,\dot p)=(u,v,\omega)$ evaluados en la posición y presión instantáneas. Se conserva la identidad del Bloque 3,

$$
\omega=(\partial_t p)_z+\mathbf u_h\cdot\nabla_z p-\varrho_{\text a}g w
$$

bajo hidrostática para la última contribución. La aproximación $\omega\simeq-\varrho_{\text a}g w$ requiere que la tendencia local y la advección horizontal de presión sean pequeñas. Integrar toda la trayectoria a presión fija impone una restricción al camino cuando $\omega\ne0$. Holton (2004), §3.5, pp. 75–76 / PDF 88–89, ecs. (3.36)–(3.41), y Wallace y Hobbs §§7.3.1–7.3.3, pp. 291–293 / PDF 308–310, ecs. (7.32)–(7.39a), respaldan la transformación ya consolidada.

**Fuentes de incertidumbre.** Distinguir el error de las condiciones iniciales o finales, el error y la resolución del campo meteorológico, la interpolación espacial y temporal y la discretización de la integral. La comparación de pasos solo examina la integración para un mismo campo interpolado. La convección, los remolinos, las capas muy delgadas y la topografía pueden afectar el camino sin estar adecuadamente representados. Esta incertidumbre es particularmente relevante al verificar contacto con una fuente cerca del suelo. Como control matemático, para un campo localmente Lipschitz en posición con constante $L_u$, dos curvas sujetas a una diferencia de velocidad acotada por $\epsilon$ en una métrica común satisfacen $\|\delta\mathbf X(t)\|\le e^{L_u|\Delta t|}\|\delta\mathbf X_0\|+\epsilon(e^{L_u|\Delta t|}-1)/L_u$. Para $L_u=0$ la cota es $\|\delta\mathbf X_0\|+\epsilon|\Delta t|$. Carbon verificó esta cota de Grönwall. La formulación queda en la nota y se lleva al manuscrito la separación de los componentes del error.

**Alcance para un receptor.** Una trayectoria retrospectiva indica un camino compatible con el viento y con la altura y el tiempo de llegada elegidos. Un cruce en planta con un foco posible requiere comprobar coincidencia temporal, solapamiento vertical y persistencia del contacto. Una curva carece de información sobre la masa emitida, la dispersión fuera del eje y la supervivencia de la fracción hasta el receptor. La reconstrucción de una pluma requiere distribuir masa mediante el núcleo o mediante un balance de concentración con emisiones y procesos. Los conjuntos construidos al variar tiempos, alturas o campos meteorológicos permiten examinar sensibilidad y robustez geométrica. Una frecuencia de cruce en un conjunto de lanzamiento no representa automáticamente una probabilidad calibrada de procedencia ni una contribución de masa. La construcción y los pesos de un conjunto probabilístico requieren el modelo de incertidumbre o de dispersión correspondiente.

## 6. Dictámenes del cotejo bibliográfico directo

Los nueve dictámenes proceden del cotejo visual directo del investigador de los ejemplares locales. Cuando se indica, Codex repitió una inspección puntual ampliada. Carbon verificó las reconstrucciones matemáticas registradas en su informe parcial. Su cotejo bibliográfico y su dictamen editorial quedaron inconclusos. Los dictámenes se conservan en esta nota para orientar el uso de las fuentes durante la redacción.

| Localizador | Dictamen |
|---|---|
| Seinfeld y Pandis, pp. 781–783 / PDF 809–811 | **Erratas en (18.65) y (18.71).** En (18.65) la media se integra sobre el dominio espacial pertinente, a diferencia de la integral temporal de velocidad de (18.68). (18.69) es un momento no centrado, válido como covarianza si la media es nula. La segunda igualdad de (18.71) omite un triángulo temporal. (18.72) recupera correctamente ambas covarianzas. La identificación de promedios temporal y de conjunto exige hipótesis estadísticas adicionales. (18.74) requiere convergencia de los términos indicados en §3. (18.79) usa el máximo de tiempos direccionales, mientras la tesis los conserva por componente. (18.80), (18.81) y la exponencial decreciente impresa en el texto previo a (18.80) son correctas. La ampliación de la página por Codex confirmó el signo negativo y se retira la observación inicial. |
| Seinfeld y Pandis, pp. 767–768 / PDF 795–796 | **Errata de referencia interna.** La remisión a (17.9) debe ser a (18.9). (18.9), (18.10) y la nota 5 tienen el signo negativo correcto. Codex lo confirmó con ampliación y retira las dos supuestas erratas de signo. La p. 768 declara $K_{jk}=K_{kj}$. Se retira la objeción de Carbon sobre su supuesta omisión. La simetría y la semidefinición positiva son condiciones distintas. La diagonalización puntual exige hipótesis adicionales para usar una base cartesiana común. (18.11) es correcta bajo las hipótesis del libro y (18.12) aproxima las reacciones no lineales al despreciar las fluctuaciones en su evaluación. |
| Seinfeld y Pandis, p. 784 / PDF 812 | **Alcance físico y estadístico.** Se confirman la separación de escalas de la teoría $K$, la advertencia sobre inhomogeneidad vertical y la distinción entre media de conjunto y realización experimental. La gaussianidad del núcleo no se sigue de estacionariedad y homogeneidad. En §18.4.2, pp. 769–771 / PDF 797–799, la hipótesis conjuntamente gaussiana basta. (18.82) es válida para transporte conservativo y superposición bajo sus condiciones. (18.83) corresponde al caso gaussiano de covarianza diagonal. Para ilustrar el alcance se empleará el contraejemplo telegráfico. |
| Seinfeld y Pandis, p. 803 / PDF 831 | **Erratas y alcance.** (18.126) requiere una conversión de edad de viaje a distancia justificada. El texto previo a (18.127) imprime $L>0$ para condiciones inestables, donde corresponde $L<0$. (18.128) se obtiene aproximadamente si se toma crecimiento lineal de varianza y se aplica la relación empírica de (18.127). (18.129) imprime $z_i^{3/4}$. El exponente dimensional y algebraicamente coherente es $4/3$, pues $w_*=u_*[z_i/(-\kappa L)]^{1/3}$ y $K_{yy}\simeq0{,}1 w_*z_i$. La parametrización empírica queda fuera del manuscrito. |
| Holton, pp. 68–71 / PDF 81–84 | **Alcance del planteamiento horizontal.** (3.18)–(3.24) son correctas. La condición de estacionariedad tras (3.19) en p. 68 es excesivamente restrictiva. La de direcciones fijas en p. 69 capta el papel del cambio de dirección. Se verificó la correspondencia bidimensional de la reconstrucción de Carbon con (3.23). La curvatura local, la curva integral global y el segmento recorrido requieren distinciones. La Fig. 3.7 respalda la diferencia entre velocidad del sistema sinóptico y velocidad de las parcelas. |
| Hanna, Briggs y Hosker, pp. 36–39 / PDF 44–47 | **Hipótesis de las fórmulas.** (5.2) es una autocorrelación normalizada. Distinguir el promedio temporal del de conjunto. El último paso de (5.3), con desfase positivo respecto del instante actual, requiere simetría de autocovarianza escalar estacionaria. (5.4)–(5.9) son correctas bajo sus hipótesis. La Fig. 5.3 es antecedente directo de la Figura 2.14a. (5.10) ejemplifica una autocorrelación algebraica de integral divergente para $0<n<1$, con varianza de orden $t^{2-n}$. (5.13) sustenta la representación espectral reservada. (5.16) postula semejanza entre autocorrelaciones euleriana y lagrangiana. (5.17) define el cociente de sus tiempos, sin un valor universal. Las parametrizaciones empíricas secundarias restantes no recibieron auditoría completa. |
| Hanna, Briggs y Hosker, pp. 41–42 / PDF 49–50 | **Imprecisiones y respaldo.** La Fig. 6.1 compara el período de muestreo con la edad de transporte y la Tabla 6.1 distingue desplazamiento colectivo y expansión interna. (6.1) omite el término cruzado entre separación inicial e incremento, que se anula, por ejemplo, con separación inicial nula o media condicional nula del incremento. En la descripción de (6.3), $Q_p$ debe ser masa total liberada para que el núcleo gaussiano entregue masa por volumen. La unidad de masa por tiempo impresa es inconsistente. (6.5)–(6.8) son dimensionalmente coherentes y el crecimiento relativo de Richardson se distingue del obtenido aquí por cizalladura. Para (6.9), igualar pendientes requiere distinguir si su valor límite es positivo. Si ambas pendientes tienden a la misma constante positiva, las varianzas tienen el mismo término lineal asintótico. Sus interceptos y sus dependencias a tiempos finitos pueden diferir. (6.2) y (6.4) quedan sin auditoría completa. |
| Wallace y Hobbs, pp. 334–335 / PDF 351–352 | **Cotejo conforme.** Se verificaron las trayectorias construidas con campos tridimensionales, las dos direcciones de integración y los movimientos convectivos no resueltos. La Fig. 8.29 está en el sistema móvil del ciclón. El ancho de flecha indica la altura de la parcela mediante una escala de presión, sin codificar concentración, rapidez ni incertidumbre. La Fig. 8.30 presenta trayectorias idealizadas de 24 horas. |
| Seinfeld y Pandis, pp. 1024–1026 / PDF 1052–1054 | **Hipótesis de columna y una imprecisión.** (25.39)–(25.42) evalúan viento y emisiones a lo largo de la trayectoria. La Fig. 25.7 muestra la llegada a Claremont a las 14:00 del 28 de agosto de 1987. Extender la cancelación de advección horizontal de (25.43) a toda la columna exige las condiciones correspondientes sobre el viento. En (25.44), al comparar magnitudes se requiere valor absoluto también en el término difusivo. (25.45) idealiza dispersión horizontal despreciable, con limitaciones cerca de fuentes intensas. (25.46) desprecia la cizalladura vertical. La geometría material puede aun cambiar por deformación horizontal o vertical. (25.47) es el modelo vertical unidimensional bajo los supuestos anteriores. El ejemplo de $H/v_d$, con 1000 m y 0,3 cm/s, da 3,858 días, coherente con los cuatro del libro. La remoción queda para el Bloque 7. (25.48) define la fracción molar gaseosa, distinta de la razón másica de la fracción de aerosol. |

El ejemplo de caja móvil de Vallero, p. 587, estima concentraciones usando emisiones, mezcla vertical y química además de la trayectoria. Interpretar su afirmación de que basta una trayectoria para un extremo fuera de ese modelo sería una generalización. En pp. 611–612 / PDF 636–637, el ejemplo de posibilidad de cuantificar el origen añade trazadores químicos y relaciones de emisión. Una curva cinemática sola carece de esos datos.

## 7. Figuras candidatas generadas

### Figura 2.13. Trayectoria, línea de corriente y línea de emisión

Corresponde a la candidata B. Se prescribe $\mathbf u_h=(U,a_y t)$, espacialmente uniforme, con $U=5\,\mathrm{m\,s^{-1}}$, $a_y=1/1800\,\mathrm{m\,s^{-2}}$, $t_*=3600\,\mathrm s$ y fuente fija en el origen. La trayectoria liberada en cero satisface $x=Ut$ y $y=a_y t^2/2$. En la línea de emisión, una parcela liberada en $s$ está en $x=U(t_*-s)$ y $y=a_y(t_*^2-s^2)/2$ cuando se observa en $t_*$. La línea de corriente que pasa por la fuente en ese mismo instante es $y=(a_y t_*/U)x$. Con $X=x/(Ut_*)$ y $Y=2y/(a_y t_*^2)$ se obtienen $Y_{\rm tray}=X^2$, $Y_{\rm emis}=2X-X^2$ y $Y_{\rm corr}=2X$, para $0\le X\le1$.

El script verifica las tres equivalencias en 361 puntos y confirma en aritmética exacta $x_{\max}=18$ km, $y_{\rm tray}=y_{\rm emis}=3{,}6$ km y $y_{\rm corr}=7{,}2$ km en ese extremo. $\mathbf u_h(t_*)=(5,2)\,\mathrm{m\,s^{-1}}$. La copia gráfica tiene ejes en kilómetros con aspecto 1:1 y patrones de línea distintos. Los círculos marcan tiempos de 15, 30 y 45 min de la trayectoria liberada en cero. Los rombos marcan edades en $t_*$ de parcelas diferentes. La coincidencia del extremo corresponde a la parcela más antigua, liberada en $s=0$. [PDF](../figuras/fig_02_curvas_flujo.pdf) · [Script](../scripts/generar_fig_curvas_flujo.py)

**Pie candidato.** Trayectoria, línea de corriente y línea de emisión en un viento horizontal idealizado $\mathbf u_h=(U,a_y t)$, con $U=5\,\mathrm{m\,s^{-1}}$ y $a_y=1/1800\,\mathrm{m\,s^{-2}}$. La fuente fija está en el origen y la línea de corriente corresponde a $t_*=60$ min. Los círculos indican el tiempo recorrido por una misma parcela y los rombos las edades de parcelas emitidas en instantes distintos, observadas juntas en $t_*$. La parcela liberada inicialmente es la más antigua y ocupa en $t_*$ el extremo común de la trayectoria y la línea de emisión. Ejemplo cinemático de elaboración propia.

### Figura 2.14. Transición balística–difusiva

Corresponde a la candidata A. Los dos paneles comparten el eje logarítmico $10^{-2}\le\xi=t/T_L\le10^2$. El panel (a) muestra la varianza normalizada $2(\xi-1+e^{-\xi})$ y los límites $\xi^2$ y $2\xi$, con ordenada logarítmica. El círculo señala el cruce de las tendencias asintóticas en $(2,4)$. Allí la varianza exacta vale $0{,}567667642$ veces la de ambas tendencias, y su pendiente logarítmica vale $1{,}523188312$. El cruce indica una propiedad de las aproximaciones. El panel (b) muestra $-\operatorname{expm1}(-\xi)=K_L(t)/K_\infty$ y $(\xi-1+e^{-\xi})/\xi=\sigma_X^2/(2tK_\infty)$. A tiempos cortos los cocientes se comportan como $\xi$ y $\xi/2$, respectivamente, y a tiempos largos tienden a uno. La evaluación usa expm1 y, por debajo de $10^{-3}$, la serie local hasta orden cinco para la varianza. [PDF](../figuras/fig_02_dispersion_taylor.pdf) · [Script](../scripts/generar_fig_dispersion_taylor.py)

Para $\xi=10$, el cociente de pendiente es $0{,}9999546001$ y el acumulado $0{,}9000045400$. La pendiente queda $0{,}004540$ % por debajo de $K_\infty$. Para la varianza, $(2K_\infty t-\sigma_X^2)/(2K_\infty t)$ da $9{,}999546$ %, y $(2K_\infty t-\sigma_X^2)/\sigma_X^2$ da $11{,}110551$ %. Carbon reprodujo los valores de la solución exponencial independientemente. La Fig. 5.3 de Hanna, Briggs y Hosker (1982, p. 37 / PDF 45) es antecedente del panel (a). El panel (b) añade la comparación de la pendiente con el promedio desde la liberación.

**Pie candidato.** Varianza del desplazamiento para una autocorrelación lagrangiana exponencial. (a) Solución exacta y aproximaciones balística y difusiva. El marcador en $\xi=2$ indica el cruce de las dos tendencias asintóticas. (b) La pendiente normalizada de la varianza alcanza el límite de difusividad antes que la medida acumulada. Elaboración propia. El panel (a) tiene como antecedente la Fig. 5.3 de Hanna, Briggs y Hosker (1982).

### Regeneración y revisión visual

Los PDF son vectoriales y tienen 450 puntos de ancho. La altura es de 241,2 puntos en 2.13 y 234 puntos en 2.14. Se mantuvieron DejaVu Serif, matemáticas STIX y la paleta azul, ocre y gris de las figuras consolidadas. Los patrones de línea y marcadores permiten distinguir las series en escala de grises. Se inspeccionaron las versiones en color y en grises sin solapamientos, con leyendas fuera de las curvas o en espacios libres. Ambas regeneraciones con los mismos scripts y entorno coincidieron byte a byte. Desde la raíz del repositorio, con Python, NumPy y Matplotlib:

~~~bash
python scripts/generar_fig_curvas_flujo.py
python scripts/generar_fig_dispersion_taylor.py
~~~

| Archivo | SHA-256 |
|---|---|
| figuras/fig_02_curvas_flujo.pdf | ad850e2ee923201f70fe35b69093737cb9be543690b98c49cedaddcc5116ac4a |
| scripts/generar_fig_curvas_flujo.py | a9d4bda29bd2ee808d1182bf7256b831e1393dd7fe9c91e4afd26b21d594df19 |
| figuras/fig_02_dispersion_taylor.pdf | 23e4e1520f450691733a2d9fb1e9f9779ea3a1fb487ccd5696153796cdd4ab1b |
| scripts/generar_fig_dispersion_taylor.py | c83b0962c6172bbf5b1330673cf18fdc8e2a39eed6ee8b05d480b57f40c1657e |

El investigador aprobó visualmente 2.13 y 2.14. Los PDF y sus generadores se incorporan al borrador con los SHA-256 registrados.

## 8. Fuentes rectoras y localizadores

Las páginas PDF se cuentan desde 1 en los ejemplares locales de ciencias_atmosfericas. La última columna registra el alcance de la lectura inicial de Codex. «Lectura» indica acceso al texto del pasaje local. «Visual» indica inspección adicional de la página o figura nombrada. El cotejo directo posterior del investigador y sus dictámenes sobre los nueve grupos prioritarios se registran en §6.

| Prioridad | Edición, pasaje y localizadores | Lectura y aspecto a cotejar |
|---|---|---|
| 1. Derivación y límites de Taylor | **Seinfeld y Pandis, 3.ª ed., 2016**, §§18.7.2–18.8, pp. 780–784 / PDF 808–812, (18.65)–(18.81), Fig. 18.3. | Lectura y cotejo visual. Revisar primero pp. 781–783, en particular el segundo paso de (18.71) y la transición a (18.72), (18.74), (18.79) y (18.81). |
| 2. Cierre y gaussianidad | **Seinfeld y Pandis**, §§18.4.1–18.5, pp. 767–772 / PDF 795–800, (18.9)–(18.15), (18.23)–(18.33), y §18.9.1, p. 784 / PDF 812, (18.82)–(18.83). §25.5.1, pp. 1026–1029 / PDF 1054–1057, (25.48)–(25.73). | Lectura directa, cotejo visual de pp. 767–768 y 784. Comparar signos y condiciones de la teoría $K$, el supuesto gaussiano y la elección de concentración o razón másica. Jacobson (2.ª ed., 2005), §3.3, p. 68 / PDF 84, (3.30)–(3.32), es el límite molecular ya aprobado. |
| 3. Diferencia de curvas y trayectorias calculadas | **Holton, 4.ª ed., 2004**, §3.3, pp. 68–71 / PDF 81–84, (3.18)–(3.24), Figs. 3.6–3.7. **Wallace y Hobbs, 2.ª ed., 2006**, §8.1.4, pp. 334–335 / PDF 351–352, Figs. 8.29–8.30. | Lectura y cotejo visual de las figuras. Comprobar la hipótesis de dirección fija, la convención de curvatura y el marco móvil de la Fig. 8.29. Holton §3.5, pp. 75–76 / PDF 88–89 y Wallace–Hobbs §§7.3.1–7.3.3, pp. 291–293 / PDF 308–310, son antecedentes de $w$ y $\omega$ ya verificados en el Bloque 3. |
| 4. Dispersión de pares, anchura y tiempos | **Seinfeld y Pandis**, §18.7.1, pp. 778–780 / PDF 806–808, Figs. 18.1–18.2, y §18.6.3, pp. 777–778 / PDF 805–806, (18.64), Tabla 18.1. **Hanna, Briggs y Hosker, 1982**, §§5-2 a 5-4, pp. 36–39 / PDF 44–47, (5.2)–(5.8), (5.17), Figs. 5.2–5.5, y §§6-1–6-2, pp. 41–42 / PDF 49–50, (6.1), Fig. 6.1. **Stull, 1988**, §1.4, pp. 5–7 / PDF 18–20, (1.4a–d), Fig. 1.4. | Lectura directa y cotejo visual de Figs. 18.1–18.2, 5.2–5.3, 5.5, 6.1 y Stull 1.4. Fig. 5.4 y Tabla 18.1 localizadas en el pasaje leído, sin usarlas como evidencia visual. Comparar promedio de una pluma, separación de pares y el uso de escalas eulerianas. |
| 5. Cizalladura y límites de columna o de escala | **Seinfeld y Pandis**, §§18.12.3 y 18.13.1, pp. 803–804 / PDF 831–832, (18.126)–(18.133); §25.4, pp. 1024–1026 / PDF 1052–1054, (25.39)–(25.47), Fig. 25.7. **Vallero, 4.ª ed., 2008**, cap. 22, §II.D, p. 587 / PDF 612, y cap. 22, §V, pp. 611–612 / PDF 636–637. **Jacobson**, §21.1.3, p. 682 / PDF 698. **Hanna et al.**, cap. 1, p. 6 / PDF 14. | Lectura de pasajes y cotejo visual de Seinfeld y Pandis p. 803 y Fig. 25.7. Revisar primero (25.46) y la hipótesis de columna para decidir el alcance de §4. Consultar en paralelo la descomposición de Carbon conservada en la [nota del Bloque 5](propuesta_bloque5_capa_limite.md). |

**Referencia complementaria aprobada y archivada.** Steven R. Hanna, Gary A. Briggs y Rayford P. Hosker, Jr., *Handbook on Atmospheric Diffusion*, Technical Information Center, U.S. Department of Energy, 1982, informe DOE/TIC-11223 (DE82002045), ISBN 0-87079-127-3, según portada y datos editoriales del ejemplar local. El archivo completo Hanna_Briggs_Hosker_Handbook_on_Atmospheric_Diffusion.pdf de la biblioteca tiene 110 páginas, 11 362 464 bytes y SHA-256 c44eb11b802a5c8f50482a5c0797081a2aee8fd35fb27bf62a9c1579ac050801. Sustenta la distinción entre dispersión de pares y de una partícula, las escalas de correlación y el antecedente del primer panel de 2.14. La referencia se incorporó a referencias.bib con clave hanna1982dispersion. Taylor, Richardson y Batchelor se reconocen por las fuentes locales, sin atribuir lectura directa de sus trabajos primarios.

El artículo *Diffusion by continuous movements* de Taylor (1921) se identifica en la bibliografía del capítulo 18 de Seinfeld y Pandis, p. 825 / PDF 853, y se atribuye allí el resultado de un trazador. Se identificó por esa referencia secundaria. El conjunto de fuentes locales resulta suficiente y esta propuesta no solicita incorporar un artículo primario nuevo. Las formulaciones analíticas del ejemplo de cizalladura se presentan como reconstrucciones propias, que pueden validarse sin atribuir sus coeficientes a una fuente no cotejada.

## 9. Selección editorial aprobada y delimitación

1. **Cinemática y cierre.** Incluir el mapa de flujo, el jacobiano y la distinción de curvas, seguidos de la ecuación de advección-difusión en razón másica de Favre con densidad variable. Conservar el Péclet condicionado a escala y mecanismo, una precisión breve sobre la parte antisimétrica y el núcleo directo conservativo. Reservar las demostraciones matriciales, las curvaturas tridimensionales, Fokker–Planck y la normalización retrospectiva.
2. **Estadística de Taylor.** Incluir la derivación desde la covarianza general, la solución exponencial, sus límites y el confinamiento, el contraejemplo telegráfico y la distinción entre dispersión absoluta y relativa. Conservar en esta nota las demostraciones secundarias, la representación espectral y la mezcla con marginales gaussianas.
3. **Cizalladura y trayectorias.** Presentar la covarianza vertical integrada, desarrollar el ejemplo de cizalladura libre y utilizar el coeficiente confinado como contraste breve. Mantener la integración directa e inversa y los límites de inferencia a partir de una trayectoria o un conjunto. Reservar la expansión modal, el problema auxiliar confinado y la cota de Grönwall al registro.

La exposición es continua y el desarrollo de Taylor constituye el centro matemático. El cotejo de la bibliografía y la selección editorial quedan cerrados para este alcance. El manuscrito se entrega como borrador para revisión.

**Bloque 7.** Reservar penachos regionales, corredores, solapamiento vertical entre aerosol y viento, intercambio regional entre capa límite y atmósfera libre, inyección en altura y remoción seca o húmeda. La formulación de este bloque permite plantear qué información se necesita sobre perfiles y exposición, sin determinar aún sus efectos en episodios paraguayos.

**Metodología.** Reservar la selección de campos y niveles de inicio, las coordenadas específicas, los pasos e interpolación numérica, la configuración WRF–CHIMERE, el protocolo de conjuntos y la evaluación de variables exógenas. La interpretación física de una trayectoria o de una escala de mezcla permite formular hipótesis. Su valor predictivo incremental y la atribución cuantitativa de fuentes requieren evaluación propia.

## 10. Borrador integrado y verificación

El investigador aprobó las Figuras 2.13 y 2.14 sin cambios gráficos y autorizó la redacción. El manuscrito incorpora las cinco unidades en prosa continua. Las ecuaciones (2.97)–(2.100) llevan del mapa y el jacobiano a las curvas y los balances de advección-difusión. Las ecuaciones (2.101)–(2.105) reúnen la integral doble de covarianza, su reducción estacionaria, ambas tasas de varianza, el caso exponencial y la separación de pares. Las ecuaciones (2.106)–(2.107) recuperan la covarianza vertical integrada y desarrollan los segundos momentos por cizalladura libre. La interpretación de trayectorias cierra el bloque y delimita qué información hace falta para interpretar el transporte regional.

El ejemplo de Taylor explicita el denominador al comparar la varianza con la tendencia difusiva en $\xi=10$. Se conserva el caso telegráfico con las masas en los extremos y el contraste con un proceso conjuntamente gaussiano. La parte antisimétrica se presenta mediante su deriva ponderada por densidad y su contribución interior nula a la disipación. El cálculo matricial, el núcleo inverso condicionado, los momentos superiores, la expansión modal, el problema auxiliar de cizalladura y la cota de Grönwall permanecen en la nota. La única incorporación bibliográfica es Hanna, Briggs y Hosker (1982), DOE/TIC-11223. Los pasajes de la bibliografía consolidada y sus dictámenes conservan la trazabilidad de §6 y §8.

**Compilación y revisión visual.** XeLaTeX y Biber mediante latexmk completaron el PDF de 88 páginas. El bloque ocupa pp. impresas 73–81 / PDF 74–82, con las Figuras 2.13 en p. 74 / PDF 75 y 2.14 en p. 78 / PDF 79. Ambas quedaron junto a su interpretación y en la página que sigue a las ecuaciones respectivas. Se inició el bloque en una página nueva para preservar la composición aprobada del Bloque 5. Se inspeccionaron las nueve páginas al tamaño de inclusión y la entrada [16], en p. 87 / PDF 88. La numeración continúa desde (2.96) y las citas y referencias cruzadas se resuelven. El capítulo previo y las entradas bibliográficas anteriores coinciden byte a byte con la base. Se verificaron el texto maquetado de PDF 3–73, las rasterizaciones de las páginas con las figuras consolidadas y los SHA-256 de los PDF y generadores de §7. En los registros finales de LaTeX y Biber no hay desbordamientos ni referencias indefinidas. Persisten únicamente los avisos técnicos de entorno previamente documentados en ESTADO_TESIS.md. El borrador queda pendiente de revisión.

## 11. Aprobación definitiva y precisiones de cierre

El investigador revisó las nueve páginas del manuscrito y aprobó los desarrollos matemáticos, el contenido, las Figuras 2.13 y 2.14 y la composición. En las pp. impresas 75, 77 y 78 se precisaron, respectivamente, los siguientes puntos.

- Para una escala común, $\mathrm{Pe}=(\ell^2/K)/(\ell/U)=U\ell/K$ divide el tiempo característico difusivo por el advectivo.
- En el confinamiento sinusoidal, la integral impropia de la autocorrelación cosenoidal es no convergente. La integral con límite superior $T$ es $\sin(\nu T)/\nu$ y oscila sin límite cuando $T\to\infty$. Para una cola algebraica positiva de exponente $0<\alpha<1$, la integral truncada crece hacia infinito.
- Bajo las hipótesis estadísticas de (2.102), la autocovarianza determina los segundos momentos de los desplazamientos centrados. El caso telegráfico y el conjuntamente gaussiano muestran que su distribución de probabilidad requiere información adicional.

La p. 81 impresa tiene espacio disponible para la continuación. Se evaluará allí la composición del comienzo del Bloque 7 cuando se redacte, sin introducir un salto de página por defecto.

**Verificación de cierre.** La recompilación con XeLaTeX y Biber mantiene el bloque en pp. impresas 73–81 / PDF 74–82 y conserva la paginación de las ecuaciones y figuras aprobadas. Se revisaron visualmente las tres páginas editadas y se comprobaron la entrada [16], las citas, las referencias cruzadas y la integridad de los Bloques 1–5. Coinciden los cuatro SHA-256 de §7. Los avisos técnicos de entorno siguen siendo los ya documentados.
