import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from graficos import estilizar_matplotlib, estilizar_plotly, obtener_paleta
import json
import math
import io
import xlsxwriter

st.markdown("""
<style>
    .header-module { border-radius: 14px; padding: 1.5rem 2rem; margin-bottom: 1.5rem; }
    .kpi-box { border-radius: 12px; padding: 1rem; text-align: center; }
    .kpi-title { font-size: 0.78rem; font-weight: 700; text-transform: uppercase; }
    .kpi-val { font-size: 1.45rem; font-weight: 800; margin-top: 0.2rem; }
</style>
""", unsafe_allow_html=True)

with open("datos/proyecto_wifi.json", "r", encoding="utf-8") as f:
    db_wifi = json.load(f)

df_wifi = pd.DataFrame(db_wifi["base_datos"])

st.markdown(f'<div class="header-module"><span style="background:rgba(56,189,248,0.2); color:#7DD3FC; font-size:0.78rem; font-weight:700; padding:0.25rem 0.7rem; border-radius:6px; border:1px solid rgba(125,211,252,0.4);">PROYECTO INTEGRADOR • INGENIERÍA DE SISTEMAS</span><h1 style="margin:0.5rem 0 0.3rem 0; font-size:1.75rem;">{db_wifi["titulo"]}</h1><p style="margin:0; font-size:0.96rem;">Escenario simulado de monitoreo horario (N = 240 periodos | n = 51 observaciones).</p></div>', unsafe_allow_html=True)

tab_plan, tab_u1, tab_u2, tab_u3, tab_u4 = st.tabs([
    "📑 Planteamiento y Base (1–12)",
    "📊 Unidad I (25%)",
    "📈 Unidad II (50%)",
    "🎲 Unidad III (75%)",
    "🔔 Unidad IV (100%)"
])
def generar_excel_unidad1(df_base, df_frec):
    buf = io.BytesIO()
    wb = xlsxwriter.Workbook(buf, {'in_memory': True})

    # Estilos ejecutivos (Paleta Azul Marino Institucional)
    f_tit = wb.add_format({'bold': True, 'font_size': 13, 'bg_color': '#0F172A', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_sub = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#E2E8F0', 'font_color': '#0F172A', 'align': 'left', 'valign': 'vcenter', 'border': 1})
    f_hdr = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#1D4ED8', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_cel = wb.add_format({'font_size': 10, 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_izq = wb.add_format({'font_size': 10, 'align': 'left', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_num = wb.add_format({'font_size': 10, 'align': 'right', 'valign': 'vcenter', 'border': 1, 'num_format': '0.0000'})
    f_tot = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#DBEAFE', 'font_color': '#1E3A8A', 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_est = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#DCFCE7', 'font_color': '#166534', 'align': 'center', 'border': 1})
    f_deg = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#FEE2E2', 'font_color': '#991B1B', 'align': 'center', 'border': 1})

    # ------------------------------------------------------------------
    # HOJA 1: BASE_DATOS + CODIFICACIÓN (n = 51)
    # ------------------------------------------------------------------
    ws1 = wb.add_worksheet("1. Base_Datos_WiFi")
    ws1.set_row(0, 28)
    ws1.set_column('A:I', 15)
    ws1.merge_range('A1:I1', "PROYECTO INTEGRADOR WI-FI — BASE DE DATOS SIMULADA Y CODIFICADA (n = 51)", f_tit)
    headers_bd = ["ID", "Usuarios (X1)", "Señal dBm (X2)", "Latencia ms (Y)", "Descarga Mbps (X3)", "Pérdida % (X4)", "Incidencias (X5)", "Estado (Z)", "Estado_Código"]
    ws1.write_row(2, 0, headers_bd, f_hdr)
    for r_i in range(len(df_base)):
        fila = df_base.iloc[r_i]
        cod = 1 if fila["Estado"] == "Estable" else 2
        vals = [int(fila["ID"]), int(fila["Usuarios"]), int(fila["Senal"]), int(fila["Latencia"]), int(fila["Descarga"]), float(fila["Perdida"]), int(fila["Incidencias"]), fila["Estado"], cod]
        ws1.write_row(3 + r_i, 0, vals, f_cel)
        ws1.write(3 + r_i, 7, fila["Estado"], f_est if cod == 1 else f_deg)

    # ------------------------------------------------------------------
    # HOJA 2: CONTROL DE CALIDAD Y CODIFICACIÓN
    # ------------------------------------------------------------------
    ws2 = wb.add_worksheet("2. Limpieza_Codificacion")
    ws2.set_row(0, 28)
    ws2.set_column('A:A', 30)
    ws2.set_column('B:B', 38)
    ws2.set_column('C:C', 16)
    ws2.set_column('D:D', 42)
    ws2.merge_range('A1:D1', "TEMA 2 — CONTROL DE CALIDAD DE DATOS Y CODIFICACIÓN", f_tit)
    ws2.write_row(2, 0, ["Indicador Verificado", "Fórmula Aplicada en Excel", "Resultado", "Interpretación Técnica"], f_hdr)
    calidad_rows = [
        ("Número de observaciones (n)", "=CONTAR(Base_Datos!A2:A52)", "51", "Muestra completa sin pérdidas de registro."),
        ("Registros vacíos en Usuarios", "=CONTAR.BLANCO(Base_Datos!B2:B52)", "0", "Integridad del 100% en la variable principal."),
        ("Mínimo de usuarios conectados", "=MIN(Base_Datos!B2:B52)", "7", "Escenario de mínima carga horaria (ID 43)."),
        ("Máximo de usuarios conectados", "=MAX(Base_Datos!B2:B52)", "36", "Escenario de máxima congestión (ID 33)."),
        ("Periodos con Estado Estable (Cód. 1)", '=CONTAR.SI(Base_Datos!H2:H52;"Estable")', "37 (72.55%)", "Latencia ≤ 50 ms y pérdida ≤ 2%."),
        ("Periodos con Estado Degradado (Cód. 2)", '=CONTAR.SI(Base_Datos!H2:H52;"Degradado")', "14 (27.45%)", "Latencia > 50 ms o pérdida > 2%.")
    ]
    for idx_q, (ind, frm, res, interp) in enumerate(calidad_rows):
        ws2.write(3 + idx_q, 0, ind, f_izq)
        ws2.write(3 + idx_q, 1, frm, f_cel)
        ws2.write(3 + idx_q, 2, res, f_tot)
        ws2.write(3 + idx_q, 3, interp, f_izq)

    # ------------------------------------------------------------------
    # HOJA 3: TABLA DE FRECUENCIAS AGRUPADA (STURGES K=7) + GRÁFICO
    # ------------------------------------------------------------------
    ws3 = wb.add_worksheet("3. Frecuencias_Usuarios")
    ws3.set_row(0, 28)
    ws3.set_column('A:K', 14)
    ws3.merge_range('A1:K1', "TEMA 2 Y 3 — TABLA DE FRECUENCIAS AGRUPADA (STURGES K = 7) — USUARIOS CONECTADOS", f_tit)
    ws3.write_row(2, 0, list(df_frec.columns), f_hdr)
    for r_i in range(len(df_frec)):
        ws3.write_row(3 + r_i, 0, list(df_frec.iloc[r_i]), f_cel)
    ws3.write_row(10, 0, ["TOTAL", "—", "—", "—", "—", 51, 1.0000, "100.00%", 51, 1.0000, "100.00%"], f_tot)

    chart = wb.add_chart({'type': 'column'})
    chart.add_series({
        'name': 'Frecuencia Absoluta (fi)',
        'categories': ['3. Frecuencias_Usuarios', 3, 1, 9, 1],
        'values': ['3. Frecuencias_Usuarios', 3, 5, 9, 5],
        'fill': {'color': '#2563EB'},
        'data_labels': {'value': True}
    })
    chart.set_title({'name': 'Histograma de Usuarios Conectados (n = 51)'})
    chart.set_x_axis({'name': 'Intervalos de Usuarios'})
    chart.set_y_axis({'name': 'Frecuencia (fi)'})
    chart.set_legend({'none': True})
    ws3.insert_chart('B13', chart, {'x_scale': 1.45, 'y_scale': 1.15})

    # ------------------------------------------------------------------
    # HOJA 4: MEDIDAS DE TENDENCIA CENTRAL, POSICIÓN Y DISPERSIÓN
    # ------------------------------------------------------------------
    ws4 = wb.add_worksheet("4. Resumen_Estadistico")
    ws4.set_row(0, 28)
    ws4.set_column('A:A', 30)
    ws4.set_column('B:C', 20)
    ws4.set_column('D:D', 46)
    ws4.merge_range('A1:D1', "TEMAS 4, 5 Y 6 — TENDENCIA CENTRAL, POSICIÓN Y DISPERSIÓN (USUARIOS CONECTADOS)", f_tit)
    ws4.write_row(2, 0, ["Medida Estadística", "Datos Originales", "Datos Agrupados", "Interpretación Técnica"], f_hdr)

    resumen_u1 = [
        ("Suma total de observaciones (Σxi)", "1135", "1135.0", "Suma corregida sobre las 51 observaciones."),
        ("Media aritmética (x̄)", "22.2549 usuarios", "22.2549 usuarios", "Promedio de usuarios conectados por periodo horario."),
        ("Mediana (Me)", "23 usuarios", "22.87 usuarios", "El 50% de los periodos registra ≤ 23 usuarios conectados."),
        ("Moda (Mo)", "18 usuarios", "28.93 usuarios", "18 es el valor puntual más repetido; 28–32 es la clase modal."),
        ("Primer cuartil (Q1 = P25)", "15 usuarios", "—", "Posición 13: el 25% tiene hasta 15 usuarios."),
        ("Segundo cuartil (Q2 = P50 = D5)", "23 usuarios", "—", "Posición 26: coincide exactamente con la mediana."),
        ("Tercer cuartil (Q3 = P75)", "29 usuarios", "—", "Posición 39: el 75% tiene hasta 29 usuarios."),
        ("Deciles corregidos (D1 | D9)", "11 | 33.8 usuarios", "—", "Posiciones 5.2 (10%) y 46.8 (90% interpolado)."),
        ("Rango o recorrido (R)", "29 usuarios", "—", "Amplitud total entre máximo (36) y mínimo (7)."),
        ("Varianza muestral (s²)", "67.1137 usuarios²", "—", "Σ(xi − x̄)² / (n − 1) = 3355.6863 / 50."),
        ("Desviación estándar muestral (s)", "8.1923 usuarios", "—", "Dispersión promedio respecto a la media de 22.25."),
        ("Coeficiente de variación (CV)", "36.81%", "—", "Variabilidad relativa apreciable (s / x̄ × 100).")
    ]
    for idx_r, (med, orig, agr, intp) in enumerate(resumen_u1):
        ws4.write(3 + idx_r, 0, med, f_izq)
        ws4.write(3 + idx_r, 1, orig, f_tot)
        ws4.write(3 + idx_r, 2, agr, f_cel)
        ws4.write(3 + idx_r, 3, intp, f_izq)

    wb.close()
    return buf.getvalue()
def generar_excel_unidad2(df_base, df_residuos, df_pred):
    buf = io.BytesIO()
    wb = xlsxwriter.Workbook(buf, {'in_memory': True})

    f_tit = wb.add_format({'bold': True, 'font_size': 13, 'bg_color': '#0F172A', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_hdr = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#1D4ED8', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_cel = wb.add_format({'font_size': 10, 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_izq = wb.add_format({'font_size': 10, 'align': 'left', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_tot = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#DBEAFE', 'font_color': '#1E3A8A', 'align': 'center', 'valign': 'vcenter', 'border': 1})

    # Hoja 1: Correlación, Regresión Simple y Múltiple
    ws1 = wb.add_worksheet("1. Modelos_Regresion")
    ws1.set_row(0, 28)
    ws1.set_column('A:A', 34)
    ws1.set_column('B:B', 26)
    ws1.set_column('C:C', 48)
    ws1.merge_range('A1:C1', "UNIDAD II — RESUMEN DE CORRELACIÓN Y REGRESIÓN (SIMPLE Y MÚLTIPLE)", f_tit)
    ws1.write_row(2, 0, ["Parámetro / Estadístico", "Valor Calculado", "Fórmula e Interpretación Técnica"], f_hdr)

    filas_m2 = [
        ("Sumatorias Base (n = 51)", "ΣX=1135 | ΣY=2015", "ΣX²=28,615 | ΣY²=90,803 | ΣXY=50,879"),
        ("Coeficiente de Pearson (r)", "0.9849 (0.984881)", "Correlación lineal positiva muy fuerte entre Usuarios y Latencia."),
        ("Pendiente Simple (b₁)", "1.79855 ms/usuario", "Por cada usuario adicional, la latencia aumenta ~1.80 ms."),
        ("Intercepto Simple (b₀)", "-0.51677 ms", "Ordenada al origen matemática (rango observado: 7 a 36 usuarios)."),
        ("Ecuación Regresión Simple", "Ŷ = -0.51677 + 1.79855X", "Permite estimar latencia (ms) a partir de usuarios conectados."),
        ("Coeficiente Determinación (R²)", "0.9700 (97.00%)", "El 97% de la variabilidad de la latencia es explicada por Usuarios."),
        ("SSE y RMSE (Regresión Simple)", f"SSE={df_residuos['Residuo² (e²)'].sum():.2f} | RMSE={np.sqrt(df_residuos['Residuo² (e²)'].mean()):.4f} ms", "Suma cuadrática y error cuadrático medio de los 51 residuos."),
        ("Ecuación Regresión Múltiple", "Ŷ = 31.53727 + 0.65045X₁ − 0.00287X₂ − 0.21971X₃ + 5.58356X₄", "Incluye Usuarios (X₁), Señal (X₂), Descarga (X₃) y Pérdida (X₄)."),
        ("R² Regresión Múltiple", "0.9989 (99.89%)", "Ajuste conjunto elevado (precaución por posible multicolinealidad).")
    ]
    for idx, (p_n, p_v, p_i) in enumerate(filas_m2):
        ws1.write(3 + idx, 0, p_n, f_izq)
        ws1.write(3 + idx, 1, p_v, f_tot)
        ws1.write(3 + idx, 2, p_i, f_izq)

    # Hoja 2: Predicciones (Interpolación vs Extrapolación)
    ws2 = wb.add_worksheet("2. Predicciones")
    ws2.set_row(0, 28)
    ws2.set_column('A:D', 24)
    ws2.merge_range('A1:D1', "TEMA 4 — ESTIMACIONES MEDIANTE INTERPOLACIÓN Y EXTRAPOLACIÓN", f_tit)
    ws2.write_row(2, 0, list(df_pred.columns), f_hdr)
    for r_i in range(len(df_pred)):
        ws2.write_row(3 + r_i, 0, list(df_pred.iloc[r_i]), f_cel)

    # Hoja 3: Tabla Completa de Residuos (n = 51)
    ws3 = wb.add_worksheet("3. Analisis_Residuos")
    ws3.set_row(0, 28)
    ws3.set_column('A:F', 18)
    ws3.merge_range('A1:F1', "TEMA 6 — ANÁLISIS DE RESIDUOS DE REGRESIÓN SIMPLE (n = 51)", f_tit)
    ws3.write_row(2, 0, list(df_residuos.columns), f_hdr)
    for r_i in range(len(df_residuos)):
        ws3.write_row(3 + r_i, 0, list(df_residuos.iloc[r_i]), f_cel)

    wb.close()
    return buf.getvalue()
def generar_excel_unidad3():
    buf = io.BytesIO()
    wb = xlsxwriter.Workbook(buf, {'in_memory': True})

    f_tit = wb.add_format({'bold': True, 'font_size': 13, 'bg_color': '#0F172A', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_hdr = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#1D4ED8', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_cel = wb.add_format({'font_size': 10, 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_izq = wb.add_format({'font_size': 10, 'align': 'left', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_tot = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#DBEAFE', 'font_color': '#1E3A8A', 'align': 'center', 'valign': 'vcenter', 'border': 1})

    # Hoja 1: Análisis Combinatorio (Temas 2 al 6)
    ws1 = wb.add_worksheet("1. Analisis_Combinatorio")
    ws1.set_row(0, 28)
    ws1.set_column('A:A', 30)
    ws1.set_column('B:B', 32)
    ws1.set_column('C:C', 16)
    ws1.set_column('D:D', 44)
    ws1.merge_range('A1:D1', "UNIDAD III (TEMAS 2–6) — ANÁLISIS COMBINATORIO APLICADO AL PROYECTO WI-FI", f_tit)
    ws1.write_row(2, 0, ["Técnica Combinatoria", "Fórmula Excel", "Resultado", "Aplicación en el Proyecto"], f_hdr)
    comb_rows = [
        ("Principio de adición", "=5+3+4", "12", "Elegir 1 indicador excluyente entre 3 grupos (5, 3 y 4)."),
        ("Principio de multiplicación", "=3*4*2", "24", "Configurar prueba: 3 tipos × 4 horarios × 2 condiciones."),
        ("Permutación sin repetición (n=3)", "=FACT(3)", "6", "Ordenar 3 actividades: latencia, pérdida y descarga."),
        ("Permutación parcial P(5,3)", "=FACT(5)/FACT(5-3)", "60", "Seleccionar y ordenar 3 de 5 indicadores disponibles."),
        ("Permutación con repetición", "=FACT(5)/(FACT(2)*FACT(2)*FACT(1))", "30", "Secuencias con categorías repetidas (E, E, D, D, I)."),
        ("Permutación circular (n=4)", "=FACT(4-1)", "6", "Distribuir 4 ingenieros alrededor de mesa redonda."),
        ("Combinación simple C(5,3)", "=COMBINAT(5;3)", "10", "Seleccionar 3 de 5 indicadores sin importar orden."),
        ("Combinación aplicada C(6,4)", "=COMBINAT(6;4)", "15", "Seleccionar 4 de 6 indicadores para análisis complementario.")
    ]
    for idx, (t_n, f_ex, res, apl) in enumerate(comb_rows):
        ws1.write(3 + idx, 0, t_n, f_izq)
        ws1.write(3 + idx, 1, f_ex, f_cel)
        ws1.write(3 + idx, 2, res, f_tot)
        ws1.write(3 + idx, 3, apl, f_izq)

    # Hoja 2: Probabilidades sobre Base_Datos (Temas 7 al 10)
    ws2 = wb.add_worksheet("2. Probabilidad_BaseDatos")
    ws2.set_row(0, 28)
    ws2.set_column('A:A', 36)
    ws2.set_column('B:B', 16)
    ws2.set_column('C:C', 18)
    ws2.set_column('D:D', 44)
    ws2.merge_range('A1:D1', "UNIDAD III (TEMAS 7–10) — PROBABILIDAD EXPERIMENTAL Y CONDICIONAL (n = 51)", f_tit)
    ws2.write_row(2, 0, ["Evento / Regla Probabilística", "Frecuencia", "Probabilidad", "Interpretación sobre Base_Datos (n = 51)"], f_hdr)
    prob_rows = [
        ("Estado Estable (B)", "37 / 51", "72.55%", "Periodos con latencia ≤ 50 ms y pérdida ≤ 2%."),
        ("Estado Degradado (A)", "14 / 51", "27.45%", "Periodos con latencia > 50 ms o pérdida > 2%."),
        ("A: Latencia > 50 ms", "10 / 51", "19.61%", "Observaciones que superan el umbral de 50 ms."),
        ("B: Pérdida de paquetes > 2 %", "12 / 51", "23.53%", "Observaciones con pérdida superior al 2%."),
        ("Intersección (A ∩ B)", "10 / 51", "19.61%", "Cumplen simultáneamente latencia > 50 ms y pérdida > 2%."),
        ("Unión (A ∪ B)", "12 / 51", "23.53%", "P(A) + P(B) − P(A ∩ B) = 10/51 + 12/51 − 10/51."),
        ("Complemento (Aᶜ: Latencia ≤ 50 ms)", "41 / 51", "80.39%", "1 − P(A) = 1 − 0.1961."),
        ("Condicional P(Latencia > 50 | Pérdida > 2%)", "10 / 12", "83.33%", "De los 12 casos con pérdida > 2%, 10 tienen latencia > 50 ms."),
        ("Condicional inversa P(Pérdida > 2% | Latencia > 50)", "10 / 10", "100.00%", "Todos los casos con latencia > 50 ms tienen pérdida > 2%."),
        ("Eventos independientes (2 muestras)", "(14/51)²", "7.54%", "Probabilidad conjunta bajo independencia entre muestras.")
    ]
    for idx, (ev_n, fr_v, pr_v, intp) in enumerate(prob_rows):
        ws2.write(3 + idx, 0, ev_n, f_izq)
        ws2.write(3 + idx, 1, fr_v, f_cel)
        ws2.write(3 + idx, 2, pr_v, f_tot)
        ws2.write(3 + idx, 3, intp, f_izq)

    # Hoja 3: Probabilidad Total y Teorema de Bayes (Temas 11 y 12)
    ws3 = wb.add_worksheet("3. ProbTotal_y_Bayes")
    ws3.set_row(0, 28)
    ws3.set_column('A:A', 38)
    ws3.set_column('B:C', 20)
    ws3.set_column('D:D', 42)
    ws3.merge_range('A1:D1', "UNIDAD III (TEMAS 11 Y 12) — PROBABILIDAD TOTAL Y TEOREMA DE BAYES", f_tit)
    ws3.write_row(2, 0, ["Modelo / Escenario Académico", "Cálculo", "Resultado", "Interpretación"], f_hdr)
    bayes_rows = [
        ("Probabilidad Total (3 escenarios de carga)", "0.30(0.10)+0.50(0.25)+0.20(0.60)", "27.50%", "Aportes: 3% (pocos) + 12.5% (moderados) + 12% (muchos)."),
        ("Probabilidad Total (2 escenarios congestión)", "0.70(0.10) + 0.30(0.50)", "22.00%", "Denominador P(A) para actualización bayesiana."),
        ("Teorema de Bayes: P(Alta Congestión | Degradada)", "(0.50 × 0.30) / 0.22", "68.18%", "Actualiza la probabilidad a priori de 30% a 68.18% tras evidencia.")
    ]
    for idx, (m_n, c_v, r_v, intp) in enumerate(bayes_rows):
        ws3.write(3 + idx, 0, m_n, f_izq)
        ws3.write(3 + idx, 1, c_v, f_cel)
        ws3.write(3 + idx, 2, r_v, f_tot)
        ws3.write(3 + idx, 3, intp, f_izq)

    wb.close()
    return buf.getvalue()
def generar_excel_unidad4():
    buf = io.BytesIO()
    wb = xlsxwriter.Workbook(buf, {'in_memory': True})

    f_tit = wb.add_format({'bold': True, 'font_size': 13, 'bg_color': '#0F172A', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_hdr = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#1D4ED8', 'font_color': '#FFFFFF', 'align': 'center', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_cel = wb.add_format({'font_size': 10, 'align': 'center', 'valign': 'vcenter', 'border': 1})
    f_izq = wb.add_format({'font_size': 10, 'align': 'left', 'valign': 'vcenter', 'border': 1, 'text_wrap': True})
    f_tot = wb.add_format({'bold': True, 'font_size': 10, 'bg_color': '#DBEAFE', 'font_color': '#1E3A8A', 'align': 'center', 'valign': 'vcenter', 'border': 1})

    # Hoja 1: Integración Final Unidad IV sobre Base_Datos (Tema 4.7)
    ws1 = wb.add_worksheet("1. Unidad_IV_Integracion")
    ws1.set_row(0, 28)
    ws1.set_column('A:A', 28)
    ws1.set_column('B:B', 32)
    ws1.set_column('C:C', 36)
    ws1.set_column('D:D', 18)
    ws1.set_column('E:E', 44)
    ws1.merge_range('A1:E1', "UNIDAD IV (TEMA 4.7) — INTEGRACIÓN DE DISTRIBUCIONES EN EL PROYECTO WI-FI", f_tit)
    ws1.write_row(2, 0, ["Distribución", "Parámetros del Proyecto", "Fórmula Excel", "Resultado", "Interpretación Técnica"], f_hdr)

    filas_int4 = [
        ("Binomial (Estado Degradado)", "n = 8, p = 14/51 (0.2745), x = 2", "=DISTR.BINOM.N(2;8;14/51;FALSO)", "27.80%", "Probabilidad de 2 periodos degradados en un grupo de 8."),
        ("Poisson (Incidencias/hora)", "λ = 62/51 (1.2157), x = 2", "=DISTR.POISSON.N(2;62/51;FALSO)", "21.28%", "Probabilidad de registrar exactamente 2 incidencias en 1 hora."),
        ("Uniforme Continua (Espera)", "a = 2 s, b = 10 s, intervalo [4, 7]", "=(7-4)/(10-2)", "37.50%", "Probabilidad de procesamiento entre 4 y 7 segundos."),
        ("Normal y Puntuación Z (Latencia)", "μ = 39.5098 ms, σ = 14.9604 ms, X = 50", "=DISTR.NORM.N(50;39.5098;14.9604;VERDADERO)", "75.84% (Z=0.7012)", "Probabilidad teórica normal < 50 ms (empírica: 72.55%).")
    ]
    for idx, (d_n, par, f_ex, res, intp) in enumerate(filas_int4):
        ws1.write(3 + idx, 0, d_n, f_izq)
        ws1.write(3 + idx, 1, par, f_cel)
        ws1.write(3 + idx, 2, f_ex, f_cel)
        ws1.write(3 + idx, 3, res, f_tot)
        ws1.write(3 + idx, 4, intp, f_izq)

    # Hoja 2: Distribución Discreta y Ejercicios Académicos (Temas 4.2 - 4.6)
    ws2 = wb.add_worksheet("2. Ejercicios_Modelos")
    ws2.set_row(0, 28)
    ws2.set_column('A:A', 32)
    ws2.set_column('B:B', 34)
    ws2.set_column('C:C', 22)
    ws2.set_column('D:D', 42)
    ws2.merge_range('A1:D1', "UNIDAD IV (TEMAS 4.2–4.6) — PARÁMETROS Y EJERCICIOS DESARROLLADOS", f_tit)
    ws2.write_row(2, 0, ["Modelo / Tema", "Datos y Parámetros", "Resultados Exactos", "Observación"], f_hdr)
    ej_u4 = [
        ("4.2 Distribución Discreta", "X={0,1,2,3}, P={0.20,0.35,0.30,0.15}", "E(X)=1.40 | σ²=0.94 | σ=0.9695", "Ejercicio comprobación X=3 → P(3)=0.20."),
        ("4.3 Binomial Académica", "n = 8, p = 0.20, x = 2", "P(X=2)=29.36% | μ=1.6 | σ=1.1314", "Ejercicio comprobación (n=5, p=0.10, x=1) → 32.81%."),
        ("4.4 Poisson Académica", "λ = 3 incidencias/h, x = 2", "P(X=2)=22.40% | P(X≤2)=42.32%", "Ejercicio comprobación (λ=2, x=0) → 13.53%."),
        ("4.5 Uniforme Continua", "X ~ U(2, 10), intervalo [4, 7]", "P=37.50% | μ=6 s | σ=2.3094 s", "Ejercicio comprobación U(4,12) en [6,10] → 50.00%."),
        ("4.6 Normal Estándar Z", "X ~ N(40, 8²), X = 52 ms", "Z=1.50 | P(X≤52)=93.32%", "Ejercicio comprobación N(50,10²), X=60 → Z=1.00 (84.13%).")
    ]
    for idx, (m_n, dat, res, obs) in enumerate(ej_u4):
        ws2.write(3 + idx, 0, m_n, f_izq)
        ws2.write(3 + idx, 1, dat, f_cel)
        ws2.write(3 + idx, 2, res, f_tot)
        ws2.write(3 + idx, 3, obs, f_izq)

    wb.close()
    return buf.getvalue()

with tab_plan:
    k1, k2, k3, k4 = st.columns(4)
    k1.markdown('<div class="kpi-box"><div class="kpi-title">Universo / Población (N)</div><div class="kpi-val">240 periodos</div></div>', unsafe_allow_html=True)
    k2.markdown('<div class="kpi-box"><div class="kpi-title">Muestra Simulada (n)</div><div class="kpi-val">51 obs.</div></div>', unsafe_allow_html=True)
    k3.markdown('<div class="kpi-box"><div class="kpi-title">Variables Medidas</div><div class="kpi-val">7 + ID</div></div>', unsafe_allow_html=True)
    k4.markdown('<div class="kpi-box"><div class="kpi-title">Hoja Base</div><div class="kpi-val">Base_Datos</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.markdown("#### 1. Planteamiento del problema")
            for parrafo in db_wifi["planteamiento"]:
                st.markdown(parrafo)

        with st.container(border=True):
            st.markdown("#### 3. Objetivos")
            st.success(f"**3.1. Objetivo general:** {db_wifi['objetivo_general']}")
            st.markdown("**3.2. Objetivos específicos:**")
            for obj in db_wifi["objetivos_especificos"]:
                st.markdown(f"* {obj}")

    with c2:
        with st.container(border=True):
            st.markdown("#### 2. Formulación del problema")
            st.info(f"**2.1. Problema general:** {db_wifi['problema_general']}")
            st.markdown("**2.2. Problemas específicos:**")
            for prob in db_wifi["problemas_especificos"]:
                st.markdown(f"* {prob}")

        with st.container(border=True):
            st.markdown("#### 4. Justificación")
            for just in db_wifi["justificacion"]:
                st.markdown(f"* {just}")

    c3, c4 = st.columns(2)
    with c3:
        with st.container(border=True):
            st.markdown("#### 5. Delimitación del estudio")
            st.markdown(f"**5.1. Ámbito de estudio:** {db_wifi['delimitacion']['ambito']}")
            st.markdown(f"**5.2. Delimitación temporal:** {db_wifi['delimitacion']['temporal']}")
            st.markdown("**5.3. Delimitación temática:**")
            for tema_d in db_wifi["delimitacion"]["tematica"]:
                st.markdown(f"* {tema_d}")

    with c4:
        with st.container(border=True):
            st.markdown("#### 6. Población y muestra")
            st.dataframe(pd.DataFrame(db_wifi["poblacion_muestra"]), hide_index=True, width="stretch")

    with st.container(border=True):
        st.markdown("#### 7 y 8. Identificación de variables y Criterios de clasificación")
        v1, v2 = st.columns(list((1.65, 1)))
        with v1:
            st.dataframe(pd.DataFrame(db_wifi["variables"]).rename(
                columns={"Simbolo": "Símbolo", "Descripcion": "Descripción"}
            ), hide_index=True, width="stretch")
        with v2:
            st.success("**🟢 Servicio estable:**\n* Latencia menor o igual a **50 ms**.\n* Pérdida de paquetes menor o igual al **2 %**.")
            st.error("**🔴 Servicio degradado:**\n* Latencia superior a **50 ms**, **o**\n* Pérdida de paquetes superior al **2 %**.")
            st.caption("Condición operativa definida para el ejercicio académico.")

    with st.container(border=True):
        st.markdown("#### 9 y 10. Procedencia, Estructura y Base de Datos Simulada (`Base_Datos`)")
        b1, b2 = st.columns(list((1, 2.1)))
        with b1:
            st.dataframe(pd.DataFrame(db_wifi["estructura_bd"]), hide_index=True, width="stretch")
        with b2:
            df_mostrar = df_wifi.rename(columns={
                "Senal": "Señal (dBm)", "Latencia": "Latencia (ms)",
                "Descarga": "Descarga (Mbps)", "Perdida": "Pérdida (%)"
            })
            st.dataframe(df_mostrar, hide_index=True, width="stretch", height=320)

    c5, c6 = st.columns(2)
    with c5:
        with st.container(border=True):
            st.markdown("#### 11. Consideraciones y limitaciones")
            for lim in db_wifi["consideraciones"]:
                st.markdown(f"* {lim}")
    with c6:
        with st.container(border=True):
            st.markdown("#### 12. Conclusión del planteamiento y Precisiones")
            for conc in db_wifi["conclusion"]:
                st.markdown(conc)
            st.warning("**Nota metodológica y precisiones:**\n1. Los **240 periodos** son una población hipotética planteada para el ejercicio.\n2. Las **51 observaciones** son datos simulados y no una muestra obtenida mediante medición de campo.")

    out_bd = io.BytesIO()
    wb_bd = xlsxwriter.Workbook(out_bd, {'in_memory': True})
    ws_bd = wb_bd.add_worksheet("Base_Datos")
    f_hdr = wb_bd.add_format({'bold': True, 'bg_color': '#1F4E78', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
    f_cel = wb_bd.add_format({'border': 1, 'align': 'center'})
    ws_bd.set_column('A:H', 15)
    cols_xl = ["ID", "Usuarios", "Señal", "Latencia", "Descarga", "Pérdida", "Incidencias", "Estado"]
    for c_i, col_n in enumerate(cols_xl):
        ws_bd.write(0, c_i, col_n, f_hdr)
    for r_i, row_v in df_wifi.iterrows():
        for c_i, val_c in enumerate(row_v):
            ws_bd.write(1 + r_i, c_i, val_c, f_cel)
    wb_bd.close()

    st.download_button(
        label="📊 Descargar Base_Datos (51 observaciones) en Excel (.xlsx)",
        data=out_bd.getvalue(),
        file_name="Base_Datos_Proyecto_WiFi.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        width="stretch"
    )
# ==============================================================================
# PESTAÑA 1: UNIDAD I — ANÁLISIS DESCRIPTIVO DE DATOS (INFORME COMPLETO)
# ==============================================================================
with tab_u1:
    st.markdown("### 📊 Unidad I: Análisis Descriptivo de Datos (Entregable Avance 25%)")
    st.caption("Desarrollo metodológico completo, paso a paso, basado en las 51 observaciones simuladas de la hoja Base_Datos.")

    u1_t1, u1_t2, u1_t3, u1_t4, u1_t5, u1_t6 = st.tabs([
        "Tema 1: Población y Variables",
        "Tema 2: Limpieza y Frecuencias",
        "Tema 3: Los 5 Gráficos",
        "Tema 4: Tendencia Central",
        "Tema 5: Medidas de Posición",
        "Tema 6: Medidas de Dispersión"
    ])

    # --------------------------------------------------------------------------
    # TEMA 1. INTRODUCCIÓN AL ANÁLISIS DE DATOS (PASOS 1 AL 4 COMPLETOS)
    # --------------------------------------------------------------------------
    with u1_t1:
        st.markdown("#### Tema 1. Introducción al Análisis de Datos")
        st.markdown("Antes de ejecutar cálculos numéricos, es indispensable delimitar qué elementos se estudian, qué representa cada registro de la base de datos y cuál es la naturaleza matemática de cada variable.")

        c1_a, c1_b = st.columns(2)
        with c1_a:
            with st.container(border=True):
                st.markdown("##### Paso 1. Identificación de la Población ($N$)")
                st.markdown("En este proyecto no se estudia directamente a las personas que utilizan el Wi-Fi, sino los **periodos horarios de monitoreo** en los que se registra el comportamiento de la red.")
                st.latex(r"N = 30 \text{ días} \times 8 \text{ horas/día} = 240 \text{ periodos horarios}")
                st.info("**Definición formal para el informe:** La población está constituida por los **240 periodos horarios de monitoreo** de una red inalámbrica Wi-Fi, considerados durante un escenario simulado de 30 días con 8 horas de observación diaria. Cada registro representa una hora de funcionamiento de la red.")

        with c1_b:
            with st.container(border=True):
                st.markdown("##### Paso 2. Identificación de la Muestra ($n$)")
                st.markdown("La muestra es el subconjunto representativo extraído de la población para ejecutar el análisis estadístico descriptivo.")
                st.latex(r"n = 51 \text{ observaciones} \quad (\text{No incluidas} = 240 - 51 = 189 \text{ periodos})")
                st.success("**Definición formal para el informe:** La muestra está conformada por **51 periodos horarios de monitoreo** seleccionados del escenario poblacional simulado. **Nota metodológica:** El tamaño $n = 51$ constituye una decisión de diseño académico del ejercicio y no el resultado de una fórmula de muestreo probabilístico.")

        with st.container(border=True):
            st.markdown("##### Paso 3. Unidad de Observación, Unidad de Análisis y Unidad de Muestreo")
            st.dataframe(pd.DataFrame({
                "Concepto Metodológico": ["Unidad de observación", "Unidad de análisis", "Unidad de muestreo"],
                "Aplicación Exacta en el Proyecto Wi-Fi": [
                    "Cada periodo de una hora de monitoreo simulado (una fila de la hoja Base_Datos).",
                    "El comportamiento y rendimiento de la red inalámbrica Wi-Fi durante ese periodo horario.",
                    "Cada uno de los 240 periodos horarios que conforman el marco poblacional."
                ],
                "Importancia Metodológica": [
                    "Define qué representa cada fila (ID 1 al 51): no es un usuario individual, sino una hora completa de monitoreo.",
                    "Determina sobre qué entidad se extraen las conclusiones técnicas de estabilidad o degradación.",
                    "Garantiza la correspondencia exacta entre la población hipotética (N = 240) y la muestra (n = 51)."
                ]
            }), hide_index=True, width="stretch")

        with st.container(border=True):
            st.markdown("##### Paso 4. Identificación, Clasificación y Escalas de Medición de las Variables")
            st.dataframe(pd.DataFrame({
                "Variable": ["Identificador (ID)", "Usuarios conectados (X1)", "Intensidad de señal (X2)", "Latencia (Y)", "Velocidad de descarga (X3)", "Pérdida de paquetes (X4)", "Número de incidencias (X5)", "Estado del servicio (Z)"],
                "Tipo de Variable": ["Cualitativa nominal", "Cuantitativa discreta", "Cuantitativa continua", "Cuantitativa continua", "Cuantitativa continua", "Cuantitativa continua", "Cuantitativa discreta", "Cualitativa nominal dicotómica"],
                "Escala de Medición": ["Nominal", "Razón", "Intervalo", "Razón", "Razón", "Razón", "Razón", "Nominal"],
                "Justificación y Ejemplo Observado": [
                    "Etiqueta secuencial del periodo (ID 1 a ID 51); no posee magnitud aritmética.",
                    "Conteo entero de dispositivos simultáneos (ej. 25 usuarios en ID 8).",
                    "Medición en decibelios-milivatios (dBm) donde el cero es relativo/convencional (ej. -65 dBm).",
                    "Medición continua de tiempo de respuesta en milisegundos con cero absoluto (ej. 43 ms).",
                    "Medición continua de tasa de transferencia en Mbps con cero absoluto (ej. 60 Mbps).",
                    "Porcentaje continuo de paquetes no entregados respecto al total enviado (ej. 1.4%).",
                    "Conteo entero de fallos o microcortes registrados en la hora (ej. 0, 1, 2, 3, 4).",
                    "Clasificación categórica binaria según umbral operativo: Estable o Degradado."
                ]
            }), hide_index=True, width="stretch")

    # --------------------------------------------------------------------------
    # TEMA 2. ORGANIZACIÓN, LIMPIEZA, CODIFICACIÓN Y FRECUENCIAS (PASOS 1 AL 6)
    # --------------------------------------------------------------------------
    with u1_t2:
        st.markdown("#### Tema 2. Organización, Limpieza, Codificación y Distribución de Frecuencias")
        st.markdown("Antes de calcular promedios o construir gráficos, se verifica la integridad de la hoja `Base_Datos` (columnas `A` a `H`, filas `2` a `52`) para descartar celdas vacías, duplicados o errores de formato.")

        c2_1, c2_2 = st.columns(list((1.35, 1)))
        with c2_1:
            with st.container(border=True):
                st.markdown("#####  Control de Calidad de Datos (`Limpieza_Codificacion`)")
                st.dataframe(pd.DataFrame({
                    "Celda": ["B2", "B3", "B4", "B5", "B6", "B7"],
                    "Indicador Verificado": ["Número de observaciones", "Registros vacíos en usuarios", "Usuarios mínimos", "Usuarios máximos", "Estados estables", "Estados degradados"],
                    "Fórmula en Excel": [
                        "=CONTAR(Base_Datos!A2:A52)",
                        "=CONTAR.BLANCO(Base_Datos!B2:B52)",
                        "=MIN(Base_Datos!B2:B52)",
                        "=MAX(Base_Datos!B2:B52)",
                        '=CONTAR.SI(Base_Datos!H2:H52;"Estable")',
                        '=CONTAR.SI(Base_Datos!H2:H52;"Degradado")'
                    ],
                    "Resultado": ["51", "0", "7", "36", "37", "14"],
                    "Función": [
                        "Cuenta registros numéricos válidos.",
                        "Detecta celdas sin información.",
                        "Identifica el valor extremo inferior.",
                        "Identifica el valor extremo superior.",
                        "Cuenta periodos con Estabilidad.",
                        "Cuenta periodos con Degradación."
                    ]
                }), hide_index=True, width="stretch")

        with c2_2:
            with st.container(border=True):
                st.markdown("#####  Codificación de Datos (`Estado_Código`)")
                st.markdown("En la columna `I` de `Base_Datos` se asigna un código numérico a cada categoría cualitativa mediante `=SI(H2=\"Estable\";1;2)`:")
                st.dataframe(pd.DataFrame({
                    "Estado Original": ["Estable", "Degradado"],
                    "Código Asignado": list((1, 2)),
                    "Frecuencia (fi)": list((37, 14)),
                    "Proporción (hi)": [0.7255, 0.2745],
                    "Porcentaje (%)": ["72.55%", "27.45%"]
                }), hide_index=True, width="stretch")
                st.warning("**Advertencia metodológica:** Los códigos `1` y `2` son etiquetas nominales para procesamiento informático; **no** significa que el estado 2 sea el doble del 1 ni debe calcularse su media aritmética.")

        with st.container(border=True):
            st.markdown("##### Construcción Paso a Paso de la Tabla de Frecuencias Agrupada (Variable: `Usuarios`)")
            p_s1, p_s2, p_s3 = st.columns(3)
            with p_s1:
                st.markdown("**Paso 1: Rango ($R$)**")
                st.latex(r"R = X_{\max} - X_{\min} = 36 - 7 = 29")
                st.caption("Excel: `=MAX(B2:B52)-MIN(B2:B52)`")
            with p_s2:
                st.markdown("**Paso 2: Intervalos ($K$ — Sturges)**")
                st.latex(r"K = 1 + 3.322\log_{10}(51) = 6.6725 \approx 7")
                st.caption("Excel: `=REDONDEAR.MAS(1+3.322*LOG10(51);0)`")
            with p_s3:
                st.markdown("**Paso 3: Amplitud de Clase ($A$)**")
                st.latex(r"A = \frac{R}{K} = \frac{29}{7} = 4.1429 \quad (A_{\text{real}} = 4.2857)")
                st.caption("Partiendo de límite real inferior `6.5` hasta `36.5`.")

            df_freq_u1 = pd.DataFrame({
                "N.º": range(1, 8),
                "Intervalo Entero": ["7 – 10", "11 – 15", "16 – 19", "20 – 23", "24 – 27", "28 – 32", "33 – 36"],
                "Lím. Real Inf.": [6.5000, 10.7857, 15.0714, 19.3571, 23.6429, 27.9286, 32.2143],
                "Lím. Real Sup.": [10.7857, 15.0714, 19.3571, 23.6429, 27.9286, 32.2143, 36.5000],
                "Marca Clase (xi)": [8.5, 13.0, 17.5, 21.5, 25.5, 30.0, 34.5],
                "fi": list((4, 9, 7, 7, 8, 10, 6)),
                "hi": [0.0784, 0.1765, 0.1373, 0.1373, 0.1569, 0.1961, 0.1176],
                "Porcentaje": ["7.84%", "17.65%", "13.73%", "13.73%", "15.69%", "19.61%", "11.76%"],
                "Fi": list((4, 13, 20, 27, 35, 45, 51)),
                "Hi": [0.0784, 0.2549, 0.3922, 0.5294, 0.6863, 0.8824, 1.0000],
                "% Acumulado": ["7.84%", "25.49%", "39.22%", "52.94%", "68.63%", "88.24%", "100.00%"]
                })
            st.dataframe(df_freq_u1, hide_index=True, width="stretch")
            st.info("""
                 Interpretación Detallada de la Distribución de Frecuencias:
                1. Intervalo con mayor frecuencia: El tramo 28 – 32 usuarios concentra 10 periodos horarios (19.61%), siendo el escenario de carga más habitual.
                2. Intervalo con menor frecuencia: El tramo 7 – 10 usuarios registra solo 4 periodos (7.84%).
                3. Porcentaje acumulado ($H_i$): Hasta el intervalo 24 – 27 usuarios se acumulan $F_5 = 35$ observaciones, lo que significa que el 68.63% de los periodos registró como máximo 27 dispositivos conectados.
                4. Datos agrupados vs. no agrupados: Los datos no agrupados conservan cada observación exacta ($8, 12, 15, \dots$), mientras que los agrupados resumen la distribución en 7 clases para facilitar su lectura visual.
                """)
    # --------------------------------------------------------------------------
    # TEMA 3. REPRESENTACIÓN GRÁFICA DE DATOS (LOS 5 GRÁFICOS COMPLETOS)
    # --------------------------------------------------------------------------
    with u1_t3:
        st.markdown("#### Tema 3. Representación Gráfica de Datos")
        st.markdown("Cada tipo de gráfico responde a la naturaleza de la variable analizada. No debe emplearse un histograma para variables cualitativas ni un gráfico circular para series continuas con muchos valores.")

        st.dataframe(pd.DataFrame({
            "Tipo de Gráfico": ["1. Diagrama de Barras", "2. Gráfico Circular / Sectores", "3. Histograma de Frecuencias", "4. Polígono de Frecuencias", "5. Gráfico de Líneas"],
            "Naturaleza de Variable": ["Cualitativa nominal / ordinal", "Cualitativa nominal", "Cuantitativa agrupada", "Cuantitativa agrupada", "Cuantitativa ordenada"],
            "Variable del Proyecto": ["Estado del servicio (Z)", "Estado del servicio (Z)", "Usuarios conectados (X1)", "Usuarios conectados (X1)", "Latencia por observación (Y)"],
            "Propósito Visual": [
                "Comparar frecuencias absolutas entre categorías separadas.",
                "Visualizar la participación porcentual de cada categoría respecto al 100%.",
                "Observar la densidad y concentración por intervalos continuos (Gap = 0%).",
                "Analizar la forma y tendencia de la distribución mediante marcas de clase (xi).",
                "Examinar fluctuaciones entre registros secuenciales (ID 1 al 51)."
            ]
        }), hide_index=True, width="stretch")

        df_est_u1 = pd.DataFrame({"Estado": ["Estable", "Degradado"], "Frecuencia": list((37, 14)), "Porcentaje": ["72.55%", "27.45%"]})

        # Fila 1: Barras y Circular
        g_r1a, g_r1b = st.columns(2)
        with g_r1a:
            with st.container(border=True):
                fig_b1 = px.bar(df_est_u1, x="Estado", y="Frecuencia", text="Frecuencia", title="1. Diagrama de Barras: Estado del Servicio Wi-Fi", color="Estado", color_discrete_sequence=["#10B981", "#EF4444"])
                fig_b1.update_traces(textposition="outside")
                fig_b1.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10), yaxis=dict(range=list((0, 44))), showlegend=False)
                st.plotly_chart(fig_b1, width="stretch")
                st.info("**Interpretación:** El estado **Estable** alcanza **37 periodos** frente a **14 periodos Degradados**. Se emplean barras separadas porque comparan categorías cualitativas independientes [0.1.32].")

        with g_r1b:
            with st.container(border=True):
                fig_p1 = px.pie(df_est_u1, names="Estado", values="Frecuencia", title="2. Gráfico Circular: Proporción del Estado del Servicio", color="Estado", color_discrete_sequence=["#10B981", "#EF4444"])
                fig_p1.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10))
                st.plotly_chart(fig_p1, width="stretch")
                st.info("**Interpretación:** Muestra la composición relativa del total: **72.55%** de las observaciones operó en estado estable y **27.45%** en estado degradado [0.1.32].")

        # Fila 2: Histograma y Polígono de Frecuencias
        g_r2a, g_r2b = st.columns(2)
        with g_r2a:
            with st.container(border=True):
                fig_h1 = px.bar(df_freq_u1, x="Intervalo Entero", y="fi", text="fi", title="3. Histograma: Distribución de Usuarios Conectados")
                fig_h1.update_traces(marker_color="#38BDF8", textposition="outside")
                fig_h1.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10), yaxis=dict(range=list((0, 12))), bargap=0.01)
                st.plotly_chart(fig_h1, width="stretch")
                st.info("**Interpretación:** Las columnas unidas evidencian que la mayor densidad ocurre en **28–32 usuarios (10 obs.)** y la menor en **7–10 usuarios (4 obs.)**. *(Nota: En rigor geométrico, intervalos de distinta amplitud requieren densidades de frecuencia)* [0.1.32].")

        with g_r2b:
            with st.container(border=True):
                fig_pol1 = px.line(df_freq_u1, x="Marca Clase (xi)", y="fi", markers=True, text="fi", title="4. Polígono de Frecuencias (Dispersión XY en Marcas xi)")
                fig_pol1.update_traces(line_color="#FBBF24", line_width=3, marker_size=9, textposition="top center")
                fig_pol1.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10), yaxis=dict(range=list((0, 12))))
                st.plotly_chart(fig_pol1, width="stretch")
                st.info("**Interpretación:** Se construye mediante dispersión XY para respetar la distancia numérica entre marcas de clase ($x_i = \\frac{L_i+L_s}{2}$). Alcanza su cúspide en **$x_6 = 30$ ($f_6 = 10$)** y desciende a $6$ en $x_7 = 34.5$ [0.1.32].")

        # Fila 3: Gráfico de Líneas
        with st.container(border=True):
            fig_lin1 = px.line(df_wifi, x="ID", y="Latencia", markers=True, title="5. Gráfico de Líneas: Comportamiento de la Latencia por Observación (ID 1 al 51)")
            fig_lin1.add_hline(y=50, line_dash="dash", line_color="#EF4444", annotation_text="Umbral Degradación (50 ms)")
            fig_lin1.update_traces(line_color="#A78BFA", marker_size=6)
            fig_lin1.update_layout(height=290, margin=dict(l=10, r=10, t=35, b=10), xaxis_title="Número de observación (ID)", yaxis_title="Latencia (ms)")
            st.plotly_chart(fig_lin1, width="stretch")
            st.warning("**Interpretación y Precisión Metodológica:** La latencia oscila entre un mínimo de **17 ms** (ID 43) y un máximo de **69 ms** (ID 33), superando el umbral de 50 ms en 14 registros. **Precisión:** Como los datos son simulados y el ID representa el orden de registro, no debe afirmarse que constituye una serie cronológica real de 51 horas consecutivas [0.1.32].")
        # --------------------------------------------------------------------------
    # TEMA 4. MEDIDAS DE TENDENCIA CENTRAL (NO AGRUPADOS VS. AGRUPADOS)
    # --------------------------------------------------------------------------
    with u1_t4:
        st.markdown("#### Tema 4. Medidas de Tendencia Central (Variable: Usuarios Conectados)")
        st.markdown("Se calculan tanto sobre los **51 datos originales** (exactos) como sobre la **tabla agrupada en 7 intervalos** (aproximados), incorporando la corrección aritmética de la suma total ($\sum x_i = 1135$).")

        tc_a, tc_b = st.columns(list((1.15, 1)))
        with tc_a:
            with st.container(border=True):
                st.markdown("##### Tabla de Cálculo para Datos Agrupados")
                df_tc_ag = pd.DataFrame({
                    "Intervalo": ["7 – 10", "11 – 15", "16 – 19", "20 – 23", "24 – 27", "28 – 32", "33 – 36", "Total"],
                    "Marca xi": ["8.5", "13.0", "17.5", "21.5", "25.5", "30.0", "34.5", "—"],
                    "fi": ["4", "9", "7", "7", "8", "10", "6", "51"],
                    "Fi": ["4", "13", "20", "27", "35", "45", "51", "—"],
                    "xi · fi": ["34.0", "117.0", "122.5", "150.5", "204.0", "300.0", "207.0", "1135.0"]
                })
                st.dataframe(df_tc_ag, hide_index=True, width="stretch")

        with tc_b:
            with st.container(border=True):
                st.markdown("##### Fórmulas Aplicadas Paso a Paso")
                st.latex(r"\bar{x}_{\text{orig}} = \frac{\sum x_i}{n} = \frac{1135}{51} = 22.2549 \quad | \quad \bar{x}_{\text{agrup}} = \frac{\sum x_i f_i}{n} = \frac{1135}{51} = 22.2549")
                st.latex(r"Me_{\text{orig}} = x_{(26)} = 23 \quad | \quad Me_{\text{agrup}} = 19.5 + \left(\frac{25.5 - 20}{7}\right)4.2857 = 22.87")
                st.latex(r"Mo_{\text{orig}} = 18 \quad | \quad Mo_{\text{agrup}} = 27.5 + \left(\frac{2}{2 + 4}\right)4.2857 = 28.93")

        with st.container(border=True):
            st.markdown("##### Cuadro Comparativo e Interpretación Estadística")
            st.dataframe(pd.DataFrame({
                "Medida Central": ["Media Aritmética (x̄)", "Mediana (Me)", "Moda (Mo)"],
                "Datos Originales": ["22.25 usuarios (Exacta)", "23 usuarios (Posición 26)", "18 usuarios (Unimodal)"],
                "Datos Agrupados": ["22.25 usuarios", "22.87 usuarios (Clase 20–23)", "28.93 usuarios (Clase 28–32)"],
                "Fórmula Excel": ["=PROMEDIO(Base_Datos!B2:B52)", "=MEDIANA(Base_Datos!B2:B52)", "=MODA.UNO(Base_Datos!B2:B52)"],
                "Interpretación Aplicada": [
                    "Promedio estadístico de dispositivos simultáneos por hora; resume el centro de gravedad de la carga.",
                    "Divide la muestra ordenada en dos mitades exactas: el 50% registra ≤ 23 usuarios y el otro 50% ≥ 23.",
                    "Valor puntual que se repite con mayor frecuencia individual (18 usuarios); la moda agrupada ubica el pico en 28–32."
                ]
            }), hide_index=True, width="stretch")

    # --------------------------------------------------------------------------
    # TEMA 5. MEDIDAS DE POSICIÓN (CUARTILES, DECILES Y PERCENTILES)
    # --------------------------------------------------------------------------
    with u1_t5:
        st.markdown("#### Tema 5. Medidas de Posición No Central (Cuartiles, Deciles y Percentiles)")
        st.markdown("Se emplea el criterio de posición **$P_k = \\frac{k(n+1)}{\\text{div}}$** con interpolación lineal (equivalente a las funciones `CUARTIL.EXC` y `PERCENTIL.EXC` de Excel) sobre los 51 datos ordenados.")

        pos1, pos2, pos3 = st.columns(3)
        with pos1:
            with st.container(border=True):
                st.markdown("##### 1. Cuartiles ($Q_1, Q_2, Q_3$)")
                st.latex(r"P_{Q_k} = \frac{k(51 + 1)}{4}")
                st.dataframe(pd.DataFrame({
                    "Cuartil": ["Q1", "Q2", "Q3"],
                    "Posición": list((13, 26, 39)),
                    "Valor": ["15 usuarios", "23 usuarios", "29 usuarios"],
                    "Excel": ["=CUARTIL.EXC(B2:B52;1)", "=CUARTIL.EXC(B2:B52;2)", "=CUARTIL.EXC(B2:B52;3)"]
                }), hide_index=True, width="stretch")
                st.info("**Interpretación:** El 25% de los periodos tiene hasta **15 usuarios** ($Q_1$), el 50% hasta **23 usuarios** ($Q_2 = Me$) y el 75% hasta **29 usuarios** ($Q_3$).")

        with pos2:
            with st.container(border=True):
                st.markdown("##### 2. Deciles ($D_1, D_5, D_9$ — Corregidos)")
                st.latex(r"P_{D_k} = \frac{k(51 + 1)}{10}")
                st.dataframe(pd.DataFrame({
                    "Decil": ["D1", "D5", "D9"],
                    "Posición": [5.2, 26.0, 46.8],
                    "Valor": ["11 usuarios", "23 usuarios", "33.8 usuarios"],
                    "Excel": ["=PERCENTIL.EXC(B2:B52;0.1)", "=PERCENTIL.EXC(B2:B52;0.5)", "=PERCENTIL.EXC(B2:B52;0.9)"]
                }), hide_index=True, width="stretch")
                st.info("**Interpretación:** El 10% inferior registra hasta **11 usuarios** ($D_1$), el 50% hasta **23** ($D_5$) y el 90% hasta **33.8 usuarios** ($D_9$, valor interpolado).")

        with pos3:
            with st.container(border=True):
                st.markdown("##### 3. Percentiles ($P_{25}, P_{50}, P_{75}, P_{90}$)")
                st.latex(r"P_{P_k} = \frac{k(51 + 1)}{100}")
                st.dataframe(pd.DataFrame({
                    "Percentil": ["P25", "P50", "P75", "P90"],
                    "Posición": [13.0, 26.0, 39.0, 46.8],
                    "Valor": ["15", "23", "29", "34.8"],
                    "Equivalencia": ["P25 = Q1", "P50 = Q2 = D5", "P75 = Q3", "P90 = D9"]
                }), hide_index=True, width="stretch")
                st.info("**Relación estructural:** Los cuartiles dividen la muestra en 4 partes (3 cortes), los deciles en 10 (9 cortes) y los percentiles en 100 (99 cortes).")

    # --------------------------------------------------------------------------
    # TEMA 6. MEDIDAS DE DISPERSIÓN, COMPARACIÓN RELATIVA Y CIERRE DE UNIDAD I
    # --------------------------------------------------------------------------
    with u1_t6:
        st.markdown("#### Tema 6. Medidas de Dispersión y Variabilidad Relativa")
        st.markdown(r"Evalúan qué tan dispersos o concentrados se encuentran los datos respecto a la media aritmética ($\bar{x} = 22.2549$). Al tratarse de una muestra ($n = 51$) extraída de un universo de $N = 240$, se aplica la **varianza muestral** con denominador $n - 1 = 50$.")

        st.latex(r"R = 36 - 7 = 29 \quad | \quad s^2 = \frac{\sum(x_i - \bar{x})^2}{n - 1} = \frac{3355.6863}{50} = 67.1137 \quad | \quad s = \sqrt{67.1137} = 8.1923 \quad | \quad CV = \frac{8.1923}{22.2549} \times 100 = 36.81\%")

        d_left, d_right = st.columns(list((1.3, 1)))
        with d_left:
            with st.container(border=True):
                st.markdown("##### Resumen de Dispersión — Usuarios Conectados")
                st.dataframe(pd.DataFrame({
                    "Medida": ["Rango (R)", "Varianza muestral (s²)", "Desviación estándar (s)", "Coeficiente de variación (CV)"],
                    "Fórmula": ["Xmáx − Xmín", "Σ(xi − x̄)² / (n − 1)", "√s²", "(s / x̄) × 100"],
                    "Fórmula Excel": ["=MAX(B2:B52)-MIN(B2:B52)", "=VAR.S(B2:B52)", "=DESVEST.M(B2:B52)", "=DESVEST.M/PROMEDIO*100"],
                    "Resultado": ["29 usuarios", "67.11 usuarios²", "8.19 usuarios", "36.81%"]
                }), hide_index=True, width="stretch")
                st.success("**Interpretación:** Existe una amplitud de **29 usuarios** entre extremos; los registros se desvían en promedio **8.19 usuarios** respecto a la media de 22.25, representando una variabilidad relativa apreciable del **36.81%**.")

        with d_right:
            with st.container(border=True):
                st.markdown("##### Aplicación Adicional: Comparación Usuarios vs. Latencia")
                cv_usr = (df_wifi["Usuarios"].std(ddof=1) / df_wifi["Usuarios"].mean()) * 100
                cv_lat = (df_wifi["Latencia"].std(ddof=1) / df_wifi["Latencia"].mean()) * 100
                st.dataframe(pd.DataFrame({
                    "Variable": ["Usuarios conectados (X1)", "Latencia de red (Y)"],
                    "Media (x̄)": [f"{df_wifi['Usuarios'].mean():.2f} disp.", f"{df_wifi['Latencia'].mean():.2f} ms"],
                    "Desv. Est. (s)": [f"{df_wifi['Usuarios'].std(ddof=1):.2f} disp.", f"{df_wifi['Latencia'].std(ddof=1):.2f} ms"],
                    "CV (%)": [f"{cv_usr:.2f}%", f"{cv_lat:.2f}%"]
                }), hide_index=True, width="stretch")
                st.info(f"**Comparación:** Aunque tienen distintas unidades (usuarios vs. ms), el **CV** demuestra que la **Latencia ({cv_lat:.2f}%)** presenta ligeramente mayor dispersión relativa que los **Usuarios conectados ({cv_usr:.2f}%)**.")

        with st.container(border=True):
            st.markdown("##### Cierre y Síntesis de la Unidad de Aprendizaje I")
            st.dataframe(pd.DataFrame({
                "Tema Desarrollado": ["1. Población y muestra", "2. Organización de datos", "3. Representación gráfica", "4. Tendencia central", "5. Medidas de posición", "6. Medidas de dispersión"],
                "Contenidos y Resultados Clave": [
                    "Población N = 240 periodos horarios; Muestra n = 51; delimitación de unidades y 7 variables con sus escalas.",
                    "Control de calidad (0 vacíos), codificación Estable=1/Degradado=2 y tabla de 7 intervalos de Sturges.",
                    "Construcción e interpretación de 5 gráficos: Barras, Circular, Histograma, Polígono XY y Líneas.",
                    "Media = 22.25 (corregida con Σ=1135), Mediana = 23 y Moda = 18; contraste con fórmulas agrupadas.",
                    "Cuartiles (Q1=15, Q2=23, Q3=29), Deciles corregidos (D1=11, D5=23, D9=33.8) y Percentiles (P25, P50, P75, P90).",
                    "Rango = 29, Varianza muestral s² = 67.11, Desviación estándar s = 8.19 y CV = 36.81%."
                ]
            }), hide_index=True, width="stretch")

            st.download_button(
                label="📊 Descargar Informe Ejecutivo Completo de la Unidad I en Excel (.xlsx)",
                data=generar_excel_unidad1(df_wifi, df_freq_u1),
                file_name="Unidad_I_Informe_Ejecutivo_WiFi.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch"
            )

# ==============================================================================
# PESTAÑA 2: UNIDAD II — REGRESIÓN Y ANÁLISIS DE CORRELACIÓN (TEMAS 1 AL 7)
# ==============================================================================
with tab_u2:
    st.markdown("### 📈 Unidad II: Regresión y Análisis de Correlación (Entregable Avance 50%)")
    st.caption("Modelamiento bivariado y multivariado sobre las 51 observaciones simuladas de la red Wi-Fi (Usuarios, Señal, Descarga, Pérdida y Latencia).")

    # Cálculos exactos de Regresión Simple (Usuarios X vs Latencia Y)
    x_u2 = df_wifi["Usuarios"].values
    y_u2 = df_wifi["Latencia"].values
    b1_s, b0_s = np.polyfit(x_u2, y_u2, 1) # b1 = 1.79855, b0 = -0.51677
    r_pearson = float(np.corrcoef(x_u2, y_u2)[0, 1]) # 0.984881332
    r2_simple = r_pearson ** 2 # 0.9700

    u2_t1, u2_t2, u2_t3, u2_t4, u2_t5, u2_t6, u2_t7 = st.tabs([
        "1️⃣ Dispersión",
        "2️⃣ Pearson (r)",
        "3️⃣ Regresión Simple",
        "4️⃣ Predicciones",
        "5️⃣ Coeficiente R²",
        "6️⃣ Residuos",
        "7️⃣ Regresión Múltiple"
    ])

    # --------------------------------------------------------------------------
    # TEMA 1. DIAGRAMA DE DISPERSIÓN Y RELACIÓN ENTRE VARIABLES
    # --------------------------------------------------------------------------
    with u2_t1:
        st.markdown("#### Tema 1. Diagrama de Dispersión y Análisis de Relación entre Variables")
        d1_a, d1_b = st.columns(list((1, 1.35)))
        with d1_a:
            with st.container(border=True):
                st.markdown("##### 1.1 y 1.2 Planteamiento e Hipótesis de Trabajo")
                st.dataframe(pd.DataFrame({
                    "Variable": ["X (Eje Horizontal)", "Y (Eje Vertical)"],
                    "Nombre": ["Usuarios conectados", "Latencia (ms)"],
                    "Función Estadística": ["Variable independiente (predictora)", "Variable dependiente (de respuesta)"]
                }), hide_index=True, width="stretch")
                st.info("**Pregunta de investigación:** ¿Existe una relación entre la cantidad de usuarios conectados y la latencia de la red inalámbrica Wi-Fi?")
                st.success("**Hipótesis de trabajo:** A medida que aumenta la cantidad de usuarios conectados, la latencia de la red tiende a incrementarse (tendencia lineal positiva).")
                st.markdown("""
                **Comportamientos posibles en un diagrama XY:**
                * **Correlación positiva:** Cuando $X$ aumenta, $Y$ tiende a aumentar.
                * **Correlación negativa:** Cuando $X$ aumenta, $Y$ tiende a disminuir.
                * **Sin correlación lineal:** Los puntos no muestran una tendencia lineal clara.
                """)

        with d1_b:
            with st.container(border=True):
                fig_disp2 = px.scatter(
                    df_wifi, x="Usuarios", y="Latencia", color="Estado",
                    color_discrete_map={"Estable": "#10B981", "Degradado": "#EF4444"},
                    title="Relación entre Usuarios Conectados (X) y Latencia (Y) — n = 51",
                    labels={"Usuarios": "Cantidad de usuarios conectados (X)", "Latencia": "Latencia (ms) (Y)"}
                )
                fig_disp2.update_traces(marker=dict(size=10, line=dict(width=1, color="#FFFFFF")))
                fig_disp2.update_layout(height=360, margin=dict(l=10, r=10, t=40, b=10))
                st.plotly_chart(fig_disp2, width="stretch")
                st.caption("Cada punto representa un periodo horario (ID 1 al 51). Se observa visualmente una marcada tendencia ascendente.")

    # --------------------------------------------------------------------------
    # TEMA 2. COEFICIENTE DE CORRELACIÓN DE PEARSON (r)
    # --------------------------------------------------------------------------
    with u2_t2:
        st.markdown("#### Tema 2. Coeficiente de Correlación Lineal de Pearson ($r$)")
        st.latex(r"r = \frac{n\sum XY - (\sum X)(\sum Y)}{\sqrt{[n\sum X^2 - (\sum X)^2][n\sum Y^2 - (\sum Y)^2]}} = \frac{51(50879) - (1135)(2015)}{\sqrt{[51(28615) - 1135^2][51(90803) - 2015^2]}} = \frac{307804}{\sqrt{171140 \times 570728}} = 0.9849")

        p2_a, p2_b = st.columns(2)
        with p2_a:
            with st.container(border=True):
                st.markdown("##### 2.4 Sumatorias Exactas sobre las 51 Observaciones")
                st.dataframe(pd.DataFrame({
                    "Elemento": ["n (Observaciones)", "ΣX (Usuarios)", "ΣY (Latencia)", "ΣX²", "ΣY²", "ΣXY", "Coeficiente r (Pearson)"],
                    "Resultado": ["51", "1,135", "2,015", "28,615", "90,803", "50,879", "0.9849 (0.984881332)"],
                    "Fórmula en Excel": ["=CONTAR(B2:B52)", "=SUMA(B2:B52)", "=SUMA(D2:D52)", "=SUMA.CUADRADOS(B2:B52)", "=SUMA.CUADRADOS(D2:D52)", "=SUMAPRODUCTO(B2:B52;D2:D52)", "=COEF.DE.CORREL(B2:B52;D2:D52)"]
                }), hide_index=True, width="stretch")

        with p2_b:
            with st.container(border=True):
                st.markdown("##### 2.1 Escala Orientativa de Intensidad Lineal")
                st.dataframe(pd.DataFrame({
                    "Valor Absoluto |r|": ["0.00 – 0.19", "0.20 – 0.39", "0.40 – 0.59", "0.60 – 0.79", "0.80 – 1.00"],
                    "Intensidad de Relación": ["Muy débil", "Débil", "Moderada", "Fuerte", "Muy fuerte (r = 0.9849)"]
                }), hide_index=True, width="stretch")
                st.success("**2.6 Interpretación para el informe:** El coeficiente de Pearson obtenido fue **$r = 0.9849$**, lo que evidencia una **relación lineal positiva muy fuerte** entre usuarios conectados y latencia. **Precisión metodológica:** Correlación no implica causalidad por sí sola.")

    # --------------------------------------------------------------------------
    # TEMA 3. REGRESIÓN LINEAL SIMPLE (ECUACIÓN DE LA RECTA)
    # --------------------------------------------------------------------------
    with u2_t3:
        st.markdown("#### Tema 3. Regresión Lineal Simple ($\hat{Y} = b_0 + b_1 X$)")
        st.latex(r"b_1 = \frac{307804}{171140} = 1.79855 \quad | \quad b_0 = \bar{Y} - b_1\bar{X} = 39.50980 - (1.79855)(22.25490) = -0.51677 \quad \Longrightarrow \quad \hat{Y} = -0.51677 + 1.79855X")

        r3_a, r3_b = st.columns(list((1.35, 1)))
        with r3_a:
            with st.container(border=True):
                fig_reg2 = go.Figure()
                fig_reg2.add_trace(go.Scatter(x=x_u2, y=y_u2, mode="markers", name="Datos observados (n=51)", marker=dict(color="#38BDF8", size=9)))
                x_rng = np.linspace(7, 36, 100)
                fig_reg2.add_trace(go.Scatter(x=x_rng, y=b0_s + b1_s * x_rng, mode="lines", name="Ŷ = -0.51677 + 1.79855X", line=dict(color="#FBBF24", width=3)))
                fig_reg2.update_layout(title="Recta de Regresión Lineal Ajustada (R² = 0.9700)", xaxis_title="Usuarios conectados (X)", yaxis_title="Latencia estimada Ŷ (ms)", height=330, margin=dict(l=10, r=10, t=40, b=10))
                st.plotly_chart(fig_reg2, width="stretch")

        with r3_b:
            with st.container(border=True):
                st.markdown("##### Parámetros y Fórmulas Excel")
                st.dataframe(pd.DataFrame({
                    "Parámetro": ["Pendiente (b₁)", "Intercepto (b₀)", "Ejemplo X = 25"],
                    "Valor": ["1.79855", "-0.51677", "44.45 ms"],
                    "Fórmula Excel": ["=PENDIENTE(D2:D52;B2:B52)", "=INTERSECCION.EJE(D2:D52;B2:B52)", "=b0 + b1 * 25"]
                }), hide_index=True, width="stretch")
                st.info("**Interpretación:** Por cada usuario adicional conectado, la latencia estimada aumenta en promedio **1.80 ms**. El intercepto ($b_0 = -0.52$) es un parámetro matemático de ajuste sin interpretación física directa porque los datos observados inician en 7 usuarios.")

    # --------------------------------------------------------------------------
    # TEMA 4. PREDICCIÓN MEDIANTE INTERPOLACIÓN Y EXTRAPOLACIÓN
    # --------------------------------------------------------------------------
    with u2_t4:
        st.markdown("#### Tema 4. Estimación y Predicción: Interpolación vs. Extrapolación")
        st.markdown("El rango observado en la base simulada abarca desde **$X_{\\min} = 7$** hasta **$X_{\\max} = 36$ usuarios**.")

        df_pred_u2 = pd.DataFrame({
            "Usuarios (X)": list((15, 25, 35, 45)),
            "Tipo de Estimación": ["Interpolación (dentro de [7, 36])", "Interpolación (dentro de [7, 36])", "Interpolación (dentro de [7, 36])", "Extrapolación (fuera de [7, 36])"],
            "Latencia Estimada (Ŷ)": [f"{b0_s + b1_s*u:.2f} ms" for u in [15, 25, 35, 45]],
            "Nivel de Confiabilidad": ["Alta confiabilidad", "Alta confiabilidad", "Alta confiabilidad", "Precaución: fuera de rango observado"]
        })

        p4_a, p4_b = st.columns(list((1.35, 1)))
        with p4_a:
            with st.container(border=True):
                st.markdown("##### Tabla de Estimaciones de Referencia (Hoja `Predicciones`)")
                st.dataframe(df_pred_u2, hide_index=True, width="stretch")
                st.caption("Fórmula Excel: `=PRONOSTICO.LINEAL(A2;Base_Datos!D$2:D$52;Base_Datos!B$2:B$52)`")

        with p4_b:
            with st.container(border=True):
                st.markdown("##### Simulador Interactivo de Predicción")
                x_test = st.slider("Seleccione cantidad de usuarios a estimar (X):", min_value=5, max_value=55, value=25)
                y_test = b0_s + b1_s * x_test
                st.metric(f"Latencia Estimada para X = {x_test} usuarios", f"{y_test:.2f} ms")
                if 7 <= x_test <= 36:
                    st.success("✅ **Interpolación:** El valor se ubica dentro del intervalo observado [7, 36] usuarios (estimación confiable).")
                else:
                    st.warning("⚠️ **Extrapolación:** El valor supera el rango observado; asume que la tendencia lineal continúa sin saturación.")

 # --------------------------------------------------------------------------
    # TEMA 5. COEFICIENTE DE DETERMINACIÓN (R²)
    # --------------------------------------------------------------------------
    with u2_t5:
        st.markdown("#### Tema 5. Coeficiente de Determinación ($R^2$)")
        st.latex(r"R^2 = r^2 = (0.984881332)^2 = 0.9700 \quad \Longrightarrow \quad R^2(\%) = 97.00\% \quad (\text{Variabilidad no explicada} = 3.00\%)")

        c5_a, c5_b = st.columns(2)
        with c5_a:
            with st.container(border=True):
                st.markdown("##### Descomposición de la Variabilidad de la Latencia")
                fig_r2 = px.pie(
                    names=["Variabilidad Explicada por Usuarios (R²)", "Variabilidad No Explicada (1 − R²)"],
                    values=[97.0, 3.0], hole=0.45,
                    title="Bondad de Ajuste del Modelo Lineal Simple",
                    color_discrete_sequence=["#38BDF8", "#475569"]
                )
                fig_r2.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10))
                st.plotly_chart(fig_r2, width="stretch")

        with c5_b:
            with st.container(border=True):
                st.markdown("##### Escala de Referencia e Interpretación Técnica")
                st.dataframe(pd.DataFrame({
                    "Valor de R²": ["0.10 (10%)", "0.30 (30%)", "0.50 (50%)", "0.75 (75%)", "0.97 (97%)"],
                    "Capacidad Explicativa": ["Muy baja", "Baja", "Moderada", "Alta", "Muy alta (Modelo Wi-Fi)"]
                }), hide_index=True, width="stretch")
                st.info("**Interpretación para el informe:** El modelo lineal simple explica el **97.00%** de la variabilidad observada de la latencia a partir de la cantidad de usuarios conectados. El **3.00%** restante responde a otros factores y variación aleatoria. *(No significa que la red opere al 97% de eficiencia)* [0.1.34].")

    # --------------------------------------------------------------------------
    # TEMA 6. ANÁLISIS DE RESIDUOS Y EVALUACIÓN DEL MODELO
    # --------------------------------------------------------------------------
    with u2_t6:
        st.markdown("#### Tema 6. Análisis de Residuos ($e_i = Y_i - \hat{Y}_i$) y Evaluación del Ajuste")
        y_hat_s = b0_s + b1_s * x_u2
        res_s = y_u2 - y_hat_s
        sse_s = float(np.sum(res_s ** 2))
        rmse_s = float(np.sqrt(sse_s / len(y_u2)))

        st.latex(rf"e_1 = Y_1 - \hat{{Y}}_1 = 19 - 13.87163 = +5.12837\text{{ ms}} \quad | \quad SSE = \sum e_i^2 = {sse_s:.4f} \quad | \quad RMSE = \sqrt{{\frac{{SSE}}{{51}}}} = {rmse_s:.4f}\text{{ ms}}")

        df_res_u2 = pd.DataFrame({
            "ID": df_wifi["ID"],
            "Usuarios (X)": x_u2,
            "Observada (Y)": y_u2,
            "Estimada (Ŷ)": np.round(y_hat_s, 4),
            "Residuo (e)": np.round(res_s, 4),
            "Residuo² (e²)": np.round(res_s ** 2, 4)
        })

        r6_a, r6_b = st.columns(list((1.25, 1)))
        with r6_a:
            with st.container(border=True):
                st.markdown("##### Tabla Completa de Residuos (Hoja `Residuos` — n = 51)")
                st.dataframe(df_res_u2, hide_index=True, width="stretch", height=310)

        with r6_b:
            with st.container(border=True):
                fig_res = px.scatter(df_res_u2, x="Estimada (Ŷ)", y="Residuo (e)", title="Gráfico de Residuos del Modelo de Regresión")
                fig_res.add_hline(y=0, line_dash="dash", line_color="#FBBF24", line_width=2)
                fig_res.update_traces(marker=dict(color="#A78BFA", size=8))
                fig_res.update_layout(height=270, margin=dict(l=10, r=10, t=35, b=10))
                st.plotly_chart(fig_res, width="stretch")
                st.caption("Un residuo positivo indica que la latencia real superó a la estimada; un residuo negativo indica sobreestimación [0.1.34].")

    # --------------------------------------------------------------------------
    # TEMA 7. REGRESIÓN LINEAL MÚLTIPLE Y CIERRE DE UNIDAD II
    # --------------------------------------------------------------------------
    with u2_t7:
        st.markdown("#### Tema 7. Regresión Lineal Múltiple (4 Variables Predictoras)")
        st.latex(r"\hat{Y} = 31.53727 + 0.65045X_1 - 0.00287X_2 - 0.21971X_3 + 5.58356X_4 \qquad \Longrightarrow \qquad R^2_{\text{múltiple}} = 99.89\%")

        m7_a, m7_b = st.columns(list((1.3, 1)))
        with m7_a:
            with st.container(border=True):
                st.markdown("##### Coeficientes Estimados por Mínimos Cuadrados ($\mathbf{b} = (X^T X)^{-1} X^T Y$)")
                st.dataframe(pd.DataFrame({
                    "Parámetro": ["Intercepto (b₀)", "Usuarios conectados (X₁)", "Intensidad de señal (X₂)", "Velocidad de descarga (X₃)", "Pérdida de paquetes (X₄)"],
                    "Coeficiente": ["31.53727", "+0.65045", "-0.00287", "-0.21971", "+5.58356"],
                    "Interpretación Parcial (Ceteris Paribus)": [
                        "Término constante de ajuste del hiperplano.",
                        "Cada usuario adicional incrementa la latencia estimada en 0.65045 ms.",
                        "Cada dBm adicional reduce marginalmente la latencia en 0.00287 ms.",
                        "Cada Mbps adicional de descarga reduce la latencia en 0.21971 ms.",
                        "Cada 1% adicional de pérdida de paquetes eleva la latencia en 5.58356 ms."
                    ]
                }), hide_index=True, width="stretch")

        with m7_b:
            with st.container(border=True):
                st.markdown("##### Evaluación y Advertencia de Multicolinealidad")
                st.metric("Coeficiente de Determinación Múltiple (R²)", "99.89%")
                st.warning("**Observación metodológica:** Las variables independientes ($X_1, X_2, X_3, X_4$) presentan correlaciones elevadas entre sí (**multicolinealidad**). Aunque el $R^2$ conjunto alcanza el 99.89%, los coeficientes individuales deben interpretarse con precaución (comprobable mediante VIF) [0.1.34].")

        with st.container(border=True):
            st.markdown("##### Síntesis Final de la Unidad de Aprendizaje II")
            st.dataframe(pd.DataFrame({
                "N.º": range(1, 8),
                "Tema Desarrollado": ["Diagrama de dispersión", "Correlación de Pearson (r)", "Regresión lineal simple", "Interpolación y extrapolación", "Coeficiente de determinación (R²)", "Análisis de residuos", "Regresión lineal múltiple"],
                "Resultado Principal": [
                    "Tendencia lineal ascendente entre Usuarios (X) y Latencia (Y).",
                    "r = 0.9849 (correlación lineal positiva muy fuerte).",
                    "Ŷ = -0.51677 + 1.79855X (+1.80 ms por cada usuario adicional).",
                    "Rango válido [7, 36] usuarios; X=25 → 44.45 ms (interpolación), X=45 → 80.42 ms (extrapolación).",
                    "R² = 0.9700 (el modelo simple explica el 97.00% de la variabilidad de la latencia).",
                    f"SSE = {sse_s:.2f}, RMSE = {rmse_s:.4f} ms; evaluación visual de errores alrededor de cero.",
                    "Ŷ = 31.53727 + 0.65045X₁ − 0.00287X₂ − 0.21971X₃ + 5.58356X₄ (R² = 99.89%)."
                ]
            }), hide_index=True, width="stretch")

            st.download_button(
                label="📊 Descargar Informe Ejecutivo Completo de la Unidad II en Excel (.xlsx)",
                data=generar_excel_unidad2(df_wifi, df_res_u2, df_pred_u2),
                file_name="Unidad_II_Informe_Ejecutivo_WiFi.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch"
            )

# ==============================================================================
# PESTAÑA 3: UNIDAD III — COMBINATORIA Y PROBABILIDAD (TEMAS 1 AL 12)
# ==============================================================================
with tab_u3:
    st.markdown("### 🎲 Unidad III: Análisis Combinatorio y Probabilidad (Entregable Avance 75%)")
    st.caption("Desarrollo completo de los 12 temas: conteo combinatorio, probabilidad experimental sobre Base_Datos (n = 51) e inferencia bayesiana.")

    u3_c1, u3_c2, u3_p1, u3_p2, u3_p3 = st.tabs([
        "1️⃣ Espacio Muestral y Conteo (T1–T2)",
        "2️⃣ Permutaciones y Combinaciones (T3–T6)",
        "3️⃣ Probabilidad y Conjuntos (T7–T8)",
        "4️⃣ Condicional e Independencia (T9–T10)",
        "5️⃣ Probabilidad Total y Bayes (T11–T12)"
    ])

    # --------------------------------------------------------------------------
    # SUBPESTAÑA 1: TEMA 1 Y TEMA 2
    # --------------------------------------------------------------------------
    with u3_c1:
        st.markdown("#### Tema 1. Experimentos Aleatorios, Espacio Muestral ($\Omega$) y Eventos")
        t1_a, t1_b = st.columns(list((1.25, 1)))
        with t1_a:
            with st.container(border=True):
                st.markdown("##### Definición del Experimento y Espacio Muestral")
                st.latex(r"\Omega_{\text{estado}} = \{\text{Estable}, \text{Degradado}\} \qquad | \qquad \Omega_{\text{ID}} = \{1, 2, 3, \ldots, 51\}")
                st.markdown("""
                * **Evento $A$ (Estable):** 37 observaciones ($A \cup B = \Omega$).
                * **Evento $B$ (Degradado):** 14 observaciones ($A \cap B = \varnothing$, mutuamente excluyentes).
                """)
                st.dataframe(pd.DataFrame({
                    "Tipo de Evento": ["Simple", "Compuesto", "Seguro", "Imposible", "Complementario"],
                    "Significado": ["Contiene un resultado elemental", "Contiene varios resultados", "Siempre ocurre", "Nunca ocurre", "Representa que no ocurra otro evento"],
                    "Ejemplo en Proyecto Wi-Fi": ["Seleccionar ID 1", "Seleccionar observación Estable (37 casos)", "Seleccionar un registro de la base (ID 1–51)", "Seleccionar registro con ID 52", "No seleccionar observación Estable (Degradado)"]
                }), hide_index=True, width="stretch")

        with t1_b:
            with st.container(border=True):
                st.markdown("##### Distribución de Estados en `Probabilidad`")
                df_p_est = pd.DataFrame({"Evento": ["A: Estable", "B: Degradado"], "Frecuencia": list((37, 14)), "Porcentaje": ["72.55%", "27.45%"]})
                st.dataframe(df_p_est, hide_index=True, width="stretch")
                fig_u3_1 = px.pie(df_p_est, names="Evento", values="Frecuencia", hole=0.42, title="Espacio Muestral (n = 51)", color_discrete_sequence=["#10B981", "#EF4444"])
                fig_u3_1.update_layout(height=240, margin=dict(l=10, r=10, t=35, b=10))
                st.plotly_chart(fig_u3_1, width="stretch")

        st.markdown("#### Tema 2. Principio de Adición y Principio de Multiplicación")
        p2_1, p2_2 = st.columns(2)
        with p2_1:
            with st.container(border=True):
                st.markdown("##### 1. Principio de Adición (Opciones Excluyentes)")
                st.latex(r"N = n_1 + n_2 + \cdots + n_k = 5 + 3 + 4 = 12 \text{ alternativas}")
                st.info("**Aplicación:** Si podemos elegir **un solo indicador** entre 5 de latencia, 3 de pérdida de paquetes o 4 de velocidad de descarga, existen **12 alternativas** excluyentes.")
        with p2_2:
            with st.container(border=True):
                st.markdown("##### 2. Principio de Multiplicación (Etapas Sucesivas)")
                st.latex(r"N = n_1 \times n_2 \times \cdots \times n_k = 3 \times 4 \times 2 = 24 \text{ configuraciones}")
                st.success("**Aplicación:** Combinando **3 tipos de prueba** × **4 horarios de medición** × **2 condiciones de red** (normal/congestionada), se obtienen **24 configuraciones** distintas.")

    # --------------------------------------------------------------------------
    # SUBPESTAÑA 2: TEMAS 3, 4, 5 Y 6 (PERMUTACIONES Y COMBINACIONES)
    # --------------------------------------------------------------------------
    with u3_c2:
        st.markdown("#### Temas 3, 4, 5 y 6. Permutaciones y Combinaciones")
        st.dataframe(pd.DataFrame({
            "Tema y Técnica": [
                "Tema 3: Permutación sin repetición total",
                "Tema 3: Permutación sin repetición parcial P(5,3)",
                "Tema 4: Permutación con repetición (A,A,B,B,C)",
                "Tema 4: Ejercicio comprobación (A,A,A,B,B,C)",
                "Tema 5: Permutación circular (4 ingenieros)",
                "Tema 5: Ejercicio aplicado circular (6 esp.)",
                "Tema 6: Combinaciones simples C(5,3)",
                "Tema 6: Ejercicio proyecto C(6,4)"
            ],
            "Fórmula": [
                "Pn = n! = 3!",
                "P(n,r) = n! / (n−r)! = 5! / 2!",
                "PR = 5! / (2! · 2! · 1!)",
                "PR = 6! / (3! · 2! · 1!)",
                "PC = (n − 1)! = (4 − 1)!",
                "PC = (6 − 1)! = 5!",
                "C(5,3) = 5! / (3! · 2!)",
                "C(6,4) = 6! / (4! · 2!)"
            ],
            "Fórmula Excel": [
                "=FACT(3)",
                "=FACT(5)/FACT(5-3)",
                "=FACT(5)/(FACT(2)*FACT(2)*FACT(1))",
                "=FACT(6)/(FACT(3)*FACT(2)*FACT(1))",
                "=FACT(4-1)",
                "=FACT(6-1)",
                "=COMBINAT(5;3)",
                "=COMBINAT(6;4)"
            ],
            "Resultado": ["6", "60", "30", "60", "6", "120", "10", "15"],
            "¿Importa el orden?": ["Sí", "Sí", "Sí", "Sí", "Sí (relativo)", "Sí (relativo)", "No", "No"]
        }), hide_index=True, width="stretch")

        with st.container(border=True):
            st.markdown("##### Calculadora Interactiva de Permutaciones y Combinaciones")
            sc1, sc2, sc3 = st.columns(3)
            with sc1:
                n_comb = st.number_input("Total de elementos (n):", min_value=2, max_value=20, value=6)
            with sc2:
                r_comb = st.number_input("Elementos a seleccionar/ordenar (r):", min_value=1, max_value=int(n_comb), value=4)
            with sc3:
                st.metric(f"Combinación C({n_comb}, {r_comb})", f"{math.comb(int(n_comb), int(r_comb)):,}")
                st.caption(f"Permutación P({n_comb}, {r_comb}) = **{math.perm(int(n_comb), int(r_comb)):,}** | Circular (n−1)! = **{math.factorial(int(n_comb)-1):,}**")
    # --------------------------------------------------------------------------
    # SUBPESTAÑA 3: TEMA 7 Y TEMA 8 (PROBABILIDAD EXPERIMENTAL Y CONJUNTOS)
    # --------------------------------------------------------------------------
    with u3_p1:
        st.markdown("#### Tema 7. Probabilidad Clásica vs. Probabilidad Experimental ($n = 51$)")
        st.latex(r"P(\text{Degradado}) = \frac{14}{51} = 0.2745 \ (27.45\%) \qquad | \qquad P(\text{Estable}) = \frac{37}{51} = 0.7255 \ (72.55\%) \qquad \Longrightarrow \qquad P(A) + P(B) = 1")

        st.markdown("#### Tema 8. Unión ($A \cup B$), Intersección ($A \cap B$) y Complemento ($A^c$)")
        st.markdown("Definimos sobre `Base_Datos`: **$A = \\{\\text{Latencia} > 50\\text{ ms}\\}$** (`10` obs.) y **$B = \\{\\text{Pérdida de paquetes} > 2\\%\\}$** (`12` obs.).")
        st.latex(r"P(A \cup B) = P(A) + P(B) - P(A \cap B) = \frac{10}{51} + \frac{12}{51} - \frac{10}{51} = \frac{12}{51} = 23.53\% \qquad | \qquad P(A^c) = 1 - \frac{10}{51} = \frac{41}{51} = 80.39\%")

        st.dataframe(pd.DataFrame({
            "Evento / Operación": ["A: Latencia > 50 ms", "B: Pérdida > 2 %", "Intersección (A ∩ B): Ambas", "Unión (A ∪ B): A o B o ambas", "Complemento (Aᶜ): Latencia ≤ 50 ms"],
            "Frecuencia": list((10, 12, 10, 12, 41)),
            "Fórmula Excel": [
                '=CONTAR.SI(Base_Datos!D4:D54;">50")',
                '=CONTAR.SI(Base_Datos!F4:F54;">2")',
                '=CONTAR.SI.CONJUNTO(Base_Datos!D4:D54;">50";Base_Datos!F4:F54;">2")',
                "=B8+B9-B10",
                "=CONTAR(Base_Datos!D4:D54)-B8"
            ],
            "Probabilidad": ["19.61%", "23.53%", "19.61%", "23.53%", "80.39%"]
        }), hide_index=True, width="stretch")

    # --------------------------------------------------------------------------
    # SUBPESTAÑA 4: TEMA 9 Y TEMA 10 (CONDICIONAL E INDEPENDENCIA)
    # --------------------------------------------------------------------------
    with u3_p2:
        st.markdown("#### Tema 9. Probabilidad Condicional ($P(A \mid B)$ vs. $P(B \mid A)$)")
        st.latex(r"P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{10}{12} = 0.8333 \ (83.33\%) \qquad \neq \qquad P(B \mid A) = \frac{P(A \cap B)}{P(A)} = \frac{10}{10} = 1.0000 \ (100.00\%)")

        c9_1, c9_2 = st.columns(2)
        with c9_1:
            with st.container(border=True):
                st.markdown("##### Comparación Condicional sobre `Base_Datos`")
                st.dataframe(pd.DataFrame({
                    "Tipo de Probabilidad": ["Simple P(Latencia > 50 ms)", "Condicional P(Latencia > 50 | Pérdida > 2%)", "Condicional Inversa P(Pérdida > 2% | Latencia > 50)"],
                    "Cálculo": ["10 / 51", "10 / 12", "10 / 10"],
                    "Resultado": ["19.61%", "83.33%", "100.00%"]
                }), hide_index=True, width="stretch")
                st.info("**Interpretación:** De las 12 observaciones con pérdida > 2%, el **83.33%** (10) también supera los 50 ms de latencia. Y el **100%** de los casos con latencia > 50 ms tiene pérdida > 2%.")

        with c9_2:
            with st.container(border=True):
                st.markdown("##### Tema 10. Eventos Independientes vs. Dependientes")
                st.latex(r"P(A \cap B) = P(A) \times P(B) = \left(\frac{14}{51}\right)\left(\frac{14}{51}\right) = 0.0754 \ (7.54\%)")
                st.warning("**Análisis técnico:** Bajo el supuesto hipotético de **dos muestras independientes**, la probabilidad de obtener estado degradado en ambas es **7.54%**. En cambio, dentro de una misma observación, `Latencia > 50 ms` y `Pérdida > 2%` son **eventos dependientes** ($P(A|B) = 83.33\% \\neq 19.61\%$).")

    # --------------------------------------------------------------------------
    # SUBPESTAÑA 5: TEMA 11 Y TEMA 12 (PROBABILIDAD TOTAL Y TEOREMA DE BAYES)
    # --------------------------------------------------------------------------
    with u3_p3:
        st.markdown("#### Tema 11. Teorema de la Probabilidad Total")
        st.latex(r"P(A) = \sum_{i=1}^{3} P(A \mid B_i)P(B_i) = (0.10)(0.30) + (0.25)(0.50) + (0.60)(0.20) = 0.03 + 0.125 + 0.12 = 0.275 \ (27.50\%)")

        b11, b12 = st.columns(2)
        with b11:
            with st.container(border=True):
                st.markdown("##### Escenarios Académicos de Carga (Tema 11)")
                st.dataframe(pd.DataFrame({
                    "Escenario": ["Pocos usuarios (B1)", "Usuarios moderados (B2)", "Muchos usuarios (B3)", "Total"],
                    "P(Escenario)": ["30.0%", "50.0%", "20.0%", "100.0%"],
                    "P(Degradada | Bi)": ["10.0%", "25.0%", "60.0%", "—"],
                    "Aporte a P(A)": ["3.0%", "12.5%", "12.0%", "27.5%"]
                }), hide_index=True, width="stretch")

        with b12:
            with st.container(border=True):
                st.markdown("##### Tema 12. Teorema de Bayes (Actualización con Evidencia)")
                st.latex(r"P(B_2 \mid A) = \frac{P(A \mid B_2)P(B_2)}{P(A)} = \frac{0.50 \times 0.30}{0.22} = \frac{0.15}{0.22} = 0.6818 \ (68.18\%)")
                st.dataframe(pd.DataFrame({
                    "Escenario": ["Baja congestión (B1)", "Alta congestión (B2)", "Total P(A)"],
                    "P(Bi)": ["70%", "30%", "100%"],
                    "P(Degradada | Bi)": ["10%", "50%", "—"],
                    "Aporte": ["7.0%", "15.0%", "22.0%"]
                }), hide_index=True, width="stretch")
                st.success("**Interpretación de Bayes:** Al detectar una conexión degradada, la probabilidad de que provenga de **Alta Congestión** sube de **30%** (a priori) a **68.18%** (a posteriori). *(Escenario académico separado de los 51 registros base)*.")

        with st.container(border=True):
            st.markdown("##### Síntesis de la Unidad III (12 Temas) y Exportación Ejecutiva")
            st.download_button(
                label="📊 Descargar Informe Ejecutivo Completo de la Unidad III en Excel (.xlsx)",
                data=generar_excel_unidad3(),
                file_name="Unidad_III_Informe_Ejecutivo_WiFi.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width="stretch"
            )

# ==============================================================================
# PESTAÑA 4: UNIDAD IV — DISTRIBUCIONES DISCRETAS Y CONTINUAS (ENTREGA 100%)
# ==============================================================================
with tab_u4:
    st.markdown("### 🔔 Unidad IV: Distribuciones Discretas y Continuas (Entrega Final 100%)")
    st.caption("Modelamiento probabilístico discreto y continuo aplicado al rendimiento de la red Wi-Fi (Temas 4.1 al 4.7).")

    u4_t1, u4_t2, u4_t3, u4_t4, u4_t5, u4_t6, u4_t7 = st.tabs([
        "4.1 Variables Aleatorias",
        "4.2 Dist. Discreta",
        "4.3 Binomial",
        "4.4 Poisson",
        "4.5 Uniforme",
        "4.6 Normal (Z)",
        "4.7 Integración Wi-Fi"
    ])

    # --------------------------------------------------------------------------
    # TEMA 4.1. VARIABLES ALEATORIAS
    # --------------------------------------------------------------------------
    with u4_t1:
        st.markdown("#### Tema 4.1. Variables Aleatorias Discretas y Continuas")
        v1_a, v1_b = st.columns(2)
        with v1_a:
            with st.container(border=True):
                st.markdown("##### Comparación Estructural")
                st.dataframe(pd.DataFrame({
                    "Característica": ["Valores", "Naturaleza", "Ejemplo Wi-Fi", "Valores posibles"],
                    "Variable Aleatoria Discreta": ["Contables (números enteros)", "Conteo", "Incidencias por hora (X)", "0, 1, 2, 3, 4…"],
                    "Variable Aleatoria Continua": ["Infinitos en un intervalo", "Medición", "Latencia en ms (Y)", "25.3, 25.75, 26.12…"]
                }), hide_index=True, width="stretch")
        with v1_b:
            with st.container(border=True):
                st.markdown("##### Variables del Caso Integrador Wi-Fi")
                st.dataframe(pd.DataFrame({
                    "Variable": ["Usuarios", "Latencia", "Descarga", "Pérdida de paquetes", "Incidencias"],
                    "Qué representa": ["Cantidad de usuarios conectados", "Tiempo de respuesta de la red", "Velocidad de descarga (Mbps)", "Porcentaje de paquetes perdidos", "Número de incidencias por hora"],
                    "Tipo": ["Discreta", "Continua", "Continua", "Continua", "Discreta"]
                }), hide_index=True, width="stretch")

    # --------------------------------------------------------------------------
    # TEMA 4.2. DISTRIBUCIONES DE PROBABILIDAD DISCRETAS
    # --------------------------------------------------------------------------
    with u4_t2:
        st.markdown("#### Tema 4.2. Distribuciones Discretas: Esperanza, Varianza y Desviación Estándar")
        st.latex(r"E(X) = \mu = \sum x P(x) = 1.40 \quad | \quad \sigma^2 = \sum x^2 P(x) - [E(X)]^2 = 2.90 - (1.40)^2 = 0.94 \quad | \quad \sigma = \sqrt{0.94} = 0.9695")

        d2_a, d2_b = st.columns(list((1.35, 1)))
        with d2_a:
            with st.container(border=True):
                st.markdown("##### Tabla de Cálculo en `Distribucion_Discreta`")
                st.dataframe(pd.DataFrame({
                    "Incidencias (X)": ["0", "1", "2", "3", "Total"],
                    "P(X)": ["0.20", "0.35", "0.30", "0.15", "1.00"],
                    "X · P(X)": ["0.00", "0.35", "0.60", "0.45", "1.40"],
                    "X²": ["0", "1", "4", "9", "—"],
                    "X² · P(X)": ["0.00", "0.35", "1.20", "1.35", "2.90"]
                }), hide_index=True, width="stretch")
        with d2_b:
            with st.container(border=True):
                st.markdown("##### Resumen y Ejercicio de Comprobación")
                st.info("**Interpretación:** El modelo representa un promedio esperado a largo plazo de **1.40 incidencias/hora**, con varianza **0.94** y desviación estándar **0.9695 incidencias**.")
                st.success("**Ejercicio de comprobación (Punto 8):** Si $P(0)=0.10$, $P(1)=0.40$ y $P(2)=0.30$, como $\sum P(X)=1$, entonces **$P(3) = 1 - 0.80 = 0.20$**.")

    # --------------------------------------------------------------------------
    # TEMA 4.3. DISTRIBUCIÓN BINOMIAL
    # --------------------------------------------------------------------------
    with u4_t3:
        st.markdown("#### Tema 4.3. Distribución Binomial ($P(X=x) = \\binom{n}{x}p^x(1-p)^{n-x}$)")
        st.latex(r"P(X=2) = \binom{8}{2}(0.20)^2(0.80)^6 = 28(0.04)(0.262144) = 0.2936 \ (29.36\%) \quad | \quad \mu = np = 1.6 \quad | \quad \sigma = \sqrt{npq} = 1.1314")

        b3_a, b3_b = st.columns(2)
        with b3_a:
            with st.container(border=True):
                st.markdown("##### Ejercicio Base y Comprobación")
                st.dataframe(pd.DataFrame({
                    "Caso Evaluado": ["Ejercicio Wi-Fi (n=8, p=0.20, x=2)", "Fórmula Excel Exacta", "Fórmula Excel Acumulada P(X≤2)", "Ejercicio Comprobación (n=5, p=0.10, x=1)"],
                    "Expresión / Resultado": [
                        "29.36% (μ = 1.6, σ² = 1.28, σ = 1.1314)",
                        "=DISTR.BINOM.N(2;8;0.20;FALSO)",
                        "=DISTR.BINOM.N(2;8;0.20;VERDADERO) → 79.69%",
                        "C(5,1)·(0.10)¹·(0.90)⁴ = 32.81%"
                    ]
                }), hide_index=True, width="stretch")
        with b3_b:
            with st.container(border=True):
                st.markdown("##### Simulador Interactivo Binomial")
                nb_s = st.slider("Número de ensayos (n):", 2, 20, 8, key="u4_nb")
                pb_s = st.slider("Probabilidad de éxito (p):", 0.05, 0.90, 0.20, 0.05, key="u4_pb")
                xb_s = st.slider("Éxitos deseados (x):", 0, int(nb_s), min(2, int(nb_s)), key="u4_xb")
                pr_b = math.comb(int(nb_s), int(xb_s)) * (pb_s ** xb_s) * ((1 - pb_s) ** (nb_s - xb_s))
                st.metric(f"P(X = {xb_s})", f"{pr_b*100:.2f}%")
                st.caption(f"Esperanza μ = **{nb_s*pb_s:.2f}** | Desv. Est. σ = **{math.sqrt(nb_s*pb_s*(1-pb_s)):.4f}**")

    # --------------------------------------------------------------------------
    # TEMA 4.4. DISTRIBUCIÓN DE POISSON
    # --------------------------------------------------------------------------
    with u4_t4:
        st.markdown("#### Tema 4.4. Distribución de Poisson ($P(X=x) = \\frac{e^{-\\lambda}\\lambda^x}{x!}$)")
        st.latex(r"P(X=2) = \frac{e^{-3}(3)^2}{2!} = \frac{0.049787 \times 9}{2} = 0.2240 \ (22.40\%) \quad | \quad P(X \le 2) = 42.32\% \quad | \quad \mu = \sigma^2 = 3, \ \sigma = 1.7321")

        p4_a, p4_b = st.columns(2)
        with p4_a:
            with st.container(border=True):
                st.markdown("##### Resultados en `Distribucion_Poisson`")
                st.dataframe(pd.DataFrame({
                    "Cálculo": ["Probabilidad exacta P(X = 2 | λ = 3)", "Probabilidad acumulada P(X ≤ 2 | λ = 3)", "Esperanza y Varianza (μ = σ²)", "Desviación estándar (σ = √λ)", "Ejercicio Comprobación (λ = 2, x = 0)"],
                    "Fórmula Excel / Valor": [
                        "=DISTR.POISSON.N(2;3;FALSO) → 22.40%",
                        "=DISTR.POISSON.N(2;3;VERDADERO) → 42.32%",
                        "3.00 incidencias/hora",
                        "1.7321 incidencias",
                        "P(X = 0) = e⁻² = 13.53%"
                    ]
                }), hide_index=True, width="stretch")
        with p4_b:
            with st.container(border=True):
                st.markdown("##### Simulador Interactivo de Poisson")
                lam_s = st.slider("Tasa promedio por hora (λ):", 0.5, 8.0, 3.0, 0.25, key="u4_lam")
                xp_s = st.slider("Eventos deseados (x):", 0, 10, 2, key="u4_xp")
                pr_p = (math.exp(-lam_s) * (lam_s ** xp_s)) / math.factorial(int(xp_s))
                st.metric(f"P(X = {xp_s} | λ = {lam_s})", f"{pr_p*100:.2f}%")
                st.caption(f"μ = **{lam_s:.2f}** | σ = **{math.sqrt(lam_s):.4f}**")
    # --------------------------------------------------------------------------
    # TEMA 4.5. DISTRIBUCIONES CONTINUAS Y DISTRIBUCIÓN UNIFORME
    # --------------------------------------------------------------------------
    with u4_t5:
        st.markdown("#### Tema 4.5. Distribución Uniforme Continua ($X \sim U(a, b)$)")
        st.latex(r"P(4 \le X \le 7) = \frac{7 - 4}{10 - 2} = \frac{3}{8} = 0.375 \ (37.50\%) \quad | \quad \mu = \frac{2+10}{2} = 6\text{ s} \quad | \quad \sigma^2 = \frac{(10-2)^2}{12} = 5.3333 \quad | \quad \sigma = 2.3094\text{ s}")

        st.dataframe(pd.DataFrame({
            "Caso Evaluado en U(2, 10)": ["Entre 4 y 7 segundos", "Entre 2 y 6 segundos", "Entre 5 y 9 segundos", "Menos de 5 segundos", "Más de 7 segundos", "Ejercicio Comprobación U(4,12) en [6,10]"],
            "Cálculo": ["(7 − 4) / 8", "(6 − 2) / 8", "(9 − 5) / 8", "(5 − 2) / 8", "(10 − 7) / 8", "(10 − 6) / (12 − 4)"],
            "Probabilidad": ["37.50%", "50.00%", "50.00%", "37.50%", "37.50%", "50.00%"]
        }), hide_index=True, width="stretch")

    # --------------------------------------------------------------------------
    # TEMA 4.6. DISTRIBUCIÓN NORMAL Y PUNTUACIÓN Z
    # --------------------------------------------------------------------------
    with u4_t6:
        st.markdown("#### Tema 4.6. Distribución Normal ($X \sim N(\mu, \sigma^2)$) y Puntuación $Z$")
        st.latex(r"Z = \frac{X - \mu}{\sigma} = \frac{52 - 40}{8} = 1.50 \quad \Longrightarrow \quad P(X \le 52) = 0.9332 \ (93.32\%) \quad | \quad P(X > 52) = 6.68\% \quad | \quad P(32 \le X \le 48) = 68.26\%")

        n6_a, n6_b = st.columns(2)
        with n6_a:
            with st.container(border=True):
                st.markdown("##### Casos Resueltos y Regla Empírica")
                st.dataframe(pd.DataFrame({
                    "Problema Evaluado": ["A. Menor que 52 ms en N(40, 8²)", "B. Mayor que 52 ms en N(40, 8²)", "C. Entre 32 y 48 ms (μ ± 1σ)", "Ejercicio Comprobación: < 60 ms en N(50, 10²)"],
                    "Puntuación Z": ["Z = +1.50", "Z = +1.50 (Complemento)", "Z₁ = -1.00 a Z₂ = +1.00", "Z = +1.00"],
                    "Probabilidad": ["93.32%", "6.68%", "68.26% (Regla empírica)", "84.13%"]
                }), hide_index=True, width="stretch")
        with n6_b:
            with st.container(border=True):
                st.markdown("##### Calculadora Interactiva Normal Z")
                mu_s = st.number_input("Media (μ):", value=40.0, step=1.0, key="u4_mu")
                sd_s = st.number_input("Desviación estándar (σ):", value=8.0, min_value=0.1, step=0.5, key="u4_sd")
                xv_s = st.number_input("Valor X a evaluar:", value=52.0, step=1.0, key="u4_xv")
                zv_s = (xv_s - mu_s) / sd_s
                pr_z = 0.5 * (1 + math.erf(zv_s / math.sqrt(2)))
                st.metric(f"Z = {zv_s:.4f}", f"P(X ≤ {xv_s}) = {pr_z*100:.2f}%")
                st.caption(f"Complemento P(X > {xv_s}) = **{(1 - pr_z)*100:.2f}%**")

    # --------------------------------------------------------------------------
    # TEMA 4.7. APLICACIÓN E INTEGRACIÓN DIRECTA SOBRE BASE_DATOS (n = 51)
    # --------------------------------------------------------------------------
    with u4_t7:
        st.markdown("#### Tema 4.7. Integración Final de las 4 Distribuciones en el Proyecto Wi-Fi ($n = 51$)")
        st.markdown("Consolidación de todos los modelos probabilísticos parametrizados directamente con las 51 observaciones simuladas de `Base_Datos`:")

        st.latex(r"\text{Binomial: } P(X=2 \mid n=8, p=\tfrac{14}{51}) = 27.80\% \quad | \quad \text{Poisson: } P(X=2 \mid \lambda=\tfrac{62}{51}=1.2157) = 21.28\%")
        st.latex(r"\text{Uniforme: } P(4 \le X \le 7 \mid U(2,10)) = 37.50\% \quad | \quad \text{Normal: } Z = \frac{50 - 39.5098}{14.9604} = 0.7012 \Rightarrow P(X < 50) = 75.84\%")

        st.dataframe(pd.DataFrame({
            "Distribución": ["1. Binomial", "2. Poisson", "3. Uniforme Continua", "4. Normal y Puntaje Z"],
            "Variable del Proyecto": ["Periodos degradados en grupo de 8", "Incidencias registradas por hora", "Tiempo de espera de solicitud (s)", "Latencia de la red Wi-Fi (ms)"],
            "Parámetros": ["n = 8, p = 14/51 (0.2745), x = 2", "λ = 62/51 = 1.2157, x = 2", "a = 2 s, b = 10 s, intervalo [4, 7]", "μ = 39.5098 ms, σ = 14.9604 ms, X = 50"],
            "Fórmula Excel": [
                "=DISTR.BINOM.N(2;8;14/51;FALSO)",
                "=DISTR.POISSON.N(2;62/51;FALSO)",
                "=(7-4)/(10-2)",
                "=DISTR.NORM.N(50;39.5098;14.9604;VERDADERO)"
            ],
            "Resultado": ["27.80%", "21.28%", "37.50%", "75.84% (Empírica: 72.55%)"]
        }), hide_index=True, width="stretch")

        st.info("**Precisión metodológica final:** Bajo el modelo normal ajustado ($\mu = 39.51\text{ ms}$, $\sigma = 14.96\text{ ms}$), la probabilidad teórica de latencia inferior a 50 ms es **75.84%**, mientras que la frecuencia empírica directa en `Base_Datos` es $37/51 = \mathbf{72.55\%}$. Asimismo, la selección sin reemplazo de 8 periodos de 51 correspondería estrictamente a una distribución hipergeométrica.")

        st.download_button(
            label="📊 Descargar Informe Ejecutivo Completo de la Unidad IV en Excel (.xlsx)",
            data=generar_excel_unidad4(),
            file_name="Unidad_IV_Informe_Ejecutivo_WiFi.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            width="stretch"
        )
