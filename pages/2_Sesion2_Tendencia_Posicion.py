import streamlit as st
import pandas as pd
import numpy as np
from graficos import estilizar_matplotlib, estilizar_plotly, obtener_paleta
import plotly.express as px
import json
import io
import xlsxwriter

st.markdown("""
<style>
    .header-module { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 14px; padding: 1.5rem 2rem; margin-bottom: 1.5rem; box-shadow: 0 2px 8px rgba(0,0,0,0.03); }
    .stat-card { background-color: #FFFFFF; border: 1px solid #E2E8F0; border-top: 4px solid #2563EB; border-radius: 10px; padding: 1.3rem; margin-bottom: 1rem; box-shadow: 0 2px 6px rgba(0,0,0,0.02); height: 100%; }
    .stat-card h4 { margin: 0 0 0.5rem 0; color: #0F172A; font-size: 1.05rem; }
    .stat-card p { margin: 0; color: #475569; font-size: 0.93rem; line-height: 1.5; }
    .kpi-box { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 1rem; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.02); }
    .kpi-title { font-size: 0.78rem; color: #64748B; font-weight: 700; text-transform: uppercase; }
    .kpi-val { font-size: 1.45rem; color: #1E3A8A; font-weight: 800; margin-top: 0.2rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header-module"><span style="background:#EFF6FF; color:#2563EB; font-size:0.78rem; font-weight:700; padding:0.25rem 0.7rem; border-radius:6px;">MÓDULO 02</span><h1 style="margin:0.5rem 0 0.3rem 0; font-size:1.9rem; color:#0F172A;">Medidas de Tendencia Central, Posición y Dispersión</h1><p style="margin:0; color:#64748B; font-size:0.98rem;">Resumen numérico de distribuciones, cuantiles (cuartiles, deciles, percentiles) y criterios de detección de atípicos.</p></div>', unsafe_allow_html=True)

with open("datos/sesion2.json", "r", encoding="utf-8") as f:
    db = json.load(f)

tab_teoria, tab_caso_a, tab_caso_b, tab_simulador = st.tabs([
    "📚 Marco Teórico",
    "📋 Caso A: Variables Nominales",
    "📊 Caso B: Variable Cuantitativa (Edad)",
    "🛠️ Simulador Cuantitativo"
])

with tab_teoria:
    st.subheader("1. Medidas de Tendencia Central: Fundamento Matemático y Propiedades")
    st.markdown("""
    Las **medidas de tendencia central** son estadísticos de localización que sintetizan el comportamiento global de una distribución empírica en torno a un valor representativo. La elección de la medida adecuada depende estrictamente de la **escala de medición** y del **grado de simetría** de los datos.
    """)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="stat-card"><h4>⚖️ Media Aritmética (x̄)</h4><p>Es el centro de gravedad de la distribución. Utiliza la magnitud exacta de todas las observaciones.</p><ul style="color:#475569; font-size:0.88rem; padding-left:1.2rem; margin-top:0.5rem;"><li><b>Propiedad nula:</b> La suma de desviaciones respecto a la media es cero: <i>Σ(xᵢ − x̄) = 0</i>.</li><li><b>Optimalidad:</b> Minimiza la suma de errores cuadráticos <i>Σ(xᵢ − c)²</i>.</li><li><b>Limitación:</b> Alta sensibilidad a valores atípicos (<i>outliers</i>) y sesgos.</li></ul></div>', unsafe_allow_html=True)
        st.latex(r"\bar{x}_{\text{simple}} = \frac{\sum x_i}{n} \quad | \quad \bar{x}_{\text{agrup}} = \frac{\sum x_i f_i}{N}")

    with c2:
        st.markdown('<div class="stat-card" style="border-top-color:#10B981;"><h4>🎯 Mediana (Me)</h4><p>Estadístico de orden que divide la distribución ordenada en dos mitades exactas (50% inferior y 50% superior).</p><ul style="color:#475569; font-size:0.88rem; padding-left:1.2rem; margin-top:0.5rem;"><li><b>Robustez:</b> Inmune a valores extremos; solo depende del orden posicional.</li><li><b>Optimalidad:</b> Minimiza la suma de desviaciones absolutas <i>Σ|xᵢ − c|</i>.</li><li><b>Restricción:</b> Exige al menos escala <b>ordinal</b>; no aplica en variables nominales.</li></ul></div>', unsafe_allow_html=True)
        st.latex(r"\text{Pos}(Me) = \frac{n + 1}{2}")

    with c3:
        st.markdown('<div class="stat-card" style="border-top-color:#F59E0B;"><h4>🏆 Moda (Mo)</h4><p>Valor o categoría con mayor densidad o frecuencia absoluta (<i>fᵢ</i>) dentro del conjunto observado.</p><ul style="color:#475569; font-size:0.88rem; padding-left:1.2rem; margin-top:0.5rem;"><li><b>Universalidad:</b> Única medida válida para variables <b>cualitativas nominales</b>.</li><li><b>Tipología:</b> Puede ser <i>amodal</i> (sin repetición), <i>unimodal</i>, <i>bimodal</i> o <i>multimodal</i>.</li><li><b>Limitación:</b> Puede no ser única o ubicarse en los extremos de la distribución.</li></ul></div>', unsafe_allow_html=True)
        st.latex(r"Mo = x_i \text{ tal que } f_i = \max(f)")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Matriz de Selección Metodológica según Escala y Forma")
    df_criterio = pd.DataFrame({
        "Escala / Naturaleza": ["Cualitativa Nominal", "Cualitativa Ordinal", "Cuantitativa Simétrica", "Cuantitativa Asimétrica / Con Atípicos"],
        "Medida Óptima": ["Moda (Mo)", "Mediana (Me) y Moda", "Media Aritmética (x̄)", "Mediana (Me)"],
        "Justificación Estadística": [
            "No existe orden ni distancia numérica; solo es legítimo contar frecuencias por categoría.",
            "Permite jerarquizar posiciones centrales sin asumir distancias constantes entre categorías.",
            "En ausencia de sesgo, x̄ ≈ Me ≈ Mo y la media aprovecha toda la información numérica con menor error estándar.",
            "La media se desplaza hacia la cola larga de la distribución; la mediana preserva el centro real del 50% de los datos."
        ]
    })
    st.dataframe(df_criterio, hide_index=True, width="stretch")

    st.divider()
    st.subheader("2. Geometría de las Distribuciones: Simetría y Sesgo")
    st.markdown('<div style="background:#FFF; border:1px solid #E2E8F0; border-radius:14px; padding:1.2rem; text-align:center;"><svg width="100%" height="185" viewBox="0 0 720 185" xmlns="http://w3.org"><text x="120" y="22" text-anchor="middle" fill="#1E3A8A" font-size="12" font-weight="bold">Sesgo Negativo (Izquierda)</text><path d="M 20 140 C 75 140, 115 35, 145 35 C 165 35, 180 140, 210 140" fill="#FEE2E2" stroke="#DC2626" stroke-width="2.2"/><line x1="115" y1="75" x2="115" y2="145" stroke="#DC2626" stroke-width="2"/><line x1="132" y1="50" x2="132" y2="145" stroke="#2563EB" stroke-width="2"/><line x1="145" y1="35" x2="145" y2="145" stroke="#059669" stroke-width="2"/><text x="120" y="165" text-anchor="middle" fill="#334155" font-size="11" font-weight="bold">x̄ &lt; Me &lt; Mo</text><text x="360" y="22" text-anchor="middle" fill="#1E3A8A" font-size="12" font-weight="bold">Distribución Simétrica (Normal)</text><path d="M 260 140 C 300 140, 320 35, 360 35 C 400 35, 420 140, 460 140" fill="#DBEAFE" stroke="#2563EB" stroke-width="2.2"/><line x1="360" y1="35" x2="360" y2="145" stroke="#0F172A" stroke-width="2.2" stroke-dasharray="5 3"/><text x="360" y="165" text-anchor="middle" fill="#334155" font-size="11" font-weight="bold">x̄ = Me = Mo</text><text x="600" y="22" text-anchor="middle" fill="#1E3A8A" font-size="12" font-weight="bold">Sesgo Positivo (Derecha)</text><path d="M 510 140 C 535 140, 550 35, 575 35 C 605 35, 645 140, 700 140" fill="#FEF3C7" stroke="#D97706" stroke-width="2.2"/><line x1="575" y1="35" x2="575" y2="145" stroke="#059669" stroke-width="2"/><line x1="590" y1="52" x2="590" y2="145" stroke="#2563EB" stroke-width="2"/><line x1="610" y1="80" x2="610" y2="145" stroke="#DC2626" stroke-width="2"/><text x="600" y="165" text-anchor="middle" fill="#334155" font-size="11" font-weight="bold">Mo &lt; Me &lt; x̄</text></svg><p style="font-size:0.84rem; color:#64748B; margin:0.2rem 0 0 0;">Leyenda de líneas verticales: <span style="color:#059669; font-weight:bold;">■ Moda (Mo)</span> &nbsp;|&nbsp; <span style="color:#2563EB; font-weight:bold;">■ Mediana (Me)</span> &nbsp;|&nbsp; <span style="color:#DC2626; font-weight:bold;">■ Media (x̄)</span></p></div>', unsafe_allow_html=True)

    st.divider()
    st.subheader("3. Medidas de Posición No Central (Cuantiles)")
    st.markdown("""
    Los **cuantiles** generalizan el concepto de mediana dividiendo un conjunto de datos ordenados en $q$ subconjuntos con igual proporción de observaciones:
    * **Cuartiles ($Q_1, Q_2, Q_3$):** Dividen la distribución en **4 partes** de 25% cada una.
    * **Deciles ($D_1, D_2, \dots, D_9$):** Dividen la distribución en **10 partes** de 10% cada una.
    * **Percentiles ($P_1, P_2, \dots, P_{99}$):** Dividen la distribución en **100 partes** de 1% cada una.
    """)

    q1_col, q2_col = st.columns(2)
    with q1_col:
        st.info("**A. Cálculo en Datos No Agrupados (Por Posición)**")
        st.latex(r"\text{Pos}(Q_k) = \frac{k(n+1)}{4} \quad | \quad \text{Pos}(D_k) = \frac{k(n+1)}{10} \quad | \quad \text{Pos}(P_k) = \frac{k(n+1)}{100}")
        st.markdown("""
        * Si la posición resulta un **número entero**, el cuantil es el valor ubicado exactamente en esa posición ordenada.
        * Si resulta **decimal**, se interpola linealmente entre los dos valores adyacentes.
        """)
    with q2_col:
        st.info("**B. Cálculo en Datos Agrupados en Intervalos**")
        st.latex(r"P_k = L_i + \left( \frac{\frac{kN}{100} - F_{i-1}}{f_i} \right) c")
        st.markdown("""
        * **$L_i$:** Límite inferior real de la clase donde cae $\\frac{kN}{100}$.
        * **$F_{i-1}$:** Frecuencia acumulada absoluta anterior a la clase crítica.
        * **$f_i$:** Frecuencia absoluta de la clase crítica &nbsp;|&nbsp; **$c$:** Amplitud del intervalo.
        """)

    st.divider()
    st.subheader("4. Dispersión Robusta, Detección de Atípicos y Varianza")
    d1, d2 = st.columns([1.15, 1])
    with d1:
        st.markdown('<div style="background:#FFF; border:1px solid #E2E8F0; border-radius:12px; padding:1rem; text-align:center;"><svg width="100%" height="175" viewBox="0 0 380 175" xmlns="http://w3.org"><text x="190" y="20" text-anchor="middle" fill="#1E3A8A" font-size="11.5" font-weight="bold">Anatomía del Diagrama de Caja y Bigotes (Regla de Tukey)</text><line x1="45" y1="85" x2="335" y2="85" stroke="#64748B" stroke-width="2"/><line x1="45" y1="68" x2="45" y2="102" stroke="#DC2626" stroke-width="2.2"/><text x="45" y="120" text-anchor="middle" fill="#DC2626" font-size="9.5" font-weight="bold">Lím. Inf.</text><text x="45" y="132" text-anchor="middle" fill="#64748B" font-size="8.5">Q1 − 1.5·RIC</text><rect x="115" y="58" width="150" height="54" rx="5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="2.2"/><line x1="185" y1="58" x2="185" y2="112" stroke="#DC2626" stroke-width="2.8"/><text x="115" y="48" text-anchor="middle" fill="#1E3A8A" font-size="10.5" font-weight="bold">Q1 (25%)</text><text x="185" y="48" text-anchor="middle" fill="#DC2626" font-size="10.5" font-weight="bold">Q2 = Me</text><text x="265" y="48" text-anchor="middle" fill="#1E3A8A" font-size="10.5" font-weight="bold">Q3 (75%)</text><text x="190" y="132" text-anchor="middle" fill="#2563EB" font-size="10.5" font-weight="bold">RIC = Q3 − Q1 (50% central)</text><line x1="335" y1="68" x2="335" y2="102" stroke="#DC2626" stroke-width="2.2"/><text x="335" y="120" text-anchor="middle" fill="#DC2626" font-size="9.5" font-weight="bold">Lím. Sup.</text><text x="335" y="132" text-anchor="middle" fill="#64748B" font-size="8.5">Q3 + 1.5·RIC</text><circle cx="20" cy="85" r="4.5" fill="#DC2626"/><text x="20" y="72" text-anchor="middle" fill="#DC2626" font-size="8.5" font-weight="bold">Atípico</text></svg></div>', unsafe_allow_html=True)
    with d2:
        st.markdown('<div class="stat-card" style="border-top-color:#6366F1;"><h4>📏 Rango Intercuartílico y Varianza Muestral</h4><p>El <b>RIC = Q₃ − Q₁</b> evalúa la dispersión del 50% central sin distorsión por extremos. Por su parte, la <b>Varianza Muestral (s²)</b> cuantifica la dispersión cuadrática promedio respecto a la media, dividiendo entre <b>n − 1</b> (corrección de Bessel) para obtener un estimador insesgado.</p></div>', unsafe_allow_html=True)
        st.latex(r"s^2 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}")
with tab_caso_a:
    st.subheader("Tendencia Central en Variables Cualitativas Nominales (n = 51)")
    for item in db["encuesta_nominal"]:
        si, no = item["Si"], item["No"]
        n = si + no
        moda = "Sí" if si > no else "No"
        f_moda = max(si, no)
        with st.container(border=True):
            st.markdown(f"#### {item['N']} — {item['Texto']}")
            ca1, ca2 = st.columns([1.2, 1])
            with ca1:
                df_f = pd.DataFrame({
                    "Ítem": ["Sí", "No", "Total"], "xᵢ": ["1", "0", "—"], "fᵢ": [si, no, n],
                    "hᵢ": [f"{si/n:.4f}", f"{no/n:.4f}", "1.0000"],
                    "Porcentaje": [f"{si/n*100:.2f}%", f"{no/n*100:.2f}%", "100.00%"], "xᵢ·fᵢ": [si, 0, si]
                })
                st.dataframe(df_f, hide_index=True, width="stretch")
                st.info(f"**Media Aritmética (x̄ = Σxᵢ·fᵢ / Σfᵢ):** `{si} / {n} = {si/n:.4f}`")
            with ca2:
                st.error("**Mediana (Me): NO APLICA** — Variable cualitativa nominal; no se fuerza un cálculo numérico.")
                st.success(f"**Moda (Mo): {moda}** — Mayor frecuencia absoluta ({f_moda} de {n}, {f_moda/n*100:.2f}%).")

with tab_caso_b:
    edades = db["edades"]
    s_ed = pd.Series(edades)
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.markdown('<div class="kpi-box"><div class="kpi-title">Media (x̄)</div><div class="kpi-val">33.10</div></div>', unsafe_allow_html=True)
    k2.markdown('<div class="kpi-box"><div class="kpi-title">Mediana (Me)</div><div class="kpi-val">32.00</div></div>', unsafe_allow_html=True)
    k3.markdown('<div class="kpi-box"><div class="kpi-title">Moda (Mo)</div><div class="kpi-val">27.00</div></div>', unsafe_allow_html=True)
    k4.markdown('<div class="kpi-box"><div class="kpi-title">RIC (Q3−Q1)</div><div class="kpi-val">11.82</div></div>', unsafe_allow_html=True)
    k5.markdown('<div class="kpi-box"><div class="kpi-title">Varianza (s²)</div><div class="kpi-val">61.53</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    fig_box = px.box(x=edades, points="all", labels={"x": "Edad (años)"}, title="Diagrama de Caja (Boxplot) y Dispersión de Edades (n = 51)")
    fig_box.update_traces(marker_color="#2563EB", line_color="#1E3A8A")
    fig_box.update_layout(height=230, margin=dict(l=10, r=10, t=35, b=10))
    st.plotly_chart(fig_box, width="stretch")

    cb1, cb2 = st.columns([1, 1.3])
    with cb1:
        st.markdown("#### 1 y 2. Datos Individuales y Ordenados")
        df_ind = pd.DataFrame({"Persona": [f"Persona {i}" for i in range(1, 52)], "Edad (xᵢ)": edades, "Ordenado": sorted(edades)})
        st.dataframe(df_ind, hide_index=True, width="stretch", height=320)
    with cb2:
        st.markdown("#### 3. Tabla de Frecuencias (No Agrupados)")
        vc = s_ed.value_counts().sort_index().reset_index()
        vc.columns = ["Edad (xᵢ)", "fᵢ"]
        vc["hᵢ"] = (vc["fᵢ"]/51).round(4)
        vc["Porcentaje"] = (vc["fᵢ"]/51*100).round(2).astype(str) + "%"
        vc["Fᵢ"] = vc["fᵢ"].cumsum()
        vc["xᵢ·fᵢ"] = vc["Edad (xᵢ)"] * vc["fᵢ"]
        st.dataframe(vc, hide_index=True, width="stretch", height=320)

    st.divider()
    cb3, cb4 = st.columns(2)
    with cb3:
        st.markdown("#### 5. Posición — Datos No Agrupados")
        st.dataframe(pd.DataFrame({
            "Medida": ["Q1", "Q2", "Q3", "D5", "P25", "P50", "P75"],
            "Posición": list((13, 26, 39, 26, 13, 26, 39)),
"Resultado": ["27.00", "32.00", "38.00", "32.00", "27.00", "32.00", "38.00"]
}), hide_index=True, width="stretch")
with cb4:
    st.markdown("#### 6. Datos Agrupados en Intervalos (c = 5)")
    st.dataframe(pd.DataFrame(db["intervalos"]), hide_index=True, width="stretch")
    cb5, cb6 = st.columns(2)
    with cb5:
        st.markdown("#### 7. Posición Agrupada y Atípicos (Tukey)")
        st.dataframe(pd.DataFrame({
            "Medida": ["Media agrupada", "Q1 = P25", "Q2 = P50", "Q3 = P75", "RIC", "Límite inferior", "Límite superior"],
            "Posición kN/100": ["—", "12.75", "25.50", "38.25", "—", "—", "—"],
            "Resultado": ["33.08", "26.71", "32.00", "38.53", "11.82", "8.99", "56.25"]
        }), hide_index=True, width="stretch")
    with cb6:
        st.markdown("#### 8. Deciles Agrupados (D1 a D9)")
        st.dataframe(pd.DataFrame({
            "Decil": [f"D{i}" for i in range(1, 10)],
            "Posición kN/100": ["5.10", "10.20", "15.30", "20.40", "25.50", "30.60", "35.70", "40.80", "45.90"],
            "Resultado": ["23.14", "25.73", "27.69", "29.68", "32.00", "34.32", "37.11", "40.17", "44.42"]
        }), hide_index=True, width="stretch")

    st.markdown("#### 9. Varianza Muestral — Desviaciones Individuales (s² = 61.5302)")
    media_ex = s_ed.mean()
    df_var = pd.DataFrame({
        "Persona": [f"Persona {i}" for i in range(1, 52)],
        "Edad (xᵢ)": edades, "xᵢ − x̄": (s_ed - media_ex).round(4), "(xᵢ − x̄)²": ((s_ed - media_ex)**2).round(4)
    })
    st.dataframe(df_var, hide_index=True, width="stretch", height=250)

with tab_simulador:
    st.subheader("🛠️ Simulador Completo: Análisis Descriptivo No Agrupado y Agrupado")
    col_in1, col_in2 = st.columns([2.2, 1])
    with col_in1:
        titulo_var = st.text_input("Nombre de la variable o pregunta:", value="Tiempo de respuesta del servidor (ms)")
        datos_txt = st.text_area("Ingresa los datos numéricos separados por comas:", value="22, 35, 28, 41, 24, 32, 27, 45, 21, 36, 29, 33, 25, 42, 31, 23, 38, 27, 34, 26, 30, 44, 37, 29, 52", height=85)
    with col_in2:
        st.info("💡 **Automatización:** El motor calcula automáticamente las tablas no agrupadas, construye los intervalos mediante la **Regla de Sturges** ($k = 1 + 3.322 \log_{10} N$) y genera el reporte Excel con gráficos.")

    try:
        vals = [float(x.strip()) for x in datos_txt.split(",") if x.strip() != ""]
        n_s = len(vals)
        if n_s >= 4:
            sv = pd.Series(vals)
            vals_ord = sorted(vals)
            media_s = sv.mean()
            mediana_s = sv.median()
            moda_s = sv.mode().values.item(0)
            var_s = sv.var(ddof=1)
            q1_na, q2_na, q3_na = np.percentile(vals, list((25, 50, 75)))

            # KPIs superiores
            k1, k2, k3, k4, k5 = st.columns(5)
            k1.markdown(f'<div class="kpi-box"><div class="kpi-title">Muestra (N)</div><div class="kpi-val">{n_s}</div></div>', unsafe_allow_html=True)
            k2.markdown(f'<div class="kpi-box"><div class="kpi-title">Media (x̄)</div><div class="kpi-val">{media_s:.2f}</div></div>', unsafe_allow_html=True)
            k3.markdown(f'<div class="kpi-box"><div class="kpi-title">Mediana (Me)</div><div class="kpi-val">{mediana_s:.2f}</div></div>', unsafe_allow_html=True)
            k4.markdown(f'<div class="kpi-box"><div class="kpi-title">Moda (Mo)</div><div class="kpi-val">{moda_s:.2f}</div></div>', unsafe_allow_html=True)
            k5.markdown(f'<div class="kpi-box"><div class="kpi-title">Varianza (s²)</div><div class="kpi-val">{var_s:.2f}</div></div>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

            # 1 y 3: Datos individuales + Tabla de Frecuencias No Agrupadas
            sc_a, sc_b = st.columns([1, 1.4])
            with sc_a:
                st.markdown("#### 1. Datos Individuales y Ordenados")
                df_s_ind = pd.DataFrame({"Registro": [f"Dato {i}" for i in range(1, n_s + 1)], "Valor (xᵢ)": vals, "Ordenado": vals_ord})
                st.dataframe(df_s_ind, hide_index=True, width="stretch", height=280)
            with sc_b:
                st.markdown("#### 2. Tabla de Frecuencias (No Agrupados)")
                df_s_freq = sv.value_counts().sort_index().reset_index()
                df_s_freq.columns = ["Valor (xᵢ)", "fᵢ"]
                df_s_freq["hᵢ"] = (df_s_freq["fᵢ"] / n_s).round(4)
                df_s_freq["Porcentaje"] = (df_s_freq["fᵢ"] / n_s * 100).round(2).astype(str) + "%"
                df_s_freq["Fᵢ"] = df_s_freq["fᵢ"].cumsum()
                df_s_freq["xᵢ·fᵢ"] = (df_s_freq["Valor (xᵢ)"] * df_s_freq["fᵢ"]).round(2)
                st.dataframe(df_s_freq, hide_index=True, width="stretch", height=280)

            # Construcción automática de intervalos (Regla de Sturges)
            k_int = max(3, int(round(1 + 3.322 * np.log10(n_s))))
            v_min, v_max = min(vals), max(vals)
            amp = max(1.0, np.ceil((v_max - v_min) / k_int))
            filas_ag, f_ac = [], 0
            lim_actual = np.floor(v_min)
            for i in range(k_int):
                ls_actual = lim_actual + amp
                if i == k_int - 1:
                    fi_c = sum(1 for x in vals if lim_actual <= x <= max(ls_actual, v_max))
                else:
                    fi_c = sum(1 for x in vals if lim_actual <= x < ls_actual)
                f_ac += fi_c
                xi_m = (lim_actual + ls_actual) / 2
                filas_ag.append({
                    "Intervalo": f"[{lim_actual:.1f} – {ls_actual:.1f})",
                    "Marca xᵢ": round(xi_m, 2), "fᵢ": fi_c, "Fᵢ": f_ac,
                    "xᵢ·fᵢ": round(xi_m * fi_c, 2), "Lᵢ": round(lim_actual, 2), "c": round(amp, 2)
                })
                lim_actual = ls_actual
            df_s_agrup = pd.DataFrame(filas_ag)

            def pk_sim(k_pct):
                pos = (k_pct * n_s) / 100
                for idx_r, row_r in df_s_agrup.iterrows():
                    if row_r["Fᵢ"] >= pos and row_r["fᵢ"] > 0:
                        f_ant = 0 if idx_r == 0 else df_s_agrup.loc[idx_r - 1, "Fᵢ"]
                        val_pk = row_r["Lᵢ"] + ((pos - f_ant) / row_r["fᵢ"]) * row_r["c"]
                        return round(pos, 2), round(val_pk, 2)
                return round(pos, 2), round(mediana_s, 2)

            _, q1_ag_s = pk_sim(25)
            _, q2_ag_s = pk_sim(50)
            _, q3_ag_s = pk_sim(75)
            ric_ag_s = round(q3_ag_s - q1_ag_s, 2)
            li_tukey = round(q1_ag_s - 1.5 * ric_ag_s, 2)
            ls_tukey = round(q3_ag_s + 1.5 * ric_ag_s, 2)
            atip_s = [v for v in vals if v < li_tukey or v > ls_tukey]

            st.divider()
            sc_c, sc_d = st.columns([1.3, 1])
            with sc_c:
                st.markdown("#### 3. Tabla de Datos Agrupados en Intervalos")
                st.dataframe(df_s_agrup, hide_index=True, width="stretch")
            with sc_d:
                st.markdown("#### 4. Posición Agrupada y Atípicos (Tukey)")
                df_s_pos = pd.DataFrame({
                    "Medida": ["Media agrupada", "Q1 (P25)", "Q2 (P50)", "Q3 (P75)", "RIC (Q3−Q1)", "Límite Inf. Tukey", "Límite Sup. Tukey"],
                    "Resultado": [round(df_s_agrup["xᵢ·fᵢ"].sum() / n_s, 2), q1_ag_s, q2_ag_s, q3_ag_s, ric_ag_s, li_tukey, ls_tukey]
                })
                st.dataframe(df_s_pos, hide_index=True, width="stretch")

            sc_e, sc_f = st.columns([1, 1.3])
            with sc_e:
                st.markdown("#### 5. Deciles Agrupados (D1 a D9)")
                df_s_dec = pd.DataFrame([{"Decil": f"D{d}", "Posición": pk_sim(d*10).item(0) if hasattr(pk_sim(d*10), "item") else pk_sim(d*10)[0], "Resultado": pk_sim(d*10)[1]} for d in range(1, 10)])
                st.dataframe(df_s_dec, hide_index=True, width="stretch", height=260)
            with sc_f:
                st.markdown("#### 6. Varianza — Desviaciones Individuales")
                df_s_var = pd.DataFrame({
                    "Registro": [f"Dato {i}" for i in range(1, n_s + 1)],
                    "Valor (xᵢ)": vals, "xᵢ − x̄": (sv - media_s).round(4), "(xᵢ − x̄)²": ((sv - media_s)**2).round(4)
                })
                st.dataframe(df_s_var, hide_index=True, width="stretch", height=260)

            if atip_s:
                st.error(f"🚨 Valores atípicos detectados fuera de [{li_tukey}, {ls_tukey}]: {atip_s}")
            else:
                st.success(f"✅ Sin valores atípicos fuera de los límites de Tukey [{li_tukey}, {ls_tukey}].")

            # Gráficos interactivos lado a lado (Histograma + Boxplot)
            cg1, cg2 = st.columns(2)
            with cg1:
                fig_hist = px.bar(df_s_agrup, x="Intervalo", y="fᵢ", text="fᵢ", title="Histograma de Frecuencias por Intervalo")
                fig_hist.update_traces(marker_color="#2563EB", textposition="outside")
                fig_hist.update_layout(height=300, margin=dict(l=10, r=10, t=35, b=10))
                st.plotly_chart(fig_hist, width="stretch")
            with cg2:
                fig_bx = px.box(x=vals, points="all", labels={"x": titulo_var}, title="Diagrama de Caja (Boxplot)")
                fig_bx.update_traces(marker_color="#2563EB", line_color="#1E3A8A")
                fig_bx.update_layout(height=300, margin=dict(l=10, r=10, t=35, b=10))
                st.plotly_chart(fig_bx, width="stretch")
            # Generar Excel Profesional Ordenado con Tablas y Gráficos
            import matplotlib.pyplot as plt
            out_xl = io.BytesIO()
            wb = xlsxwriter.Workbook(out_xl, {'in_memory': True})
            ws = wb.add_worksheet("Análisis Completo")

            f_tit = wb.add_format({'bold': True, 'font_size': 13, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
            f_sub = wb.add_format({'bold': True, 'font_size': 11, 'bg_color': '#D9E1F2', 'font_color': '#1F4E78', 'border': 1})
            f_hdr = wb.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
            f_cel = wb.add_format({'border': 1, 'align': 'center'})
            f_num = wb.add_format({'border': 1, 'align': 'right', 'num_format': '0.00'})

            ws.set_column('A:A', 22)
            ws.set_column('B:G', 14)
            ws.set_column('I:N', 12)

            ws.merge_range('A1:N1', f"REPORTE ESTADÍSTICO: {titulo_var.upper()}", f_tit)

            # Bloque 1: Tendencia Central y Dispersión (Filas 3-11)
            ws.merge_range('A3:B3', "1. TENDENCIA CENTRAL Y DISPERSIÓN", f_sub)
            ws.write(3, 0, "Indicador", f_hdr)
            ws.write(3, 1, "Resultado", f_hdr)
            resumen_xl = [
                ("Total de datos (N)", n_s), ("Media aritmética (x̄)", round(media_s, 4)),
                ("Mediana (Me)", round(mediana_s, 4)), ("Moda (Mo)", round(moda_s, 4)),
                ("Varianza muestral (s²)", round(var_s, 4)), ("Q1 Agrupado", q1_ag_s),
                ("Q3 Agrupado", q3_ag_s), ("RIC (Q3 − Q1)", ric_ag_s),
                ("Límite Inf. Tukey", li_tukey), ("Límite Sup. Tukey", ls_tukey)
            ]
            for idx_m, (nom_m, val_m) in enumerate(resumen_xl, start=4):
                ws.write(idx_m, 0, nom_m, f_cel)
                ws.write(idx_m, 1, val_m, f_num)

            # Bloque 2: Tabla de Intervalos Agrupados (Filas 16+)
            row_int = 16
            ws.merge_range(row_int, 0, row_int, 6, "2. TABLA DE DATOS AGRUPADOS EN INTERVALOS", f_sub)
            for c_i, col_name in enumerate(df_s_agrup.columns):
                ws.write(row_int + 1, c_i, col_name, f_hdr)
            for r_i, row_data in df_s_agrup.iterrows():
                for c_i, val_cell in enumerate(row_data):
                    ws.write(row_int + 2 + r_i, c_i, val_cell, f_cel if c_i == 0 else f_num)

            # Bloque 3: Deciles D1-D9 (Debajo de Intervalos)
            row_dec = row_int + len(df_s_agrup) + 4
            ws.merge_range(row_dec, 0, row_dec, 2, "3. DECILES AGRUPADOS (D1 - D9)", f_sub)
            for c_i, col_name in enumerate(df_s_dec.columns):
                ws.write(row_dec + 1, c_i, col_name, f_hdr)
            for r_i, row_data in df_s_dec.iterrows():
                for c_i, val_cell in enumerate(row_data):
                    ws.write(row_dec + 2 + r_i, c_i, val_cell, f_cel if c_i == 0 else f_num)

            # Bloque 4: Tabla de Frecuencias No Agrupadas (Columnas D-G, Filas 3+)
            ws.merge_range('D3:G3', "4. FRECUENCIAS NO AGRUPADAS", f_sub)
            cols_na = list(("Valor (xᵢ)", "fᵢ", "hᵢ", "Fᵢ"))
            for c_i, cname in enumerate(cols_na):
                ws.write(3, 3 + c_i, cname, f_hdr)
            for r_i, r_na in df_s_freq.iterrows():
                ws.write(4 + r_i, 3, r_na["Valor (xᵢ)"], f_num)
                ws.write(4 + r_i, 4, r_na["fᵢ"], f_cel)
                ws.write(4 + r_i, 5, r_na["hᵢ"], f_num)
                ws.write(4 + r_i, 6, r_na["Fᵢ"], f_cel)

            # Gráfico combinado (Histograma + Boxplot) incrustado en I3
            fig_m, (ax_h, ax_b) = plt.subplots(2, 1, figsize=(5.2, 4.2), dpi=130, gridspec_kw={'height_ratios': [2.5, 1]})
            ax_h.bar(df_s_agrup["Intervalo"], df_s_agrup["fᵢ"], color="#2563EB", edgecolor="#1E3A8A")
            ax_h.set_title(f"Distribución: {titulo_var}", fontsize=10, fontweight="bold")
            ax_h.tick_params(axis='x', rotation=25, labelsize=8)
            ax_b.boxplot(vals, vert=False, patch_artist=True, boxprops=dict(facecolor="#DBEAFE", color="#1D4ED8"), medianprops=dict(color="#DC2626", linewidth=2))
            ax_b.set_yticks([])
            ax_b.set_xlabel("Boxplot (Tukey)", fontsize=8)
            plt.tight_layout()
            buf_m = io.BytesIO()
            plt.savefig(buf_m, format="png", bbox_inches="tight")
            plt.close(fig_m)
            buf_m.seek(0)
            ws.insert_image('I3', 'graficos.png', {'image_data': buf_m})

            wb.close()
            st.download_button(
                label="📊 Descargar Reporte Completo en Excel (.xlsx)",
                data=out_xl.getvalue(),
                file_name="reporte_completo_modulo2.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch"
            )
        else:
            st.warning("⚠️ Ingresa al menos 4 números separados por comas para construir los intervalos.")
    except ValueError:
        st.error("❌ Asegúrate de ingresar únicamente números separados por comas.")
