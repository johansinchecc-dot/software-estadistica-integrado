import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import math
import io
import xlsxwriter

st.markdown("""
<style>
    .header-sim { border-radius: 14px; padding: 1.5rem 2rem; margin-bottom: 1.5rem; }
    .kpi-sim { border-radius: 12px; padding: 0.95rem; text-align: center; }
    .kpi-t { font-size: 0.76rem; font-weight: 700; text-transform: uppercase; }
    .kpi-v { font-size: 1.4rem; font-weight: 800; margin-top: 0.2rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header-sim"><span style="background:rgba(16,185,129,0.2); color:#6EE7B7; font-size:0.78rem; font-weight:700; padding:0.25rem 0.7rem; border-radius:6px; border:1px solid rgba(110,231,183,0.4);">MOTOR ANALÍTICO AUTÓNOMO • UNIDADES I, II, III Y IV</span><h1 style="margin:0.5rem 0 0.3rem 0; font-size:1.75rem;">🚀 Súper Simulador Estadístico Integrado</h1><p style="margin:0; font-size:0.96rem;">Plantea cualquier caso empresarial, tecnológico o académico, ingresa o sube tus datos y obtén la resolución completa de las 4 unidades.</p></div>', unsafe_allow_html=True)
# ==============================================================================
# BLOQUE 0: PLANTEAMIENTO DEL CASO Y CONSTRUCTOR DINÁMICO DE COLUMNAS
# ==============================================================================
with st.expander("⚙️ 1. Configurar Planteamiento del Caso y Estructura de Columnas", expanded=True):
    p_c1, p_c2 = st.columns(list((1.35, 1)))
    with p_c1:
        titulo_caso = st.text_input("Título del Estudio / Caso:", value="Análisis Estadístico de Rendimiento Operativo")
        unidad_obs = st.text_input("Unidad de Observación (¿Qué representa cada fila?):", value="Cada registro u observación de la muestra")
    with p_c2:
        n_pob = st.number_input("Población / Universo (N):", min_value=5, max_value=1000000, value=240, step=10)
        modo_ingreso = st.radio(
            "Modo de ingreso de datos:",
            ["Constructor de Columnas a Medida", "Subir Excel / CSV (.xlsx, .csv)", "Pegar desde Excel (Texto TSV/CSV)"],
            horizontal=True
        )

    if modo_ingreso == "Subir Excel / CSV (.xlsx, .csv)":
        archivo = st.file_uploader("Sube cualquier archivo (.xlsx o .csv) con las columnas de tu ejercicio:", type=["xlsx", "csv"])
        if archivo is not None:
            df_raw = pd.read_csv(archivo) if archivo.name.endswith(".csv") else pd.read_excel(archivo)
            df_raw = st.data_editor(df_raw, num_rows="dynamic", width="stretch", height=240)
        else:
            st.info("👆 Sube tu archivo Excel o CSV, o cambia a **Constructor de Columnas a Medida**.")
            st.stop()

    elif modo_ingreso == "Pegar desde Excel (Texto TSV/CSV)":
        st.caption("Copia tu tabla directamente desde Excel (incluyendo encabezados) con Ctrl+C y pégala aquí abajo:")
        txt_pegar = st.text_area(
            "Pegar tabla aquí:",
            value="ID\tHoras_Estudio\tNota_Final\tFaltas\tEstado\n1\t5\t12\t1\tAprobado\n2\t8\t15\t0\tAprobado\n3\t10\t17\t0\tAprobado\n4\t4\t11\t2\tObservado\n5\t7\t14\t1\tAprobado\n6\t12\t18\t0\tAprobado\n7\t6\t13\t1\tAprobado\n8\t3\t10\t2\tObservado\n9\t9\t16\t0\tAprobado\n10\t11\t17\t0\tAprobado",
            height=160
        )
        try:
            sep_char = "\t" if "\t" in txt_pegar else ","
            df_raw = pd.read_csv(io.StringIO(txt_pegar.strip()), sep=sep_char)
        except Exception:
            st.error("No se pudo leer la tabla pegada. Asegúrate de incluir la fila de encabezados.")
            st.stop()

    else:
        st.markdown("**Paso A: Define los nombres de las columnas de tu ejercicio** (separa por comas; puedes agregar o quitar las que quieras):")
        col_cfg1, col_cfg2, col_cfg3 = st.columns(list((2.2, 1.3, 0.8)))
        with col_cfg1:
            cols_num_str = st.text_input("Columnas Numéricas (separa con comas):", value="Usuarios, Latencia_ms, Descarga_Mbps, Incidencias")
        with col_cfg2:
            cols_cat_str = st.text_input("Columnas Categóricas (opcional):", value="Estado")
        with col_cfg3:
            n_filas_init = st.number_input("N.º de filas:", min_value=5, max_value=200, value=15, step=5)

        lista_num = [c.strip() for c in cols_num_str.split(",") if c.strip()]
        lista_cat = [c.strip() for c in cols_cat_str.split(",") if c.strip()]

        if len(lista_num) < 1:
            st.error("Escribe al menos 1 columna numérica.")
            st.stop()

        # Genera plantilla inicial editable con las columnas exactas que escribió el usuario
        rng_seed = np.random.default_rng(42)
        base_dict = {"ID": list(range(1, int(n_filas_init) + 1))}
        x_base = np.linspace(10, 35, int(n_filas_init)).round(0)
        for idx_c, nom_c in enumerate(lista_num):
            if idx_c == 0:
                base_dict[nom_c] = [int(v) for v in x_base]
            else:
                factor = 1.8 if idx_c == 1 else (0.5 if idx_c % 2 == 0 else 0.1)
                ruido = rng_seed.normal(0, 1.5, int(n_filas_init))
                base_dict[nom_c] = np.round(np.maximum(0, x_base * factor + ruido), 2).tolist()
        for nom_cat in lista_cat:
            base_dict[nom_cat] = ["Estable" if i % 3 != 0 else "Alerta" for i in range(int(n_filas_init))]

        st.markdown("**Paso B: Edita los datos directamente en la tabla (o pega encima desde Excel):**")
        df_raw = st.data_editor(pd.DataFrame(base_dict), num_rows="dynamic", width="stretch", height=240)

    # Mapeo flexible según las columnas disponibles en la tabla actual
    cols_num = [c for c in df_raw.select_dtypes(include=[np.number]).columns if c.lower() != "id"]
    cols_cat = list(df_raw.select_dtypes(exclude=[np.number]).columns)

    if len(cols_num) == 0:
        st.error("Tu tabla necesita al menos una columna con valores numéricos.")
        st.stop()
    if len(cols_num) == 1:
        # Si el ejercicio es univariado (1 sola columna numérica), crea un índice secuencial como X
        df_raw["Orden_X"] = range(1, len(df_raw) + 1)
        cols_num = ["Orden_X"] + cols_num

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        col_x = st.selectbox("Variable Independiente (X):", cols_num, index=0)
    with m2:
        col_y = st.selectbox("Variable Dependiente (Y):", cols_num, index=min(1, len(cols_num)-1))
    with m3:
        col_cnt = st.selectbox("Variable Conteo (Poisson λ):", cols_num, index=len(cols_num)-1)
    with m4:
        if cols_cat:
            col_cat = st.selectbox("Variable Categórica (Estado):", cols_cat, index=0)
        else:
            df_raw["Categoria_Auto"] = np.where(df_raw[col_y] > df_raw[col_y].median(), "Superior", "Normal")
            col_cat = "Categoria_Auto"


df = df_raw.dropna(subset=[col_x, col_y]).copy()
n_obs = len(df)
sx = df[col_x].astype(float)
sy = df[col_y].astype(float)

# Resumen KPI superior
k1, k2, k3, k4 = st.columns(4)
k1.markdown(f'<div class="kpi-sim"><div class="kpi-t">Población (N) / Muestra (n)</div><div class="kpi-v">{n_pob:,} / {n_obs}</div></div>', unsafe_allow_html=True)
k2.markdown(f'<div class="kpi-sim"><div class="kpi-t">Media {col_x} (X̄)</div><div class="kpi-v">{sx.mean():.2f}</div></div>', unsafe_allow_html=True)
k3.markdown(f'<div class="kpi-sim"><div class="kpi-t">Media {col_y} (Ȳ)</div><div class="kpi-v">{sy.mean():.2f}</div></div>', unsafe_allow_html=True)
r_val = float(np.corrcoef(sx, sy)[0, 1]) if n_obs > 1 and sx.std() > 0 and sy.std() > 0 else 0.0
k4.markdown(f'<div class="kpi-sim"><div class="kpi-t">Correlación Pearson (r)</div><div class="kpi-v">{r_val:.4f}</div></div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

tab_s1, tab_s2, tab_s3, tab_s4, tab_s5 = st.tabs([
    "📊 Unidad I: Descriptiva",
    "📈 Unidad II: Regresión",
    "🎲 Unidad III: Probabilidades",
    "🔔 Unidad IV: Distribuciones",
    "📥 Exportar Todo a Excel"
])

# ==============================================================================
# UNIDAD I: ANÁLISIS DESCRIPTIVO AUTOMÁTICO
# ==============================================================================
with tab_s1:
    st.markdown(f"### Unidad I: Análisis Descriptivo Completo — `{titulo_caso}`")
    var_u1 = st.radio("Seleccionar variable cuantitativa para tabla de frecuencias y gráficos:", [col_x, col_y], horizontal=True)
    sv = df[var_u1].astype(float)

    # Regla de Sturges y tabla agrupada automática
    rango_v = float(sv.max() - sv.min())
    k_sturges = max(3, int(math.ceil(1 + 3.322 * math.log10(n_obs))))
    amp = rango_v / k_sturges if rango_v > 0 else 1.0

    filas_f, f_acum = [], 0
    for i in range(k_sturges):
        li = sv.min() + i * amp
        ls = sv.min() + (i + 1) * amp
        fi = int(((sv >= li) & (sv <= ls)).sum()) if i == k_sturges - 1 else int(((sv >= li) & (sv < ls)).sum())
        f_acum += fi
        filas_f.append({
            "Clase": i + 1,
            "Intervalo": f"{li:.2f} – {ls:.2f}",
            "Lím. Inf.": round(li, 4),
            "Lím. Sup.": round(ls, 4),
            "Marca (xi)": round((li + ls) / 2, 4),
            "fi": fi,
            "hi": round(fi / n_obs, 4),
            "%": round((fi / n_obs) * 100, 2),
            "Fi": f_acum,
            "Hi": round(f_acum / n_obs, 4)
        })
    df_frec_s1 = pd.DataFrame(filas_f)

    # Cálculos Originales vs Agrupados
    media_orig = float(sv.mean())
    media_agrup = float((df_frec_s1["Marca (xi)"] * df_frec_s1["fi"]).sum() / n_obs)
    mediana_orig = float(sv.median())
    moda_orig = float(sv.mode().values.item(0))
    q1_v = float(np.quantile(sv, 0.25, method="weibull"))
    q2_v = float(np.quantile(sv, 0.50, method="weibull"))
    q3_v = float(np.quantile(sv, 0.75, method="weibull"))
    d1_v = float(np.quantile(sv, 0.10, method="weibull"))
    d9_v = float(np.quantile(sv, 0.90, method="weibull"))
    var_m = float(sv.var(ddof=1))
    std_m = float(sv.std(ddof=1))
    cv_m = (std_m / abs(media_orig)) * 100 if media_orig != 0 else 0.0

    c_u1a, c_u1b = st.columns(list((1.35, 1)))
    with c_u1a:
        st.markdown(f"**Tabla de Distribución de Frecuencias (Sturges $K = {k_sturges}$, Amplitud $A = {amp:.4f}$)**")
        st.dataframe(df_frec_s1, hide_index=True, width="stretch")
    with c_u1b:
        st.markdown("**Medidas de Tendencia Central, Posición y Dispersión**")
        df_med_s1 = pd.DataFrame({
            "Indicador": ["Media original (x̄)", "Media agrupada", "Mediana (Me)", "Moda (Mo)", "Cuartiles (Q1 | Q2 | Q3)", "Deciles (D1 | D9)", "Rango (R)", "Varianza muestral (s²)", "Desviación estándar (s)", "Coef. Variación (CV)"],
            "Resultado": [
                f"{media_orig:.4f}", f"{media_agrup:.4f}", f"{mediana_orig:.4f}", f"{moda_orig:.4f}",
                f"{q1_v:.2f} | {q2_v:.2f} | {q3_v:.2f}", f"{d1_v:.2f} | {d9_v:.2f}",
                f"{rango_v:.4f}", f"{var_m:.4f}", f"{std_m:.4f}", f"{cv_m:.2f}%"
            ]
        })
        st.dataframe(df_med_s1, hide_index=True, width="stretch")

    # Gráficos de la Unidad I
    g1, g2, g3 = st.columns(3)
    with g1:
        fig_h = px.bar(df_frec_s1, x="Intervalo", y="fi", text="fi", title=f"Histograma: {var_u1}")
        fig_h.update_traces(marker_color="#38BDF8", textposition="outside")
        fig_h.update_layout(height=270, margin=dict(l=10, r=10, t=35, b=10), bargap=0.02)
        st.plotly_chart(fig_h, width="stretch")
    with g2:
        fig_p = px.line(df_frec_s1, x="Marca (xi)", y="fi", markers=True, text="fi", title="Polígono de Frecuencias")
        fig_p.update_traces(line_color="#FBBF24", line_width=3, textposition="top center")
        fig_p.update_layout(height=270, margin=dict(l=10, r=10, t=35, b=10))
        st.plotly_chart(fig_p, width="stretch")
    with g3:
        vc_cat = df[col_cat].value_counts().reset_index()
        vc_cat.columns = ["Categoría", "Frecuencia"]
        fig_c = px.pie(vc_cat, names="Categoría", values="Frecuencia", hole=0.4, title=f"Distribución: {col_cat}")
        fig_c.update_layout(height=270, margin=dict(l=10, r=10, t=35, b=10))
        st.plotly_chart(fig_c, width="stretch")
 # ==============================================================================
# UNIDAD II: CORRELACIÓN Y REGRESIÓN LINEAL AUTOMÁTICA
# ==============================================================================
with tab_s2:
    st.markdown(f"### Unidad II: Correlación y Regresión Lineal (`{col_x}` $\\rightarrow$ `{col_y}`)")
    b1_u2, b0_u2 = np.polyfit(sx, sy, 1)
    r2_u2 = r_val ** 2
    y_est_u2 = b0_u2 + b1_u2 * sx
    res_u2 = sy - y_est_u2
    sse_u2 = float(np.sum(res_u2 ** 2))
    rmse_u2 = float(np.sqrt(sse_u2 / n_obs))

    st.latex(rf"r = {r_val:.4f} \quad | \quad R^2 = {r2_u2*100:.2f}\% \quad | \quad \hat{{Y}} = {b0_u2:.4f} + ({b1_u2:.4f})X \quad | \quad RMSE = {rmse_u2:.4f}")

    r_c1, r_c2 = st.columns(list((1.35, 1)))
    with r_c1:
        fig_reg_s2 = go.Figure()
        fig_reg_s2.add_trace(go.Scatter(x=sx, y=sy, mode="markers", name="Observaciones", marker=dict(color="#38BDF8", size=9)))
        xl_s2 = np.linspace(sx.min(), sx.max(), 100)
        fig_reg_s2.add_trace(go.Scatter(x=xl_s2, y=b0_u2 + b1_u2 * xl_s2, mode="lines", name=f"Ŷ = {b0_u2:.2f} + {b1_u2:.2f}X", line=dict(color="#FBBF24", width=3)))
        fig_reg_s2.update_layout(title=f"Dispersión y Recta Ajustada ({col_x} vs. {col_y})", xaxis_title=col_x, yaxis_title=col_y, height=320, margin=dict(l=10, r=10, t=40, b=10))
        st.plotly_chart(fig_reg_s2, width="stretch")

    with r_c2:
        with st.container(border=True):
            st.markdown("##### Predictor Interactivo (Interpolación vs. Extrapolación)")
            x_in = st.number_input(f"Ingresar valor de {col_x} (X):", value=float(round(sx.mean(), 2)), step=1.0)
            y_out = b0_u2 + b1_u2 * x_in
            st.metric(f"Estimación Ŷ ({col_y})", f"{y_out:.4f}")
            if sx.min() <= x_in <= sx.max():
                st.success(f"✅ **Interpolación válida:** Dentro del rango observado [{sx.min():.2f}, {sx.max():.2f}].")
            else:
                st.warning(f"⚠️ **Extrapolación:** Fuera del rango observado [{sx.min():.2f}, {sx.max():.2f}].")

    # Tabla de residuos y Regresión Múltiple automática
    df_res_s2 = pd.DataFrame({
        "Obs.": range(1, n_obs + 1),
        f"{col_x} (X)": sx.values,
        f"{col_y} (Y)": sy.values,
        "Estimada (Ŷ)": np.round(y_est_u2.values, 4),
        "Residuo (e)": np.round(res_u2.values, 4),
        "Residuo² (e²)": np.round((res_u2.values) ** 2, 4)
    })

    res_c1, res_c2 = st.columns(list((1.2, 1)))
    with res_c1:
        st.markdown("**Tabla Completa de Residuos ($e_i = Y_i - \hat{Y}_i$)**")
        st.dataframe(df_res_s2, hide_index=True, width="stretch", height=250)
    with res_c2:
        otras_x = [c for c in cols_num if c != col_y]
        if len(otras_x) >= 2:
            Xm = np.column_stack([np.ones(n_obs)] + [df[c].astype(float).values for c in otras_x])
            betas = np.linalg.lstsq(Xm, sy.values, rcond=None)[0]
            yp_m = Xm @ betas
            r2_m = 1 - (np.sum((sy.values - yp_m) ** 2) / np.sum((sy.values - sy.mean()) ** 2))
            st.markdown(f"**Regresión Lineal Múltiple ($R^2 = {r2_m*100:.2f}\\%$)**")
            st.dataframe(pd.DataFrame({
                "Variable": ["Intercepto (b₀)"] + otras_x,
                "Coeficiente": [round(float(b), 5) for b in betas]
            }), hide_index=True, width="stretch")
        else:
            fig_res_s2 = px.scatter(df_res_s2, x="Estimada (Ŷ)", y="Residuo (e)", title="Gráfico de Residuos")
            fig_res_s2.add_hline(y=0, line_dash="dash", line_color="#FBBF24")
            fig_res_s2.update_layout(height=250, margin=dict(l=10, r=10, t=35, b=10))
            st.plotly_chart(fig_res_s2, width="stretch")
 # ==============================================================================
# UNIDAD III: COMBINATORIA, PROBABILIDAD CONDICIONAL Y BAYES AUTOMÁTICO
# ==============================================================================
with tab_s3:
    st.markdown("### Unidad III: Análisis Combinatorio, Probabilidad Condicional y Bayes")
    u3_1, u3_2 = st.columns(2)
    with u3_1:
        with st.container(border=True):
            st.markdown("##### 1. Laboratorio Combinatorio")
            nc = st.number_input("Total de elementos (n):", min_value=2, max_value=30, value=min(10, n_obs), key="sim_nc")
            rc = st.number_input("Elementos seleccionados (r):", min_value=1, max_value=int(nc), value=min(3, int(nc)), key="sim_rc")
            st.dataframe(pd.DataFrame({
                "Técnica": ["Permutación total (n!)", f"Permutación parcial P({nc},{rc})", f"Permutación circular ({nc}-1)!", f"Combinación C({nc},{rc})"],
                "Resultado": [f"{math.factorial(int(nc)):,}", f"{math.perm(int(nc), int(rc)):,}", f"{math.factorial(int(nc)-1):,}", f"{math.comb(int(nc), int(rc)):,}"]
            }), hide_index=True, width="stretch")

    with u3_2:
        with st.container(border=True):
            st.markdown("##### 2. Probabilidad Empírica, Condicional y Teorema de Bayes")
            umb_x = st.number_input(f"Umbral Evento B ({col_x} >):", value=float(round(sx.median(), 2)), key="sim_ux")
            umb_y = st.number_input(f"Umbral Evento A ({col_y} >):", value=float(round(sy.median(), 2)), key="sim_uy")
            ev_a = sy > umb_y
            ev_b = sx > umb_x
            pa = float(ev_a.mean())
            pb = float(ev_b.mean())
            pab = float((ev_a & ev_b).mean())
            pa_dado_b = pab / pb if pb > 0 else 0.0
            pb_dado_a = (pa_dado_b * pb) / pa if pa > 0 else 0.0

            st.dataframe(pd.DataFrame({
                "Probabilidad": [f"P(A: {col_y} > {umb_y})", f"P(B: {col_x} > {umb_x})", "Intersección P(A ∩ B)", "Unión P(A ∪ B)", "Condicional P(A | B)", "Teorema de Bayes P(B | A)"],
                "Valor": [f"{pa*100:.2f}%", f"{pb*100:.2f}%", f"{pab*100:.2f}%", f"{(pa+pb-pab)*100:.2f}%", f"{pa_dado_b*100:.2f}%", f"{pb_dado_a*100:.2f}%"]
            }), hide_index=True, width="stretch")

# ==============================================================================
# UNIDAD IV: DISTRIBUCIONES DISCRETAS Y CONTINUAS PARAMETRIZADAS AL CASO
# ==============================================================================
with tab_s4:
    st.markdown("### Unidad IV: Distribuciones Binomial, Poisson, Uniforme y Normal (Z)")
    cat_obj = df[col_cat].value_counts().index[-1]
    p_emp = float((df[col_cat] == cat_obj).mean())
    lam_emp = float(df[col_cnt].astype(float).mean())
    mu_emp = float(sy.mean())
    sd_emp = float(sy.std(ddof=1))

    d1, d2, d3 = st.columns(3)
    with d1:
        with st.container(border=True):
            st.markdown(f"##### 1. Binomial (`{col_cat} = {cat_obj}`)")
            nb = st.number_input("Ensayos (n):", 1, 50, 8, key="s4_nb")
            xb = st.number_input("Éxitos (x):", 0, int(nb), min(2, int(nb)), key="s4_xb")
            pr_bin = math.comb(int(nb), int(xb)) * (p_emp ** xb) * ((1 - p_emp) ** (nb - xb))
            st.metric(f"P(X = {xb} | p = {p_emp:.4f})", f"{pr_bin*100:.2f}%")
            st.caption(f"μ = **{nb*p_emp:.2f}** | σ = **{math.sqrt(nb*p_emp*(1-p_emp)):.4f}**")

    with d2:
        with st.container(border=True):
            st.markdown(f"##### 2. Poisson (`{col_cnt}`)")
            xp = st.number_input("Eventos deseados (x):", 0, 30, 2, key="s4_xp")
            pr_poi = (math.exp(-lam_emp) * (lam_emp ** xp)) / math.factorial(int(xp))
            st.metric(f"P(X = {xp} | λ = {lam_emp:.4f})", f"{pr_poi*100:.2f}%")
            st.caption(f"μ = σ² = **{lam_emp:.4f}** | σ = **{math.sqrt(lam_emp):.4f}**")

    with d3:
        with st.container(border=True):
            st.markdown(f"##### 3. Normal Estándar Z (`{col_y}`)")
            xv = st.number_input(f"Valor X de {col_y}:", value=float(round(mu_emp + 0.5*sd_emp, 2)), key="s4_xv")
            zv = (xv - mu_emp) / sd_emp if sd_emp > 0 else 0.0
            pz = 0.5 * (1 + math.erf(zv / math.sqrt(2)))
            st.metric(f"Z = {zv:.4f}", f"P(X ≤ {xv}) = {pz*100:.2f}%")
            st.caption(f"P(X > {xv}) = **{(1-pz)*100:.2f}%**")

# ==============================================================================
# PESTAÑA 5: EXPORTACIÓN EJECUTIVA INTEGRADA DE LAS 4 UNIDADES (.XLSX)
# ==============================================================================
with tab_s5:
    st.markdown("### 📥 Exportar Reporte Ejecutivo Completo (Unidades I, II, III y IV)")
    st.caption("Incluye 5 hojas estructuradas con formato profesional, tablas completas y gráfico incrustado.")

    buf_sim = io.BytesIO()
    wb = xlsxwriter.Workbook(buf_sim, {'in_memory': True})

    # Estilos institucionales
    f_tit = wb.add_format({'bold': True, 'font_size': 13, 'bg_color': '#0F172A', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_hdr = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#1D4ED8', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_cel = wb.add_format({'font_size': 10, 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_izq = wb.add_format({'font_size': 10, 'align': 'left', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_tot = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#DBEAFE', 'font_color': '#1E3A8A', 'align': 'center', 'valign': 'vcenter', 'border': 1})

    def escribir_tabla_formateada(ws, titulo, df_tabla, ancho_col=16):
        n_cols = len(df_tabla.columns)
        ws.set_row(0, 28)
        ws.set_column(0, max(0, n_cols - 1), ancho_col)
        if n_cols > 1:
            ws.merge_range(0, 0, 0, n_cols - 1, titulo, f_tit)
        else:
            ws.write(0, 0, titulo, f_tit)
        ws.write_row(2, 0, list(df_tabla.columns), f_hdr)
        for r_idx in range(len(df_tabla)):
            fila_vals = [None if pd.isna(v) else v for v in df_tabla.iloc[r_idx]]
            ws.write_row(3 + r_idx, 0, fila_vals, f_cel)

    # Hoja 1: Base de Datos
    ws1 = wb.add_worksheet("1. Base_Datos")
    escribir_tabla_formateada(ws1, f"BASE DE DATOS: {titulo_caso.upper()} (N = {n_pob}, n = {n_obs})", df, 16)

    # Hoja 2: Unidad I — Tabla de Frecuencias + Gráfico Histograma
    ws2 = wb.add_worksheet("2. Unidad_I_Frecuencias")
    escribir_tabla_formateada(ws2, f"UNIDAD I — DISTRIBUCIÓN DE FRECUENCIAS ({var_u1.upper()})", df_frec_s1, 14)
    chart_s = wb.add_chart({'type': 'column'})
    chart_s.add_series({
        'name': 'Frecuencia (fi)',
        'categories': ['2. Unidad_I_Frecuencias', 3, 1, 2 + len(df_frec_s1), 1],
        'values': ['2. Unidad_I_Frecuencias', 3, 5, 2 + len(df_frec_s1), 5],
        'fill': {'color': '#2563EB'},
        'data_labels': {'value': True}
    })
    chart_s.set_title({'name': f'Histograma de {var_u1} (n = {n_obs})'})
    chart_s.set_x_axis({'name': 'Intervalos de Clase'})
    chart_s.set_y_axis({'name': 'Frecuencia Absoluta (fi)'})
    chart_s.set_legend({'none': True})
    ws2.insert_chart(f'B{5 + len(df_frec_s1)}', chart_s, {'x_scale': 1.4, 'y_scale': 1.15})

    # Hoja 3: Unidad I — Medidas Estadísticas
    ws3 = wb.add_worksheet("3. Unidad_I_Medidas")
    escribir_tabla_formateada(ws3, f"UNIDAD I — MEDIDAS DESCRIPTIVAS ({var_u1.upper()})", df_med_s1, 28)

    # Hoja 4: Unidad II — Regresión y Residuos
    ws4 = wb.add_worksheet("4. Unidad_II_Regresion")
    escribir_tabla_formateada(ws4, f"UNIDAD II — REGRESIÓN LINEAL Y RESIDUOS ({col_x} vs. {col_y})", df_res_s2, 18)

    # Hoja 5: Unidades II, III y IV — Resumen Ejecutivo Consolidado
    ws5 = wb.add_worksheet("5. Resumen_4_Unidades")
    ws5.set_row(0, 28)
    ws5.set_column('A:A', 36)
    ws5.set_column('B:B', 28)
    ws5.set_column('C:C', 44)
    ws5.merge_range('A1:C1', "RESUMEN EJECUTIVO INTEGRADO — UNIDADES I, II, III Y IV", f_tit)
    ws5.write_row(2, 0, ["Unidad y Modelo", "Resultado Calculado", "Detalle / Parámetros"], f_hdr)

    resumen_exec = [
        ("Unidad I: Media y Desv. Estándar", f"x̄ = {media_orig:.4f} | s = {std_m:.4f}", f"Variable analizada: {var_u1} (CV = {cv_m:.2f}%)."),
        ("Unidad II: Correlación de Pearson (r)", f"r = {r_val:.4f}", f"Relación lineal entre {col_x} y {col_y} (R² = {r2_u2*100:.2f}%)."),
        ("Unidad II: Ecuación de Regresión Simple", f"Ŷ = {b0_u2:.4f} + ({b1_u2:.4f})X", f"Error cuadrático medio RMSE = {rmse_u2:.4f}."),
        ("Unidad III: Probabilidad Condicional P(A|B)", f"{pa_dado_b*100:.2f}%", f"P({col_y} > {umb_y} | {col_x} > {umb_x})."),
        ("Unidad III: Teorema de Bayes P(B|A)", f"{pb_dado_a*100:.2f}%", f"Probabilidad posterior P({col_x} > {umb_x} | {col_y} > {umb_y})."),
        ("Unidad IV: Distribución Binomial", f"P(X = {xb}) = {pr_bin*100:.2f}%", f"Ensayos n = {nb}, p empírico = {p_emp:.4f} ({col_cat} = {cat_obj})."),
        ("Unidad IV: Distribución de Poisson", f"P(X = {xp}) = {pr_poi*100:.2f}%", f"Tasa promedio λ = {lam_emp:.4f} ({col_cnt})."),
        ("Unidad IV: Distribución Normal (Z)", f"Z = {zv:.4f} → P(X ≤ {xv}) = {pz*100:.2f}%", f"Parámetros: μ = {mu_emp:.4f}, σ = {sd_emp:.4f} ({col_y}).")
    ]
    for r_i, (u_nom, u_res, u_det) in enumerate(resumen_exec):
        ws5.write(3 + r_i, 0, u_nom, f_izq)
        ws5.write(3 + r_i, 1, u_res, f_tot)
        ws5.write(3 + r_i, 2, u_det, f_izq)

    wb.close()

    st.download_button(
        label="📊 Descargar Informe Ejecutivo Profesional (5 Hojas Formateadas .xlsx)",
        data=buf_sim.getvalue(),
        file_name="Reporte_Ejecutivo_Simulador_4_Unidades.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        width="stretch"
    )
