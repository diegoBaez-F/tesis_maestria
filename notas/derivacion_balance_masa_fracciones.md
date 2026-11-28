# Derivación del balance de conservación de masa para una fracción granulométrica acotada

## Propósito documental

Esta nota conserva en la documentación científica del proyecto la derivación microfísica multivariante que respalda la extensión macroscópica de la ecuación `(2.3)` de `capitulos/02_marco_teorico.tex` a una fracción granulométrica del material particulado atmosférico (como el $\text{PM}_{2{,}5}$ ideal o seleccionado operacionalmente). De acuerdo con las decisiones registradas en `ESTADO_TESIS.md`, el cuerpo principal de la Sección 2.2 incorpora únicamente la definición integral mediante función de selección, la descomposición lagrangiana elemental por regla del producto, el balance macroscópico en términos de $G_f$ y $J_f$, la propiedad de complementariedad $J_f + J_{f^{\complement}} = 0$ y la recuperación del balance de masa particulada total, reservando el desarrollo íntegro-diferencial completo para esta nota y, eventualmente, para los fundamentos de la modelización físico-química.

---

## 1. Espacio de estados microfísicos y selección granulométrica

Para evitar restringir el análisis a partículas esféricas de densidad constante —supuesto bajo el cual el volumen $v$ o el diámetro geométrico $D_{\text{p}}$ bastan como coordenada escalar única en Seinfeld y Pandis (2016, Cap. 13, pp. 538 y 559)—, sea $\boldsymbol{\xi} \in \mathcal{S}$ el vector de estado interno de una partícula (por ejemplo, $\boldsymbol{\xi} = (\mathbf{m}, \chi)$, donde $\mathbf{m} = (m_1, \dots, m_S)$ contiene las masas de las especies condensadas presentes en la partícula, incluida el agua asociada a componentes higroscópicos, y $\chi \ge 1$ es el factor dinámico de forma). Se excluyen de $\mathcal{S}$ los hidrometeoros (gotas de nube, niebla y precipitación, y cristales de hielo), en coherencia con la delimitación establecida en la Sección 2.1 (Seinfeld y Pandis, 2016, Secc. 2.1 y 10.2, pp. 19 y 409–410).

Del estado $\boldsymbol{\xi}$ se obtienen la masa individual $m(\boldsymbol{\xi}) = \sum_{s=1}^S m_s > 0$, el volumen de partícula $V_{\text{p}}(\boldsymbol{\xi})$, el diámetro equivalente en volumen $D_{\text{ve}}(\boldsymbol{\xi}) = [6V_{\text{p}}(\boldsymbol{\xi})/\pi]^{1/3}$ y la densidad interna efectiva $\varrho_{\text{p}}(\boldsymbol{\xi}) = m(\boldsymbol{\xi})/V_{\text{p}}(\boldsymbol{\xi})$. Al igualar la velocidad terminal de sedimentación de una partícula arbitraria en régimen de Stokes corregido ($\mathrm{Re} < 0{,}1$, $\varrho_{\text{p}} \gg \varrho_{\text{a}}$) con la de una esfera de densidad de referencia $\varrho_0 = 1\text{ g}\,\text{cm}^{-3} = 10^3\text{ kg}\,\text{m}^{-3}$ (Seinfeld y Pandis, 2016, ecs. 9.104 y 9.108, pp. 390–391), la aceleración gravitatoria $g$ y la viscosidad dinámica $\mu$ se cancelan y el diámetro aerodinámico clásico $D_{\text{ca}} = \mathcal{D}(\boldsymbol{\xi}; \lambda)$ queda definido implícitamente por

$$D_{\text{ca}}^2\,C_{\text{c}}(D_{\text{ca}}; \lambda) = \frac{\varrho_{\text{p}}(\boldsymbol{\xi})}{\chi(\boldsymbol{\xi})\,\varrho_0}\,D_{\text{ve}}(\boldsymbol{\xi})^2\,C_{\text{c}}\bigl(D_{\text{ve}}(\boldsymbol{\xi}); \lambda\bigr),$$

donde la única dependencia respecto del estado termodinámico del gas portador entra a través del recorrido libre medio $\lambda(T, p)$ en el factor de deslizamiento de Cunningham $C_{\text{c}}$.

En el régimen continuo ($\mathrm{Kn} \ll 1$, $C_{\text{c}} \approx 1$), $D_{\text{ca}} \approx D_{\text{ve}}\sqrt{\varrho_{\text{p}}/(\chi\,\varrho_0)}$ y la masa individual satisface

$$m \approx \frac{\pi}{6}\,\varrho_0\,D_{\text{ca}}^3\,\frac{\chi^{3/2}}{(\varrho_{\text{p}}/\varrho_0)^{1/2}},$$

lo que demuestra que $D_{\text{ca}}$ no determina unívocamente la masa $m$ en una mezcla externa con densidades o morfologías diversas. Sin embargo, si $\psi(\boldsymbol{\xi}, \mathbf{x}, t)\,\mathrm{d}\boldsymbol{\xi}$ denota la concentración numérica de partículas en $\mathrm{d}\boldsymbol{\xi}$, la distribución diferencial de masa respecto de $D_{\text{ca}}$ queda rigurosamente definida mediante la proyección marginal

$$n_M(D_{\text{ca}}, \mathbf{x}, t) = \int_{\mathcal{S}} m(\boldsymbol{\xi})\,\delta\bigl(D_{\text{ca}} - \mathcal{D}(\boldsymbol{\xi}; \lambda)\bigr)\,\psi(\boldsymbol{\xi}, \mathbf{x}, t)\,\mathrm{d}\boldsymbol{\xi}.$$

Sea $w_f(D_{\text{ca}}) \in [0, 1]$ una función adimensional de selección granulométrica asociada a la fracción $f$:

1. **Definición granulométrica ideal ($\rho_{\text{PM}_{2{,}5}}^{\text{id}}$):** función escalón $w_{\text{id}}(D_{\text{ca}}) = H(D_{\text{c}} - D_{\text{ca}})$ con $D_{\text{c}} = 2{,}5\,\mu\text{m}$ ($w_{\text{id}} = 1$ para $0 < D_{\text{ca}} \le D_{\text{c}}$ y $w_{\text{id}} = 0$ para $D_{\text{ca}} > D_{\text{c}}$), cuya derivada en sentido distribucional es $w_{\text{id}}'(D_{\text{ca}}) = -\delta(D_{\text{ca}} - D_{\text{c}})$.
2. **Concentración granulométricamente seleccionada ($\rho_{\text{PM}_{2{,}5}}^{\text{sel}}$):** función continua de eficiencia de penetración del cabezal selector $w_{\text{sel}}(D_{\text{ca}}) = \eta(D_{\text{ca}}) \in [0, 1]$ (con $\eta(D_{50}) = 0{,}5$ en el diámetro de corte efectivo al $50\,\%$ y $\eta'(D_{\text{ca}}) \le 0$ en la banda de transición). Se adopta el superíndice «$\text{sel}$» para distinguir estrictamente la selección aerodinámica a la entrada respecto del proceso completo de medición (que involucra además filtración o transducción física, eventuales alteraciones térmicas o evaporativas en el conducto y sobre el soporte, y acondicionamiento gravimétrico o calibración instrumental).

La concentración másica local y la masa contenida en el dominio de control $\Omega(t)$ son entonces

$$\rho_f(\mathbf{x}, t) = \int_0^\infty w_f(D_{\text{ca}})\,n_M(D_{\text{ca}}, \mathbf{x}, t)\,\mathrm{d}D_{\text{ca}} = \int_{\mathcal{S}} w_f\bigl(\mathcal{D}(\boldsymbol{\xi}; \lambda)\bigr)\,m(\boldsymbol{\xi})\,\psi(\boldsymbol{\xi}, \mathbf{x}, t)\,\mathrm{d}\boldsymbol{\xi}, \qquad Q_f(t) = \int_{\Omega(t)} \rho_f(\mathbf{x}, t)\,\mathrm{d}V.$$

---

## 2. Ecuación de evolución en el espacio de estados e integración sobre $\Omega(t)$

En aire subsaturado (fuera de hidrometeoros activos), la densidad $\psi(\boldsymbol{\xi}, \mathbf{x}, t)$ verifica la generalización multivariante de la ecuación dinámica general continua (Seinfeld y Pandis, 2016, ec. 13.86, p. 559) acoplada al transporte espacial:

$$\frac{\partial \psi}{\partial t} + \nabla_{\mathbf{x}} \cdot (\mathbf{v}_{\text{p}}\,\psi) + \nabla_{\boldsymbol{\xi}} \cdot (\dot{\boldsymbol{\xi}}\,\psi) = J_{\text{nuc}}(\mathbf{x}, t)\,\delta(\boldsymbol{\xi} - \boldsymbol{\xi}_0) + \mathcal{C}[\psi](\boldsymbol{\xi}, \mathbf{x}, t) + \dot{\psi}_{\text{em}} - \dot{\psi}_{\text{rem}},$$

donde $\mathbf{v}_{\text{p}}$ es la velocidad de transporte de las partículas (advección/difusión turbulenta más deriva gravitatoria), $\dot{\boldsymbol{\xi}}$ es la velocidad lagrangiana de cambio continuo del estado interno de cada partícula (condensación, evaporación, captación o pérdida de agua higroscópica, reacciones heterogéneas o multifásicas en aerosol y reestructuración morfológica), $J_{\text{nuc}}$ es la tasa numérica de nucleación de agregados críticos de estado $\boldsymbol{\xi}_0$ y masa $m_0$, y $\mathcal{C}[\psi]$ es el operador de coagulación binaria de Smoluchowski.

Bajo la hipótesis de que $D_{\text{ca}}$ se evalúa a condiciones termodinámicas de referencia fijas —o bien despreciando la deriva cinemática $(\partial \mathcal{D}/\partial \lambda)\,\mathrm{D}_{\text{p}}\lambda/\mathrm{D}t$ inducida por variaciones barométricas y térmicas del recorrido libre medio— se cumple $\partial_t w_f + \mathbf{v}_{\text{p}}\cdot\nabla_{\mathbf{x}} w_f = 0$. *(Nota sobre alcance cuantitativo: únicamente a título ilustrativo, para una partícula esférica compacta con $\chi = 1$, $\varrho_{\text{p}} = 1{,}5\text{ g}\,\text{cm}^{-3}$ y $D_{\text{ca}} \approx 2{,}5\,\mu\text{m}$ cerca de $298\text{ K}$ y $1\text{ atm}$, donde $\lambda \approx 0{,}0651\,\mu\text{m}$ y $\mathrm{Kn} \approx 0{,}05 \ll 1$, una variación de presión del $20\,\%$ a temperatura constante modifica $D_{\text{ca}}$ en menos del $0{,}3\,\%$; esta cota numérica no debe extrapolarse al régimen de transición o molecular libre, donde $\mathrm{Kn} \gtrsim 1$ hace que $D_{\text{ca}}$ dependa apreciablemente de la presión, según Seinfeld y Pandis, 2016, p. 392).*

Multiplicando la ecuación de evolución por $w_f\,m$, integrando sobre $\mathcal{S}$ y sobre $\Omega(t)$ y aplicando el teorema de transporte de Reynolds en el contorno espacial $\partial\Omega(t)$, los términos de frontera permeable, emisiones directas y remoción superficial/húmeda generan $(F_{f,\text{ent}} - F_{f,\text{sal}}) + E_f - (D_{f,\text{s}} + D_{f,\text{h}})$. Si en el interior de $\Omega(t)$ ocurren ciclos no precipitantes de activación y evaporación de gotas de nube o niebla, las partículas activadas abandonan transitoriamente el conjunto del material particulado no activado y reingresan tras la evaporación del hidrometeoro (frecuentemente enriquecidas en especies secundarias acuosas dentro del submodo de gota; Seinfeld y Pandis, 2016, p. 342), mientras que la fracción incorporada a hidrometeoros precipitantes queda contabilizada en $D_{f,\text{h}}$.

---

## 3. Separación exacta entre intercambio interfásico ($G_f$) y migración granulométrica ($J_f^{\text{mig}}$)

Para cada partícula individual cuya masa $m(t)$ y diámetro aerodinámico $D_{\text{ca}}(t)$ evolucionan de forma continua, su contribución másica a la fracción $f$ es $m_f(t) = w_f\bigl(D_{\text{ca}}(t)\bigr)\,m(t)$. Aplicando la regla del producto:

$$\frac{\mathrm{d}}{\mathrm{d}t}\Bigl[w_f\bigl(D_{\text{ca}}(t)\bigr)\,m(t)\Bigr] = w_f\bigl(D_{\text{ca}}(t)\bigr)\,\frac{\mathrm{d}m}{\mathrm{d}t} + m(t)\,\frac{\mathrm{d}w_f}{\mathrm{d}t} = w_f\bigl(D_{\text{ca}}(t)\bigr)\,\frac{\mathrm{d}m}{\mathrm{d}t} + m(t)\,w_f'\bigl(D_{\text{ca}}(t)\bigr)\,\frac{\mathrm{d}D_{\text{ca}}}{\mathrm{d}t}.$$

En la formulación euleriana sobre $\mathcal{S}$, integrar por partes el término $-\int_{\mathcal{S}} w_f\,m\,\nabla_{\boldsymbol{\xi}}\cdot(\dot{\boldsymbol{\xi}}\,\psi)\,\mathrm{d}\boldsymbol{\xi}$ produce exactamente la suma de ambos aportes, ya que los términos de contorno en los extremos físicos $m \to 0^+$ y $m \to \infty$ se anulan:
- en $m \to \infty$, $\psi$ decae rápidamente a cero;
- en $m \to 0^+$, incluso cuando partículas totalmente volátiles sin núcleo refractario se evaporan hasta desaparecer con un flujo numérico finito $\Phi_N(0^+, t) = \lim_{m \to 0^+} I_m(m, t)\,n(m, t) < 0$, el flujo másico en el origen verifica $\lim_{m \to 0^+} m\,I_m(m, t)\,n(m, t) = 0 \cdot \Phi_N(0^+, t) = 0$, pues toda su masa fue transferida previamente al gas mediante $\mathrm{d}m/\mathrm{d}t < 0$ durante el encogimiento.

Sumando la nucleación homogénea al primer término e integrando sobre $\Omega(t)$, resultan:

1. **Transferencia neta de masa entre fases dentro de la fracción ($G_f$):**

   $$G_f(t) = \int_{\Omega(t)} \left[ m_0\,J_{\text{nuc}}(\mathbf{x}, t)\,w_f(D_{\text{ca},0}) + \int_{\mathcal{S}} w_f\bigl(D_{\text{ca}}(\boldsymbol{\xi})\bigr)\,\dot{m}(\boldsymbol{\xi}, \mathbf{x}, t)\,\psi(\boldsymbol{\xi}, \mathbf{x}, t)\,\mathrm{d}\boldsymbol{\xi} \right] \mathrm{d}V.$$

   $G_f$ agrupa exclusivamente el intercambio másico entre la fase gaseosa y las partículas ponderadas por su pertenencia actual a $f$ (nucleación, condensación, evaporación/volatilización, absorción o desorción de agua higroscópica y reacciones heterogéneas gas–partícula). Las reacciones internas en fase condensada que no intercambian masa con el gas verifican $\dot{m} = 0$ y no aportan directamente a $G_f$.

2. **Migración continua a través de la selección granulométrica ($J_f^{\text{mig}}$):**

   $$J_f^{\text{mig}}(t) = \int_{\Omega(t)} \int_0^\infty w_f'(D_{\text{ca}})\,\bar{I}_{\text{ca}}(D_{\text{ca}}, \mathbf{x}, t)\,n_M(D_{\text{ca}}, \mathbf{x}, t)\,\mathrm{d}D_{\text{ca}}\,\mathrm{d}V,$$

   donde $\bar{I}_{\text{ca}}(D_{\text{ca}}, \mathbf{x}, t) \equiv \langle m\,\dot{D}_{\text{ca}} \mid D_{\text{ca}} \rangle / \langle m \mid D_{\text{ca}} \rangle$. En el límite de corte ideal $w_{\text{id}}(D_{\text{ca}}) = H(D_{\text{c}} - D_{\text{ca}})$, $w_{\text{id}}'(D_{\text{ca}}) = -\delta(D_{\text{ca}} - D_{\text{c}})$ y la integral colapsa al flujo evaluado en la frontera aerodinámica:

   $$J_{\text{id}}^{\text{mig}}(t) = -\int_{\Omega(t)} \bar{I}_{\text{ca}}(D_{\text{c}}, \mathbf{x}, t)\,n_M(D_{\text{c}}, \mathbf{x}, t)\,\mathrm{d}V.$$

   No existe doble contabilización: el vapor ganado o perdido por una partícula antes de cruzar $D_{\text{c}}$ queda registrado en $G_f$; en el instante de cruzar la frontera transporta su masa acumulada mediante $J_f^{\text{mig}}$ hacia la fracción complementaria $f^{\complement}$, y todo intercambio ulterior con el gas ocurre en $G_{f^{\complement}}$. Asimismo, dado que

   $$\frac{\mathrm{d}D_{\text{ca}}}{\mathrm{d}t} = \left(\frac{\partial \mathcal{D}}{\partial m}\right)_{\varrho_{\text{p}}, \chi, \lambda}\frac{\mathrm{d}m}{\mathrm{d}t} + \left(\frac{\partial \mathcal{D}}{\partial \varrho_{\text{p}}}\right)_{m, \chi, \lambda}\frac{\mathrm{d}\varrho_{\text{p}}}{\mathrm{d}t} + \left(\frac{\partial \mathcal{D}}{\partial \chi}\right)_{m, \varrho_{\text{p}}, \lambda}\frac{\mathrm{d}\chi}{\mathrm{d}t},$$

   una reestructuración morfológica a masa constante ($\mathrm{d}m/\mathrm{d}t = 0 \implies G_f = 0$, por ejemplo compactación capilar con $\mathrm{d}\chi/\mathrm{d}t < 0$ y $\partial \mathcal{D}/\partial \chi < 0$) puede hacer cruzar el umbral aerodinámico generando $J_f^{\text{mig}} \neq 0$ sin intercambio interfásico.

---

## 4. Transferencia intergranulométrica por coagulación ($J_f^{\text{coag}}$) y condición de signo

En cada colisión coalescente cerrada entre dos partículas de estados $\boldsymbol{\xi}_1$ y $\boldsymbol{\xi}_2$ que forman $\boldsymbol{\xi}_{12}$ sin intercambio con la fase gaseosa, la masa individual se conserva ($m_{12} = m_1 + m_2$). Simetrizando el operador de Smoluchowski sobre $\mathcal{S} \times \mathcal{S}$ se obtiene de manera exacta:

$$J_f^{\text{coag}}(t) = \frac{1}{2}\int_{\Omega(t)} \iint_{\mathcal{S} \times \mathcal{S}} \Bigl\{\bigl[w_f(D_{\text{ca},12}) - w_f(D_{\text{ca},1})\bigr]\,m_1 + \bigl[w_f(D_{\text{ca},12}) - w_f(D_{\text{ca},2})\bigr]\,m_2\Bigr\} K(\boldsymbol{\xi}_1, \boldsymbol{\xi}_2)\,\psi(\boldsymbol{\xi}_1)\,\psi(\boldsymbol{\xi}_2)\,\mathrm{d}\boldsymbol{\xi}_1\,\mathrm{d}\boldsymbol{\xi}_2\,\mathrm{d}V.$$

- La expresión anterior es general y no presupone que $D_{\text{ca},12}$ supere necesariamente a $\max(D_{\text{ca},1}, D_{\text{ca},2})$.
- **Condición suficiente para signo no positivo en una fracción acumulada inferior:** únicamente bajo la **hipótesis adicional de crecimiento aerodinámico monótono** en las colisiones ($D_{\text{ca},12} \ge \max(D_{\text{ca},1}, D_{\text{ca},2})$, válida por ejemplo para partículas coalescentes esféricas de densidad uniforme), toda función de selección monótonamente no creciente ($w_f(D_{\text{ca},12}) \le \min[w_f(D_{\text{ca},1}), w_f(D_{\text{ca},2})]$) garantiza $J_f^{\text{coag}}(t) \le 0$ (reduciéndose, para el corte escalón $w_{\text{id}} = H(D_{\text{c}} - D_{\text{ca}})$, a la captura intermodal de partículas finas por gruesas y a la coalescencia de pares finos cuyo agregado supera $D_{\text{c}}$). En ausencia de dicha hipótesis —por ejemplo, si la aglomeración no coalescente entre partículas heterodensas incrementase suficientemente el factor dinámico de forma $\chi_{12}$—, el signo de los corchetes individuales no está fijado a priori, aunque la identidad general de $J_f^{\text{coag}}(t)$ permanece exacta.

---

## 5. Balance macroscópico, complementariedad y límite sin restricción granulométrica

Definiendo la transferencia neta intergranulométrica total como $J_f(t) = J_f^{\text{mig}}(t) + J_f^{\text{coag}}(t)$, el balance macroscópico de conservación de masa para la fracción $f$ en $\Omega(t)$ se escribe

$$\frac{\mathrm{d}Q_f}{\mathrm{d}t} = (F_{f,\text{ent}} - F_{f,\text{sal}}) + E_f + G_f + J_f - (D_{f,\text{s}} + D_{f,\text{h}}).$$

Para la fracción complementaria definida por $w_{f^{\complement}}(D_{\text{ca}}) = 1 - w_f(D_{\text{ca}})$ (tal que $\rho_f + \rho_{f^{\complement}} = \rho_{\text{PM}}$ y $Q_f + Q_{f^{\complement}} = Q_{\text{PM}}$), las identidades $w_{f^{\complement}}' = -w_f'$ y $(w_{f^{\complement},12} - w_{f^{\complement},k}) = -(w_{f,12} - w_{f,k})$ implican exactamente, sin hipótesis adicionales sobre morfología ni densidad:

$$J_f(t) + J_{f^{\complement}}(t) = 0.$$

Al suprimir la restricción granulométrica ($w_f(D_{\text{ca}}) \equiv 1$ para todo $D_{\text{ca}} > 0$, límite $D_{\text{c}} \to \infty$), se anulan idénticamente $w_f' \equiv 0$ y $w_{f,12} - w_{f,k} \equiv 0$, por lo que $J_{\text{PM}}(t) \equiv 0$, $G_f \to G_{\text{PM}}$ y se recupera el balance global de masa del material particulado suspendido:

$$\frac{\mathrm{d}Q_{\text{PM}}}{\mathrm{d}t} = (F_{\text{PM,ent}} - F_{\text{PM,sal}}) + E_{\text{PM}} + G_{\text{PM}} - (D_{\text{PM,s}} + D_{\text{PM,h}}).$$

---

## 6. Trazabilidad bibliográfica

- **Formulaciones tomadas de la bibliografía:** marco de balance de masa en un dominio de control (Seinfeld y Pandis, 2016, Secc. 2.1, pp. 19–22); distribuciones granulométricas continuas y relaciones de transformación (Seinfeld y Pandis, 2016, Secc. 8.1, pp. 328–334); diámetro equivalente en volumen, factor dinámico de forma y diámetro aerodinámico clásico (Seinfeld y Pandis, 2016, Secc. 9.7, pp. 388–392); ecuación continua de condensación/evaporación y ecuación dinámica general continua en coordenadas escalares (Seinfeld y Pandis, 2016, Secc. 13.1–13.5, pp. 538–540, 553–554 y 559–560); concepto regulatorio de curva de penetración y punto de corte al $50\,\%$ (US EPA, 2016, `81 FR 58014`, Secc. II.C.1, nota 23; US EPA, 2025, `40 CFR Part 50, Appendix L`).
- **Síntesis y derivación propia del proyecto:** formulación en el espacio de estados $\mathcal{S}$ proyectada sobre $D_{\text{ca}}$ mediante función de selección general $w_f(D_{\text{ca}})$; separación lagrangiana y euleriana entre $G_f$ y $J_f^{\text{mig}}$ vía regla del producto e integración por partes (incluida la verificación del límite nulo en $m \to 0^+$); forma simetrizada general de $J_f^{\text{coag}}$ y explicitación de la condición de monotonicidad aerodinámica; demostración de $J_f + J_{f^{\complement}} = 0$ y paso al límite hacia $Q_{\text{PM}}$.
