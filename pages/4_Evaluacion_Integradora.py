import streamlit as st
import pandas as pd
import numpy as np
from graficos import estilizar_matplotlib, estilizar_plotly, obtener_paleta
import plotly.express as px
import plotly.graph_objects as go
import json
import io
import xlsxwriter
import matplotlib.pyplot as plt

st.markdown("""
<style>
    .header-module { border-radius: 14px; padding: 1.5rem 2rem; margin-bottom: 1.5rem; }
    .stat-card { border-radius: 10px; padding: 1.3rem; margin-bottom: 1rem; height: 100%; }
    .kpi-box { border-radius: 12px; padding: 1rem; text-align: center; }
    .kpi-title { font-size: 0.78rem; font-weight: 700; text-transform: uppercase; }
    .kpi-val { font-size: 1.45rem; font-weight: 800; margin-top: 0.2rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header-module"><span style="background:rgba(56,189,248,0.2); color:#7DD3FC; font-size:0.78rem; font-weight:700; padding:0.25rem 0.7rem; border-radius:6px; border:1px solid rgba(125,211,252,0.4);">EVALUACIÓN INTEGRADORA</span><h1 style="margin:0.5rem 0 0.3rem 0; font-size:1.9rem;">Casos Prácticos Completos (Módulos 1, 2 y 3)</h1><p style="margin:0; font-size:0.98rem;">Resolución paso a paso con tablas completas, representación gráfica, cuantiles, dispersión e interpretación.</p></div>', unsafe_allow_html=True)

with open("datos/evaluacion_caso1.json", "r", encoding="utf-8") as f:
  db_c1 = json.load(f)
with open("datos/evaluacion_caso2.json", "r", encoding="utf-8") as f:
  db_c2 = json.load(f)
with open("datos/evaluacion_caso3.json", "r", encoding="utf-8") as f:
  db_c3 = json.load(f)
with open("datos/evaluacion_caso4.json", "r", encoding="utf-8") as f:
  db_c4 = json.load(f)
with open("datos/evaluacion_caso5.json", "r", encoding="utf-8") as f:
  db_c5 = json.load(f)
with open("datos/evaluacion_caso6.json", "r", encoding="utf-8") as f:
  db_c6 = json.load(f)

tab_c1, tab_c2, tab_c3, tab_c4, tab_c5, tab_c6 = st.tabs([
    "📋 Caso 1: Asistente (N=40)",
    "📦 Caso 2: Pedidos (n=40)",
    "🏦 Caso 3: Financiera (n=40)",
    "💼 Caso 4: Ventas (n=40)",
    "🎓 Caso 5: Estudiantes (n=30)",
    "💻 Caso 6: Vendedores (n=32)",
])




with tab_c1:
    puntajes = db_c1["puntajes"]
    s = pd.Series(puntajes)
    df_crudo = pd.DataFrame({
        "Postulante": range(1, 41),
        "Puntaje": puntajes,
        "Condición": ["Destacado (≥24)" if x >= 24 else "No destacado (<24)" for x in puntajes]
    })

    # ==========================================
    # PREGUNTA 1 COMPLETA (ENUNCIADO + TABLA ORIGINAL + 8 INCISOS)
    # ==========================================
    with st.container(border=True):
        st.markdown("### 📝 Pregunta 1 — Enunciado y Datos del Examen")
        st.markdown("""
        **1.** Una empresa desea contratar personal para ocupar el cargo de **Asistente Administrativo**. Para realizar una selección objetiva, se aplicó una evaluación de conocimientos y habilidades a **40 postulantes**, obteniendo puntajes en una escala de **0 a 30 puntos**.

        **Los resultados fueron los siguientes:**
        """)

        # Tabla original en formato 4 pares de columnas (Postulantes 1-10, 11-20, 21-30, 31-40)
        df_tabla_examen = pd.DataFrame({
            "Postulante (1–10)": range(1, 11),
            "Puntaje A": puntajes[0:10],
            "Postulante (11–20)": range(11, 21),
            "Puntaje B": puntajes[10:20],
            "Postulante (21–30)": range(21, 31),
            "Puntaje C": puntajes[20:30],
            "Postulante (31–40)": range(31, 41),
            "Puntaje D": puntajes[30:40],
        })
        st.dataframe(df_tabla_examen, hide_index=True, width="stretch")

        st.markdown("""
        La empresa considera que los postulantes con **24 puntos o más** tienen un desempeño destacado y pasarán a la siguiente etapa del proceso de selección.

        **A partir de esta situación, se deberá realizar un análisis estadístico descriptivo completo. Es decir:**
        1. Identificar la población y la muestra.
        2. Identifiquen las variables presentes en la situación y clasifíquenlas según corresponda (*Variable | Tipo de variable | Escala de medición*).
        3. Ordenar los datos.
        4. Tabla de frecuencias.
        5. Representación gráfica: histograma, gráfico de barras o sectores, interpretación gráfica.
        6. Calcular: media aritmética, mediana, moda.
        7. Determinen: Primer cuartil ($Q_1$), Segundo cuartil ($Q_2$), Tercer cuartil ($Q_3$), Percentil 25 ($P_{25}$), Percentil 50 ($P_{50}$), Percentil 75 ($P_{75}$). Además, interpreten al menos dos de los resultados.
        8. Determinen: rango, varianza, desviación estándar, coeficiente de variación.
        """)

    st.divider()
    st.markdown("### 📊 Desarrollo y Respuestas Completas")


    # Respuesta 1 y Respuesta 2
    r1_col, r2_col = st.columns(list((1, 1.3)))
    with r1_col:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 1: Población y Muestra")
            st.dataframe(pd.DataFrame({
                "Elemento": ["Población (N)", "Muestra (n)"],
                "Valor": ["Todos los postulantes", "40"],
                "Descripción": ["Postulantes al cargo de Asistente Administrativo", "Postulantes evaluados en la prueba de conocimientos"]
            }), hide_index=True, width="stretch")

    with r2_col:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 2: Clasificación de Variables")
            st.dataframe(pd.DataFrame({
                "Variable": ["Puntaje obtenido en la evaluación", "Condición de desempeño (Destacado / No destacado)"],
                "Tipo de variable": ["Cuantitativa discreta", "Cualitativa nominal (dicotómica)"],
                "Escala de medición": ["De intervalo / razón", "Nominal"]
            }), hide_index=True, width="stretch")

    # Respuesta 3 y Respuesta 4
    r3_col, r4_col = st.columns(list((1, 1.4)))
    with r3_col:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 3: Datos Ordenados (n = 40)")
            df_ord = df_crudo.sort_values(by=["Puntaje", "Postulante"]).reset_index(drop=True)
            st.dataframe(df_ord, hide_index=True, width="stretch", height=360)

    with r4_col:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 4: Tabla de Frecuencias Completa")
            vc = s.value_counts().sort_index()
            df_freq = pd.DataFrame({
                "Ítem": range(1, len(vc) + 1),
                "Puntaje (Xᵢ)": vc.index,
                "Frec. absoluta (fᵢ)": vc.values,
                "Frec. acumulada (Fᵢ)": vc.cumsum().values,
                "Frec. relativa (hᵢ)": (vc.values / 40).round(3),
                "Porcentaje (%)": (vc.values / 40 * 100).round(1),
                "% Acumulado": (vc.cumsum().values / 40 * 100).round(1)
            })
            st.dataframe(df_freq, hide_index=True, width="stretch", height=360)

    # Respuesta 5: Representación Gráfica Completa (Barras, Histograma y Sectores)
    with st.container(border=True):
        st.markdown("#### ✅ Respuesta 5: Representación Gráfica e Interpretación")
        g1, g2, g3 = st.columns(list((1.2, 1.2, 1)))
        with g1:
            fig_bar = px.bar(
                df_freq, x="Frec. absoluta (fᵢ)", y=df_freq["Puntaje (Xᵢ)"].astype(str) + " pts",
                orientation="h", text="Frec. absoluta (fᵢ)", title="Barras: Puntaje por Postulante"
            )
            fig_bar.update_traces(marker_color="#38BDF8", textposition="outside")
            fig_bar.update_layout(height=320, margin=dict(l=10, r=20, t=35, b=10), yaxis_title="Puntaje", xaxis_title="Postulantes")
            st.plotly_chart(fig_bar, width="stretch")

        with g2:
            fig_hist = px.histogram(x=puntajes, nbins=5, text_auto=True, title="Histograma de Puntajes", labels={"x": "Intervalos de Puntaje"})
            fig_hist.update_traces(marker_color="#818CF8", marker_line_color="#FFFFFF", marker_line_width=1)
            fig_hist.update_layout(height=320, margin=dict(l=10, r=10, t=35, b=10), yaxis_title="Frecuencia (fᵢ)", bargap=0.05)
            st.plotly_chart(fig_hist, width="stretch")

        with g3:
            conteo_cond = df_crudo["Condición"].value_counts().reset_index()
            conteo_cond.columns = ["Condición", "Cantidad"]
            fig_pie = px.pie(conteo_cond, names="Condición", values="Cantidad", hole=0.42, title="Sectores: Condición de Desempeño", color_discrete_sequence=["#3B82F6", "#10B981"])
            fig_pie.update_layout(height=320, margin=dict(l=10, r=10, t=35, b=10), legend=dict(orientation="h", y=-0.15))
            st.plotly_chart(fig_pie, width="stretch")

        st.info("**Interpretación Gráfica:** La mayor concentración de postulantes se ubica en el tramo central entre **18 y 21 puntos** (4 postulantes en cada puntaje, sumando 16 personas o el 40% del total). Asimismo, el gráfico de sectores evidencia que **8 postulantes (20%)** alcanzaron 24 puntos o más (desempeño destacado), mientras que **32 postulantes (80%)** obtuvieron menos de 24 puntos.")
    # Cálculos exactos para Respuestas 6, 7 y 8
    media_x = float(s.mean())
    q1 = float(np.percentile(puntajes, 25))
    q2 = float(np.percentile(puntajes, 50))
    q3 = float(np.percentile(puntajes, 75))

    df_disp = pd.DataFrame({
        "Ítem": range(1, len(vc) + 1),
        "Puntaje (Xᵢ)": vc.index,
        "fᵢ": vc.values,
        "Xᵢ · fᵢ": vc.index * vc.values,
        "(Xᵢ − X̄)": (vc.index - media_x).round(2),
        "(Xᵢ − X̄)²": ((vc.index - media_x) ** 2).round(2),
        "fᵢ · (Xᵢ − X̄)²": (vc.values * ((vc.index - media_x) ** 2)).round(2)
    })

    suma_cuad = float(df_disp["fᵢ · (Xᵢ − X̄)²"].sum())
    var_muestral = suma_cuad / 39
    desv_est = float(np.sqrt(var_muestral))
    cv = (desv_est / media_x) * 100
    rango = max(puntajes) - min(puntajes)

    # Respuesta 6 y Respuesta 7
    r6_col, r7_col = st.columns(2)
    with r6_col:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 6: Medidas de Tendencia Central")
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Media aritmética (X̄)", "Mediana (Me)", "Moda (Mo)"],
                "Valor": [f"{media_x:.2f}", "20.00 (Pos. 20 y 21)", "18, 19, 20, 21 (Multimodal)"],
                "Interpretación": [
                    "El puntaje promedio obtenido por los 40 postulantes es de 20.20 puntos.",
                    "Aproximadamente la mitad de los postulantes obtuvo 20 puntos o menos.",
                    "Los puntajes que más se repiten (4 veces cada uno) son 18, 19, 20 y 21 puntos."
                ]
            }), hide_index=True, width="stretch")

    with r7_col:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 7: Cuartiles y Percentiles")
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Q1 = P25", "Q2 = P50", "Q3 = P75"],
                "Posición": ["10.25 (entre dato 10 y 11)", "20.50 (entre dato 20 y 21)", "30.25 (entre dato 30 y 31)"],
                "Valor": [f"{q1:.2f}", f"{q2:.2f}", f"{q3:.2f}"],
                "Interpretación": [
                    "El 25% de los postulantes obtuvo 17.25 puntos o menos.",
                    "El 50% de los postulantes obtuvo 20.00 puntos o menos.",
                    "El 75% obtuvo 23 puntos o menos (el 25% superior obtuvo ≥ 23)."
                ]
            }), hide_index=True, width="stretch")

    # Respuesta 8: Variabilidad y Conclusión General
    with st.container(border=True):
        st.markdown("#### ✅ Respuesta 8: Medidas de Dispersión y Conclusión General")
        d1, d2 = st.columns(list((1.35, 1)))
        with d1:
            st.dataframe(df_disp, hide_index=True, width="stretch", height=330)
        with d2:
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Rango (R)", "Varianza muestral (S²)", "Desviación estándar (S)", "Coef. de variación (CV)", "Destacados (≥ 24 pts)"],
                "Valor": [f"{rango} pts", f"{var_muestral:.2f}", f"{desv_est:.2f} pts", f"{cv:.2f}%", "8 postulantes (20%)"],
                "Interpretación": [
                    "Diferencia entre puntaje máximo (28) y mínimo (14).",
                    "Dispersión cuadrática respecto a la media de 20.20 puntos.",
                    "Los puntajes se alejan en promedio 3.56 puntos de la media.",
                    "Variabilidad baja (0% < CV ≤ 20%), reflejando alta homogeneidad.",
                    "El 20% de los evaluados pasa a la siguiente etapa de selección."
                ]
            }), hide_index=True, width="stretch", height=330)

        # Exportar Caso 1 Completo a Excel (.xlsx)
        out_c1 = io.BytesIO()
        wb = xlsxwriter.Workbook(out_c1, {'in_memory': True})
        ws = wb.add_worksheet("Caso 1 - Asistente")
        f_tit = wb.add_format({'bold': True, 'font_size': 12, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
        f_hdr = wb.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
        f_cel = wb.add_format({'border': 1, 'align': 'center'})
        f_num = wb.add_format({'border': 1, 'align': 'right', 'num_format': '0.00'})

        ws.set_column('A:G', 16)
        ws.merge_range('A1:G1', "CASO 1: SELECCIÓN DE ASISTENTE ADMINISTRATIVO (N = 40)", f_tit)
        for c_i, col_n in enumerate(df_disp.columns):
            ws.write(2, c_i, col_n, f_hdr)
        for r_i, row_v in df_disp.iterrows():
            for c_i, val_c in enumerate(row_v):
                ws.write(3 + r_i, c_i, val_c, f_cel if c_i < 3 else f_num)
        wb.close()

        st.download_button(
            label="📊 Descargar Resolución Completa del Caso 1 en Excel (.xlsx)",
            data=out_c1.getvalue(),
            file_name="Caso1_Asistente_Administrativo.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
with tab_c2:
    pedidos = db_c2["pedidos"]
    s2 = pd.Series(pedidos)

    def nivel_prod(x):
        if x <= 17:
            return "Baja (12–17)"
        elif x <= 21:
            return "Media (18–21)"
        return "Alta (22–26)"

    df_crudo2 = pd.DataFrame({
        "Trabajador": range(1, 41),
        "Pedidos": pedidos,
        "Nivel": [nivel_prod(x) for x in pedidos]
    })

    # ==========================================
    # PREGUNTA 2 COMPLETA (ENUNCIADO + DATOS + 8 INCISOS)
    # ==========================================
    with st.container(border=True):
        st.markdown("### 📝 Pregunta 2 — Enunciado y Datos del Examen")
        st.markdown("""
        **2.** Una empresa dedicada a la atención y procesamiento de pedidos desea conocer el nivel de productividad de sus trabajadores. Para ello, durante una jornada laboral se registró el número de pedidos procesados correctamente por cada trabajador.

        La empresa cuenta con **50 trabajadores**, pero para realizar el estudio se seleccionó una muestra aleatoria de **40 trabajadores**.

        **Los resultados obtenidos fueron:**
        """)

        df_datos_ex2 = pd.DataFrame({
            "Fila": ["Grupo 1 (Trab. 1–10)", "Grupo 2 (Trab. 11–20)", "Grupo 3 (Trab. 21–30)", "Grupo 4 (Trab. 31–40)"],
            "C1": [pedidos[0], pedidos[10], pedidos[20], pedidos[30]],
            "C2": [pedidos[1], pedidos[11], pedidos[21], pedidos[31]],
            "C3": [pedidos[2], pedidos[12], pedidos[22], pedidos[32]],
            "C4": [pedidos[3], pedidos[13], pedidos[23], pedidos[33]],
            "C5": [pedidos[4], pedidos[14], pedidos[24], pedidos[34]],
            "C6": [pedidos[5], pedidos[15], pedidos[25], pedidos[35]],
            "C7": [pedidos[6], pedidos[16], pedidos[26], pedidos[36]],
            "C8": [pedidos[7], pedidos[17], pedidos[27], pedidos[37]],
            "C9": [pedidos[8], pedidos[18], pedidos[28], pedidos[38]],
            "C10": [pedidos[9], pedidos[19], pedidos[29], pedidos[39]],
        })
        st.dataframe(df_datos_ex2, hide_index=True, width="stretch")

        st.markdown("""
        La empresa considera que un trabajador presenta un **nivel de productividad alto cuando procesa 22 o más pedidos** correctamente durante la jornada.

        **A partir de esta información, se deberá realizar un análisis estadístico descriptivo completo. Es decir:**
        1. Identificar la población y la muestra.
        2. Identifiquen las variables presentes en la situación y clasifíquenlas según corresponda (*Variable | Tipo de variable | Escala de medición*).
        3. Ordenar los datos.
        4. Tabla de frecuencias utilizando los siguientes intervalos: `12–14`, `15–17`, `18–20`, `21–23`, `24–26`.
        5. Representación gráfica: histograma, gráfico de barras o circular teniendo en cuenta tres categorías: **Baja (12–17 pedidos)**, **Media (18–21 pedidos)**, **Alta (22–26 pedidos)**, e interpretación gráfica.
        6. Calcular: media aritmética, mediana y explique qué significa que el 50 % de los trabajadores se encuentre por debajo o por encima de este valor, moda.
        7. Determinen: Primer cuartil ($Q_1$), $Q_2$, $Q_3$, $D_5$, $D_8$, Percentil 25 ($P_{25}$), Percentil 50 ($P_{50}$), Percentil 75 ($P_{75}$). Además, interpreten al menos dos de los resultados.
        8. Determinen: rango, varianza, desviación estándar, coeficiente de variación.
        """)

    st.divider()
    st.markdown("### 📊 Desarrollo y Respuestas Completas (Pgta 2)")

    # Respuesta 1 y Respuesta 2
    c2_r1, c2_r2 = st.columns(list((1, 1.35)))
    with c2_r1:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 1: Población y Muestra")
            st.dataframe(pd.DataFrame({
                "Elemento": ["Población (N)", "Muestra (n)"],
                "Valor": ["50 trabajadores", "40 trabajadores"],
                "Descripción": ["Total de trabajadores de la empresa", "Muestra aleatoria seleccionada para el estudio"]
            }), hide_index=True, width="stretch")

    with c2_r2:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 2: Clasificación de Variables")
            st.dataframe(pd.DataFrame({
                "Variable": ["Número de pedidos procesados correctamente", "Nivel de productividad (Baja, Media, Alta)"],
                "Tipo de variable": ["Cuantitativa discreta", "Cualitativa ordinal"],
                "Escala de medición": ["Razón", "Ordinal"]
            }), hide_index=True, width="stretch")

    # Respuesta 3 y Respuesta 4
    c2_r3, c2_r4 = st.columns(list((1, 1.4)))
    with c2_r3:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 3: Datos Ordenados (n = 40)")
            df_ord2 = df_crudo2.sort_values(by=["Pedidos", "Trabajador"]).reset_index(drop=True)
            df_ord2.insert(0, "Posición", range(1, 41))
            st.dataframe(df_ord2[["Posición", "Trabajador", "Pedidos", "Nivel"]], hide_index=True, width="stretch", height=320)

    with c2_r4:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 4: Tabla de Frecuencias por Intervalos")
            intervalos_2 = [(12, 14), (15, 17), (18, 20), (21, 23), (24, 26)]
            filas_i2, f_ac2 = [], 0
            for li, ls in intervalos_2:
                fi = sum(1 for x in pedidos if li <= x <= ls)
                f_ac2 += fi
                filas_i2.append({
                    "Intervalo": f"{li} – {ls}",
                    "Frec. absoluta (fᵢ)": fi,
                    "Frec. acumulada (Fᵢ)": f_ac2,
                    "Frec. relativa (hᵢ)": round(fi / 40, 3),
                    "Porcentaje (%)": round(fi / 40 * 100, 1),
                    "% Acumulado": round(f_ac2 / 40 * 100, 1)
                })
            df_int2 = pd.DataFrame(filas_i2)
            st.dataframe(df_int2, hide_index=True, width="stretch")

    # Respuesta 5: Gráfico Circular por Categorías + Barras por Intervalo
    with st.container(border=True):
        st.markdown("#### ✅ Respuesta 5: Representación Gráfica e Interpretación")
        g2_a, g2_b = st.columns(list((1, 1.2)))
        with g2_a:
            df_cat2 = pd.DataFrame({
                "Nivel": ["Baja", "Media", "Alta"],
                "Intervalo": ["12 – 17", "18 – 21", "22 – 26"],
                "Trabajadores": list((15, 15, 10)),
                "Porcentaje (%)": [37.5, 37.5, 25.0]
            })
            st.dataframe(df_cat2, hide_index=True, width="stretch")
            fig_pie2 = px.pie(
                df_cat2, names="Nivel", values="Trabajadores", hole=0.4,
                title="Nivel de Productividad de Trabajadores",
                color_discrete_sequence=["#94A3B8", "#F97316", "#38BDF8"]
            )
            fig_pie2.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10))
            st.plotly_chart(fig_pie2, width="stretch")

        with g2_b:
            fig_bar2 = px.bar(
                df_int2, x="Intervalo", y="Frec. absoluta (fᵢ)", text="Frec. absoluta (fᵢ)",
                title="Distribución por Intervalos de Pedidos (n = 40)"
            )
            fig_bar2.update_traces(marker_color="#38BDF8", textposition="outside")
            fig_bar2.update_layout(height=390, margin=dict(l=10, r=10, t=35, b=10), yaxis=dict(range=list((0, 15))))
            st.plotly_chart(fig_bar2, width="stretch")

        st.info("**Interpretación Gráfica:** El **37.5%** (15 trabajadores) presenta productividad **Baja** (12–17 pedidos) y otro **37.5%** (15 trabajadores) presenta productividad **Media** (18–21 pedidos). Solo el **25%** (10 trabajadores, es decir, **1 de cada 4**) alcanza el nivel de productividad **Alta** (22–26 pedidos) considerado óptimo por la empresa.")
    # Respuesta 6 y Respuesta 7
    vc2 = s2.value_counts().sort_index()
    media_2 = float(s2.mean()) # 18.93
    mediana_2 = float(s2.median()) # 19.00

    c2_r6, c2_r7 = st.columns(2)
    with c2_r6:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 6: Medidas de Tendencia Central")
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Media aritmética (X̄)", "Mediana (Me)", "Moda (Mo)"],
                "Valor": [f"{media_2:.2f}", f"{mediana_2:.2f} (Pos. 20 y 21)", "16, 17, 18, 19, 20 (Multimodal)"],
                "Interpretación": [
                    "Cada trabajador procesa aproximadamente 18.93 pedidos correctamente durante la jornada.",
                    "El 50% de los trabajadores procesa 19 pedidos o menos, mientras que el otro 50% procesa 19 pedidos o más.",
                    "Distribución multimodal: los valores que más se repiten (4 veces cada uno) son 16, 17, 18, 19 y 20 pedidos."
                ]
            }), hide_index=True, width="stretch")

    with c2_r7:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 7: Cuartiles, Deciles y Percentiles")
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Q1 = P25", "Q2 = D5 = P50", "Q3 = P75", "D8 (Decil 8)"],
                "Posición": ["10.25 (entre dato 10 y 11)", "20.50 (entre dato 20 y 21)", "30.25 (entre dato 30 y 31)", "32.80 (entre dato 32 y 33)"],
                "Valor": ["16.0", "19.0", "21.5", "22.0"],
                "Interpretación": [
                    "Aproximadamente el 25% de los trabajadores procesó 16 pedidos o menos.",
                    "El 50% de los trabajadores procesó 19 pedidos o menos (coincide con la mediana).",
                    "El 75% de los trabajadores procesó 21.5 pedidos o menos.",
                    "El 80% procesó 22 pedidos o menos; el 20% superior procesó 22 o más pedidos."
                ]
            }), hide_index=True, width="stretch")

    # Respuesta 8 y Respuesta General
    df_disp2 = pd.DataFrame({
        "Ítem": range(1, len(vc2) + 1),
        "Pedidos (Xᵢ)": vc2.index,
        "fᵢ": vc2.values,
        "Xᵢ · fᵢ": vc2.index * vc2.values,
        "(Xᵢ − X̄)": (vc2.index - media_2).round(2),
        "(Xᵢ − X̄)²": ((vc2.index - media_2) ** 2).round(4),
        "fᵢ · (Xᵢ − X̄)²": (vc2.values * ((vc2.index - media_2) ** 2)).round(4)
    })

    suma_cuad2 = float(df_disp2["fᵢ · (Xᵢ − X̄)²"].sum()) # 484.775
    var_2 = suma_cuad2 / 39 # 12.43
    std_2 = float(np.sqrt(var_2)) # 3.53
    cv_2 = (std_2 / media_2) * 100 # 18.63%
    rango_2 = max(pedidos) - min(pedidos) # 14

    with st.container(border=True):
        st.markdown("#### ✅ Respuesta 8: Variabilidad y Respuesta General")
        d2_1, d2_2 = st.columns(list((1.35, 1)))
        with d2_1:
            st.dataframe(df_disp2, hide_index=True, width="stretch", height=330)
        with d2_2:
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Rango (R)", "Varianza muestral (S²)", "Desviación estándar (S)", "Coef. de variación (CV)", "Productividad Alta (≥ 22)"],
                "Valor": [f"{rango_2} pedidos", f"{var_2:.2f}", f"{std_2:.2f} pedidos", f"{cv_2:.2f}%", "10 trabajadores (25%)"],
                "Interpretación": [
                    "Diferencia de 14 pedidos entre el trabajador más productivo (26) y el menos productivo (12).",
                    "Dispersión cuadrática de 12.43 pedidos² respecto a la media de 18.93 pedidos.",
                    "Los rendimientos individuales se desvían en promedio 3.53 pedidos respecto al promedio.",
                    "Variabilidad baja (0% < CV ≤ 20%), indicando estabilidad en el rendimiento del equipo.",
                    "10 de 40 trabajadores (25%) alcanzan productividad alta; 30 trabajadores (75%) no alcanzan ese nivel."
                ]
            }), hide_index=True, width="stretch", height=330)

        out_c2 = io.BytesIO()
        wb2 = xlsxwriter.Workbook(out_c2, {'in_memory': True})
        ws2 = wb2.add_worksheet("Caso 2 - Productividad")
        f_tit2 = wb2.add_format({'bold': True, 'font_size': 12, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
        f_hdr2 = wb2.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
        f_cel2 = wb2.add_format({'border': 1, 'align': 'center'})
        f_num2 = wb2.add_format({'border': 1, 'align': 'right', 'num_format': '0.00'})

        ws2.set_column('A:G', 16)
        ws2.merge_range('A1:G1', "CASO 2: PRODUCTIVIDAD EN PROCESAMIENTO DE PEDIDOS (n = 40)", f_tit2)
        for c_i, col_n in enumerate(df_disp2.columns):
            ws2.write(2, c_i, col_n, f_hdr2)
        for r_i, row_v in df_disp2.iterrows():
            for c_i, val_c in enumerate(row_v):
                ws2.write(3 + r_i, c_i, val_c, f_cel2 if c_i < 3 else f_num2)
        wb2.close()

        st.download_button(
            label="📊 Descargar Resolución Completa del Caso 2 en Excel (.xlsx)",
            data=out_c2.getvalue(),
            file_name="Caso2_Productividad_Pedidos.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
with tab_c3:
    tiempos = db_c3["tiempos"]
    s3 = pd.Series(tiempos)
    rango_3 = max(tiempos) - min(tiempos)

    # ==========================================
    # PREGUNTA 3 COMPLETA (ENUNCIADO + DATOS + 8 INCISOS)
    # ==========================================
    with st.container(border=True):
        st.markdown("### 📝 Pregunta 3 — Enunciado y Datos del Examen")
        st.markdown("""
        **3.** Una entidad financiera desea evaluar la eficiencia del servicio brindado en una de sus agencias. Para ello, durante una jornada laboral se registró el **tiempo de atención, en minutos, de 40 clientes** que realizaron diferentes operaciones.

        **Los tiempos registrados fueron:**
        """)

        df_datos_ex3 = pd.DataFrame({
            "Grupo": ["Clientes 1–10", "Clientes 11–20", "Clientes 21–30", "Clientes 31–40"],
            "T1": [tiempos[0], tiempos[10], tiempos[20], tiempos[30]],
            "T2": [tiempos[1], tiempos[11], tiempos[21], tiempos[31]],
            "T3": [tiempos[2], tiempos[12], tiempos[22], tiempos[32]],
            "T4": [tiempos[3], tiempos[13], tiempos[23], tiempos[33]],
            "T5": [tiempos[4], tiempos[14], tiempos[24], tiempos[34]],
            "T6": [tiempos[5], tiempos[15], tiempos[25], tiempos[35]],
            "T7": [tiempos[6], tiempos[16], tiempos[26], tiempos[36]],
            "T8": [tiempos[7], tiempos[17], tiempos[27], tiempos[37]],
            "T9": [tiempos[8], tiempos[18], tiempos[28], tiempos[38]],
            "T10": [tiempos[9], tiempos[19], tiempos[29], tiempos[39]],
        })
        st.dataframe(df_datos_ex3, hide_index=True, width="stretch")

        st.markdown("""
        La empresa establece que el **tiempo de atención esperado no debe superar los 15 minutos**. Por ello, la gerencia desea conocer si el servicio está cumpliendo con este estándar.

        **A partir de esta información, el equipo deberá realizar un análisis estadístico descriptivo completo. Es decir:**
        1. Identificar la población y la muestra.
        2. Identifiquen las variables presentes en la situación y clasifíquenlas según corresponda (*Variable | Tipo de variable | Escala de medición*).
        3. Ordenar los datos: Número de observaciones, Valor mínimo, Valor máximo, Rango.
        4. Tabla de frecuencias utilizando los siguientes intervalos: `8–10`, `11–13`, `14–16`, `17–19`, `20–22`, `23–25` e interpretación de los datos (*intervalo con mayor concentración, % entre 14 y 19 min, % superior a 20 min, información de frecuencia acumulada*).
        5. Representación gráfica: histograma, gráfico de barras o circular, e interpretación gráfica.
        6. Calcular: media aritmética, mediana, moda.
        7. Determinen: Primer cuartil ($Q_1$), $Q_2$, $Q_3$, $D_8$, Percentil 25 ($P_{25}$), Percentil 50 ($P_{50}$), Percentil 75 ($P_{75}$). Además, interpreten al menos dos de los resultados.
        8. Determinen: rango, varianza, desviación estándar, coeficiente de variación.
        """)

    st.divider()
    st.markdown("### 📊 Desarrollo y Respuestas Completas (Pgta 3)")

    # Respuesta 1 y Respuesta 2
    c3_r1, c3_r2 = st.columns(list((1, 1.35)))
    with c3_r1:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 1: Población y Muestra")
            st.dataframe(pd.DataFrame({
                "Elemento": ["Población (N)", "Muestra (n)"],
                "Valor": ["Todos los clientes de la agencia", "40 clientes"],
                "Descripción": ["Total de clientes atendidos en la entidad financiera", "Clientes registrados durante la jornada laboral"]
            }), hide_index=True, width="stretch")

    with c3_r2:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 2: Clasificación de Variables")
            st.dataframe(pd.DataFrame({
                "Variable": ["Tiempo de atención en minutos", "Cumplimiento del estándar (≤ 15 min / > 15 min)"],
                "Tipo de variable": ["Cuantitativa continua", "Cualitativa nominal"],
                "Escala de medición": ["Razón", "Nominal"]
            }), hide_index=True, width="stretch")

    # Respuesta 3 y Respuesta 4
    c3_r3, c3_r4 = st.columns(list((1, 1.45)))
    with c3_r3:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 3: Ordenamiento y Resumen")
            st.dataframe(pd.DataFrame({
                "Indicador": ["Número de observaciones (n)", "Valor mínimo", "Valor máximo", "Rango (R)"],
                "Resultado": ["40 clientes", "8 minutos", "25 minutos", "17 minutos"]
            }), hide_index=True, width="stretch")
            df_ord3 = pd.DataFrame({
                "Posición": range(1, 41),
                "Tiempo (min)": sorted(tiempos),
                "Estándar": ["Cumple (≤15)" if x <= 15 else "Supera (>15)" for x in sorted(tiempos)]
            })
            st.dataframe(df_ord3, hide_index=True, width="stretch", height=240)

    with c3_r4:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 4: Tabla de Frecuencias e Interpretaciones")
            intervalos_3 = [(8, 10), (11, 13), (14, 16), (17, 19), (20, 22), (23, 25)]
            filas_i3, f_ac3 = [], 0
            for li, ls in intervalos_3:
                fi = sum(1 for x in tiempos if li <= x <= ls)
                f_ac3 += fi
                filas_i3.append({
                    "Intervalo": f"{li} – {ls}",
                    "Frec. absoluta (fᵢ)": fi,
                    "Frec. acumulada (Fᵢ)": f_ac3,
                    "Frec. relativa (hᵢ)": round(fi / 40, 3),
                    "Porcentaje (%)": round(fi / 40 * 100, 1),
                    "% Acumulado": round(f_ac3 / 40 * 100, 1)
                })
            df_int3 = pd.DataFrame(filas_i3)
            st.dataframe(df_int3, hide_index=True, width="stretch")

            st.dataframe(pd.DataFrame({
                "Pregunta de Interpretación": [
                    "¿Cuál es el intervalo que concentra mayor cantidad de clientes?",
                    "¿Qué porcentaje de clientes esperó entre 14 y 19 minutos?",
                    "¿Qué porcentaje tuvo un tiempo de atención superior a 20 minutos?",
                    "¿Qué información proporciona la frecuencia acumulada?"
                ],
                "Respuesta": [
                    "14 – 16 minutos con 10 clientes (25.0%).",
                    "19 clientes, equivalente al 47.5%.",
                    "7 clientes (tiempos de 21 a 25 min), equivalente al 17.5%.",
                    "Hasta 13 min se acumulan 11 clientes; hasta 16 min, 21; hasta 19 min, 30; hasta 22 min, 37; y hasta 25 min, los 40 clientes."
                ]
            }), hide_index=True, width="stretch")

    # Respuesta 5: Gráficos
    rango_vals3 = list(range(8, 26))
    frecs_3 = [tiempos.count(v) for v in rango_vals3]

    with st.container(border=True):
        st.markdown("#### ✅ Respuesta 5: Representación Gráfica e Interpretación")
        g3_a, g3_b = st.columns(2)
        with g3_a:
            fig_bar3 = px.bar(
                df_int3, x="Intervalo", y="Frec. absoluta (fᵢ)", text="Frec. absoluta (fᵢ)",
                title="Distribución por Intervalos de Tiempo (n = 40)"
            )
            fig_bar3.update_traces(marker_color="#38BDF8", textposition="outside")
            fig_bar3.update_layout(height=310, margin=dict(l=10, r=10, t=35, b=10), yaxis=dict(range=list((0, 12))))
            st.plotly_chart(fig_bar3, width="stretch")

        with g3_b:
            df_exact3 = pd.DataFrame({"Tiempo (min)": rango_vals3, "Frecuencia (fᵢ)": frecs_3})
            fig_ex3 = px.bar(df_exact3, x="Tiempo (min)", y="Frecuencia (fᵢ)", text="Frecuencia (fᵢ)", title="Frecuencia por Tiempo Exacto vs. Estándar (15 min)")
            fig_ex3.update_traces(marker_color="#818CF8", textposition="outside")
            fig_ex3.add_vline(x=15, line_width=2.5, line_dash="dash", line_color="#EF4444", annotation_text="Estándar (15 min)")
            fig_ex3.update_layout(height=310, margin=dict(l=10, r=10, t=35, b=10), yaxis=dict(range=list((0, 5))))
            st.plotly_chart(fig_ex3, width="stretch")

        st.info("**Interpretación Gráfica:** El gráfico muestra que la mayor concentración puntual de clientes se encuentra a los **15 minutos** (4 clientes), mientras que por intervalos el tramo **14 – 16 minutos** agrupa al **25%** del total (10 clientes), y la menor concentración se ubica en los extremos **8 – 10 minutos** y **23 – 25 minutos** (3 clientes o 7.5% cada uno).")
    media_3 = float(s3.mean()) # 16.38
    mediana_3 = float(s3.median()) # 16.00

    # Respuesta 6 y Respuesta 7
    c3_r6, c3_r7 = st.columns(2)
    with c3_r6:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 6: Medidas de Tendencia Central")
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Media aritmética (X̄)", "Mediana (Me)", "Moda (Mo)"],
                "Valor": [f"{media_3:.2f} min", f"{mediana_3:.2f} min (Pos. 20 y 21)", "15 min (f = 4)"],
                "Interpretación": [
                    "Cada cliente fue atendido en un promedio de 16.38 minutos, superando el estándar de 15 minutos.",
                    "Aproximadamente el 50% de los clientes tuvo un tiempo de atención de 16 minutos o menos.",
                    "El tiempo de atención que más se repite es 15 minutos, coincidiendo exactamente con el estándar esperado."
                ]
            }), hide_index=True, width="stretch")

    with c3_r7:
        with st.container(border=True):
            st.markdown("#### ✅ Respuesta 7: Cuartiles, Deciles y Percentiles")
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Q1 = P25", "Q2 = P50", "Q3 = P75", "D8 (Decil 8)"],
                "Posición": ["10.75 (entre dato 10 y 11)", "20.50 (entre dato 20 y 21)", "30.25 (entre dato 30 y 31)", "32.20 (entre dato 32 y 33)"],
                "Valor": ["13.0 min", "16.0 min", "19.5 min", "20.0 min"],
                "Interpretación": [
                    "Aproximadamente el 25% de los clientes son atendidos en 13 minutos o menos.",
                    "El 50% de los clientes fue atendido en 16 minutos o menos (Q2 = Me).",
                    "El 75% de los clientes fue atendido en 19.5 minutos o menos; el 25% superior esperó 19.5 min o más.",
                    "El 80% de los clientes esperó 20 minutos o menos; el 20% restante superó los 20 minutos."
                ]
            }), hide_index=True, width="stretch")

    # Respuesta 8 y Respuesta General
    df_disp3 = pd.DataFrame({
        "Posición": range(1, len(rango_vals3) + 1),
        "Tiempo (Xᵢ)": rango_vals3,
        "fᵢ": frecs_3,
        "Xᵢ · fᵢ": [v * f for v, f in zip(rango_vals3, frecs_3)],
        "(Xᵢ − X̄)": [round(v - media_3, 2) for v in rango_vals3],
        "(Xᵢ − X̄)²": [round((v - media_3) ** 2, 4) for v in rango_vals3],
        "fᵢ · (Xᵢ − X̄)²": [round(f * ((v - media_3) ** 2), 4) for v, f in zip(rango_vals3, frecs_3)]
    })

    suma_cuad3 = float(df_disp3["fᵢ · (Xᵢ − X̄)²"].sum()) # 677.375
    var_3 = suma_cuad3 / 39 # 17.37
    std_3 = float(np.sqrt(var_3)) # 4.17
    cv_3 = (std_3 / media_3) * 100 # 25.45%

    with st.container(border=True):
        st.markdown("#### ✅ Respuesta 8: Variabilidad y Respuesta General")
        d3_1, d3_2 = st.columns(list((1.35, 1)))
        with d3_1:
            st.dataframe(df_disp3, hide_index=True, width="stretch", height=340)
        with d3_2:
            st.dataframe(pd.DataFrame({
                "Estadístico": ["Rango (R)", "Varianza muestral (S²)", "Desviación estándar (S)", "Coef. de variación (CV)"],
                "Valor": [f"{rango_3} min", f"{var_3:.2f} min²", f"{std_3:.2f} min", f"{cv_3:.2f}%"],
                "Interpretación": [
                    "Diferencia de 17 minutos entre el cliente con mayor tiempo (25 min) y el de menor tiempo (8 min).",
                    "La varianza muestral es de 17.37 minutos² respecto a la media de 16.38 minutos.",
                    "Existe una dispersión promedio de 4.17 minutos en los tiempos de atención respecto al promedio.",
                    "CV = 25.45% indica una variabilidad moderada (20% < CV ≤ 60%) en los tiempos de atención."
                ]
            }), hide_index=True, width="stretch")

            st.warning("**Respuesta General:** El análisis muestra que el servicio **no está cumpliendo adecuadamente el estándar de 15 minutos**. El tiempo promedio de atención es de **16.38 minutos** y la mediana es de **16 minutos**, ambos superiores al límite establecido.")

        out_c3 = io.BytesIO()
        wb3 = xlsxwriter.Workbook(out_c3, {'in_memory': True})
        ws3 = wb3.add_worksheet("Caso 3 - Financiera")
        f_tit3 = wb3.add_format({'bold': True, 'font_size': 12, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
        f_hdr3 = wb3.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
        f_cel3 = wb3.add_format({'border': 1, 'align': 'center'})
        f_num3 = wb3.add_format({'border': 1, 'align': 'right', 'num_format': '0.00'})

        ws3.set_column('A:G', 16)
        ws3.merge_range('A1:G1', "CASO 3: EFICIENCIA DE ATENCIÓN FINANCIERA (n = 40)", f_tit3)
        for c_i, col_n in enumerate(df_disp3.columns):
            ws3.write(2, c_i, col_n, f_hdr3)
        for r_i, row_v in df_disp3.iterrows():
            for c_i, val_c in enumerate(row_v):
                ws3.write(3 + r_i, c_i, val_c, f_cel3 if c_i < 3 else f_num3)
        wb3.close()

        st.download_button(
            label="📊 Descargar Resolución Completa del Caso 3 en Excel (.xlsx)",
            data=out_c3.getvalue(),
            file_name="Caso3_Atencion_Financiera.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
with tab_c4:
    ventas = db_c4["ventas"]
    s4 = pd.Series(ventas)
    media_4 = float(s4.mean()) # 22.475
    ventas_ord = sorted(ventas)

    # ==========================================
    # PREGUNTA 4 COMPLETA (ENUNCIADO + DATOS + 8 INCISOS)
    # ==========================================
    with st.container(border=True):
        st.markdown("### 📝 Pregunta 4 — Enunciado y Datos del Examen")
        st.markdown("""
        **4.** Una empresa comercializadora de productos tecnológicos desea evaluar el desempeño de su equipo de ventas. Para ello, durante un mes registró el **número de productos vendidos por cada uno de sus 40 vendedores**.

        La gerencia desea conocer cómo se distribuyen las ventas, identificar el nivel de desempeño más frecuente y determinar si existen diferencias importantes entre los vendedores.

        **Los resultados obtenidos fueron:**
        """)

        df_datos_ex4 = pd.DataFrame({
            "Grupo": ["Vendedores 1–10", "Vendedores 11–20", "Vendedores 21–30", "Vendedores 31–40"],
            "V1": [ventas[0], ventas[10], ventas[20], ventas[30]],
            "V2": [ventas[1], ventas[11], ventas[21], ventas[31]],
            "V3": [ventas[2], ventas[12], ventas[22], ventas[32]],
            "V4": [ventas[3], ventas[13], ventas[23], ventas[33]],
            "V5": [ventas[4], ventas[14], ventas[24], ventas[34]],
            "V6": [ventas[5], ventas[15], ventas[25], ventas[35]],
            "V7": [ventas[6], ventas[16], ventas[26], ventas[36]],
            "V8": [ventas[7], ventas[17], ventas[27], ventas[37]],
            "V9": [ventas[8], ventas[18], ventas[28], ventas[38]],
            "V10": [ventas[9], ventas[19], ventas[29], ventas[39]],
        })
        st.dataframe(df_datos_ex4, hide_index=True, width="stretch")

        st.markdown("""
        **La empresa ha establecido la siguiente clasificación:**
        * **Desempeño bajo:** menos de 20 productos vendidos.
        * **Desempeño medio:** de 20 a 24 productos vendidos.
        * **Desempeño alto:** 25 productos vendidos o más.

        **A partir de esta información, el equipo deberá realizar un análisis estadístico descriptivo completo. Es decir:**
        1. Identificar la población y la muestra.
        2. Identifiquen las variables presentes en la situación y clasifíquenlas según corresponda (*Variable | Tipo de variable | Escala de medición*).
        3. Ordenar los datos: Número de observaciones, Valor mínimo, Valor máximo, Rango.
        4. Tabla de frecuencias utilizando los intervalos: `15–17`, `18–20`, `21–23`, `24–26`, `27–29`, `30–32` e interpretación (*intervalo con mayor frecuencia, % entre 21 y 26 productos, % con 25 productos o más, cuántos vendedores en desempeño bajo, información de la frecuencia acumulada*).
        5. Representación gráfica: histograma, gráfico de barras o circular teniendo tres niveles de desempeño alto, medio y bajo, interpretación gráfica.
        6. Calcular: media aritmética, mediana, moda.
        7. Determinen: Primer cuartil ($Q_1$), $Q_2$, $Q_3$, $D_7$, Percentil 25 ($P_{25}$), Percentil 50 ($P_{50}$), Percentil 75 ($P_{75}$). Además, interpreten al menos dos de los resultados.
        8. Determinen: rango, varianza, desviación estándar, coeficiente de variación.
        """)

    st.divider()
    st.markdown("### 📊 Desarrollo y Respuestas Completas (Ejercicio 4)")

    # Respuesta 1 y Respuesta 2
    c4_r1, c4_r2 = st.columns(list((1, 1.35)))
    with c4_r1:
        with st.container(border=True):
            st.markdown("#### ✅ 1. Población y Muestra")
            st.dataframe(pd.DataFrame({
                "Elemento": ["Población", "Muestra"],
                "Respuesta": [
                    "Vendedores que conforman el equipo de ventas de la empresa.",
                    "Los 40 vendedores observados durante el mes."
                ]
            }), hide_index=True, width="stretch")

    with c4_r2:
        with st.container(border=True):
            st.markdown("#### ✅ 2. Variable, Tipo y Escala de Medición")
            st.dataframe(pd.DataFrame({
                "Variable": ["Número de productos vendidos por vendedor", "Nivel de desempeño: bajo, medio y alto"],
                "Tipo de variable": ["Cuantitativa discreta", "Cualitativa ordinal"],
                "Escala de medición": ["Razón", "Ordinal"]
            }), hide_index=True, width="stretch")

    # Respuesta 3: Ordenar los datos y desviaciones (n = 40, min = 15, max = 31, rango = 16, suma = 899, media = 22.475)
    with st.container(border=True):
        st.markdown("#### ✅ 3. Ordenar los Datos: n, Mínimo, Máximo, Rango y Desviaciones")
        c4_r3a, c4_r3b = st.columns(list((1.5, 1)))
        with c4_r3a:
            df_ord4 = pd.DataFrame({
                "N.º vendedor": [f"Vendedor {i}" for i in range(1, 41)],
                "Dato original (xi)": ventas,
                "Dato ordenado": ventas_ord,
                "xi − x̄": [round(x - media_4, 4) for x in ventas],
                "(xi − x̄)²": [round((x - media_4) ** 2, 4) for x in ventas]
            })
            st.dataframe(df_ord4, hide_index=True, width="stretch", height=310)
        with c4_r3b:
            st.dataframe(pd.DataFrame({
                "Medida": ["Número de observaciones", "Valor mínimo", "Valor máximo", "Rango", "Suma Σxi", "Media (x̄)", "Suma Σ(xi − x̄)²"],
                "Fórmula Excel": ["=CONTAR(B15:B54)", "=MIN(B15:B54)", "=MAX(B15:B54)", "=MAX−MIN", "=SUMA(B15:B54)", "=PROMEDIO(B15:B54)", "=SUMA(E15:E54)"],
                "Resultado": ["40", "15", "31", "16", "899", "22.4750", "691.975"]
            }), hide_index=True, width="stretch", height=310)

    # Respuesta 4: Tabla de Frecuencias + Interpretación
    with st.container(border=True):
        st.markdown("#### ✅ 4. Tabla de Frecuencias (Intervalos Exigidos) e Interpretación")
        c4_r4a, c4_r4b = st.columns(list((1.35, 1)))
        with c4_r4a:
            intervalos_4 = [(15, 17), (18, 20), (21, 23), (24, 26), (27, 29), (30, 32)]
            filas_i4, f_ac4 = [], 0
            for li, ls in intervalos_4:
                fi = sum(1 for x in ventas if li <= x <= ls)
                f_ac4 += fi
                filas_i4.append({
                    "Intervalo": f"{li}–{ls}",
                    "Lím. Inf.": li,
                    "Lím. Sup.": ls,
                    "Marca (xi)": (li + ls) / 2,
                    "fi": fi,
                    "hi": round(fi / 40, 3),
                    "Porcentaje": f"{fi / 40 * 100:.1f}%",
                    "Fi": f_ac4
                })
            df_int4 = pd.DataFrame(filas_i4)
            st.dataframe(df_int4, hide_index=True, width="stretch")

        with c4_r4b:
            st.dataframe(pd.DataFrame({
                "Pregunta": [
                    "¿Cuál es el intervalo con mayor frecuencia?",
                    "¿Qué porcentaje de vendedores se encuentra entre 21 y 26 productos?",
                    "¿Qué porcentaje presenta ventas de 25 productos o más?",
                    "¿Cuántos vendedores pertenecen al nivel de desempeño bajo?",
                    "¿Qué información proporciona la frecuencia acumulada?"
                ],
                "Respuesta": ["21–23", "45.0%", "32.5%", "11", "Indica cuántos vendedores se acumulan hasta cada intervalo."],
                "Conteo": ["10", "18", "13", "11", "Fi: suma progresiva"]
            }), hide_index=True, width="stretch")

    # Respuesta 5: Representación Gráfica (Tres niveles de desempeño)
    with st.container(border=True):
        st.markdown("#### ✅ 5. Representación Gráfica — Tres Niveles de Desempeño")
        c4_r5a, c4_r5b = st.columns(list((1, 1.3)))
        with c4_r5a:
            df_niv4 = pd.DataFrame({
                "Nivel": ["Bajo", "Medio", "Alto"],
                "Criterio": ["Menos de 20 productos vendidos", "De 20 a 24 productos vendidos", "25 productos vendidos o más"],
                "Vendedores": list((11, 16, 13)),
                "Porcentaje": ["27.5%", "40.0%", "32.5%"]
            })
            st.dataframe(df_niv4, hide_index=True, width="stretch")
            st.info("**Interpretación Gráfica:** El gráfico compara los tres niveles de desempeño establecidos por la empresa: **bajo (<20)** con 27.5% (11 vendedores), **medio (20–24)** con 40.0% (16 vendedores, siendo el más frecuente) y **alto (≥25)** con 32.5% (13 vendedores).")

        with c4_r5b:
            fig_bar4 = px.bar(
                df_niv4, x="Vendedores", y="Nivel", orientation="h", text="Vendedores",
                title="Distribución de vendedores según nivel de desempeño",
                color="Nivel", color_discrete_sequence=["#94A3B8", "#38BDF8", "#10B981"]
            )
            fig_bar4.update_traces(textposition="outside")
            fig_bar4.update_layout(height=300, margin=dict(l=10, r=25, t=35, b=10), xaxis=dict(range=list((0, 19))), showlegend=False)
            st.plotly_chart(fig_bar4, width="stretch")
    # Respuesta 6 y Respuesta 7
    c4_r6, c4_r7 = st.columns(2)
    with c4_r6:
        with st.container(border=True):
            st.markdown("#### ✅ 6. Media Aritmética, Mediana y Moda")
            st.dataframe(pd.DataFrame({
                "Medida": ["Media aritmética", "Mediana", "Moda"],
                "Resultado": ["22.4750", "22.0000", "21.0000"],
                "Interpretación": [
                    "En promedio, cada vendedor vendió aproximadamente 22.48 productos.",
                    "La mediana es 22 productos, lo que indica que el valor central de los datos ordenados (posiciones 20 y 21) se encuentra en 22 productos vendidos.",
                    "La moda es 21 productos, porque es el número de productos vendidos que aparece con mayor frecuencia entre los 40 vendedores."
                ]
            }), hide_index=True, width="stretch")

    with c4_r7:
        with st.container(border=True):
            st.markdown("#### ✅ 7. Medidas de Posición — Cuartiles, D7 y Percentiles")
            st.caption("Convención utilizada: Pos(Qk) = k(n+1)/4; Pos(Dk) = k(n+1)/10; Pos(Pk) = k(n+1)/100 con interpolación lineal entre los datos ordenados.")
            st.dataframe(pd.DataFrame({
                "Medida": ["Q1", "Q2", "Q3", "D7", "P25", "P50", "P75"],
                "Posición": ["10.25", "20.50", "30.75", "28.70", "10.25", "20.50", "30.75"],
                "Resultado": ["19.00", "22.00", "25.75", "25.00", "19.00", "22.00", "25.75"],
                "Interpretación": [
                    "Primer cuartil = P25 (25% de los datos hasta 19.00).",
                    "Segundo cuartil = P50 = mediana (22.00).",
                    "Tercer cuartil = P75 (75% de los datos hasta 25.75).",
                    "Deja por debajo aproximadamente al 70% de los datos (25.00).",
                    "Primer cuartil; coincide con Q1.",
                    "Percentil 50; coincide con Q2 y la mediana.",
                    "Tercer cuartil; coincide con Q3."
                ]
            }), hide_index=True, width="stretch")

    # Respuesta 8: Rango, Varianza, Desviación Estándar y Coeficiente de Variación
    with st.container(border=True):
        st.markdown("#### ✅ 8. Rango, Varianza, Desviación Estándar y Coeficiente de Variación")
        st.dataframe(pd.DataFrame({
            "Medida": ["Rango", "Varianza muestral (s²)", "Desviación estándar muestral (s)", "Coeficiente de variación (CV)"],
            "Fórmula de la teoría": ["Xmáx − Xmín", "Σ(xi−x̄)² / (n−1)", "√s²", "s / x̄ × 100"],
            "Resultado": ["16.0000", "17.7429", "4.2122", "18.74%"],
            "Interpretación": [
                "La diferencia entre el máximo y el mínimo es 16 productos.",
                "Mide la dispersión cuadrática respecto de la media. Se usa VAR.S por tratarse de varianza muestral.",
                "Es la raíz de la varianza y se expresa en productos vendidos.",
                "Expresa la desviación estándar como porcentaje de la media (variabilidad baja: 18.74%)."
            ]
        }), hide_index=True, width="stretch")

        # Exportar Caso 4 Completo a Excel (.xlsx)
        out_c4 = io.BytesIO()
        wb4 = xlsxwriter.Workbook(out_c4, {'in_memory': True})
        ws4 = wb4.add_worksheet("Caso 4 - Ventas")
        f_tit4 = wb4.add_format({'bold': True, 'font_size': 12, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
        f_hdr4 = wb4.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
        f_cel4 = wb4.add_format({'border': 1, 'align': 'center'})
        f_num4 = wb4.add_format({'border': 1, 'align': 'right', 'num_format': '0.0000'})

        ws4.set_column('A:E', 18)
        ws4.merge_range('A1:E1', "EJERCICIO 4 — ANÁLISIS ESTADÍSTICO DEL EQUIPO DE VENTAS (n = 40)", f_tit4)
        for c_i, col_n in enumerate(df_ord4.columns):
            ws4.write(2, c_i, col_n, f_hdr4)
        for r_i, row_v in df_ord4.iterrows():
            for c_i, val_c in enumerate(row_v):
                ws4.write(3 + r_i, c_i, val_c, f_cel4 if c_i < 3 else f_num4)
        wb4.close()

        st.download_button(
            label="📊 Descargar Resolución Completa del Caso 4 en Excel (.xlsx)",
            data=out_c4.getvalue(),
            file_name="Caso4_Equipo_Ventas.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
with tab_c5:
    df_est5 = pd.DataFrame(db_c5["estudiantes"])

    # ==========================================
    # PREGUNTA 5 COMPLETA (ENUNCIADO + TABLA DE 30 ESTUDIANTES + 7 INCISOS)
    # ==========================================
    with st.container(border=True):
        st.markdown("### 📝 Pregunta 5 — Enunciado y Datos del Examen")
        st.markdown("""
        **5.** Una institución de educación superior desea analizar el rendimiento académico y algunos hábitos de estudio de sus estudiantes para identificar factores que podrían estar relacionados con su desempeño.

        Se seleccionó una **muestra de 30 estudiantes** de una **población de 300 estudiantes** matriculados en un determinado curso.

        Para cada estudiante se registraron las siguientes variables: **Edad** (en años), **Sexo**, **Horas de estudio semanal**, **Modalidad de estudio**, **Nota final** (en una escala de 0 a 20), **Número de cursos desaprobados**, **Nivel de satisfacción con el curso**.

        **Los datos obtenidos fueron:**
        """)

        st.dataframe(df_est5, hide_index=True, width="stretch", height=320)

        st.markdown("""
        **A partir de esta información, se deberá realizar un análisis estadístico descriptivo completo. Es decir:**
        1. Identificar la población y la muestra.
        2. Identifiquen las variables presentes en la situación y clasifíquenlas según corresponda (*Variable | Tipo de variable | Escala de medición*).
        3. Ordenar los datos.
        4. Representación gráfica: Seleccione y construya el gráfico más apropiado para representar la variable **Modalidad** y **Satisfacción**. Justifique su elección. Represente la distribución de las **notas finales** mediante un histograma.
        5. Considere las siguientes notas: `12, 15, 17, 11, 14, 18, 13, 10, 16, 12, 17, 11, 15, 13, 16, 9, 14, 16, 12, 18, 13, 10, 16, 14, 17, 12, 15, 9, 17, 13`. Calcular: media aritmética, mediana, moda. Compare las tres medidas obtenidas. Interprete.
        6. Determinen: Primer cuartil ($Q_1$), $Q_2$, $Q_3$, interpreten al menos dos de los resultados.
        7. Determinen: rango, varianza, desviación estándar, coeficiente de variación.
        """)

    st.divider()
    st.markdown("### 📊 Desarrollo y Respuestas Completas (Ejercicio 5)")

    # Respuesta 1 y Respuesta 2
    c5_r1, c5_r2 = st.columns(list((1, 1.4)))
    with c5_r1:
        with st.container(border=True):
            st.markdown("#### ✅ 1. Población y Muestra")
            st.dataframe(pd.DataFrame({
                "Elemento": ["Población", "Muestra"],
                "Respuesta": ["300 estudiantes matriculados en el curso", "30 estudiantes seleccionados"]
            }), hide_index=True, width="stretch")

    with c5_r2:
        with st.container(border=True):
            st.markdown("#### ✅ 2. Variables, Tipo y Escala de Medición")
            st.dataframe(pd.DataFrame({
                "Variable": ["Edad", "Sexo", "Horas de estudio semanal", "Modalidad", "Nota final", "Número de cursos desaprobados", "Nivel de satisfacción"],
                "Tipo de variable": ["Cuantitativa continua", "Cualitativa nominal", "Cuantitativa continua", "Cualitativa nominal", "Cuantitativa continua", "Cuantitativa discreta", "Cualitativa ordinal"],
                "Escala de medición": ["Razón", "Nominal", "Razón", "Nominal", "Intervalo", "Razón", "Ordinal"]
            }), hide_index=True, width="stretch")

    # Respuesta 3: Ordenamiento y Resumen de los Datos
    with st.container(border=True):
        st.markdown("#### ✅ 3. Ordenamiento y Resumen de los Datos")
        c5_r3a, c5_r3b = st.columns(list((1.1, 1)))
        with c5_r3a:
            df_res_ord5 = pd.DataFrame({
                "Variable": ["Edad", "Horas de estudio", "Nota final", "Cursos desaprobados"],
                "n": list((30, 30, 30, 30)),
                "Mínimo": list((18, 3, 9, 0)),
                "Máximo": list((24, 13, 18, 3)),
                "Rango": list((6, 10, 9, 3))
            })
            st.dataframe(df_res_ord5, hide_index=True, width="stretch")
        with c5_r3b:
            df_ord_vars5 = pd.DataFrame({
                "Edad": sorted(df_est5["Edad"]),
                "Horas estudio": sorted(df_est5["Horas"]),
                "Nota final": sorted(df_est5["Nota"]),
                "Cursos desaprob.": sorted(df_est5["Desaprobados"])
            })
            st.dataframe(df_ord_vars5, hide_index=True, width="stretch", height=230)

    # Respuesta 4: Tablas de Frecuencia y Representación Gráfica
    with st.container(border=True):
        st.markdown("#### ✅ 4. Tablas de Frecuencia y Representación Gráfica")
        t5_1, t5_2, t5_3 = st.columns(3)
        with t5_1:
            df_mod5 = pd.DataFrame({"Categoría": ["Presencial", "Virtual"], "fi": list((15, 15)), "hi": [0.5, 0.5], "%": ["50.00%", "50.00%"]})
            st.markdown("**Modalidad**")
            st.dataframe(df_mod5, hide_index=True, width="stretch")
        with t5_2:
            df_sat5 = pd.DataFrame({"Categoría": ["Baja", "Media", "Alta"], "fi": list((6, 11, 13)), "hi": [0.2, 0.3667, 0.4333], "%": ["20.00%", "36.67%", "43.33%"]})
            st.markdown("**Satisfacción**")
            st.dataframe(df_sat5, hide_index=True, width="stretch")
        with t5_3:
            notas5 = df_est5["Nota"]
            interv5 = [(9, 10), (11, 12), (13, 14), (15, 16), (17, 18)]
            df_not_i5 = pd.DataFrame({"Intervalo": [f"{a}–{b}" for a, b in interv5], "fi": [sum(1 for x in notas5 if a <= x <= b) for a, b in interv5]})
            st.markdown("**Notas Finales**")
            st.dataframe(df_not_i5, hide_index=True, width="stretch")

        g5_1, g5_2, g5_3 = st.columns(3)
        with g5_1:
            fig_m5 = px.bar(df_mod5, x="fi", y="Categoría", orientation="h", text="fi", title="Modalidad")
            fig_m5.update_traces(marker_color="#38BDF8", textposition="outside")
            fig_m5.update_layout(height=270, margin=dict(l=10, r=20, t=35, b=10), xaxis=dict(range=list((0, 18))))
            st.plotly_chart(fig_m5, width="stretch")
            st.info("La muestra está distribuida de manera equitativa según la modalidad: **15 estudiantes (50%)** estudian presencial y **15 (50%)** virtual.")

        with g5_2:
            fig_s5 = px.bar(df_sat5, x="fi", y="Categoría", orientation="h", text="fi", title="SATISFACCIÓN")
            fig_s5.update_traces(marker_color="#10B981", textposition="outside")
            fig_s5.update_layout(height=270, margin=dict(l=10, r=20, t=35, b=10), xaxis=dict(range=list((0, 16))))
            st.plotly_chart(fig_s5, width="stretch")
            st.info("El nivel de satisfacción más frecuente es **Alto** con **13 estudiantes (43.33%)**, seguido de Medio con 11 (36.67%) y Bajo con 6 (20%).")

        with g5_3:
            fig_n5 = px.bar(df_not_i5, x="Intervalo", y="fi", text="fi", title="NOTAS FINALES")
            fig_n5.update_traces(marker_color="#818CF8", textposition="outside")
            fig_n5.update_layout(height=270, margin=dict(l=10, r=10, t=35, b=10), yaxis=dict(range=list((0, 9))), bargap=0.04)
            st.plotly_chart(fig_n5, width="stretch")
            st.info("Los intervalos **13–14** y **15–16** presentan la mayor frecuencia (**7 estudiantes cada uno**), concentrando el rendimiento entre 13 y 16 puntos.")
    media_5 = float(notas5.mean()) # 13.8333
    var_5 = float(notas5.var(ddof=1)) # 7.1092
    std_5 = float(notas5.std(ddof=1)) # 2.6663
    cv_5 = (std_5 / media_5) * 100 # 19.27%

    # Respuesta 5 y Respuesta 6
    c5_r5, c5_r6 = st.columns(2)
    with c5_r5:
        with st.container(border=True):
            st.markdown("#### ✅ 5. Media, Mediana y Moda — Nota Final")
            st.dataframe(pd.DataFrame({
                "Medida": ["Media", "Mediana", "Moda"],
                "Resultado": [f"{media_5:.4f}", "14", "12, 13, 16 y 17"],
                "Interpretación": [
                    "Promedio de la nota final (13.83 puntos).",
                    "Los valores centrales son las posiciones 15 y 16 (ambas iguales a 14).",
                    "Distribución multimodal: cada uno de esos cuatro puntajes aparece 4 veces."
                ]
            }), hide_index=True, width="stretch")

    with c5_r6:
        with st.container(border=True):
            st.markdown("#### ✅ 6. Medidas de Posición — Cuartiles")
            st.dataframe(pd.DataFrame({
                "Medida": ["Q1", "Q2", "Q3"],
                "Posición": ["7.75", "15.5", "23.25"],
                "Resultado": list((12, 14, 16)),
                "Interpretación": [
                    "Aproximadamente el 25% de las observaciones se encuentra hasta Q1 (12 puntos).",
                    "Q2 coincide con la mediana (14 puntos).",
                    "Aproximadamente el 75% de las observaciones se encuentra hasta Q3 (16 puntos)."
                ]
            }), hide_index=True, width="stretch")

    # Respuesta 7: Medidas de Dispersión — Nota Final
    with st.container(border=True):
        st.markdown("#### ✅ 7. Medidas de Dispersión — Nota Final")
        st.dataframe(pd.DataFrame({
            "Medida": ["Rango", "Varianza muestral (s²)", "Desviación estándar muestral (s)", "Coeficiente de variación (CV)"],
            "Resultado": ["9", f"{var_5:.4f}", f"{std_5:.4f}", f"{cv_5:.2f}%"],
            "Interpretación": [
                "Diferencia entre la nota máxima (18) y mínima (9).",
                "Se utiliza VAR.S porque los 30 estudiantes constituyen una muestra de 300.",
                "Raíz cuadrada de la varianza muestral (dispersión promedio de 2.67 puntos).",
                "Desviación estándar relativa respecto de la media (19.27%, variabilidad baja)."
            ]
        }), hide_index=True, width="stretch")

        # Exportar Caso 5 Completo a Excel (.xlsx)
        out_c5 = io.BytesIO()
        wb5 = xlsxwriter.Workbook(out_c5, {'in_memory': True})
        ws5 = wb5.add_worksheet("Caso 5 - Estudiantes")
        f_tit5 = wb5.add_format({'bold': True, 'font_size': 12, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
        f_hdr5 = wb5.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
        f_cel5 = wb5.add_format({'border': 1, 'align': 'center'})

        ws5.set_column('A:H', 16)
        ws5.merge_range('A1:H1', "EJERCICIO 5 — ANÁLISIS ESTADÍSTICO DE ESTUDIANTES (n = 30)", f_tit5)
        for c_i, col_n in enumerate(df_est5.columns):
            ws5.write(2, c_i, col_n, f_hdr5)
        for r_i, row_v in df_est5.iterrows():
            for c_i, val_c in enumerate(row_v):
                ws5.write(3 + r_i, c_i, val_c, f_cel5)
        wb5.close()

        st.download_button(
            label="📊 Descargar Resolución Completa del Caso 5 en Excel (.xlsx)",
            data=out_c5.getvalue(),
            file_name="Caso5_Estudiantes.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
# ==============================================================================
# CASO 6: EMPRESA COMERCIALIZADORA DE PRODUCTOS TECNOLÓGICOS (n = 32)
# ==============================================================================
with tab_c6:
  df_raw6 = pd.DataFrame(db_c6["datos_crudos"])

  # Lógica de depuración
  df_clean6 = df_raw6.copy()
  df_clean6["Ventas"] = df_clean6["Ventas"].replace("veinticinco", 25)
  df_clean6["Ventas"] = pd.to_numeric(df_clean6["Ventas"], errors="coerce")
  df_clean6.loc[df_clean6["Ventas"] < 0, "Ventas"] = np.nan
  df_clean6["Area"] = df_clean6["Area"].str.upper()
  df_clean6["Area_Cod"] = df_clean6["Area"].map({"A": 1, "B": 2, "C": 3})
  ventas_v6 = np.sort(df_clean6["Ventas"].dropna().astype(int).values)

  # --- ENUNCIADO Y DATOS ---
  st.subheader("📄 Enunciado y Base de Datos del Caso 6")
  st.info(
      f"**6.** {db_c6['contexto']} Se seleccionó una muestra de **30"
      " vendedores** y el auditor detectó **4 registros adicionales**"
      " (Vendedores 31 al 34)."
  )

  with st.expander(
      "Ver Base de Datos Original (30) + Registros de Auditoría (31–34)",
      expanded=False,
  ):
    st.dataframe(df_raw6, use_container_width=True, hide_index=True)

  st.divider()

  # --- PREGUNTA 1 ---
  st.subheader("1️⃣ Pregunta 1 — Población y Muestra")
  col_p1, col_m1 = st.columns(2)
  col_p1.success(f"**Población:** {db_c6['poblacion_muestra']['poblacion']}")
  col_m1.info(f"**Muestra:** {db_c6['poblacion_muestra']['muestra']}")

  st.divider()

  # --- PREGUNTA 2 ---
  st.subheader("2️⃣ Pregunta 2 — Identificación y Clasificación de Variables")
  st.dataframe(
      pd.DataFrame(db_c6["variables"]), use_container_width=True, hide_index=True
  )

  st.divider()

  # --- PREGUNTA 3 ---
  st.subheader(
      "3️⃣ Pregunta 3 — Calidad de Datos, Depuración, Codificación y Datos"
      " Ordenados"
  )
  st.markdown("**a) Problemas de calidad y decisiones de depuración:**")
  st.dataframe(
      pd.DataFrame(db_c6["auditoria"]), use_container_width=True, hide_index=True
  )

  c_cod, c_ord = st.columns([1, 2])
  with c_cod:
    st.markdown("**b) Codificación de Área:**")
    st.dataframe(
        pd.DataFrame(db_c6["codificacion_area"]),
        use_container_width=True,
        hide_index=True,
    )
  with c_ord:
    st.markdown(
        f"**c) Datos válidos de Ventas ordenados (n = {len(ventas_v6)}):**"
    )
    st.code(", ".join(map(str, ventas_v6)))
    st.caption(
        "**Justificación Ventas = -3:** Es un valor imposible en el dominio"
        " real (no hay ventas negativas); excluirlo evita sesgar a la baja la"
        " media y distorsionar la dispersión."
    )

  st.divider()

  # --- PREGUNTA 4 ---
  st.subheader(
      "4️⃣ Pregunta 4 — Tablas de Frecuencia, Representación Gráfica y"
      " Análisis"
  )
  bins6 = [13, 18, 23, 28, 33, 38]
  etiquetas6 = ["13–17", "18–22", "23–27", "28–32", "33–37"]
  cortes6 = pd.cut(ventas_v6, bins=bins6, labels=etiquetas6, right=False)
  fi6 = cortes6.value_counts().sort_index()
  hi6 = fi6 / len(ventas_v6)

  df_freq6 = pd.DataFrame({
      "Intervalo": etiquetas6,
      "fi": fi6.values,
      "hi": hi6.values,
      "%": (hi6 * 100).round(3).values,
      "Fi": fi6.cumsum().values,
      "% acumulado": (hi6.cumsum() * 100).round(3).values,
  })

  fi_sat6 = (
      df_clean6["Satisfaccion"]
      .dropna()
      .value_counts()
      .reindex(["Baja", "Media", "Alta"])
  )
  df_sat6 = pd.DataFrame({
      "Nivel": fi_sat6.index,
      "fi": fi_sat6.values,
      "%": ((fi_sat6 / fi_sat6.sum()) * 100).round(2).values,
  })

  ct1, ct2 = st.columns(2)
  with ct1:
    st.markdown("**Tabla de Frecuencias – Ventas (n = 32)**")
    st.dataframe(df_freq6, use_container_width=True, hide_index=True)
  with ct2:
    st.markdown("**Tabla de Frecuencias – Satisfacción Laboral (n = 30)**")
    st.dataframe(df_sat6, use_container_width=True, hide_index=True)

  fig6, ax6 = plt.subplots(1, 2, figsize=(12, 4.2))
  fig6.patch.set_alpha(0.0)
  for a in ax6:
    a.set_facecolor("#0F172A")
    a.tick_params(colors="white")
    a.xaxis.label.set_color("white")
    a.yaxis.label.set_color("white")
    a.title.set_color("white")

  ax6[0].hist(
      ventas_v6, bins=bins6, color="#38BDF8", edgecolor="#0F172A", alpha=0.9
  )
  ax6[0].set_title("Histograma: Número de Ventas (n = 32)", fontweight="bold")
  ax6[0].set_xlabel("Intervalos de Ventas")
  ax6[0].set_ylabel("Frecuencia (fi)")
  ax6[0].set_xticks(bins6)
  ax6[0].grid(axis="y", linestyle="--", alpha=0.3, color="white")

  bars6 = ax6[1].bar(
      df_sat6["Nivel"],
      df_sat6["fi"],
      color=["#F87171", "#FBBF24", "#34D399"],
      edgecolor="#0F172A",
      width=0.5,
  )
  ax6[1].set_title(
      "Gráfico de Barras: Satisfacción Laboral (n = 30)", fontweight="bold"
  )
  ax6[1].set_xlabel("Nivel de Satisfacción")
  ax6[1].set_ylabel("Frecuencia (fi)")
  ax6[1].set_ylim(0, 16)
  ax6[1].grid(axis="y", linestyle="--", alpha=0.3, color="white")
  for b, p in zip(bars6, df_sat6["%"]):
    ax6[1].text(
        b.get_x() + b.get_width() / 2,
        b.get_height() + 0.4,
        f"{int(b.get_height())} ({p:.1f}%)",
        ha="center",
        color="white",
        fontweight="bold",
    )

  plt.tight_layout()
  st.pyplot(fig6)

  st.info(
      "**Comparación de gráficos:**"
      f" {db_c6['interpretaciones']['comparacion_graficos']}"
  )
  st.warning(
      "**Decisión sobre gráfico circular en Monto vendido:**"
      f" {db_c6['interpretaciones']['grafico_circular']}"
  )

  st.divider()

  # --- PREGUNTAS 5, 6 Y 7 ---
  media6 = float(np.mean(ventas_v6))
  mediana6 = float(np.median(ventas_v6))
  moda6 = int(pd.Series(ventas_v6).mode()[0])
  q1_6 = float(np.quantile(ventas_v6, 0.25, method="weibull"))
  q2_6 = float(np.quantile(ventas_v6, 0.50, method="weibull"))
  q3_6 = float(np.quantile(ventas_v6, 0.75, method="weibull"))
  rango6 = int(np.max(ventas_v6) - np.min(ventas_v6))
  var6 = float(np.var(ventas_v6, ddof=1))
  de6 = float(np.std(ventas_v6, ddof=1))
  cv6 = (de6 / media6) * 100

  st.subheader("5️⃣ Pregunta 5 — Medidas de Tendencia Central (Ventas)")
  m1, m2, m3 = st.columns(3)
  m1.metric("Media aritmética", f"{media6:.5f}")
  m2.metric("Mediana", f"{mediana6:.1f}")
  m3.metric("Moda", f"{moda6}")
  st.success(
      f"**Interpretación:** {db_c6['interpretaciones']['tendencia_central']}"
  )

  st.divider()

  st.subheader("6️⃣ Pregunta 6 — Cuartiles (Método posición k(n+1)/4)")
  qcol1, qcol2, qcol3 = st.columns(3)
  qcol1.metric("Q1 (Pos. 8.25)", f"{q1_6:.2f}")
  qcol2.metric("Q2 (Pos. 16.50)", f"{q2_6:.1f}")
  qcol3.metric("Q3 (Pos. 24.75)", f"{q3_6:.1f}")
  st.success(f"**Interpretación:** {db_c6['interpretaciones']['cuartiles']}")

  st.divider()

  st.subheader("7️⃣ Pregunta 7 — Medidas de Dispersión (Ventas)")
  dcol1, dcol2, dcol3, dcol4 = st.columns(4)
  dcol1.metric("Rango (R)", f"{rango6}")
  dcol2.metric("Varianza muestral (s²)", f"{var6:.4f}")
  dcol3.metric("Desviación estándar (s)", f"{de6:.4f}")
  dcol4.metric("Coef. de variación (CV)", f"{cv6:.2f}%")
  st.success(f"**Interpretación:** {db_c6['interpretaciones']['dispersion']}")
  st.divider()

  # --- DESCARGA EJECUTIVA EN EXCEL (.XLSX) DEL CASO 6 ---
  out_c6 = io.BytesIO()
  wb6 = xlsxwriter.Workbook(out_c6, {'in_memory': True})

  f_tit6 = wb6.add_format({'bold': True, 'font_size': 12, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'align': 'center'})
  f_sub6 = wb6.add_format({'bold': True, 'font_size': 10, 'bg_color': '#D9E1F2', 'font_color': '#1F4E78', 'border': 1})
  f_hdr6 = wb6.add_format({'bold': True, 'bg_color': '#4472C4', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
  f_cel6 = wb6.add_format({'border': 1, 'align': 'center'})
  f_num6 = wb6.add_format({'border': 1, 'align': 'right', 'num_format': '0.00'})

  # Hoja 1: Base de Datos Depurada y Codificada (n = 34 / 32 válidas)
  ws6_bd = wb6.add_worksheet("1. Base Depurada")
  ws6_bd.set_column('A:I', 15)
  ws6_bd.merge_range('A1:I1', "CASO 6 — BASE DE DATOS DEPURADA Y CODIFICADA (VENDEDORES 1–34)", f_tit6)

  for c_i, col_n in enumerate(df_clean6.columns):
    ws6_bd.write(2, c_i, col_n, f_hdr6)
  for r_i, row_v in df_clean6.iterrows():
    for c_i, val_c in enumerate(row_v):
      ws6_bd.write(3 + r_i, c_i, "" if pd.isna(val_c) else val_c, f_cel6)

  # Hoja 2: Tablas de Frecuencia e Indicadores Estadísticos
  ws6_res = wb6.add_worksheet("2. Resultados y Frecuencias")
  ws6_res.set_column('A:F', 24)
  ws6_res.merge_range('A1:F1', "CASO 6 — TABLAS DE FRECUENCIA Y MEDIDAS ESTADÍSTICAS (n = 32 VENTAS VÁLIDAS)", f_tit6)

  ws6_res.merge_range('A3:F3', "A) TABLA DE FRECUENCIAS – NÚMERO DE VENTAS (n = 32)", f_sub6)
  for c_i, col_n in enumerate(df_freq6.columns):
    ws6_res.write(4, c_i, col_n, f_hdr6)
  for r_i, row_v in df_freq6.iterrows():
    for c_i, val_c in enumerate(row_v):
      ws6_res.write(5 + r_i, c_i, val_c, f_cel6 if c_i < 2 else f_num6)

  ws6_res.merge_range('A12:C12', "B) TABLA DE FRECUENCIAS – SATISFACCIÓN LABORAL (n = 30)", f_sub6)
  for c_i, col_n in enumerate(df_sat6.columns):
    ws6_res.write(13, c_i, col_n, f_hdr6)
  for r_i, row_v in df_sat6.iterrows():
    for c_i, val_c in enumerate(row_v):
      ws6_res.write(14 + r_i, c_i, val_c, f_cel6 if c_i < 2 else f_num6)

  ws6_res.merge_range('A19:C19', "C) RESUMEN DE TENDENCIA CENTRAL, POSICIÓN Y DISPERSIÓN", f_sub6)
  ws6_res.write(20, 0, "Indicador Estadístico", f_hdr6)
  ws6_res.write(20, 1, "Valor Calculado", f_hdr6)
  ws6_res.write(20, 2, "Criterio / Método", f_hdr6)

  resumen_c6 = [
      ("Media aritmética (x̄)", round(media6, 5), "Promedio de 32 ventas válidas"),
      ("Mediana (Me)", round(mediana6, 1), "Valor central ordenado"),
      ("Moda (Mo)", moda6, "Valor más frecuente"),
      ("Primer cuartil (Q1)", round(q1_6, 2), "Posición 8.25 — k(n+1)/4"),
      ("Segundo cuartil (Q2)", round(q2_6, 1), "Posición 16.50 — k(n+1)/4"),
      ("Tercer cuartil (Q3)", round(q3_6, 1), "Posición 24.75 — k(n+1)/4"),
      ("Rango (R)", rango6, "Xmáx (34) − Xmín (13)"),
      ("Varianza muestral (s²)", round(var6, 4), "VAR.S (n − 1)"),
      ("Desviación estándar (s)", round(de6, 4), "Raíz cuadrada de s²"),
      ("Coeficiente de variación (CV %)", round(cv6, 2), "(s / x̄) × 100")
  ]
  for idx_r, (ind_n, ind_v, ind_m) in enumerate(resumen_c6):
    ws6_res.write(21 + idx_r, 0, ind_n, f_cel6)
    ws6_res.write(21 + idx_r, 1, ind_v, f_num6)
    ws6_res.write(21 + idx_r, 2, ind_m, f_cel6)

  wb6.close()

  st.download_button(
      label="📊 Descargar Reporte Completo del Caso 6 en Excel (.xlsx)",
      data=out_c6.getvalue(),
      file_name="Caso6_Auditoria_Ventas_Completo.xlsx",
      mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
      width="stretch"
  )

