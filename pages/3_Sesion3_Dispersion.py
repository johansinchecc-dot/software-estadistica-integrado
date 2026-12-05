import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from graficos import estilizar_matplotlib, estilizar_plotly, obtener_paleta
import plotly.express as px
import json
import io
import xlsxwriter
import matplotlib.pyplot as plt

st.markdown("""
<style>
    .header-module { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 14px; padding: 1.5rem 2rem; margin-bottom: 1.5rem; box-shadow: 0 2px 8px rgba(0,0,0,0.03); }
    .stat-card { background-color: #FFFFFF; border: 1px solid #E2E8F0; border-top: 4px solid #2563EB; border-radius: 10px; padding: 1.3rem; margin-bottom: 1rem; box-shadow: 0 2px 6px rgba(0,0,0,0.02); height: 100%; }
    .stat-card h4 { margin: 0 0 0.5rem 0; color: #0F172A; font-size: 1.05rem; }
    .stat-card p { margin: 0; color: #475569; font-size: 0.93rem; line-height: 1.55; }
    .kpi-box { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 1rem; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.02); }
    .kpi-title { font-size: 0.78rem; color: #64748B; font-weight: 700; text-transform: uppercase; }
    .kpi-val { font-size: 1.45rem; color: #1E3A8A; font-weight: 800; margin-top: 0.2rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header-module"><span style="background:#EFF6FF; color:#2563EB; font-size:0.78rem; font-weight:700; padding:0.25rem 0.7rem; border-radius:6px;">MÓDULO 03</span><h1 style="margin:0.5rem 0 0.3rem 0; font-size:1.9rem; color:#0F172A;">Medidas de Dispersión o Variabilidad</h1><p style="margin:0; color:#64748B; font-size:0.98rem;">Cuantificación de la propagación respecto al centro, representatividad de la media, homogeneidad y comparación relativa.</p></div>', unsafe_allow_html=True)

with open("datos/sesion3.json", "r", encoding="utf-8") as f:
    db3 = json.load(f)

tab_teoria, tab_caso, tab_simulador = st.tabs([
    "📚 Marco Teórico Fundamentado",
    "📊 Caso Práctico (n = 380 Postulantes)",
    "🛠️ Simulador de Dispersión Agrupada"
])

with tab_teoria:
    st.subheader("1. Importancia Metodológica del Estudio de la Dispersión")
    st.markdown("""
    Una medida de localización central (como la media $\\bar{x}$ o la mediana $Me$) resume únicamente el centro de gravedad de los datos, pero **no informa cuán concentrados o extendidos están los valores individuales**. Estudiar la dispersión responde a tres objetivos analíticos fundamentales:
    * **Validar la representatividad de la media:** Una dispersión pequeña indica que los datos se acumulan próximos a $\\bar{x}$ (alta representatividad); una dispersión grande advierte que la media no es confiable como resumen único.
    * **Evaluar riesgo, estabilidad y consistencia:** En procesos operativos o evaluaciones, menor dispersión implica mayor homogeneidad y previsibilidad.
    * **Comparar dos o más distribuciones:** Permite contrastar el grado de propagación entre grupos distintos, incluso si poseen medias iguales o unidades de medida diferentes.
    """)

    # SVG Comparativo: Baja Dispersión vs Alta Dispersión con la misma Media
    st.markdown('<div style="background:#FFF; border:1px solid #E2E8F0; border-radius:14px; padding:1.2rem; text-align:center;"><svg width="100%" height="180" viewBox="0 0 700 180" xmlns="http://w3.org"><text x="175" y="20" text-anchor="middle" fill="#059669" font-size="12" font-weight="bold">Baja Dispersión (Alta Homogeneidad)</text><line x1="30" y1="140" x2="320" y2="140" stroke="#94A3B8" stroke-width="1.5"/><path d="M 105 140 C 135 140, 150 32, 175 32 C 200 32, 215 140, 245 140" fill="#D1FAE5" stroke="#059669" stroke-width="2.5"/><line x1="175" y1="28" x2="175" y2="145" stroke="#DC2626" stroke-width="2" stroke-dasharray="4 3"/><text x="175" y="162" text-anchor="middle" fill="#334155" font-size="11">Media μ idéntica — Datos agrupados cerca del centro</text><text x="525" y="20" text-anchor="middle" fill="#D97706" font-size="12" font-weight="bold">Alta Dispersión (Baja Representatividad de x̄)</text><line x1="380" y1="140" x2="670" y2="140" stroke="#94A3B8" stroke-width="1.5"/><path d="M 390 140 C 440 140, 475 82, 525 82 C 575 82, 610 140, 660 140" fill="#FEF3C7" stroke="#D97706" stroke-width="2.5"/><line x1="525" y1="28" x2="525" y2="145" stroke="#DC2626" stroke-width="2" stroke-dasharray="4 3"/><text x="525" y="162" text-anchor="middle" fill="#334155" font-size="11">Misma Media μ — Datos muy extendidos y heterogéneos</text></svg></div>', unsafe_allow_html=True)

    st.divider()
    st.subheader("2. Medidas Absolutas de Dispersión")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="stat-card"><h4>📏 Rango o Amplitud Total (R)</h4><p>Diferencia directa entre el valor máximo y el mínimo observados. Es muy utilizado en <b>Control Estadístico de Procesos (CEP)</b> por su rapidez de cálculo, aunque su principal debilidad es depender exclusivamente de los dos valores extremos ignorando la densidad interna.</p></div>', unsafe_allow_html=True)
        st.latex(r"R = X_{\max} - X_{\min}")

        st.markdown('<div class="stat-card" style="border-top-color:#0EA5E9;"><h4>📐 Varianza Poblacional (σ²) y Muestral (S²)</h4><p>Es la media aritmética de las desviaciones respecto a la media elevadas al cuadrado. Elevar al cuadrado evita que las desviaciones positivas y negativas se cancelen entre sí y penaliza los alejamientos grandes. <b>Limitación:</b> Expresa el resultado en <i>unidades al cuadrado</i> (ej. puntos² o libras²), dificultando la interpretación directa.</p></div>', unsafe_allow_html=True)
        st.latex(r"\sigma^2 = \frac{\sum (X_i - \mu)^2 f_i}{N} \qquad | \qquad S^2 = \frac{\sum (X_i - \bar{x})^2 f_i}{n - 1}")

    with c2:
        st.markdown('<div class="stat-card" style="border-top-color:#10B981;"><h4>🎯 Desviación Típica o Estándar (σ y S)</h4><p>Es la raíz cuadrada positiva de la varianza. Restaura la medida de variabilidad a las <b>mismas unidades originales</b> de los datos, convirtiéndose en el indicador absoluto más utilizado. Solo debe emplearse cuando la <b>Media Aritmética</b> es la medida de tendencia central elegida, y siempre cumple <i>S ≥ 0</i> (es 0 solo si todos los datos son iguales).</p></div>', unsafe_allow_html=True)
        st.latex(r"S = \sqrt{S^2}")

        st.markdown('<div class="stat-card" style="border-top-color:#F59E0B;"><h4>⚖️ Coeficiente de Variación o Variabilidad (CV)</h4><p>Medida de <b>dispersión relativa adimensional</b> que expresa la desviación estándar como porcentaje de la media. Elimina las unidades de medida, permitiendo comparar objetivamente la estabilidad entre variables con distintas escalas o magnitudes.</p></div>', unsafe_allow_html=True)
        st.latex(r"CV = \left( \frac{S}{\bar{x}} \right) \times 100")

    st.divider()
    st.subheader("3. Escala de Interpretación del Coeficiente de Variación (CV)")
    df_escala_cv = pd.DataFrame({
        "Rango del Coeficiente de Variación (CV)": ["Igual a 0%", "Mayor de 0% hasta 20%", "Mayor de 20% hasta 60%", "Mayor de 60% hasta 90%", "Mayor de 90%"],
        "Grado de Variabilidad": ["Nula", "Baja", "Moderada", "Alta", "Muy alta"],
        "Nivel de Estabilidad / Homogeneidad": ["Muy alta (datos idénticos)", "Alta (media muy representativa)", "Moderada (dispersión aceptable)", "Baja (alta heterogeneidad)", "Nula (media no representativa)"]
    })
    st.dataframe(df_escala_cv, hide_index=True, width="stretch")
with tab_caso:
    st.subheader(f"Caso Aplicado: {db3['titulo_caso']}")
    filas_c = []
    n_tot = sum(x["fi"] for x in db3["intervalos"])
    sum_xifi = sum(((x["li"] + x["ls"]) / 2) * x["fi"] for x in db3["intervalos"])
    media_c = sum_xifi / n_tot

    sum_desv2_fi = 0
    for x in db3["intervalos"]:
        xi = (x["li"] + x["ls"]) / 2
        xifi = xi * x["fi"]
        desv = xi - media_c
        desv2 = desv ** 2
        desv2_fi = desv2 * x["fi"]
        sum_desv2_fi += desv2_fi
        filas_c.append({
            "Lím. Inf.": x["li"], "Lím. Sup.": x["ls"], "fᵢ": x["fi"],
            "Marca Xᵢ": round(xi, 2), "Xᵢ·fᵢ": round(xifi, 2),
            "(Xᵢ − X̄)": round(desv, 2), "(Xᵢ − X̄)²": round(desv2, 2), "(Xᵢ − X̄)²·fᵢ": round(desv2_fi, 2)
        })

    var_c = sum_desv2_fi / n_tot
    desv_c = np.sqrt(var_c)
    cv_c = (desv_c / media_c) * 100
    rango_c = 29 - 6

    k1, k2, k3, k4, k5 = st.columns(5)
    k1.markdown(f'<div class="kpi-box"><div class="kpi-title">Rango (R)</div><div class="kpi-val">{rango_c} pts</div></div>', unsafe_allow_html=True)
    k2.markdown(f'<div class="kpi-box"><div class="kpi-title">Media (X̄)</div><div class="kpi-val">{media_c:.2f}</div></div>', unsafe_allow_html=True)
    k3.markdown(f'<div class="kpi-box"><div class="kpi-title">Varianza (S²)</div><div class="kpi-val">{var_c:.2f}</div></div>', unsafe_allow_html=True)
    k4.markdown(f'<div class="kpi-box"><div class="kpi-title">Desv. Est. (S)</div><div class="kpi-val">{desv_c:.2f}</div></div>', unsafe_allow_html=True)
    k5.markdown(f'<div class="kpi-box"><div class="kpi-title">Coef. Var. (CV)</div><div class="kpi-val">{cv_c:.2f}%</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    st.dataframe(pd.DataFrame(filas_c), hide_index=True, width="stretch")

    cc1, cc2 = st.columns([1.4, 1])
    with cc1:
        etiquetas_c = [f"{x['li']}–{x['ls']}" for x in db3["intervalos"]]
        marcas_c = [(x["li"] + x["ls"]) / 2 for x in db3["intervalos"]]
        frecs_c = [x["fi"] for x in db3["intervalos"]]
        fig_c = go.Figure()
        fig_c.add_trace(go.Bar(x=marcas_c, y=frecs_c, text=frecs_c, textposition="outside", marker_color="#2563EB", name="Postulantes (fᵢ)"))
        fig_c.add_vrect(x0=media_c - desv_c, x1=media_c + desv_c, fillcolor="#F59E0B", opacity=0.2, line_width=0, annotation_text="Banda X̄ ± S")
        fig_c.add_vline(x=media_c, line_width=2.5, line_dash="dash", line_color="#DC2626", annotation_text=f"Media ({media_c:.2f})")
        fig_c.update_layout(title="Distribución de Puntajes y Banda ±1 Desviación Estándar", xaxis=dict(tickvals=marcas_c, ticktext=etiquetas_c, title="Puntaje"), yaxis=dict(range=list((0, 118)), title="Frecuencia (fᵢ)"), height=320, margin=dict(l=10, r=10, t=40, b=10), showlegend=False)
        st.plotly_chart(fig_c, width="stretch")

    with cc2:
        st.info(f"**Sumatorias Verificadas:**\n* $\\Sigma f_i = {n_tot}$\n* $\\Sigma (X_i \\cdot f_i) = {sum_xifi:.0f}$\n* $\\Sigma (X_i - \\bar{{X}})^2 f_i = {sum_desv2_fi:.2f}$")
        st.success(f"**Diagnóstico de Variabilidad:** Con un **CV = {cv_c:.2f}%** (ubicado en el rango de 20% a 60%), la distribución presenta **variabilidad moderada y estabilidad moderada** alrededor de la media de {media_c:.2f} puntos.")
        st.markdown("#### Comparativa de Referencia (CV)")
        st.dataframe(pd.DataFrame(db3["comparativa_cv"]), hide_index=True, width="stretch")
with tab_simulador:
    st.subheader("🛠️ Simulador Interactivo de Dispersión para Datos Agrupados")
    st.markdown("Edita los intervalos y frecuencias directamente en la tabla o agrega nuevas filas para calcular Rango, Varianza, Desviación Estándar, Coeficiente de Variación y descargar el reporte en Excel.")

    col_s1, col_s2 = st.columns([1.4, 1])
    with col_s1:
        nombre_estudio = st.text_input("Título del ejercicio o variable:", value="Calificaciones de Evaluación Técnica")
        df_base = pd.DataFrame({
            "Lím. Inferior": [10.0, 20.0, 30.0, 40.0, 50.0],
            "Lím. Superior": [19.0, 29.0, 39.0, 49.0, 59.0],
            "Frecuencia (fi)": [8, 15, 24, 12, 6]
        })
        df_edit = st.data_editor(df_base, num_rows="dynamic", width="stretch")

    with col_s2:
        tipo_divisor = st.radio(
            "Fórmula de Varianza a aplicar:",
            ["Poblacional / Total (Divisor N)", "Muestral Insesgada (Divisor n − 1)"],
            index=0
        )
        st.info("💡 **Guía:** Usa divisor **N** cuando analices el total de registros cerrados (como en el ejercicio de clase) y **n − 1** cuando estimes a partir de una muestra.")

    df_clean = df_edit.dropna()
    df_clean = df_clean[df_clean["Frecuencia (fi)"] > 0]

    if len(df_clean) >= 2:
        n_sim = float(df_clean["Frecuencia (fi)"].sum())
        marcas_sim = (df_clean["Lím. Inferior"] + df_clean["Lím. Superior"]) / 2
        xifi_sim = marcas_sim * df_clean["Frecuencia (fi)"]
        media_sim = float(xifi_sim.sum() / n_sim)

        desv_sim = marcas_sim - media_sim
        desv2_sim = desv_sim ** 2
        desv2_fi_sim = desv2_sim * df_clean["Frecuencia (fi)"]
        suma_cuad_sim = float(desv2_fi_sim.sum())

        divisor = n_sim if "Total" in tipo_divisor else (n_sim - 1)
        var_sim = suma_cuad_sim / divisor
        std_sim = float(np.sqrt(var_sim))
        cv_sim = (std_sim / media_sim) * 100 if media_sim != 0 else 0.0
        rango_sim = float(df_clean["Lím. Superior"].max() - df_clean["Lím. Inferior"].min())

        if cv_sim == 0:
            diag_cv = "Nula (Estabilidad Muy Alta)"
        elif cv_sim <= 20:
            diag_cv = "Baja (Estabilidad Alta)"
        elif cv_sim <= 60:
            diag_cv = "Moderada (Estabilidad Moderada)"
        elif cv_sim <= 90:
            diag_cv = "Alta (Estabilidad Baja)"
        else:
            diag_cv = "Muy Alta (Estabilidad Nula)"

        df_tabla_res = pd.DataFrame({
            "Lím. Inf.": df_clean["Lím. Inferior"],
            "Lím. Sup.": df_clean["Lím. Superior"],
            "fᵢ": df_clean["Frecuencia (fi)"].astype(int),
            "Marca Xᵢ": marcas_sim.round(2),
            "Xᵢ·fᵢ": xifi_sim.round(2),
            "(Xᵢ − X̄)": desv_sim.round(2),
            "(Xᵢ − X̄)²": desv2_sim.round(2),
            "(Xᵢ − X̄)²·fᵢ": desv2_fi_sim.round(2)
        })

        st.markdown("### 📊 Tabla de Cálculo Completo y Resultados")
        st.dataframe(df_tabla_res, hide_index=True, width="stretch")

        m1, m2, m3, m4, m5 = st.columns(5)
        m1.metric("Rango (R)", f"{rango_sim:.2f}")
        m2.metric("Media (X̄)", f"{media_sim:.2f}")
        m3.metric("Varianza (S²)", f"{var_sim:.2f}")
        m4.metric("Desv. Estándar (S)", f"{std_sim:.2f}")
        m5.metric("Coef. Variación (CV)", f"{cv_sim:.2f}%")
        st.success(f"**Interpretación Automática del CV ({cv_sim:.2f}%):** Variabilidad **{diag_cv}**.")

        # Exportar a Excel (.xlsx) Ordenado con Tabla y Gráfico
        out_xl3 = io.BytesIO()
        wb3 = xlsxwriter.Workbook(out_xl3, {'in_memory': True})
        ws3 = wb3.add_worksheet("Dispersión")

        f_tit = wb3.add_format({'bold': True, 'font_size': 13, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
        f_hdr = wb3.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
        f_cel = wb3.add_format({'border': 1, 'align': 'right', 'num_format': '0.00'})
        f_int = wb3.add_format({'border': 1, 'align': 'center'})
        f_tot = wb3.add_format({'bold': True, 'bg_color': '#D9E1F2', 'border': 1, 'align': 'right', 'num_format': '0.00'})
        f_lbl = wb3.add_format({'bold': True, 'bg_color': '#F1F5F9', 'border': 1, 'align': 'left'})

        ws3.set_column('A:H', 14)
        ws3.set_column('J:O', 12)
        ws3.merge_range('A1:O1', f"ANÁLISIS DE DISPERSIÓN: {nombre_estudio.upper()}", f_tit)

        for c_idx, col_n in enumerate(df_tabla_res.columns):
            ws3.write(2, c_idx, col_n, f_hdr)

        for r_idx, row_v in df_tabla_res.iterrows():
            for c_idx, val_c in enumerate(row_v):
                ws3.write(3 + r_idx, c_idx, val_c, f_int if c_idx == 2 else f_cel)

        row_tot = 3 + len(df_tabla_res)
        ws3.merge_range(row_tot, 0, row_tot, 1, "TOTALES", f_lbl)
        ws3.write(row_tot, 2, int(n_sim), f_int)
        ws3.write(row_tot, 3, "", f_cel)
        ws3.write(row_tot, 4, round(float(xifi_sim.sum()), 2), f_tot)
        ws3.write(row_tot, 5, "", f_cel)
        ws3.write(row_tot, 6, "", f_cel)
        ws3.write(row_tot, 7, round(suma_cuad_sim, 2), f_tot)

        # Cuadro Resumen de Indicadores debajo de la tabla
        r_res = row_tot + 2
        indicadores_xl = [
            ("Rango (R)", round(rango_sim, 2)),
            ("Media Aritmética (X̄)", round(media_sim, 2)),
            ("Varianza (S²)", round(var_sim, 2)),
            ("Desviación Estándar (S)", round(std_sim, 2)),
            ("Coeficiente de Variación (CV %)", round(cv_sim, 2)),
            ("Interpretación CV", diag_cv)
        ]
        for idx_k, (nom_k, val_k) in enumerate(indicadores_xl):
            ws3.merge_range(r_res + idx_k, 4, r_res + idx_k, 6, nom_k, f_lbl)
            ws3.write(r_res + idx_k, 7, val_k, f_int if isinstance(val_k, str) else f_tot)

        # Gráfico incrustado en J3
        fig_xl3, ax_xl3 = plt.subplots(figsize=(5.0, 3.2), dpi=130)
        etq_xl = [f"{int(li)}-{int(ls)}" for li, ls in zip(df_clean["Lím. Inferior"], df_clean["Lím. Superior"])]
        ax_xl3.bar(marcas_sim, df_clean["Frecuencia (fi)"],width=(df_clean["Lím. Superior"] - df_clean["Lím. Inferior"]) * 0.75, color="#2563EB", edgecolor="#1E3A8A")
        ax_xl3.axvline(media_sim, color="#DC2626", linestyle="--", linewidth=2, label=f"Media = {media_sim:.2f}")
        ax_xl3.axvspan(media_sim - std_sim, media_sim + std_sim, color="#F59E0B", alpha=0.22, label=f"±1S ({std_sim:.2f})")
        ax_xl3.set_xticks(marcas_sim)
        ax_xl3.set_xticklabels(etq_xl, fontsize=8)
        ax_xl3.set_title(nombre_estudio, fontsize=10, fontweight="bold")
        ax_xl3.legend(fontsize=8)
        plt.tight_layout()
        buf_xl3 = io.BytesIO()
        plt.savefig(buf_xl3, format="png", bbox_inches="tight")
        plt.close(fig_xl3)
        buf_xl3.seek(0)
        ws3.insert_image('J3', 'dispersion.png', {'image_data': buf_xl3})

        wb3.close()
        st.download_button(
            label="📊 Descargar Reporte de Dispersión en Excel (.xlsx)",
            data=out_xl3.getvalue(),
            file_name="reporte_dispersion_modulo3.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
    else:
        st.warning("⚠️ Ingresa al menos 2 intervalos con frecuencia mayor a 0.")
