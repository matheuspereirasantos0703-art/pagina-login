"""
theme.py — Tema visual compartilhado do APEX GARAGE.

Paleta ancorada na cor de marca #6441A5 (roxo), com variantes para os
modos claro e escuro garantindo contraste adequado em ambos.
Tipografia: 'Rajdhani' (display, técnica/automotiva) + 'Inter' (corpo).
"""

import streamlit as st

ACCENT = "#6441A5"


def get_theme(dark: bool) -> dict:
    """Retorna o dicionário de tokens de cor para o modo solicitado."""
    if dark:
        return {
            "dark": True,
            "bg": "#0e0b16",
            "bg_grad": "radial-gradient(circle at 15% 0%, #1d1430 0%, #0e0b16 55%)",
            "card_bg": "#1a1426",
            "card_bg_hover": "#221a33",
            "text": "#f1edf9",
            "subtext": "#a79bc4",
            "border": "#2c2440",
            "input_bg": "#150f22",
            "accent": "#8a6fd1",
            "accent_solid": ACCENT,
            "accent_hover": "#9d84e0",
            "btn_text": "#ffffff",
            "success_bg": "#16291f",
            "success_text": "#5ee79a",
            "error_bg": "#2e1620",
            "error_text": "#ff8aa3",
            "info_bg": "#1a2236",
            "info_text": "#7eb6ff",
            "shadow": "0 10px 36px rgba(0,0,0,0.55)",
            "glow": "0 0 0 1px rgba(138,111,209,0.35), 0 14px 32px rgba(138,111,209,0.28)",
            "toggle_icon": "☀️",
            "toggle_label": "Modo Claro",
        }
    return {
        "dark": False,
        "bg": "#f3f0fa",
        "bg_grad": "radial-gradient(circle at 15% 0%, #ece4fb 0%, #f3f0fa 55%)",
        "card_bg": "#ffffff",
        "card_bg_hover": "#fbf9ff",
        "text": "#1c1530",
        "subtext": "#675f80",
        "border": "#e1daf2",
        "input_bg": "#f8f6fd",
        "accent": ACCENT,
        "accent_solid": ACCENT,
        "accent_hover": "#523488",
        "btn_text": "#ffffff",
        "success_bg": "#f0fdf6",
        "success_text": "#15803d",
        "error_bg": "#fef2f4",
        "error_text": "#c81e45",
        "info_bg": "#eef3ff",
        "info_text": "#2452b3",
        "shadow": "0 10px 30px rgba(100,65,165,0.14)",
        "glow": "0 0 0 1px rgba(100,65,165,0.18), 0 14px 28px rgba(100,65,165,0.18)",
        "toggle_icon": "🌙",
        "toggle_label": "Modo Escuro",
    }


def inject_global_css(t: dict) -> None:
    """CSS base compartilhado por todas as telas (fontes, inputs, botões, alertas)."""
    st.markdown(
        f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap');

    html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {{
        background: {t['bg_grad']} !important;
        font-family: 'Inter', sans-serif !important;
        color: {t['text']};
        transition: background-color 0.35s ease, color 0.35s ease;
    }}

    [data-testid="stSidebar"] {{ display: none; }}
    [data-testid="stHeader"] {{
        background-color: transparent !important;
    }}

    .main .block-container {{
        padding: 2.2rem 1.4rem 4rem !important;
    }}

    /* Tipografia de destaque */
    .apex-eyebrow {{
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        font-size: 0.78rem;
        letter-spacing: 0.22em;
        text-transform: uppercase;
        color: {t['accent']};
        text-align: center;
        margin-bottom: 0.2rem;
    }}

    .apex-title {{
        font-family: 'Rajdhani', sans-serif;
        font-weight: 700;
        font-size: 2.4rem;
        letter-spacing: -0.01em;
        color: {t['text']};
        text-align: center;
        margin: 0;
    }}

    .apex-subtitle {{
        font-family: 'Inter', sans-serif;
        font-size: 0.92rem;
        color: {t['subtext']};
        text-align: center;
        margin-top: 0.35rem;
    }}

    .apex-divider {{
        width: 52px;
        height: 3px;
        background: linear-gradient(90deg, {t['accent_solid']}, transparent);
        border-radius: 2px;
        margin: 1.1rem auto 1.8rem;
    }}

    /* Inputs */
    [data-testid="stTextInput"] label {{
        color: {t['subtext']} !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 0.8rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.08em !important;
        text-transform: uppercase !important;
    }}

    [data-testid="stTextInput"] input {{
        background-color: {t['input_bg']} !important;
        color: {t['text']} !important;
        border: 1.5px solid {t['border']} !important;
        border-radius: 10px !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.95rem !important;
        padding: 0.65rem 1rem !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }}

    [data-testid="stTextInput"] input:focus {{
        border-color: {t['accent']} !important;
        box-shadow: 0 0 0 3px {t['accent']}2a !important;
        outline: none !important;
    }}

    [data-testid="stCheckbox"] label {{
        color: {t['text']} !important;
        font-size: 0.9rem !important;
    }}

    [data-testid="stRadio"] > label {{
        color: {t['subtext']} !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 0.8rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.08em !important;
        text-transform: uppercase !important;
    }}

    [data-testid="stRadio"] div[role="radiogroup"] label {{
        color: {t['text']} !important;
        font-weight: 500 !important;
    }}

    /* Botões */
    [data-testid="stButton"] > button {{
        background: {t['accent_solid']} !important;
        color: {t['btn_text']} !important;
        border: none !important;
        border-radius: 10px !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.03em !important;
        padding: 0.62rem 1.4rem !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 6px 16px {t['accent_solid']}40 !important;
        cursor: pointer !important;
    }}

    [data-testid="stButton"] > button:hover {{
        background: {t['accent_hover']} !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 8px 20px {t['accent_solid']}55 !important;
    }}

    [data-testid="stButton"] > button:active {{ transform: translateY(0) !important; }}

    [data-testid="stAlert"] {{
        border-radius: 10px !important;
        border: none !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.88rem !important;
        font-weight: 500 !important;
    }}

    /* Toggle de tema fixo */
    .theme-toggle-container {{
        position: fixed;
        bottom: 18px;
        right: 18px;
        z-index: 9999;
        pointer-events: none;
    }}
    .theme-toggle-btn {{
        background: {t['card_bg']};
        border: 1.5px solid {t['border']};
        border-radius: 50px;
        padding: 6px 14px;
        font-family: 'Rajdhani', sans-serif;
        font-size: 0.78rem;
        font-weight: 600;
        color: {t['text']};
        display: flex;
        align-items: center;
        gap: 6px;
        box-shadow: {t['shadow']};
        white-space: nowrap;
    }}
    div[data-testid="stButton"].theme-btn-wrap > button,
    .st-key-btn_tema button {{
        position: fixed !important;
        bottom: 14px !important;
        right: 14px !important;
        z-index: 10000 !important;
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        width: auto !important;
        padding: 0 !important;
        opacity: 0 !important;
        cursor: pointer !important;
        min-height: 40px !important;
        min-width: 150px !important;
    }}
    </style>
    """,
        unsafe_allow_html=True,
    )


def theme_toggle_button(t: dict, on_click) -> None:
    """Botão flutuante de alternância de tema (visual em HTML + botão real invisível por cima)."""
    st.markdown(
        f"""
    <div class="theme-toggle-container">
      <span class="theme-toggle-btn">{t['toggle_icon']} {t['toggle_label']}</span>
    </div>
    """,
        unsafe_allow_html=True,
    )
    with st.container(key="btn_tema"):
        st.button(f"{t['toggle_icon']} {t['toggle_label']}", on_click=on_click, key="theme_toggle_real")