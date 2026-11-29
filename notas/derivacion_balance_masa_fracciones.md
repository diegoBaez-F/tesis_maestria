# Derivación del balance de conservación de masa para una fracción granulométrica acotada

## Propósito documental

Esta nota conserva en la documentación científica del proyecto la derivación microfísica multivariante que respalda la extensión macroscópica de la ecuación `(2.3)` de `capitulos/02_marco_teorico.tex` a una fracción granulométrica del material particulado atmosférico (como el $\text{PM}_{2{,}5}$ ideal o seleccionado operacionalmente). De acuerdo con las decisiones registradas en `ESTADO_TESIS.md`, el cuerpo principal de la Sección 2.2 incorpora únicamente la definición integral mediante función de selección, la descomposición lagrangiana elemental por regla del producto, el balance macroscópico en términos de $G_f$ y $J_f$, la propiedad de complementariedad $J_f + J_{f^{\complement}} = 0$ y la recuperación del balance de masa particulada total, reservando el desarrollo íntegro-diferencial completo para esta nota y, eventualmente, para los fundamentos de la modelización físico-química.

---

## 1. Espacio de estados microfísicos y selección granulométrica

**Fundamento bibliográfico y extensión propia.** Seinfeld y Pandis (2016, Cap. 13, pp. 538 y 559) formulan la dinámica escalar en volumen para partículas cuyo crecimiento y coagulación pueden describirse mediante esa coordenada. Su generalización a mezclas con densidades, formas y estados de fase diversos es un desarrollo propio del proyecto. Se mantiene la delimitación de material particulado de la Sección 2.1: se incluye el agua asociada a partículas higroscópicas y se excluyen los hidrometeoros (gotas de nube, niebla y precipitación, y cristales de hielo).

Una representación suficiente del estado interno es $\boldsymbol{\xi}=(\mathbf m,V_{\text{p}},\mathbf a,\theta)$, donde $\mathbf m=(m_1,\ldots,m_S)$ contiene las masas de las especies condensadas, incluida el agua; $V_{\text{p}}>0$ es el volumen del material junto con las cavidades internas cerradas que el gas no penetra, conforme al Bloque 3; $\mathbf a$ recoge las variables estructurales y de orientación necesarias para el cierre hidrodinámico; y $\theta$ identifica el estado o rama de fase (por ejemplo, sólido, solución o coexistencia). Los intersticios abiertos de un agregado no forman parte de $V_{\text{p}}$. Las coordenadas admisibles satisfacen las relaciones constitutivas de cada fase: no se presupone que todas puedan elegirse arbitrariamente e independientemente.

La masa, la densidad y el diámetro equivalente en volumen son

$$m(\boldsymbol\xi)=\sum_{s=1}^{S}m_s>0,\qquad \varrho_{\text{p}}=\frac{m}{V_{\text{p}}},\qquad D_{\text{ve}}=\left(\frac{6V_{\text{p}}}{\pi}\right)^{1/3}.$$

La densidad es una magnitud derivada; introducirla simultáneamente como coordenada independiente sin imponer $\varrho_{\text{p}}V_{\text{p}}=m$ duplicaría grados de libertad. El factor dinámico de forma se obtiene mediante un cierre $\chi=\chi(\boldsymbol\xi;T,p)>0$, que puede depender de estructura, orientación y régimen de deslizamiento. No se impone $\chi\ge1$ como cota universal, en coherencia con el Bloque 3 aprobado. Incluir $\theta$ permite distinguir ramas con historia de humedad distinta; no se deduce una rama única de la humedad relativa instantánea. Las leyes de evolución y transición de fase requieren cierres físicos, no suministrados por el balance.

Para fases discretas se entiende $\mathcal S$ como la unión de sus dominios continuos admisibles; $\int_{\mathcal S}\mathrm d\boldsymbol\xi$ abrevia la suma sobre fases y la integración en coordenadas independientes dentro de cada dominio. Se elige un espacio admisible fijo, independiente de los campos ambientales; los cambios térmicos, barométricos o de equilibrio se representan mediante evolución del estado, transiciones o desplazamiento de su soporte como medida. Si se eliminan coordenadas usando una variedad de equilibrio que depende de $T,p$, es necesario transformar también la medida y los términos de transporte; no se aplica sin más la divergencia escrita abajo. Los estados concentrados en caras de composición o en tamaños discretos se tratan como medidas en la formulación débil, sin suponer una densidad ordinaria en un espacio redundante.

**Diámetro aerodinámico general.** En el régimen de arrastre lineal adoptado en el Bloque 3, sea

$$A(D;T,p)=D^2C_{\text{c}}\bigl(D;\lambda(T,p)\bigr).$$

La igualdad de velocidades terminales con empuje, conforme a la ecuación `(2.18)` del capítulo, define implícitamente $D_{\text{ca}}=\mathcal D(\boldsymbol\xi;T,p)$ mediante

$$\mathcal F(D_{\text{ca}},\boldsymbol\xi,T,p)=(\varrho_0-\varrho_{\text{a}})A(D_{\text{ca}};T,p)-\frac{\varrho_{\text{p}}-\varrho_{\text{a}}}{\chi}\,A(D_{\text{ve}};T,p)=0,$$

con $\varrho_0=10^3\text{ kg}\,\text{m}^{-3}$ y $\varrho_{\text{p}},\varrho_0>\varrho_{\text{a}}(T,p)$. Se presuponen condiciones de bajo Reynolds para la partícula y su esfera de referencia y la misma convención operativa de $\chi$ y $C_{\text{c}}$ que en el Bloque 3. La viscosidad y $g$ se cancelan al comparar las velocidades; permanecen la dependencia por deslizamiento, la del empuje y la del cierre de forma.

Despreciando el empuje para $\varrho_{\text{p}},\varrho_0\gg\varrho_{\text{a}}$, se conserva la relación anterior de la nota:

$$D_{\text{ca}}^2C_{\text{c}}(D_{\text{ca}};\lambda)=\frac{\varrho_{\text{p}}}{\chi\varrho_0}\,D_{\text{ve}}^2C_{\text{c}}(D_{\text{ve}};\lambda).$$

En esta aproximación, a estado interno y $\chi$ fijos, la dependencia explícita del gas entra por $\lambda$; en el caso general no puede afirmarse que esta sea la única dependencia termodinámica.

**Derivada total: desarrollo propio.** En cada rama suave, para una trayectoria de velocidad $\mathbf v_{\text{p}}$, se define $\mathrm D_{\text{p}}/\mathrm Dt=\partial_t+\mathbf v_{\text{p}}\cdot\nabla_{\mathbf x}$ sobre los campos del gas. Entonces

$$\dot D_{\text{ca}}=\nabla_{\boldsymbol\xi}\mathcal D\cdot\dot{\boldsymbol\xi}+\mathcal D_T\frac{\mathrm D_{\text{p}}T}{\mathrm Dt}+\mathcal D_p\frac{\mathrm D_{\text{p}}p}{\mathrm Dt}
=-\frac{\nabla_{\boldsymbol\xi}\mathcal F\cdot\dot{\boldsymbol\xi}+\mathcal F_T\,\mathrm D_{\text{p}}T/\mathrm Dt+\mathcal F_p\,\mathrm D_{\text{p}}p/\mathrm Dt}{\mathcal F_D}.$$

Las derivadas parciales se evalúan manteniendo fijas las otras coordenadas independientes. Para el factor de Cunningham adoptado, $\partial_D A=2D C_{\text{c}}+D^2\partial_D C_{\text{c}}>0$ para $D>0$; por tanto $\mathcal F_D=(\varrho_0-\varrho_{\text{a}})\partial_D A>0$. En efecto, con $z=1{,}1D/(2\lambda)$, $\partial_D A=2D+2\lambda[1{,}257+0{,}4e^{-z}(1-z)]>0$, pues $e^{-z}(1-z)\ge-e^{-2}$ para $z\ge0$. El teorema de la función implícita justifica la derivada local. No se deriva respecto de una etiqueta de fase discreta: sus cambios se tratan en el apartado 3.3.

En la aproximación sin empuje puede utilizarse la parametrización efectiva $\widetilde{\mathcal D}(m,\varrho_{\text{p}},\chi,\lambda)$, obtenida sustituyendo $D_{\text{ve}}=(6m/(\pi\varrho_{\text{p}}))^{1/3}$:

$$\dot D_{\text{ca}}=\widetilde{\mathcal D}_m\dot m+\widetilde{\mathcal D}_{\varrho_{\text{p}}}\dot\varrho_{\text{p}}+\widetilde{\mathcal D}_\chi\dot\chi+\widetilde{\mathcal D}_\lambda\dot\lambda,\qquad \dot\lambda=\lambda_T\frac{\mathrm D_{\text{p}}T}{\mathrm Dt}+\lambda_p\frac{\mathrm D_{\text{p}}p}{\mathrm Dt}.$$

Aquí $\dot\chi$ y $\dot\varrho_{\text{p}}$ ya contienen sus dependencias físicas; no deben añadirse por segunda vez sus contribuciones térmicas o barométricas. La variación de densidad obedece $\dot\varrho_{\text{p}}/\varrho_{\text{p}}=\dot m/m-\dot V_{\text{p}}/V_{\text{p}}$.

**Límites asintóticos y caso de referencia.** Sin empuje, los límites aprobados son

$$D_{\text{ca}}\approx D_{\text{ve}}\sqrt{\frac{\varrho_{\text{p}}}{\chi\varrho_0}}\quad(\mathrm{Kn}_{\text{ve}},\mathrm{Kn}_{\text{ca}}\ll1),\qquad D_{\text{ca}}\approx D_{\text{ve}}\frac{\varrho_{\text{p}}}{\chi\varrho_0}\quad(\mathrm{Kn}_{\text{ve}},\mathrm{Kn}_{\text{ca}}\gg1).$$

En el segundo límite se cancela el factor $3{,}314\lambda$. Con $D_{\text{ve}}$, $\varrho_{\text{p}}$ y $\chi$ fijos, ninguno de los dos límites depende explícitamente de $\lambda$; la dependencia explícita aparece en transición o cuando los dos diámetros no están en el mismo límite. Persisten posibles dependencias indirectas por evolución del estado interno o de $\chi$, y por $\varrho_{\text{a}}$ si se retiene el empuje. Se retira el ejemplo numérico de sensibilidad ante una variación de presión del $20\,\%$, al no acompañarse de una especificación y un cálculo reproducibles suficientes; las conclusiones analíticas anteriores no dependen de ese ejemplo.

Como caso particular de clasificación, puede elegirse $D_{\text{ca}}^{\text{ref}}=\mathcal D(\boldsymbol\xi;T_{\text{ref}},p_{\text{ref}})$. Sus derivadas explícitas respecto de los campos ambientales se anulan; la partícula puede seguir intercambiando masa y cambiando de volumen, fase o morfología en el ambiente real. Fijar las condiciones de clasificación no equivale a fijar su estado físico.

En el régimen continuo ($\mathrm{Kn} \ll 1$, $C_{\text{c}} \approx 1$), $D_{\text{ca}} \approx D_{\text{ve}}\sqrt{\varrho_{\text{p}}/(\chi\,\varrho_0)}$ y la masa individual satisface

$$m \approx \frac{\pi}{6}\,\varrho_0\,D_{\text{ca}}^3\,\frac{\chi^{3/2}}{(\varrho_{\text{p}}/\varrho_0)^{1/2}},$$

lo que demuestra que $D_{\text{ca}}$ no determina unívocamente la masa $m$ en una mezcla externa con densidades o morfologías diversas. Sin embargo, si $\psi(\boldsymbol{\xi}, \mathbf{x}, t)\,\mathrm{d}\boldsymbol{\xi}$ denota la concentración numérica de partículas en $\mathrm{d}\boldsymbol{\xi}$, la distribución diferencial de masa respecto de $D_{\text{ca}}$ queda rigurosamente definida mediante la proyección marginal

$$n_M(D_{\text{ca}}, \mathbf{x}, t) = \int_{\mathcal{S}} m(\boldsymbol{\xi})\,\delta\bigl(D_{\text{ca}} - \mathcal{D}(\boldsymbol{\xi};T,p)\bigr)\,\psi(\boldsymbol{\xi}, \mathbf{x}, t)\,\mathrm{d}\boldsymbol{\xi}.$$

Sea $w_f(D_{\text{ca}}) \in [0, 1]$ una función adimensional de selección granulométrica asociada a la fracción $f$:

1. **Definición granulométrica ideal ($\rho_{\text{PM}_{2{,}5}}^{\text{id}}$):** función escalón $w_{\text{id}}(D_{\text{ca}}) = H(D_{\text{c}} - D_{\text{ca}})$ con $D_{\text{c}} = 2{,}5\,\mu\text{m}$ ($w_{\text{id}} = 1$ para $0 < D_{\text{ca}} \le D_{\text{c}}$ y $w_{\text{id}} = 0$ para $D_{\text{ca}} > D_{\text{c}}$), cuya derivada en sentido distribucional es $w_{\text{id}}'(D_{\text{ca}}) = -\delta(D_{\text{ca}} - D_{\text{c}})$.
2. **Concentración granulométricamente seleccionada ($\rho_{\text{PM}_{2{,}5}}^{\text{sel}}$):** función continua de eficiencia de penetración del cabezal selector $w_{\text{sel}}(D_{\text{ca}}) = \eta(D_{\text{ca}}) \in [0, 1]$ (con $\eta(D_{50}) = 0{,}5$ en el diámetro de corte efectivo al $50\,\%$ y $\eta'(D_{\text{ca}}) \le 0$ en la banda de transición). La función instrumental fija $\eta(D_{\text{ca}})$ corresponde a condiciones de operación especificadas del selector, entre ellas el caudal y el estado del gas pertinentes a su caracterización; no se presupone invariable ante cambios de operación. Si estas condiciones varían, su dependencia explícita espacial o temporal debe añadirse al peso $W_f$ y a sus derivadas e incrementos. Se adopta el superíndice «$\text{sel}$» para distinguir estrictamente la selección aerodinámica a la entrada respecto del proceso completo de medición (que involucra además filtración o transducción física, eventuales alteraciones térmicas o evaporativas en el conducto y sobre el soporte, y acondicionamiento gravimétrico o calibración instrumental).

La concentración másica local y la masa contenida en el dominio de control $\Omega(t)$ son entonces

$$\rho_f(\mathbf{x}, t) = \int_0^\infty w_f(D_{\text{ca}})\,n_M(D_{\text{ca}}, \mathbf{x}, t)\,\mathrm{d}D_{\text{ca}} = \int_{\mathcal{S}} w_f\bigl(\mathcal{D}(\boldsymbol{\xi};T,p)\bigr)\,m(\boldsymbol{\xi})\,\psi(\boldsymbol{\xi}, \mathbf{x}, t)\,\mathrm{d}\boldsymbol{\xi}, \qquad Q_f(t) = \int_{\Omega(t)} \rho_f(\mathbf{x}, t)\,\mathrm{d}V.$$

---

## 2. Conexión con la ecuación dinámica general y transporte espacial

### 2.1. Formulación bibliográfica y generalización propia

La ecuación `(13.86)` de Seinfeld y Pandis (2016, p. 559) reúne coagulación, deriva continua por condensación/evaporación, nucleación y fuentes/sumideros en la coordenada escalar de volumen $v$. No contiene directamente nuestra clasificación aerodinámica ni la separación $G_f/J_f$. La extensión siguiente es propia, bajo las hipótesis de partículas descritas por su estado actual, coagulación binaria y cierres de transporte y transformación especificados. No constituye un cierre predictivo de esos procesos. Se adopta una dinámica interna por deriva y saltos; una difusión adicional en el espacio interno exigiría incorporar su operador y su momento, no incluidos aquí.

Sea $\mathbf j_{\mathbf x}(\boldsymbol\xi,\mathbf x,t)$ el flujo numérico espacial por unidad de estado y $\mathbf b=\dot{\boldsymbol\xi}$ la deriva continua interna. La ecuación generalizada, interpretada débilmente y sumada sobre ramas de fase, es

$$\partial_t\psi+\nabla_{\mathbf x}\cdot\mathbf j_{\mathbf x}+\nabla_{\boldsymbol\xi}\cdot(\mathbf b\psi)=J_{\text{nuc}}\delta(\boldsymbol\xi-\boldsymbol\xi_0)+\mathcal C[\psi]+\mathcal L_{\text{salto}}[\psi]+\dot\psi_{\text{em}}-\dot\psi_{\text{rem}}.$$

$J_{\text{nuc}}$ es una tasa numérica por volumen de aire y tiempo; $m_0=m(\boldsymbol\xi_0)$ es la masa de cada núcleo introducido en el modelo. La difusión espacial no se identifica con una velocidad material: puede escribirse $\mathbf j_{\mathbf x}=\mathbf v_{\text{p}}\psi+\mathbf j_{\text{dif}}$, donde $\mathbf v_{\text{p}}$ comprende el transporte advectivo y la deriva gravitatoria adoptados, y $\mathbf j_{\text{dif}}$ es un flujo dispersivo explícito. La elección de este flujo requiere un cierre, que no se presupone universal ni se atribuye a la ecuación escalar del libro. $\mathcal L_{\text{salto}}$ representa transiciones internas discontinuas, separadas de la coagulación.

Como comprobación de correspondencia, al suprimir el transporte espacial y los saltos, adoptar una fase de densidad constante y volumen aditivo en las colisiones y tomar $\boldsymbol\xi=v$, se recuperan la deriva $-\partial_v[I(v)n(v,t)]$, el operador escalar de coagulación y las fuentes de `(13.86)`. Esta recuperación se refiere a su estructura y a las mismas convenciones de núcleo y fuentes; nuestras condiciones de evaporación completa amplían el tratamiento de frontera para el momento de masa.

### 2.2. Hipótesis del balance principal y momento ponderado

El balance principal no resuelve un reservorio dinámico de hidrometeoros: se excluyen ciclos internos de activación y devolución de partículas mediante gotas de nube o niebla. La deposición húmeda puede mantenerse como sumidero terminal efectivo, sin almacenamiento ni retorno resueltos; si la hipótesis física es ausencia de toda interacción con hidrometeoros, también debe imponerse $D_{f,\text{h}}=0$. La extensión con almacenamiento y retorno se desarrolla en el apartado 5.2.

Para $W_f(\boldsymbol\xi,\mathbf x,t)=w_f(\mathcal D(\boldsymbol\xi;T(\mathbf x,t),p(\mathbf x,t)))$ y $a_f=mW_f$, el momento local, una vez tratados los contornos internos según 3.1, satisface

$$\partial_t\rho_f+\nabla_{\mathbf x}\cdot\mathbf j_{M,f}=\int_{\mathcal S}\!\left[\psi\,\partial_t a_f+\mathbf j_{\mathbf x}\cdot\nabla_{\mathbf x}a_f+\psi\mathbf b\cdot\nabla_{\boldsymbol\xi}a_f\right]\mathrm d\boldsymbol\xi+\langle a_f,\text{fuentes y operadores de eventos}\rangle,\qquad \mathbf j_{M,f}=\int_{\mathcal S}a_f\mathbf j_{\mathbf x}\,\mathrm d\boldsymbol\xi.$$

Las derivadas temporales y espaciales se toman a estado interno fijo. Estos términos son necesarios porque las condiciones ambientales pueden cambiar la ponderación aun sin cambiar el estado interno. En particular, no se impone en general $\partial_tW_f+\mathbf v_{\text{p}}\cdot\nabla_{\mathbf x}W_f=0$.

Si $\mathbf u_{\partial\Omega}$ es la velocidad de la frontera espacial, el teorema de transporte de Reynolds da su contribución neta

$$-\int_{\partial\Omega(t)}\bigl(\mathbf j_{M,f}-\rho_f\mathbf u_{\partial\Omega}\bigr)\cdot\mathbf n\,\mathrm dA.$$

Se distribuye entre transporte de entrada/salida y las transferencias superficiales de emisión/deposición, sin contabilizar dos veces un mismo flujo. Si una deposición se implementa como sumidero volumétrico equivalente, se excluye de la parte superficial del flujo; la sedimentación que abandona el dominio por la base tampoco se suma de nuevo como exportación genérica.

---

## 3. Separación entre intercambio interfásico y redistribución granulométrica

### 3.1. Integración por partes y condiciones de frontera

En cada dominio continuo de estado, la identidad exacta es

$$-\int_{\mathcal S}a_f\nabla_{\boldsymbol\xi}\cdot(\mathbf b\psi)\,\mathrm d\boldsymbol\xi=\int_{\mathcal S}\nabla_{\boldsymbol\xi}a_f\cdot\mathbf b\psi\,\mathrm d\boldsymbol\xi-\int_{\partial\mathcal S}a_f\psi\,\mathbf b\cdot\mathbf n_\xi\,\mathrm d\Sigma.$$

La desaparición del último término exige condiciones explícitas, no solo que $\psi$ tienda a cero:

- **Integrabilidad:** momentos de masa y términos de tasa finitos; para coagulación, integrabilidad del núcleo ponderado que permita intercambiar integrales y simetrizar. Se supone ausencia de fuga de masa hacia agregados de tamaño infinito en tiempo finito; si un modelo de núcleo admitiera esa fuga, haría falta un reservorio adicional.
- **Fronteras no acotadas:** el flujo másico ponderado integrado sobre superficies que se alejan al infinito debe tender a cero, también en coordenadas estructurales. La finitud de $\int m\psi$ no garantiza por sí sola esta condición sobre $m\psi\mathbf b$.
- **Evaporación completa:** en el origen de masa total se conserva el argumento anterior. Si $\Phi_N(0^+,t)=\lim_{m\to0^+}I_m n(m,t)$ es finito, incluso negativo, entonces $\lim_{m\to0^+}mI_m n=0$. Puede desaparecer número sin flujo másico residual: la masa ya se transfirió al gas. Un corte numérico a masa positiva requiere contabilizar la masa que aún lleva la partícula eliminada.
- **Caras de composición y estructura:** una cara $m_s=0$ puede tener $m>0$, por lo que no elimina automáticamente el flujo ponderado. Se requieren condiciones de invariancia del dominio/no salida, o transferencia conservativa explícita a otra cara o rama. Las restricciones constitutivas se manejan en coordenadas admisibles, no como fronteras absorbentes ficticias.
- **Interfaces de fase o de parametrización:** las contribuciones emparejadas se cancelan únicamente si el flujo y la magnitud física transportada tienen trazas compatibles. Un cambio finito de $a_f$ se representa como evento de salto, no se descarta por simple continuidad del flujo numérico. No se exige flujo nulo a través del umbral granulométrico: ese flujo es precisamente parte de $J_f$.

El corte ideal se interpreta débilmente o como límite de selecciones suaves. La expresión del flujo en el corte requiere trazas apropiadas; si existe masa atómica exactamente en él, debe conservarse la formulación por medidas y la convención de inclusión adoptada, sin sustituir automáticamente una densidad puntual.

### 3.2. Evolución continua, $G_f$ y $J_f^{\text{mig}}$

Para una trayectoria suave se mantiene exactamente la regla del producto:

$$\frac{\mathrm d}{\mathrm dt}(W_fm)=W_f\dot m+m\dot W_f=W_f\dot m+m\,w_f'(D_{\text{ca}})\dot D_{\text{ca}},$$

con la derivada total de $D_{\text{ca}}$ del apartado 1. La masa ganada o perdida y el cambio de pertenencia granulométrica son efectos distintos, aunque los produzca un mismo proceso físico.

La contribución continua más la nucleación al intercambio gas–partícula es

$$G_f^{\text{cont+nuc}}=\int_{\Omega(t)}\!\left[m_0J_{\text{nuc}}w_f(D_{\text{ca},0})+\int_{\mathcal S}W_f\dot m\,\psi\,\mathrm d\boldsymbol\xi\right]\mathrm dV.$$

Se incluyen condensación, evaporación, intercambio de agua y masa aportada o retirada por reacciones con el gas. Las transformaciones internas cerradas conservan $m=\sum_s m_s$ y no aportan directamente a $G_f$, aunque cambien densidad, fase o forma. Esta afirmación se refiere a masa particulada total, no a la masa de cada especie química por separado.

Con transporte puramente advectivo de estados, la expresión proyectada anterior se conserva:

$$J_f^{\text{mig,adv}}=\int_{\Omega(t)}\int_0^\infty w_f'(D_{\text{ca}})\,\bar I_{\text{ca}}\,n_M(D_{\text{ca}},\mathbf x,t)\,\mathrm dD_{\text{ca}}\,\mathrm dV,\qquad \bar I_{\text{ca}}=\frac{\langle m\dot D_{\text{ca}}\mid D_{\text{ca}}\rangle}{\langle m\mid D_{\text{ca}}\rangle}.$$

El promedio condicional se entiende sobre la población numérica a diámetro dado y solo donde haya masa; en el resto se usa directamente el flujo proyectado. $\dot D_{\text{ca}}$ incluye tanto la evolución interna como los cambios de $T,p$ a lo largo del transporte advectivo. Para el corte ideal, cuando existan las trazas necesarias,

$$J_{\text{id}}^{\text{mig,adv}}=-\int_{\Omega(t)}\bar I_{\text{ca}}(D_{\text c},\mathbf x,t)n_M(D_{\text c},\mathbf x,t)\,\mathrm dV.$$

Si el transporte incluye el flujo dispersivo $\mathbf j_{\text{dif}}$, el momento exacto de 2.2 añade

$$J_f^{\text{mig}}=J_f^{\text{mig,adv}}+\int_{\Omega(t)}\int_{\mathcal S}m\,\mathbf j_{\text{dif}}\cdot\nabla_{\mathbf x}W_f\,\mathrm d\boldsymbol\xi\,\mathrm dV.$$

Este último término representa redistribución de la ponderación espacial al dispersar partículas entre ambientes con distinta clasificación aerodinámica; no es intercambio con el gas. Se anula si $T,p$ son espacialmente uniformes o si se clasifica en condiciones de referencia fijas. La expresión evita tratar la difusión promediada como una velocidad material ordinaria. Tanto esta contribución como la deriva ambiental se cancelan entre selecciones complementarias.

Para el corte ideal, el vapor captado antes de cruzarlo queda en $G_f$; la masa acumulada se transfiere de fracción al cruzarlo mediante $J_f^{\text{mig}}$. Para una selección suave, ambos términos describen el mismo principio con ponderación continua. Una reestructuración cerrada a masa constante puede producir $J_f^{\text{mig}}\ne0$ sin contribución propia a $G_f$; que una partícula tenga $\dot m=0$ no implica que se anule el $G_f$ de toda la población.

### 3.3. Procesos discontinuos y delicuescencia idealizada

**Desarrollo propio basado en conservación.** Para un evento instantáneo se denotan con $-$ y $+$ los estados inmediatamente anterior y posterior. El incremento total exacto es

$$\Delta a_f=w_f^+m^+-w_f^-m^-=w_f^-\Delta m+m^-\Delta w_f+\Delta m\,\Delta w_f=\bar w_f\Delta m+\bar m\Delta w_f,$$

con $\bar w_f=(w_f^++w_f^-)/2$ y $\bar m=(m^++m^-)/2$. El término cruzado no puede omitirse cuando cambian masa y selección. No se multiplican formalmente derivadas de Dirac por valores discontinuos no definidos.

Si el evento dispone de una trayectoria física rápida pero resuelta, parametrizada por $s\in[0,1]$, el reparto es

$$\Delta G_f=\int_0^1w_f(D_{\text{ca}}(s))\frac{\mathrm dm(s)}{\mathrm ds}\,\mathrm ds,\qquad \Delta J_f^{\text{salto}}=\int_0^1m(s)\frac{\mathrm dw_f(D_{\text{ca}}(s))}{\mathrm ds}\,\mathrm ds,\qquad \Delta a_f=\Delta G_f+\Delta J_f^{\text{salto}}.$$

Las integrales se interpretan por tramos y, para el corte ideal, incluyen los cruces de selección. Si solo se conocen los extremos y cambian simultáneamente $m$ y $w_f$, el total $\Delta a_f$ está determinado, pero ese reparto no es único sin trayectoria o convención. Puede adoptarse explícitamente la convención simétrica $\Delta G_f=\bar w_f\Delta m$, $\Delta J_f^{\text{salto}}=\bar m\Delta w_f$ como representación del evento no resuelto; no se afirma que reproduzca la distribución física del intercambio durante una transición desconocida. Ambas opciones conservan $\Delta G_f+\Delta G_{f^\complement}=\Delta m$ y $\Delta J_f^{\text{salto}}+\Delta J_{f^\complement}^{\text{salto}}=0$.

La delicuescencia e histéresis se sustentan en Seinfeld y Pandis (2016, pp. 409–410); la formalización de sus saltos aquí es propia. La transición real tiene una duración finita. Su idealización instantánea puede incorporar agua del gas, cambiar $V_{\text{p}}$, $\varrho_{\text{p}}$, $\chi$ y la selección sin cambiar el número de partículas. Si no cambia $w_f$, $\Delta a_f=w_f\Delta m$; si la transición es cerrada y conserva masa, $\Delta a_f=m\Delta w_f$. Si una partícula cruza un corte inferior con $w_f^-=1$, $w_f^+=0$ mientras capta agua, $\Delta a_f=-m^-$: puede disminuir su contribución a la fracción aunque aumente su masa total. No se presupone que toda captación de agua provoque ese cruce ni que todos los componentes delicuescan.

Para incorporar eventos al balance poblacional se define una medida de tasa $\mathrm d\mathcal R(\boldsymbol\xi^-,\boldsymbol\xi^+;\mathbf x,t)$, con unidades de eventos por volumen de aire y tiempo, ligada a la población de partida mediante su ley de transición (por ejemplo, una medida numérica inicial multiplicada por un núcleo de tasas de transición por partícula). La forma débil del operador es

$$\int_{\mathcal S}a_f\mathcal L_{\text{salto}}[\psi]\,\mathrm d\boldsymbol\xi=\iint\Delta a_f\,\mathrm d\mathcal R.$$

Integrando $\Delta G_f$ y $\Delta J_f^{\text{salto}}$ contra esta tasa y sobre $\Omega$ se obtienen $G_f^{\text{salto}}$ y $J_f^{\text{salto}}$ en $\text{kg}\,\text{s}^{-1}$. Los eventos sincronizados se representan mediante medidas temporales, de modo que el balance admite impulsos. La coagulación se mantiene en su operador binario; no se cuenta otra vez en $\mathcal L_{\text{salto}}$. Una transición se representa por deriva resuelta o por salto, nunca por ambos a la vez.

---

## 4. Transferencia intergranulométrica por coagulación ($J_f^{\text{coag}}$) y condición de signo

En cada colisión coagulante cerrada entre dos partículas de estados $\boldsymbol{\xi}_1$ y $\boldsymbol{\xi}_2$ que forman $\boldsymbol{\xi}_{12}$ sin intercambio con la fase gaseosa, se conserva la masa total del par ($m_{12} = m_1 + m_2$). Para un núcleo simétrico $K$ y un estado producto especificado por el cierre de colisión, simetrizando el operador de Smoluchowski sobre $\mathcal{S} \times \mathcal{S}$ se obtiene de manera exacta:

$$J_f^{\text{coag}}(t) = \frac{1}{2}\int_{\Omega(t)} \iint_{\mathcal{S} \times \mathcal{S}} \Bigl\{\bigl[w_f(D_{\text{ca},12}) - w_f(D_{\text{ca},1})\bigr]\,m_1 + \bigl[w_f(D_{\text{ca},12}) - w_f(D_{\text{ca},2})\bigr]\,m_2\Bigr\} K(\boldsymbol{\xi}_1, \boldsymbol{\xi}_2)\,\psi(\boldsymbol{\xi}_1)\,\psi(\boldsymbol{\xi}_2)\,\mathrm{d}\boldsymbol{\xi}_1\,\mathrm{d}\boldsymbol{\xi}_2\,\mathrm{d}V.$$

- Si el estado producto es aleatorio, el corchete se sustituye por su esperanza condicional sobre los productos, con conservación de masa en cada evento. No basta conocer el núcleo de colisión para cerrar la morfología posterior.
- La expresión anterior es general y no presupone que $D_{\text{ca},12}$ supere necesariamente a $\max(D_{\text{ca},1}, D_{\text{ca},2})$.
- **Condición suficiente para signo no positivo en una fracción acumulada inferior:** si las colisiones presentan **crecimiento aerodinámico monótono** ($D_{\text{ca},12} \ge \max(D_{\text{ca},1}, D_{\text{ca},2})$, condición válida por ejemplo para partículas coalescentes esféricas de densidad uniforme), toda función de selección monótonamente no creciente ($w_f(D_{\text{ca},12}) \le \min[w_f(D_{\text{ca},1}), w_f(D_{\text{ca},2})]$) garantiza $J_f^{\text{coag}}(t) \le 0$ como condición suficiente, no necesaria (reduciéndose, para el corte escalón $w_{\text{id}} = H(D_{\text{c}} - D_{\text{ca}})$, a la captura intermodal de partículas finas por gruesas y a la coalescencia de pares finos cuyo agregado supera $D_{\text{c}}$). En ausencia de dicha hipótesis —por ejemplo, si la aglomeración no coalescente entre partículas heterodensas incrementase suficientemente el factor dinámico de forma $\chi_{12}$—, el signo de los corchetes individuales no está fijado a priori, aunque la identidad general de $J_f^{\text{coag}}(t)$ permanece exacta.

---

## 5. Balance macroscópico, complementariedad y límite sin restricción granulométrica

### 5.1. Balance principal sin reservorio explícito de hidrometeoros

Bajo las hipótesis de 2.2 y 3.1, con $G_f=G_f^{\text{cont+nuc}}+G_f^{\text{salto}}$ y $J_f=J_f^{\text{mig}}+J_f^{\text{salto}}+J_f^{\text{coag}}$, se conserva la forma macroscópica aprobada:

$$\frac{\mathrm{d}Q_f}{\mathrm{d}t} = (F_{f,\text{ent}} - F_{f,\text{sal}}) + E_f + G_f + J_f - (D_{f,\text{s}} + D_{f,\text{h}}).$$

Para la fracción complementaria definida por $w_{f^{\complement}}(D_{\text{ca}}) = 1 - w_f(D_{\text{ca}})$ (tal que $\rho_f + \rho_{f^{\complement}} = \rho_{\text{PM}}$ y $Q_f + Q_{f^{\complement}} = Q_{\text{PM}}$), las derivadas espaciales, temporales e internas opuestas, la cancelación de los incrementos de selección en los saltos y la identidad $(w_{f^{\complement},12} - w_{f^{\complement},k}) = -(w_{f,12} - w_{f,k})$ implican exactamente, bajo los cierres conservativos establecidos y sin hipótesis adicionales de monotonicidad aerodinámica:

$$J_f(t) + J_{f^{\complement}}(t) = 0.$$

Al suprimir la restricción granulométrica ($w_f(D_{\text{ca}}) \equiv 1$ para todo $D_{\text{ca}} > 0$, límite $D_{\text{c}} \to \infty$), se anulan todas las derivadas e incrementos de la selección, incluido $w_{f,12}-w_{f,k}\equiv0$, por lo que $J_{\text{PM}}(t) \equiv 0$, $G_f \to G_{\text{PM}}$ y se recupera el balance global de masa del material particulado suspendido:

$$\frac{\mathrm{d}Q_{\text{PM}}}{\mathrm{d}t} = (F_{\text{PM,ent}} - F_{\text{PM,sal}}) + E_{\text{PM}} + G_{\text{PM}} - (D_{\text{PM,s}} + D_{\text{PM,h}}).$$

Para una selección suave, $f^\complement$ es la ponderación complementaria, no necesariamente una clase física gruesa separada por un corte. La cancelación de $J_f$ no elimina los intercambios interfásicos: $G_f+G_{f^\complement}=G_{\text{PM}}$. En el balance de todas las especies en ambas fases, estos intercambios tienen la contrapartida opuesta en el gas, incluida la masa de agua y los reactivos gaseosos captados. No se suman además como producción química independiente de masa particulada total. Para una especie química concreta sí debe conservarse su producción/pérdida química específica, coherente con la ecuación `(2.3)`.

### 5.2. Extensión con reservorio de hidrometeoros

Si se resuelven activación, captura por gotas o hielo y retorno de residuos, se añade la tasa neta propia de intercambio

$$\mathcal H_f=\mathcal H_{f,\text{ret}}-\mathcal H_{f,\text{cap}},\qquad \left.\frac{\mathrm dQ_f}{\mathrm dt}\right|_{\text{extendido}}=(F_{f,\text{ent}}-F_{f,\text{sal}})+E_f+G_f+J_f+\mathcal H_f-(D_{f,\text{s}}+D_{f,\text{h}}^{\text{directo}}).$$

$\mathcal H_{f,\text{cap}}$ pesa la masa de aerosol que abandona $\mathcal S$ con su selección inmediatamente anterior a la captura; $\mathcal H_{f,\text{ret}}$ pesa la masa del residuo que retorna con su estado y selección posteriores. Se integran contra las tasas numéricas correspondientes sobre $\Omega$. No se aplica el diámetro aerodinámico del aerosol a la gota completa ni se supone que regrese al mismo tamaño: la química acuosa y los intercambios de gases y agua en el reservorio pueden alterar la masa y composición del residuo. El submodo de gota descrito en la p. 342 es el fundamento bibliográfico del fenómeno; este esquema de intercambio es propio.

$\mathcal H_f$ es transferencia entre aerosol e hidrometeoros, no parte de $G_f$ ni de $J_f$. Para el total de aerosol, $\mathcal H_{\text{PM}}=\mathcal H_f+\mathcal H_{f^\complement}$ y su contraparte en el reservorio tiene signo opuesto. Si $Q_{\text H}$ es la masa de los hidrometeoros resueltos, incluida su agua, puede escribirse

$$\dot Q_{\text{PM}}=\mathcal B_{\text{PM}}+\mathcal H_{\text{PM}},\qquad \dot Q_{\text H}=\mathcal B_{\text H}-\mathcal H_{\text{PM}},\qquad \frac{\mathrm d}{\mathrm dt}(Q_{\text{PM}}+Q_{\text H})=\mathcal B_{\text{PM}}+\mathcal B_{\text H}.$$

$\mathcal B_{\text{PM}}$ y $\mathcal B_{\text H}$ agrupan sus otros aportes y pérdidas; el segundo incluye la condensación/evaporación de agua y otros intercambios gas–hidrometeoro, el transporte y la precipitación hacia la superficie. La masa transferida en activación debe distinguirse del agua que la gota incorpora después desde el gas; si ambos se idealizan como un solo evento, sus contribuciones se desagregan para conservar masa.

Toda captura cuya masa se siga en $Q_{\text H}$ se incluye en $\mathcal H_{f,\text{cap}}$, y su eventual precipitación se descuenta del reservorio, sin restarla además como $D_{f,\text{h}}$. $D_{f,\text{h}}^{\text{directo}}$ queda reservado a rutas de remoción terminal no representadas en ese reservorio; vale cero si se resuelven todas. La complementariedad de $J_f$ y su desaparición para $w\equiv1$ se conservan, pero $\mathcal H_{\text{PM}}$ no desaparece al sumar fracciones. La reducción al balance principal requiere $\mathcal H_f=0$ o un cierre efectivo coherente de remoción terminal sin retorno; eliminar el reservorio no justifica ignorar devoluciones de masa presentes.

### 5.3. Comprobaciones de momentos y dimensiones

En unidades SI, $\psi\,\mathrm d\boldsymbol\xi$ tiene unidades $\text{m}^{-3}$; $n_M(D_{\text{ca}})$, $\text{kg}\,\text{m}^{-4}$; $w_f'\dot D_{\text{ca}}$, $\text{s}^{-1}$; y $K$, $\text{m}^3\,\text{s}^{-1}$. El momento volumétrico de cada fuente tiene unidades $\text{kg}\,\text{m}^{-3}\,\text{s}^{-1}$, y $G_f,J_f,\mathcal H_f,F_f,E_f,D_f$, $\text{kg}\,\text{s}^{-1}$. Cada $\Delta a_f$ es una masa; multiplicarlo por una tasa de eventos produce la tasa másica correspondiente.

La conexión con la GDE puede comprobarse mediante sus momentos, sin atribuir al libro nuestras extensiones:

- Con prueba $a=1$, una colisión binaria reduce el número en uno; una transición de fase uno-a-uno no lo cambia. Con núcleo constante, en un volumen fijo sin otros procesos se recupera $\dot N_{\text t}=-(K/2)N_{\text t}^2$ y $\tau_{\text{coag}}=2/[K N_{\text t}(0)]$, de las pp. 553–554. La evaporación completa puede reducir número por la frontera de masa cero, aunque su flujo másico allí sea nulo.
- Con prueba $a=m$, la coagulación cerrada da $m_{12}-m_1-m_2=0$; la deriva interna da $\dot m$; la nucleación aporta $m_0J_{\text{nuc}}$; los saltos aportan $\Delta m$. En el caso escalar de densidad constante, $m=\varrho_{\text{p}}v$, la deriva da $\varrho_{\text{p}}\int I(v)n(v)\,\mathrm dv$ cuando se cumplen las condiciones de frontera. No se generaliza la conservación de volumen de la Tabla 13.4 a cambios de densidad o de cavidades internas.
- Con prueba $a=mW_f$ se obtienen, además, la deriva y los saltos de selección y el momento ponderado de coagulación. Su suma complementaria recupera exactamente el momento $m$. Esta identidad explica la consistencia con las distribuciones del Bloque 1, la química multicomponente del Bloque 2 y la equivalencia aerodinámica del Bloque 3 sin exigir una relación unívoca entre $D_{\text{ca}}$ y masa individual.

---

## 6. Trazabilidad bibliográfica y condición documental

- **Resultados bibliográficos previamente consultados y verificados por el autor:** balance de dominio (Seinfeld y Pandis, 2016, Secc. 2.1, pp. 19–22); distribuciones granulométricas (Secc. 8.1, pp. 328–334); residuos del procesamiento en nube (p. 342); diámetros equivalentes y factor de forma (Secc. 9.7, pp. 388–392, con las precisiones y erratas registradas en el Bloque 3); delicuescencia e histéresis (Secc. 10.2, pp. 409–410); condensación/evaporación y GDE escalar (Secc. 13.1–13.5, p. 538 y pp. 553–554 y 559–560); naturaleza y envejecimiento del aerosol orgánico (pp. 573–575 y 605–607). La consulta de páginas seleccionadas no equivale a lectura integral de los libros. Curva de penetración y corte al $50\,\%$: US EPA (2016), `81 FR 58014`, Secc. II.C.1, nota 23; US EPA (2025), `40 CFR Part 50, Appendix L`, según verificaciones ya documentadas.
- **Hipótesis físicas y cierres explícitos:** delimitación de aerosol e hidrometeoros; arrastre lineal y convención hidrodinámica del Bloque 3; estado interno suficiente y cierres de volumen, fase y forma; coagulación binaria cerrada; definición de transporte y dispersión; condiciones de frontera e integrabilidad; clasificación de referencia como caso particular; tratamiento resuelto o instantáneo de transiciones; ausencia de almacenamiento y retorno de hidrometeoros en el balance principal. No se presentan estas hipótesis como resultados universales del libro.
- **Desarrollos propios:** estado multivariante y proyección másica sobre $D_{\text{ca}}$; derivada total con $T,p$ variables; momento débil con selección dependiente de espacio y tiempo; separación continua $G_f/J_f$, incluidos términos de transporte de una selección variable; incrementos finitos y convenciones de reparto de saltos; momento simetrizado de coagulación y condición de signo; complementariedad y recuperación del balance total; extensión con $\mathcal H_f$ y comprobaciones dimensionales. Las identidades son exactas bajo las hipótesis indicadas; los cierres constitutivos no quedan determinados por ellas.
- **Estado de esta revisión:** desarrollo matemático íntegramente revisado y aprobado por el autor; incorporadas antes de redactar el Bloque 4 las precisiones adicionales autorizadas sobre condición suficiente de signo, retirada del ejemplo numérico de presión sin cálculo reproducible adjunto y condiciones de operación de la selección instrumental. Las identidades y los cierres se mantienen diferenciados. Esta nota conserva el desarrollo técnico completo que no se traslada íntegramente al cuerpo de la memoria.
