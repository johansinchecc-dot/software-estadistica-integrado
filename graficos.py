import matplotlib.pyplot as plt
import plotly.graph_objects as go
import streamlit as st


def obtener_paleta():
  """Devuelve los colores según el tema elegido en el menú lateral."""
  tema = st.session_state.get("tema_visual", "Cyber-Noche Neón")
  if "Esmeralda" in tema:
    return {
        "primario": "#10B981",
        "secundario": "#34D399",
        "acento": "#FBBF24",
        "alerta": "#F87171",
        "fondo_plot": "rgba(6, 78, 59, 0.25)",
        "texto": "#ECFDF5",
        "grilla": "rgba(236, 253, 245, 0.15)",
    }
  return {
      "primario": "#38BDF8",
      "secundario": "#818CF8",
      "acento": "#FBBF24",
      "alerta": "#F87171",
      "fondo_plot": "rgba(15, 23, 42, 0.55)",
      "texto": "#F8FAFC",
      "grilla": "rgba(248, 250, 252, 0.15)",
  }


def estilizar_plotly(fig, titulo="", eje_x="", eje_y="", es_histograma=False):
  """Aplica alto contraste y márgenes seguros para que nunca se corten números ni textos."""
  paleta = obtener_paleta()
  fig.update_layout(
      title=dict(text=titulo, font=dict(size=16, color=paleta["texto"]), x=0.02),
      paper_bgcolor="rgba(0,0,0,0)",
      plot_bgcolor=paleta["fondo_plot"],
      font=dict(family="sans-serif", size=13, color=paleta["texto"]),
      bargap=0.02 if es_histograma else 0.25,
      margin=dict(t=55, b=50, l=50, r=25),
      xaxis=dict(
          title=dict(text=eje_x, font=dict(size=13, color=paleta["texto"])),
          tickfont=dict(size=12, color=paleta["texto"]),
          gridcolor=paleta["grilla"],
          showline=True,
          linecolor=paleta["grilla"],
      ),
      yaxis=dict(
          title=dict(text=eje_y, font=dict(size=13, color=paleta["texto"])),
          tickfont=dict(size=12, color=paleta["texto"]),
          gridcolor=paleta["grilla"],
          zerolinecolor=paleta["grilla"],
      ),
      legend=dict(font=dict(color=paleta["texto"])),
  )
  fig.update_traces(
      textposition="outside",
      textfont=dict(size=13, color=paleta["texto"]),
      cliponaxis=False,
  )
  return fig


def estilizar_matplotlib(fig, axes):
  """Corrige cualquier gráfico Matplotlib existente en tu proyecto para fondo oscuro."""
  paleta = obtener_paleta()
  fig.patch.set_alpha(0.0)
  if not isinstance(axes, (list, tuple)):
    axes = [axes] if not hasattr(axes, "flat") else list(axes.flat)

  for ax in axes:
    ax.set_facecolor("#0F172A")
    ax.title.set_color(paleta["texto"])
    ax.title.set_fontsize(12)
    ax.title.set_fontweight("bold")
    ax.xaxis.label.set_color(paleta["texto"])
    ax.yaxis.label.set_color(paleta["texto"])
    ax.tick_params(colors=paleta["texto"], labelsize=10)
    for spine in ax.spines.values():
      spine.set_color(paleta["grilla"])
    ax.grid(axis="y", linestyle="--", alpha=0.25, color=paleta["texto"])
  plt.tight_layout()
  return fig
