import streamlit as st
import streamlit.components.v1 as components

def aplicar_tema_global():
    st.markdown("""
    <style>
        header[data-testid="stHeader"] { background: transparent !important; }
        [data-testid="stToolbar"] { visibility: visible !important; }
        [data-testid="stSidebarCollapsedControl"] { visibility: visible !important; }
        /* Ocultar solo el menú de desarrollador (Deploy / 3 puntos) sin ocultar el botón del menú lateral */
        #MainMenu, [data-testid="stAppDeployButton"] { display: none !important; }
    </style>
    """, unsafe_allow_html=True)


    with st.sidebar:
        st.markdown("### 🎨 Atmósfera Visual")
        tema = st.radio(
            "Selecciona el estilo:",
            ["🌌 Cyber-Noche Neón", "🟢 Matrix Esmeralda"],
            index=0,
            key="tema_visual",
        )

    es_cyber = "Cyber-Noche" in tema
    c_primary = "#38BDF8" if es_cyber else "#10B981"
    c_secondary = "#A78BFA" if es_cyber else "#FBBF24"
    c_accent = "#34D399" if es_cyber else "#2DD4BF"
    c_text = "rgba(125, 211, 252, 0.22)" if es_cyber else "rgba(52, 211, 153, 0.22)"

    # Motor Gráfico de Probabilidad en Vivo (60 FPS)
    components.html(f"""
    <script>
        const parentDoc = window.parent.document;
        let canvas = parentDoc.getElementById('statlab-live-bg');
        if (!canvas) {{
            canvas = parentDoc.createElement('canvas');
            canvas.id = 'statlab-live-bg';
            canvas.style.position = 'fixed';
            canvas.style.top = '0';
            canvas.style.left = '0';
            canvas.style.width = '100vw';
            canvas.style.height = '100vh';
            canvas.style.zIndex = '0';
            canvas.style.pointerEvents = 'none';
            parentDoc.body.appendChild(canvas);
        }}
        canvas.dataset.c1 = "{c_primary}";
        canvas.dataset.c2 = "{c_secondary}";
        canvas.dataset.c3 = "{c_accent}";
        canvas.dataset.ctxt = "{c_text}";

        if (!window.parent.statlabAnimRunning) {{
            window.parent.statlabAnimRunning = true;
            const ctx = canvas.getContext('2d');
            let w, h, t = 0;

            const simbolos = ['∑xᵢ', 'μ', 'σ²', 'x̄', 'P(X)', 'Q₃−Q₁', 'f(x)', 'CV%', 'Me', 'Mo'];
            const floats = Array.from({{length: 20}}, (_, i) => ({{
                x: Math.random() * 1600,
                y: Math.random() * 900,
                vy: -0.35 - Math.random() * 0.35,
                txt: simbolos[i % simbolos.length],
                sz: 14 + Math.random() * 10
            }}));

            function resize() {{
                const dpr = window.parent.devicePixelRatio || 1;
                w = window.parent.innerWidth;
                h = window.parent.innerHeight;
                canvas.width = w * dpr;
                canvas.height = h * dpr;
                ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            }}
            window.parent.addEventListener('resize', resize);
            resize();

            function render() {{
                const c1 = canvas.dataset.c1;
                const c2 = canvas.dataset.c2;
                const c3 = canvas.dataset.c3;
                const ctxt = canvas.dataset.ctxt;

                ctx.clearRect(0, 0, w, h);

                ctx.fillStyle = ctxt;
                floats.forEach(p => {{
                    p.y += p.vy;
                    if (p.y < -30) {{ p.y = h + 30; p.x = Math.random() * w; }}
                    ctx.font = `bold ${{p.sz}}px monospace`;
                    ctx.fillText(p.txt, p.x, p.y);
                }});

                const numBars = 12;
                const barW = 18;
                const startX = w - (numBars * (barW + 8)) - 40;
                for (let i = 0; i < numBars; i++) {{
                    const distCenter = Math.exp(-Math.pow((i - 5.5) / 3.2, 2));
                    const wave = Math.sin(t * 0.03 + i * 0.6) * 22;
                    const barH = Math.max(15, (140 * distCenter) + wave);
                    ctx.fillStyle = i % 2 === 0 ? c1 : c2;
                    ctx.globalAlpha = 0.18;
                    ctx.fillRect(startX + i * (barW + 8), h - barH - 20, barW, barH);
                }}

                [{{color: c1, amp: 110, speed: 0.025, shift: 0}},
                 {{color: c3, amp: 75, speed: -0.02, shift: 1.8}}].forEach(curve => {{
                    ctx.beginPath();
                    ctx.strokeStyle = curve.color;
                    ctx.globalAlpha = 0.34;
                    ctx.lineWidth = 2.5;
                    for (let x = 0; x <= w; x += 8) {{
                        const gauss = Math.exp(-Math.pow((x - w * 0.55) / (w * 0.24), 2));
                        const y = h * 0.78 - (gauss * curve.amp * (0.85 + 0.2 * Math.sin(t * curve.speed + curve.shift)));
                        if (x === 0) ctx.moveTo(x, y);
                        else ctx.lineTo(x, y);
                    }}
                    ctx.stroke();
                }});

                ctx.globalAlpha = 1.0;
                t += 1;
                window.parent.requestAnimationFrame(render);
            }}
            render();
        }}
    </script>
    """, height=0, width=0)

    if es_cyber:
        grad_fondo = "radial-gradient(circle at 20% 20%, rgba(30, 27, 75, 0.90) 0%, rgba(6, 11, 25, 0.96) 100%)"
        grad_header = "linear-gradient(135deg, #1E3A8A 0%, #312E81 55%, #4C1D95 100%)"
        borde_neon = "rgba(56, 189, 248, 0.38)"
        color_acento = "#38BDF8"
        grad_kpi = "linear-gradient(90deg, #38BDF8, #A78BFA)"
    else:
        grad_fondo = "radial-gradient(circle at 20% 20%, rgba(6, 78, 59, 0.88) 0%, rgba(3, 18, 14, 0.96) 100%)"
        grad_header = "linear-gradient(135deg, #065F46 0%, #0F766E 55%, #1E3A8A 100%)"
        borde_neon = "rgba(16, 185, 129, 0.42)"
        color_acento = "#34D399"
        grad_kpi = "linear-gradient(90deg, #34D399, #FBBF24)"

    st.markdown(f"""
    <style>
        @import url('https://googleapis.com');
        html, body, [class*="css"] {{ font-family: 'Plus Jakarta Sans', sans-serif; color: #F8FAFC !important; }}
        .stApp {{ background: {grad_fondo} !important; }}
        [data-testid="stAppViewContainer"], [data-testid="stMain"] {{ background: transparent !important; position: relative; z-index: 1; }}
        [data-testid="stSidebar"] {{
            background: rgba(7, 12, 22, 0.94) !important;
            backdrop-filter: blur(16px);
            border-right: 1px solid {borde_neon};
            z-index: 1 !important;
        }}
        .header-module {{
            background: {grad_header} !important;
            border: 1px solid {borde_neon} !important;
            box-shadow: 0 15px 35px -8px rgba(0, 0, 0, 0.55) !important;
        }}
        .header-module h1, .header-module p {{ color: #FFFFFF !important; }}
        .feature-card, .stat-card, .kpi-box {{
            background: rgba(13, 21, 36, 0.85) !important;
            backdrop-filter: blur(14px);
            border: 1px solid {borde_neon} !important;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.45) !important;
            transition: all 0.25s ease !important;
        }}
        .feature-card:hover, .stat-card:hover, .kpi-box:hover {{
            transform: translateY(-5px) !important;
            border-color: {color_acento} !important;
            box-shadow: 0 12px 30px rgba(16, 185, 129, 0.25) !important;
        }}
        .feature-card h4, .stat-card h4 {{ color: #FFFFFF !important; }}
        .feature-card p, .stat-card p, .kpi-title {{ color: #E2E8F0 !important; }}
        .kpi-val {{
            background: {grad_kpi};
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        [data-testid="stAlert"], [data-testid="stAlert"] > div, div[role="alert"], [data-baseweb="notification"] {{
            background-color: rgba(13, 21, 36, 0.92) !important;
            border: 1px solid {borde_neon} !important;
            border-radius: 12px !important;
            color: #F8FAFC !important;
        }}
        div[role="alert"] p, div[role="alert"] li, div[role="alert"] span, div[role="alert"] strong {{ color: #F8FAFC !important; }}
        .katex-display {{
            background: rgba(13, 21, 36, 0.78) !important;
            border: 1px solid {borde_neon} !important;
            border-radius: 10px !important;
            padding: 0.75rem 1rem !important;
            margin: 0.5rem 0 !important;
            overflow-x: auto !important;
        }}
        .katex, .katex-html, .katex span, .katex .mord, .katex .mbin, .katex .mrel, .katex .mop {{
            color: {color_acento} !important;
            fill: {color_acento} !important;
        }}
        h1, h2, h3, h4, p, li, label {{ color: #F8FAFC !important; }}
        code {{ background-color: rgba(20, 30, 48, 0.95) !important; color: {color_acento} !important; border: 1px solid {borde_neon} !important; }}
        [data-testid="stMetric"] {{
            background: rgba(13, 21, 36, 0.85) !important;
            border: 1px solid {borde_neon} !important;
            border-radius: 12px !important;
            padding: 0.8rem !important;
        }}
        [data-testid="stMetricValue"] {{ color: {color_acento} !important; }}
        [data-testid="stVerticalBlockBorderWrapper"] {{
            background: rgba(13, 21, 36, 0.65) !important;
            border-color: {borde_neon} !important;
            border-radius: 14px !important;
        }}
        [data-testid="stMarkdownContainer"] div[style*="border-radius:12px"],
        [data-testid="stMarkdownContainer"] div[style*="border-radius: 12px"],
        [data-testid="stMarkdownContainer"] div[style*="border-radius:14px"],
        [data-testid="stMarkdownContainer"] div[style*="border-radius: 14px"] {{
            background: rgba(13, 21, 36, 0.92) !important;
            background-color: rgba(13, 21, 36, 0.92) !important;
            border: 1px solid {borde_neon} !important;
        }}
        svg text {{
            fill: #F8FAFC !important;
            font-weight: 600 !important;
        }}
        .js-plotly-plot {{
            background: rgba(13, 21, 36, 0.85) !important;
            border: 1px solid {borde_neon} !important;
            border-radius: 12px !important;
        }}
        .js-plotly-plot .plotly .main-svg,
        .js-plotly-plot .plotly .bg {{
            background: transparent !important;
            fill: transparent !important;
        }}
        .js-plotly-plot .plotly text {{
            fill: #F8FAFC !important;
        }}



        .stTabs [data-baseweb="tab"] {{ color: #94A3B8 !important; font-weight: 700 !important; }}
        .stTabs [aria-selected="true"] {{ color: {color_acento} !important; border-bottom-color: {color_acento} !important; }}
         /* =========================================================
        OPTIMIZACIÓN INTEGRAL PARA CELULARES (MÓVIL < 768px)
        ========================================================= */
        @media (max-width: 768px) {{
            html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{
                max-width: 100vw !important;
                overflow-x: hidden !important;
            }}
            .block-container {{
                padding: 3.2rem 0.75rem 1.5rem 0.75rem !important;
                max-width: 100% !important;
            }}
            /* Restaurar botón para abrir el menú de páginas en celular */
            [data-testid="stToolbar"], [data-testid="stSidebarCollapsedControl"] {{
                visibility: visible !important;
                height: auto !important;
            }}
            /* Suavizar fondo animado para lectura clara en pantalla chica */
            #statlab-live-bg {{
                opacity: 0.30 !important;
            }}
            /* Apilar todas las columnas verticalmente al 100% */
            [data-testid="stHorizontalBlock"] {{
                flex-direction: column !important;
                align-items: stretch !important;
                gap: 0.65rem !important;
            }}
            [data-testid="stColumn"] {{
                width: 100% !important;
                flex: 1 1 100% !important;
                min-width: 100% !important;
                max-width: 100% !important;
            }}
            /* Ajustar encabezados, tarjetas y métricas KPI */
            .hero-box, .header-module, .header-sim {{
                padding: 1rem 0.9rem !important;
                border-radius: 10px !important;
            }}
            .hero-box h1, .header-module h1, .header-sim h1 {{
                font-size: 1.22rem !important;
                line-height: 1.28 !important;
            }}
            .hero-box p, .header-module p, .header-sim p {{
                font-size: 0.85rem !important;
            }}
            .feature-card, .stat-card, .kpi-box, .kpi-sim {{
                padding: 0.85rem !important;
                margin-bottom: 0.5rem !important;
            }}
            .kpi-val, .kpi-v, [data-testid="stMetricValue"] {{
                font-size: 1.2rem !important;
            }}
            /* Scroll interno en fórmulas LaTeX, tablas y gráficos */
            .katex-display {{
                overflow-x: auto !important;
                overflow-y: hidden !important;
                padding: 0.5rem !important;
                font-size: 0.82rem !important;
                max-width: 100% !important;
            }}
            [data-testid="stDataFrame"], .js-plotly-plot {{
                max-width: 100% !important;
                overflow-x: auto !important;
            }}
            /* Pestañas deslizables horizontalmente */
            [data-baseweb="tab-list"] {{
                overflow-x: auto !important;
                flex-wrap: nowrap !important;
                gap: 0.25rem !important;
            }}
            [data-baseweb="tab"] {{
                white-space: nowrap !important;
                font-size: 0.8rem !important;
                padding: 0.4rem 0.65rem !important;
            }}
        }}
  
    </style>
    """, unsafe_allow_html=True)
