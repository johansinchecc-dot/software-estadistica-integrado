import streamlit as st
import pandas as pd
from graficos import estilizar_matplotlib, estilizar_plotly, obtener_paleta
import plotly.express as px
import json

st.markdown("""
<style>
    .header-module { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 14px; padding: 1.5rem 2rem; margin-bottom: 1.5rem; box-shadow: 0 2px 8px rgba(0,0,0,0.03); }
    .stat-card { background-color: #FFFFFF; border: 1px solid #E2E8F0; border-top: 4px solid #2563EB; border-radius: 10px; padding: 1.3rem; margin-bottom: 1rem; box-shadow: 0 2px 6px rgba(0,0,0,0.02); height: 100%; }
    .stat-card h4 { margin: 0 0 0.5rem 0; color: #0F172A; font-size: 1.05rem; }
    .stat-card p { margin: 0; color: #475569; font-size: 0.93rem; line-height: 1.5; }
    .kpi-box { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 1rem 1.2rem; text-align: center; box-shadow: 0 2px 5px rgba(0,0,0,0.02); }
    .kpi-title { font-size: 0.8rem; color: #64748B; font-weight: 600; text-transform: uppercase; }
    .kpi-val { font-size: 1.5rem; color: #1E3A8A; font-weight: 800; margin-top: 0.2rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="header-module"><span style="background:#EFF6FF; color:#2563EB; font-size:0.78rem; font-weight:700; padding:0.25rem 0.7rem; border-radius:6px;">MÓDULO 01</span><h1 style="margin:0.5rem 0 0.3rem 0; font-size:1.9rem; color:#0F172A;">Fundamentos del Estudio Estadístico y Visualización Categórica</h1><p style="margin:0; color:#64748B; font-size:0.98rem;">Delimitación conceptual, escalas de medición de variables y reglas de correspondencia gráfica.</p></div>', unsafe_allow_html=True)

tab_teoria, tab_ejercicio, tab_simulador = st.tabs([
    "📚 Marco Teórico Fundamentado",
    "📈 Laboratorio Práctico (Caso n = 51)",
    "🛠️ Simulador Interactivo"
])

with tab_teoria:
    st.subheader("1. Arquitectura del Estudio Estadístico")
    col_diag, col_intro = st.columns([1.1, 1.4])
    with col_diag:
        st.markdown('<div style="background:#FFFFFF; border:1px solid #E2E8F0; border-radius:12px; padding:1.2rem; text-align:center;"><svg width="100%" height="210" viewBox="0 0 360 210" xmlns="http://w3.org"><ellipse cx="135" cy="105" rx="120" ry="88" fill="#EFF6FF" stroke="#2563EB" stroke-width="2" stroke-dasharray="6 4"/><text x="135" y="38" text-anchor="middle" fill="#1E3A8A" font-size="13" font-weight="bold">POBLACIÓN O UNIVERSO (N)</text><circle cx="70" cy="80" r="5" fill="#93C5FD"/><circle cx="95" cy="65" r="5" fill="#93C5FD"/><circle cx="60" cy="115" r="5" fill="#93C5FD"/><circle cx="85" cy="145" r="5" fill="#93C5FD"/><circle cx="120" cy="165" r="5" fill="#93C5FD"/><circle cx="165" cy="160" r="5" fill="#93C5FD"/><circle cx="215" cy="110" r="5" fill="#93C5FD"/><circle cx="195" cy="70" r="5" fill="#93C5FD"/><circle cx="145" cy="105" r="46" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="2.5"/><text x="145" y="100" text-anchor="middle" fill="#1E3A8A" font-size="12" font-weight="bold">MUESTRA (n)</text><text x="145" y="116" text-anchor="middle" fill="#2563EB" font-size="10">Subconjunto (n &lt; N)</text><circle cx="130" cy="82" r="4.5" fill="#2563EB"/><circle cx="162" cy="85" r="4.5" fill="#2563EB"/><circle cx="135" cy="128" r="4.5" fill="#2563EB"/><circle cx="158" cy="126" r="4.5" fill="#2563EB"/><path d="M 192 105 L 275 105" stroke="#0F172A" stroke-width="2" marker-end="url(#arrow)"/><text x="275" y="88" text-anchor="middle" fill="#0F172A" font-size="11" font-weight="bold">Generalización</text><text x="275" y="102" text-anchor="middle" fill="#64748B" font-size="10">(Inferencia válida</text><text x="275" y="114" text-anchor="middle" fill="#64748B" font-size="10">si es representativa)</text><defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#0F172A"/></marker></defs></svg><p style="font-size:0.82rem; color:#64748B; margin:0.3rem 0 0 0;">Esquema de extracción muestral bajo marco delimitador.</p></div>', unsafe_allow_html=True)

    with col_intro:
        st.markdown("La **Estadística Descriptiva** comprende el conjunto de técnicas matemáticas y visuales destinadas a **recolectar, depurar, organizar, sintetizar y presentar** las propiedades de un conjunto de datos observados. Su objetivo central es transformar datos crudos en información estructurada mediante **distribuciones de frecuencia, medidas de resumen y representaciones geométricas**, respetando siempre la naturaleza matemática de cada variable.")
        st.info("💡 **Principio de Rigor:** Toda técnica descriptiva depende estrictamente de cómo se delimita la población y en qué escala se mide la variable.")

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="stat-card"><h4>🌐 Población o Universo (N)</h4><p>Totalidad de elementos (sujetos, objetos, registros o eventos) que poseen al menos una característica observable definida bajo criterios precisos de espacio y tiempo. Puede ser <b>finita</b> (contable) o <b>infinita</b> (procesos continuos).</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="stat-card" style="border-top-color:#0EA5E9;"><h4>🔬 Unidad de Observación (Elemento)</h4><p>Cada entidad individual que integra la población y en la cual se miden directamente las variables de interés. Constituye la unidad mínima de registro de información.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="stat-card" style="border-top-color:#10B981;"><h4>🎯 Muestra Representativa (n)</h4><p>Subconjunto seleccionado de la población (<i>n &lt; N</i>) cuando el censo es costoso, destructivo o inviable. Debe ser <b>representativa</b> (reproducir la estructura poblacional) y <b>adecuada</b> en tamaño para controlar el error muestral.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="stat-card" style="border-top-color:#F59E0B;"><h4>🗂️ Unidad de Muestreo y Marco Muestral</h4><p>La <b>unidad de muestreo</b> es el elemento operativo usado para seleccionar la muestra (puede ser un conglomerado, como un hogar). El <b>marco muestral</b> es el listado o delimitación que identifica sin ambigüedad a toda la población.</p></div>', unsafe_allow_html=True)

    st.divider()
    st.subheader("2. Taxonomía, Escalas de Medición y Operacionalización (Avalos, 2014)")
    df_vars = pd.DataFrame({
        "Naturaleza": ["Cualitativa", "Cualitativa", "Cuantitativa", "Cuantitativa"],
        "Subtipo / Escala": ["Nominal (Dicotómica / Politómica)", "Ordinal", "Discreta (Razón / Intervalo)", "Continua (Razón / Intervalo)"],
        "Fundamento Matemático": [
            "Relaciones de equivalencia (=, ≠). Clasifica atributos mutuamente excluyentes sin orden jerárquico.",
            "Relaciones de orden (=, ≠, <, >). Jerarquiza categorías según grado, pero sin distancia constante entre niveles.",
            "Surge de conteo. Recorrido finito o infinito numerable; admite únicamente valores enteros.",
            "Surge de medición. Recorrido en los números reales (ℝ); admite infinitos valores intermedios (decimales)."
        ],
        "Estadísticos Válidos": [
            "Frecuencias absolutas, proporciones, porcentajes y Moda.",
            "Frecuencias acumuladas, porcentajes, Moda, Mediana y cuantiles.",
            "Media, Varianza, Desviación Estándar, Mediana, Moda y cuantiles.",
            "Cálculo aritmético e integral completo: Media, Desviación, densidad."
        ],
        "Ejemplos Técnicos": [
            "Estado binario (Sí / No), género, tipo de sistema.",
            "Nivel de riesgo (Bajo, Medio, Alto), escala de Likert.",
            "N° de simulacros, cantidad de fallos, personas afectadas.",
            "Magnitud sísmica, tiempo de respuesta (ms), pH, densidad."
        ]
    })
    st.dataframe(df_vars, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("3. Reglas Formales de Correspondencia Gráfica")
    g1, g2 = st.columns(2)
    with g1:
        st.success("**✅ Geometrías Válidas para Variables Categóricas**\n\n* **Barras Horizontales:** Óptimas ante etiquetas extensas o alta concentración en una categoría.\n* **Columnas Verticales:** Ideales para contrastar pocas categorías con frecuencias próximas.\n* **Circular / Anillo:** Válido exclusivamente cuando suman el **100%** y son pocas categorías (2 a 4).")
    with g2:
        st.error("**❌ Incompatibilidades de Escala (Errores Comunes)**\n\n* **Gráficos de Líneas en datos nominales:** Unir categorías sin secuencia temporal sugiere falsamente evolución continua.\n* **Histogramas y Polígonos:** Exigen continuidad numérica (intervalos adyacentes). Aplicarlos a categorías distorsiona los datos.")

with tab_ejercicio:
    k1, k2, k3, k4 = st.columns(4)
    k1.markdown('<div class="kpi-box"><div class="kpi-title">Muestra del Caso (n)</div><div class="kpi-val">51 Hogares</div></div>', unsafe_allow_html=True)
    k2.markdown('<div class="kpi-box"><div class="kpi-title">Ítems Evaluados</div><div class="kpi-val">5 Preguntas</div></div>', unsafe_allow_html=True)
    k3.markdown('<div class="kpi-box"><div class="kpi-title">Escala de Medición</div><div class="kpi-val">Nominal Binaria</div></div>', unsafe_allow_html=True)
    k4.markdown('<div class="kpi-box"><div class="kpi-title">Mayor Adopción (P4)</div><div class="kpi-val">54.90% Sí</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    with open("datos/sesion1.json", "r", encoding="utf-8") as f:
        datos = json.load(f)

    for item in datos:
        with st.container(border=True):
            st.markdown(f"#### {item['N']} — {item['Pregunta']}")
            col_t, col_g, col_j = st.columns([1, 1.4, 1.2])
            with col_t:
                st.caption("Distribución de Frecuencias")
                df_t = pd.DataFrame({"Ítem": ["Sí", "No", "Total"], "Frecuencia": [item["Si_Frec"], item["No_Frec"], item["Total"]], "Porcentaje": [item["Si_Porc"], item["No_Porc"], "100.00%"]})
                st.dataframe(df_t, hide_index=True, use_container_width=True)
            with col_g:
                        df_plot = pd.DataFrame({"Respuesta": ["Sí", "No"], "Frecuencia": [item["Si_Frec"], item["No_Frec"]]})
                        colores = {"Sí": "#2563EB", "No": "#94A3B8"}
                        if item["Grafico"] == "Barras Horizontales":
                            fig = px.bar(df_plot, x="Frecuencia", y="Respuesta", orientation="h", text="Frecuencia", color="Respuesta", color_discrete_map=colores)
                            fig.update_layout(xaxis_range=list((0, 60)), showlegend=False)
                        elif item["Grafico"] == "Circular":
                            fig = px.pie(df_plot, values="Frecuencia", names="Respuesta", hole=0.48, color="Respuesta", color_discrete_map=colores)
                            fig.update_traces(textinfo="value+percent")
                        else:
                            fig = px.bar(df_plot, x="Respuesta", y="Frecuencia", text="Frecuencia", color="Respuesta", color_discrete_map=colores)
                            fig.update_layout(yaxis_range=list((0, 35)), showlegend=False)
                        fig.update_layout(height=230, margin=dict(l=10, r=10, t=28, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", title=dict(text=f"Geometría: {item['Grafico']}", font=dict(size=13, color="#334155")))
                        st.plotly_chart(fig, use_container_width=True)

            with col_j:
                st.caption("Justificación Metodológica")
                st.info(item["Justificacion"])

    st.info("📌 **Síntesis Metodológica del Caso:** No descartamos los otros gráficos arbitrariamente. Los seleccionamos según el tipo de variable y lo que queremos mostrar. Como nuestras variables son cualitativas dicotómicas, priorizamos barras, columnas y circular. No usamos líneas porque no analizamos tendencias temporales, ni histogramas o polígonos de frecuencia porque nuestros datos no son variables cuantitativas agrupadas en intervalos.")
with tab_simulador:
    st.subheader("🛠️ Simulador de Análisis Categórico y Selección Gráfica")
    st.markdown("Ingresa los datos de tu propia variable cualitativa dicotómica, selecciona la geometría adecuada y descarga tu tabla de frecuencias.")

    with st.container(border=True):
        col_form1, col_form2 = st.columns([1.3, 1])
        with col_form1:
            pregunta_sim = st.text_input(
                "Enunciado de la pregunta o variable:",
                value="¿Cuenta su hogar con una mochila de emergencia equipada?"
            )
            c_cat1, c_cat2 = st.columns(2)
            with c_cat1:
                cat1_nombre = st.text_input("Categoría 1:", value="Sí")
                cat1_frec = st.number_input("Frecuencia Categoría 1:", min_value=0, value=18, step=1)
            with c_cat2:
                cat2_nombre = st.text_input("Categoría 2:", value="No")
                cat2_frec = st.number_input("Frecuencia Categoría 2:", min_value=0, value=33, step=1)

        with col_form2:
            grafico_sim = st.selectbox(
                "Selecciona el tipo de gráfico:",
                ["Barras Horizontales", "Columnas Verticales", "Circular"]
            )
            justificacion_sim = st.text_area(
                "Justificación metodológica:",
                value="Elegimos este gráfico porque la variable es cualitativa nominal dicotómica y permite contrastar de forma clara ambas frecuencias.",
                height=115
            )

    total_sim = cat1_frec + cat2_frec

    if total_sim > 0:
        porc1 = round((cat1_frec / total_sim) * 100, 2)
        porc2 = round((cat2_frec / total_sim) * 100, 2)

        df_sim = pd.DataFrame({
            "Ítem": [cat1_nombre, cat2_nombre, "Total"],
            "Frecuencia": [cat1_frec, cat2_frec, total_sim],
            "Frec. Relativa (hi)": [round(cat1_frec / total_sim, 4), round(cat2_frec / total_sim, 4), 1.0000],
            "Porcentaje": [f"{porc1:.2f}%", f"{porc2:.2f}%", "100.00%"]
        })

        st.markdown("### 📊 Vista Previa del Resultado")
        with st.container(border=True):
            st.markdown(f"#### {pregunta_sim}")
            sc1, sc2, sc3 = st.columns([1.1, 1.4, 1.1])

            with sc1:
                st.caption("Tabla de Frecuencias Generada")
                st.dataframe(df_sim, hide_index=True, use_container_width=True)

            with sc2:
                df_plot_sim = pd.DataFrame({
                    "Categoría": [cat1_nombre, cat2_nombre],
                    "Frecuencia": [cat1_frec, cat2_frec]
                })
                colores_sim = {cat1_nombre: "#2563EB", cat2_nombre: "#94A3B8"}

                if grafico_sim == "Barras Horizontales":
                    fig_sim = px.bar(df_plot_sim, x="Frecuencia", y="Categoría", orientation="h",
                                     text="Frecuencia", color="Categoría", color_discrete_map=colores_sim)
                    fig_sim.update_layout(xaxis_range=list((0, max(cat1_frec, cat2_frec) * 1.2)), showlegend=False)
                elif grafico_sim == "Circular":
                    fig_sim = px.pie(df_plot_sim, values="Frecuencia", names="Categoría", hole=0.48,
                                     color="Categoría", color_discrete_map=colores_sim)
                    fig_sim.update_traces(textinfo="value+percent")
                else:
                    fig_sim = px.bar(df_plot_sim, x="Categoría", y="Frecuencia",
                                     text="Frecuencia", color="Categoría", color_discrete_map=colores_sim)
                    fig_sim.update_layout(yaxis_range=list((0, max(cat1_frec, cat2_frec) * 1.2)), showlegend=False)

                fig_sim.update_layout(
                    height=240,
                    margin=dict(l=10, r=10, t=28, b=10),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    title=dict(text=f"Geometría: {grafico_sim}", font=dict(size=13, color="#334155"))
                )
                st.plotly_chart(fig_sim, use_container_width=True)

            with sc3:
                st.caption("Criterio Metodológico")
                st.info(justificacion_sim)

        # Botones de descarga (CSV para Excel y Reporte TXT/HTML)
                # Generar archivo Excel (.xlsx) real con tabla formateada, gráfico y justificación
        import io
        import matplotlib.pyplot as plt

        def generar_excel_profesional():
            output = io.BytesIO()
            workbook = xlsxwriter.Workbook(output, {'in_memory': True})
            worksheet = workbook.add_worksheet("Reporte Estadístico")

            # Estilos visuales de Excel
            formato_titulo = workbook.add_format({'bold': True, 'font_size': 13, 'font_color': '#1E3A8A'})
            formato_pregunta = workbook.add_format({'bold': True, 'font_size': 11, 'font_color': '#0F172A', 'text_wrap': True})
            formato_header = workbook.add_format({'bold': True, 'bg_color': '#2563EB', 'font_color': '#FFFFFF', 'border': 1, 'align': 'center'})
            formato_celda = workbook.add_format({'border': 1, 'align': 'center'})
            formato_celda_izq = workbook.add_format({'border': 1, 'align': 'left'})
            formato_total = workbook.add_format({'bold': True, 'bg_color': '#F1F5F9', 'border': 1, 'align': 'center'})
            formato_total_izq = workbook.add_format({'bold': True, 'bg_color': '#F1F5F9', 'border': 1, 'align': 'left'})
            formato_just_titulo = workbook.add_format({'bold': True, 'bg_color': '#EFF6FF', 'font_color': '#1E3A8A', 'border': 1})
            formato_just_texto = workbook.add_format({'border': 1, 'text_wrap': True, 'valign': 'top'})

            # Ajustar ancho de columnas
            worksheet.set_column('A:A', 18)
            worksheet.set_column('B:D', 16)
            worksheet.set_column('F:J', 12)

            # Escribir título y pregunta
            worksheet.write('A1', 'REPORTE DE ANÁLISIS ESTADÍSTICO DESCRIPTIVO', formato_titulo)
            worksheet.merge_range('A3:J3', f"Pregunta: {pregunta_sim}", formato_pregunta)

            # Escribir encabezados de la tabla (Fila 5)
            headers = ["Ítem", "Frecuencia", "Frec. Relativa (hi)", "Porcentaje"]
            for col_num, header in enumerate(headers):
                worksheet.write(4, col_num, header, formato_header)

            # Escribir filas de datos
            filas_datos = [
                [cat1_nombre, cat1_frec, round(cat1_frec / total_sim, 4), f"{porc1:.2f}%"],
                [cat2_nombre, cat2_frec, round(cat2_frec / total_sim, 4), f"{porc2:.2f}%"]
            ]
            for row_idx, fila in enumerate(filas_datos, start=5):
                worksheet.write(row_idx, 0, fila[0], formato_celda_izq)
                worksheet.write(row_idx, 1, fila[1], formato_celda)
                worksheet.write(row_idx, 2, fila[2], formato_celda)
                worksheet.write(row_idx, 3, fila[3], formato_celda)

            # Escribir fila de Total (Fila 8)
            worksheet.write(7, 0, "Total", formato_total_izq)
            worksheet.write(7, 1, total_sim, formato_total)
            worksheet.write(7, 2, 1.0000, formato_total)
            worksheet.write(7, 3, "100.00%", formato_total)

            # Escribir cuadro de Justificación Metodológica debajo de la tabla
            worksheet.merge_range('A10:D10', 'Justificación Metodológica', formato_just_titulo)
            worksheet.merge_range('A11:D14', justificacion_sim, formato_just_texto)

            # Generar el gráfico con Matplotlib e incrustarlo en la celda F5
            fig_xl, ax_xl = plt.subplots(figsize=(4.5, 2.7), dpi=130)
            azul_xl, gris_xl = "#2563EB", "#94A3B8"
            if grafico_sim == "Barras Horizontales":
                bars = ax_xl.barh([cat1_nombre, cat2_nombre], [cat1_frec, cat2_frec], color=[azul_xl, gris_xl], height=0.45)
                ax_xl.set_xlim(0, max(cat1_frec, cat2_frec) * 1.25)
                for b in bars:
                    ax_xl.text(b.get_width() + 0.5, b.get_y() + b.get_height()/2, f"{int(b.get_width())}", va="center", fontsize=9)
            elif grafico_sim == "Circular":
                ax_xl.pie([cat1_frec, cat2_frec], labels=[cat1_nombre, cat2_nombre], autopct="%1.2f%%", colors=[azul_xl, gris_xl], startangle=90)
            else:
                bars = ax_xl.bar([cat1_nombre, cat2_nombre], [cat1_frec, cat2_frec], color=[azul_xl, gris_xl], width=0.4)
                ax_xl.set_ylim(0, max(cat1_frec, cat2_frec) * 1.25)
                for b in bars:
                    ax_xl.text(b.get_x() + b.get_width()/2, b.get_height() + 0.5, f"{int(b.get_height())}", ha="center", fontsize=9)

            ax_xl.set_title(f"Frecuencia ({grafico_sim})", fontsize=10, fontweight="bold")
            plt.tight_layout()
            img_buffer = io.BytesIO()
            plt.savefig(img_buffer, format="png", bbox_inches="tight")
            plt.close(fig_xl)
            img_buffer.seek(0)

            worksheet.insert_image('F5', 'grafico.png', {'image_data': img_buffer})
            workbook.close()
            return output.getvalue()

        import xlsxwriter
        excel_bytes = generar_excel_profesional()

        d1, d2 = st.columns(2)
        with d1:
            st.download_button(
                label="📊 Descargar Reporte en Excel (.xlsx)",
                data=excel_bytes,
                file_name="reporte_estadistico.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        with d2:
            reporte_txt = (
                f"REPORTE DE ANÁLISIS ESTADÍSTICO\n"
                f"Pregunta: {pregunta_sim}\n"
                f"Gráfico Seleccionado: {grafico_sim}\n\n"
                f"{df_sim.to_string(index=False)}\n\n"
                f"Justificación Metodológica:\n{justificacion_sim}\n"
            )
            st.download_button(
                label="📄 Descargar Ficha en Texto (TXT)",
                data=reporte_txt.encode("utf-8"),
                file_name="ficha_analisis_estadistico.txt",
                mime="text/plain",
                use_container_width=True
            )
    else:
        st.warning("⚠️ Ingresa al menos un valor mayor a 0 en las frecuencias para generar la tabla y el gráfico.")
