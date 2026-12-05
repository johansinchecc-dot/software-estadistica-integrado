import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from estilos import aplicar_tema_global

st.set_page_config(
    page_title="StatLab | Estadística Descriptiva",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://googleapis.com');
    html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }
    .stApp { background-color: #F8FAFC; background-image: radial-gradient(#CBD5E1 1px, transparent 1px); background-size: 24px 24px; }
    .block-container { padding-top: 1.6rem; padding-bottom: 2.5rem; max-width: 1200px; }
    @keyframes floatSlow { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-6px); } }
    @keyframes pulseDot { 0%, 100% { r: 5; opacity: 1; } 50% { r: 8.5; opacity: 0.55; } }
    @keyframes barWave { 0%, 100% { transform: scaleY(1); } 50% { transform: scaleY(0.84); } }
    .hero-banner {
        background: radial-gradient(circle at top right, #1D4ED8 0%, #0F172A 65%);
        color: white; padding: 2.6rem; border-radius: 20px; margin-bottom: 1.8rem;
        display: flex; align-items: center; justify-content: space-between;
        box-shadow: 0 20px 35px -10px rgba(15, 23, 42, 0.3); border: 1px solid rgba(148, 163, 184, 0.2);
    }
    .hero-text h1 { color: #FFFFFF; font-size: 2.3rem; font-weight: 800; margin: 0 0 0.7rem 0; letter-spacing: -0.6px; line-height: 1.15; }
    .hero-text p { color: #CBD5E1; font-size: 1.03rem; margin: 0; max-width: 620px; line-height: 1.6; }
    .badge { display: inline-block; background: rgba(56, 189, 248, 0.15); color: #7DD3FC; border: 1px solid rgba(125, 211, 252, 0.35); padding: 0.3rem 0.85rem; border-radius: 999px; font-size: 0.75rem; font-weight: 700; margin-right: 0.5rem; margin-bottom: 0.8rem; }
    .svg-float { animation: floatSlow 4s ease-in-out infinite; }
    .live-bar { transform-origin: bottom; animation: barWave 2.6s ease-in-out infinite; }
    .live-dot { animation: pulseDot 2s ease-in-out infinite; }
    .feature-card { background: rgba(255, 255, 255, 0.95); padding: 1.6rem; border-radius: 16px; border: 1px solid #E2E8F0; box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04); transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease; height: 100%; }
    .feature-card:hover { transform: translateY(-6px); box-shadow: 0 18px 30px -8px rgba(37, 99, 235, 0.18); border-color: #3B82F6; }
    .icon-box { width: 48px; height: 48px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; margin-bottom: 1rem; }
</style>
""", unsafe_allow_html=True)
def pagina_inicio():
    if "splash_visto" not in st.session_state:
        st.session_state.splash_visto = True
        splash = st.empty()
        splash.markdown("""
        <style>
            @keyframes fadeOutSplash { 0% { opacity: 1; visibility: visible; } 75% { opacity: 1; visibility: visible; } 100% { opacity: 0; visibility: hidden; } }
            @keyframes drawCurve { to { stroke-dashoffset: 0; } }
            @keyframes growBar { 0% { transform: scaleY(0); } 100% { transform: scaleY(1); } }
            .splash-overlay {
                position: fixed !important; inset: 0 !important;
                width: 100vw !important; height: 100vh !important;
                background: radial-gradient(circle at center, #1E3A8A 0%, #0F172A 100%) !important;
                z-index: 2147483647 !important;
                display: grid !important; place-items: center !important;
                padding: 1.5rem !important; box-sizing: border-box !important;
                animation: fadeOutSplash 2.2s ease-in-out forwards !important;
                pointer-events: none !important;
            }
            .splash-box {
                display: flex !important; flex-direction: column !important;
                align-items: center !important; justify-content: center !important;
                text-align: center !important; width: 100% !important; max-width: 480px !important;
            }
            .splash-box svg {
                width: 75vw !important; max-width: 340px !important; height: auto !important;
                display: block !important; margin: 0 auto 1rem auto !important;
            }
            .splash-title {
                color: #FFFFFF !important; font-size: clamp(2.3rem, 5vw, 3.4rem) !important;
                font-weight: 800 !important; letter-spacing: 1.5px !important;
                line-height: 1.1 !important; margin: 0 0 0.45rem 0 !important;
                text-align: center !important;
            }
            .splash-sub {
                color: #93C5FD !important; font-size: clamp(0.95rem, 2vw, 1.2rem) !important;
                font-weight: 500 !important; line-height: 1.4 !important;
                margin: 0 !important; text-align: center !important;
            }
            .gauss-path { stroke-dasharray: 450; stroke-dashoffset: 450; animation: drawCurve 1.3s ease-out forwards; }
            .bar-anim { transform-origin: bottom; animation: growBar 0.9s cubic-bezier(0.22, 1, 0.36, 1) forwards; }
        </style>
        <div class="splash-overlay" translate="no">
            <div class="splash-box">
                <svg viewBox="0 0 260 150" fill="none" xmlns="http://w3.org">
                    <line x1="20" y1="130" x2="240" y2="130" stroke="rgba(255,255,255,0.35)" stroke-width="2.5"/>
                    <rect class="bar-anim" x="42" y="92" width="24" height="38" rx="4" fill="#38BDF8" fill-opacity="0.65"/>
                    <rect class="bar-anim" x="78" y="62" width="24" height="68" rx="4" fill="#60A5FA" fill-opacity="0.85"/>
                    <rect class="bar-anim" x="118" y="34" width="24" height="96" rx="4" fill="#93C5FD"/>
                    <rect class="bar-anim" x="158" y="62" width="24" height="68" rx="4" fill="#60A5FA" fill-opacity="0.85"/>
                    <rect class="bar-anim" x="194" y="92" width="24" height="38" rx="4" fill="#38BDF8" fill-opacity="0.65"/>
                    <path class="gauss-path" d="M 25 126 C 65 126, 95 28, 130 28 C 165 28, 195 126, 235 126" stroke="#FBBF24" stroke-width="4.5" stroke-linecap="round"/>
                    <circle cx="130" cy="28" r="5" fill="#FBBF24"/>
                </svg>
                <div class="splash-title">StatLab</div>
                <div class="splash-sub">Inicializando Motor de Estadística Descriptiva...</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <style>
        @keyframes spinSlow { 100% { transform: rotate(360deg); } }
        @keyframes pulseGlow { 0%, 100% { opacity: 0.6; transform: scale(1); } 50% { opacity: 1; transform: scale(1.06); } }
        @keyframes waveMove { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-7px); } }
        .vibrant-hero {
            background: linear-gradient(135deg, #1E3A8A 0%, #312E81 50%, #4C1D95 100%);
            border-radius: 22px;
            padding: 2.5rem 2.8rem;
            margin-bottom: 1.8rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 20px 45px -10px rgba(49, 46, 129, 0.55);
            border: 1px solid rgba(129, 140, 248, 0.45);
            position: relative;
            overflow: hidden;
        }
        .hero-glow {
            position: absolute; top: -60px; right: -60px; width: 280px; height: 280px;
            background: radial-gradient(circle, rgba(56, 189, 248, 0.35) 0%, transparent 70%);
            animation: pulseGlow 4s ease-in-out infinite;
        }
        .ring-spin { transform-origin: 130px 85px; animation: spinSlow 18s linear infinite; }
        .float-group { animation: waveMove 3.5s ease-in-out infinite; }
                /* =========================================================
           DISEÑO RESPONSIVO MÓVIL PARA LA PORTADA (.vibrant-hero)
           ========================================================= */
        @media (max-width: 768px) {
            .vibrant-hero {
                flex-direction: column !important;
                align-items: flex-start !important;
                padding: 1.4rem 1.1rem !important;
                border-radius: 16px !important;
                gap: 1rem !important;
            }
            .vibrant-hero h1 {
                font-size: 1.45rem !important;
                line-height: 1.25 !important;
            }
            .vibrant-hero p {
                font-size: 0.9rem !important;
            }
            .vibrant-hero .float-group {
                display: none !important;
            }

            .splash-overlay svg {
                width: 260px !important;
                height: auto !important;
            }
            .splash-overlay h1 {
                font-size: 2.3rem !important;
            }
            .splash-overlay p {
                font-size: 0.95rem !important;
                text-align: center !important;
                padding: 0 1rem !important;
            }
            .feature-card {
                padding: 1.1rem !important;
                height: auto !important;
                margin-bottom: 0.5rem !important;
            }
            [data-testid="stPageLink-NavLink"] {
                width: 100% !important;
                justify-content: center !important;
                margin-top: 0.35rem !important;
                background: rgba(56, 189, 248, 0.14) !important;
                border: 1px solid rgba(56, 189, 248, 0.4) !important;
                border-radius: 8px !important;
                padding: 0.45rem 0.8rem !important;
            }
        }

    </style>
    <div class="vibrant-hero">
        <div class="hero-glow"></div>
        <div style="z-index: 2; max-width: 630px;">
            <div style="margin-bottom: 0.9rem;">
                <span style="background:rgba(56,189,248,0.2); color:#7DD3FC; border:1px solid rgba(125,211,252,0.4); padding:0.3rem 0.85rem; border-radius:999px; font-size:0.75rem; font-weight:700; margin-right:0.4rem;">PYTHON + STREAMLIT</span>
                <span style="background:rgba(167,139,250,0.2); color:#DDD6FE; border:1px solid rgba(196,181,253,0.4); padding:0.3rem 0.85rem; border-radius:999px; font-size:0.75rem; font-weight:700; margin-right:0.4rem;">MOTOR INTERACTIVO</span>
                <span style="background:rgba(52,211,153,0.2); color:#6EE7B7; border:1px solid rgba(110,231,183,0.4); padding:0.3rem 0.85rem; border-radius:999px; font-size:0.75rem; font-weight:700;">DATA SCIENCE</span>
            </div>
            <h1 style="color:#FFFFFF; font-size:2.35rem; font-weight:800; margin:0 0 0.7rem 0; line-height:1.15;">StatLab — Entorno Analítico de Estadística Descriptiva</h1>
            <p style="color:#E2E8F0; font-size:1.05rem; margin:0; line-height:1.6;">Explora distribuciones en tiempo real, valida supuestos matemáticos y genera reportes ejecutivos con rigor estadístico.</p>
        </div>
        <div class="float-group" style="z-index: 2; flex-shrink: 0; padding-left: 1rem;">
            <svg width="260" height="170" viewBox="0 0 260 170" fill="none" xmlns="http://w3.org">
                <circle class="ring-spin" cx="130" cy="85" r="72" stroke="rgba(125, 211, 252, 0.35)" stroke-width="2" stroke-dasharray="14 8"/>
                <circle cx="130" cy="85" r="54" stroke="rgba(196, 181, 253, 0.25)" stroke-width="1.5"/>
                <rect x="68" y="88" width="18" height="36" rx="4" fill="#38BDF8"/>
                <rect x="94" y="64" width="18" height="60" rx="4" fill="#818CF8"/>
                <rect x="120" y="42" width="18" height="82" rx="4" fill="#34D399"/>
                <rect x="146" y="58" width="18" height="66" rx="4" fill="#818CF8"/>
                <rect x="172" y="78" width="18" height="46" rx="4" fill="#38BDF8"/>
                <path d="M55 118 C 85 118, 105 36, 130 36 C 155 36, 175 118, 205 118" stroke="#FBBF24" stroke-width="3.5" stroke-linecap="round"/>
                <circle cx="130" cy="36" r="5.5" fill="#FBBF24"/>
            </svg>
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="feature-card"><div class="icon-box" style="background:#EFF6FF; color:#2563EB;">📚</div><h4 style="margin:0 0 0.5rem 0; color:#0F172A; font-weight:700;">Fundamentación Teórica</h4><p style="color:#475569; font-size:0.93rem; margin:0; line-height:1.5;">Delimitación poblacional, teoría de muestreo y escalas de medición matemática.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="feature-card"><div class="icon-box" style="background:#ECFDF5; color:#059669;">📊</div><h4 style="margin:0 0 0.5rem 0; color:#0F172A; font-weight:700;">Geometría Visual Óptima</h4><p style="color:#475569; font-size:0.93rem; margin:0; line-height:1.5;">Reglas de correspondencia gráfica que evitan distorsiones según la naturaleza de cada variable.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="feature-card"><div class="icon-box" style="background:#FEF3C7; color:#D97706;">⚡</div><h4 style="margin:0 0 0.5rem 0; color:#0F172A; font-weight:700;">Simulación y Exportación</h4><p style="color:#475569; font-size:0.93rem; margin:0; line-height:1.5;">Calculadoras interactivas con generación automática de reportes en Excel (.xlsx).</p></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("🎛️ Laboratorio Rápido: Simulador Dinámico de Distribuciones")
    with st.container(border=True):
        col_ctrl, col_viz = st.columns(list((1, 2.2)))
        with col_ctrl:
            tipo_dist = st.selectbox("Forma de la distribución:", ["Simétrica (Normal)", "Sesgada a la Derecha (+)", "Sesgada a la Izquierda (-)"])
            n_muestra = st.slider("Tamaño de muestra (n):", min_value=30, max_value=500, value=150, step=10)
            rng = np.random.default_rng(42)
            if tipo_dist == "Simétrica (Normal)":
                datos_sim = rng.normal(50, 10, n_muestra)
                rel_txt = "x̄ ≈ Me ≈ Mo (Equilibrio central)"
            elif tipo_dist == "Sesgada a la Derecha (+)":
                datos_sim = rng.exponential(15, n_muestra) + 20
                rel_txt = "Mo < Me < x̄ (La media es arrastrada a la derecha)"
            else:
                datos_sim = 80 - rng.exponential(15, n_muestra)
                rel_txt = "x̄ < Me < Mo (La media es arrastrada a la izquierda)"

            media_v = float(np.mean(datos_sim))
            mediana_v = float(np.median(datos_sim))
            st.metric("Media (x̄) vs Mediana (Me)", f"{media_v:.2f}  |  {mediana_v:.2f}")
            st.info(f"**Comportamiento:** {rel_txt}")

        with col_viz:
            fig_live = go.Figure()
            fig_live.add_trace(go.Histogram(x=datos_sim, nbinsx=18, marker_color="#3B82F6", opacity=0.8, name="Frecuencia"))
            fig_live.add_vline(x=media_v, line_width=2.5, line_dash="dash", line_color="#DC2626", annotation_text=f"Media ({media_v:.1f})")
            fig_live.add_vline(x=mediana_v, line_width=2.5, line_color="#059669", annotation_text=f"Mediana ({mediana_v:.1f})", annotation_position="top left")
            fig_live.update_layout(height=265, margin=dict(l=10, r=10, t=25, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", xaxis_title="Valor observado", yaxis_title="Frecuencia", showlegend=False)
            st.plotly_chart(fig_live, width="stretch")

    st.subheader("🗂️ Ruta de Aprendizaje y Módulos")
    with st.container(border=True):
        col_info, col_btn = st.columns(list((4, 1)))
        with col_info:
            st.markdown("🟢 **Módulo 01 - Fundamentos del Estudio Estadístico y Visualización Categórica**")
            st.caption("Población, muestra, taxonomía de variables, laboratorio práctico y simulador categórico.")
        with col_btn:
            st.page_link("pages/1_Sesion1_Introduccion.py", label="Abrir Módulo →", icon="📊", width="stretch")

    with st.container(border=True):
        col_info2, col_btn2 = st.columns(list((4, 1)))
        with col_info2:
            st.markdown("🟢 **Módulo 02 - Medidas de Tendencia Central, Posición y Dispersión**")
            st.caption("Media, mediana, moda, cuantiles (cuartiles, deciles, percentiles), atípicos de Tukey y simulador cuantitativo.")
        with col_btn2:
            st.page_link("pages/2_Sesion2_Tendencia_Posicion.py", label="Abrir Módulo →", icon="📐", width="stretch")
    
    with st.container(border=True):
        col_info3, col_btn3 = st.columns(list((4, 1)))
        with col_info3:
            st.markdown("🟢 **Módulo 03 - Medidas de Dispersión o Variabilidad**")
            st.caption("Rango, varianza poblacional y muestral, desviación estándar, coeficiente de variación (CV) y simulador agrupado.")
        with col_btn3:
            st.page_link("pages/3_Sesion3_Dispersion.py", label="Abrir Módulo →", icon="📏", width="stretch")

    with st.container(border=True):
        col_info4, col_btn4 = st.columns(list((4, 1)))
        with col_info4:
            st.markdown("🔵 **Evaluación Integradora - 6 Casos Prácticos Resueltos**")
            st.caption("Resolución paso a paso de los 6 casos del examen con tablas completas, gráficos e interpretación.")
        with col_btn4:
            st.page_link("pages/4_Evaluacion_Integradora.py", label="Abrir Casos →", icon="📝", width="stretch")

    with st.container(border=True):
        col_info5, col_btn5 = st.columns(list((4, 1)))
        with col_info5:
            st.markdown("🟣 **Proyecto Integrador - Rendimiento de Red Inalámbrica Wi-Fi**")
            st.caption("Planteamiento metodológico (N = 240, n = 51), Base_Datos simulada y desarrollo progresivo (Unidades I–IV).")
        with col_btn5:
            st.page_link("pages/5_Proyecto_Integrador.py", label="Abrir Proyecto →", icon="📡", width="stretch")
    with st.container(border=True):
        col_info6, col_btn6 = st.columns(list((4, 1)))
        with col_info6:
            st.markdown("🟠 **Súper Simulador Estadístico Integrado (Unidades I–IV)**")
            st.caption("Constructor dinámico de columnas a medida, carga de Excel/CSV y resolución automática de las 4 unidades.")
        with col_btn6:
            st.page_link("pages/6_Simulador_Universal.py", label="Abrir Simulador →", icon="🚀", width="stretch")

pg = st.navigation({
    "Plataforma": [st.Page(pagina_inicio, title="Inicio", icon="🏠", default=True)],
        "Módulos del Curso": [
        st.Page("pages/1_Sesion1_Introduccion.py", title="Módulo 1: Variables y Gráficos", icon="📊"),
        st.Page("pages/2_Sesion2_Tendencia_Posicion.py", title="Módulo 2: Tendencia y Posición", icon="📐"),
        st.Page("pages/3_Sesion3_Dispersion.py", title="Módulo 3: Medidas de Dispersión", icon="📏"),
        st.Page("pages/4_Evaluacion_Integradora.py", title="Evaluación Integradora (6 Casos)", icon="📝"),
        st.Page("pages/5_Proyecto_Integrador.py", title="Proyecto Integrador Wi-Fi", icon="📡"),
        st.Page("pages/6_Simulador_Universal.py", title="Súper Simulador (4 Unidades)", icon="🚀")
    ]

})


with st.sidebar:
    st.markdown("### 📐 StatLab")
    st.caption("Entorno de Estadística Descriptiva")
    st.divider()

aplicar_tema_global()
pg.run()

