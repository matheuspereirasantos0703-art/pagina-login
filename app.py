import streamlit as st

import main
from theme import get_theme, inject_global_css, theme_toggle_button
from vehicles import VEICULOS

st.set_page_config(page_title="APEX Garage", page_icon="🏎️", layout="centered")

# ── Estado da aplicação ─────────────────────────────────────────
if "tema_escuro" not in st.session_state:
    st.session_state.tema_escuro = False
if "logado" not in st.session_state:
    st.session_state.logado = False
if "usuario" not in st.session_state:
    st.session_state.usuario = None
if "veiculo_selecionado" not in st.session_state:
    st.session_state.veiculo_selecionado = None


def alternar_tema():
    st.session_state.tema_escuro = not st.session_state.tema_escuro


def fazer_logout():
    st.session_state.logado = False
    st.session_state.usuario = None
    st.session_state.veiculo_selecionado = None


THEME = get_theme(st.session_state.tema_escuro)
inject_global_css(THEME)
theme_toggle_button(THEME, on_click=alternar_tema)


# ── Tela 1: Login / Cadastro ─────────────────────────────────────
def tela_autenticacao():
    st.markdown('<p class="apex-eyebrow">Acesso restrito</p>', unsafe_allow_html=True)
    st.markdown('<h1 class="apex-title">🏎️ APEX Garage</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p class="apex-subtitle">Catálogo de alta performance — entre para escolher seu veículo</p>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="apex-divider"></div>', unsafe_allow_html=True)

    opcao = st.radio("Escolha uma opção:", ["Login", "Cadastro"], horizontal=True)
    st.markdown("<br>", unsafe_allow_html=True)

    if opcao == "Login":
        user = st.text_input("Usuário", key="login_user")
        senha = st.text_input("Senha", type="password", key="login_senha")

        if st.button("Entrar", key="btn_entrar"):
            ok, msg = main.login(user, senha)
            if ok:
                st.session_state.logado = True
                st.session_state.usuario = user
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)

    else:
        user = st.text_input("Novo usuário", key="cad_user")
        auto = st.checkbox("Gerar senha automática", key="cad_auto")
        senha = None

        if not auto:
            senha = st.text_input("Senha", type="password", key="cad_senha")

        if st.button("Cadastrar", key="btn_cadastrar"):
            ok, resultado = main.cadastrar(user, senha, auto)

            if ok:
                st.success("Conta criada com sucesso! Faça login para continuar.")
                if auto:
                    st.info(f"Sua senha automática é: {resultado}")
            else:
                st.error(resultado)


# ── Tela 2: Garagem (pós-login) ──────────────────────────────────
def cartao_css(t):
    st.markdown(
        f"""
    <style>
    div[data-testid="column"] {{
        padding: 0.5rem !important;
    }}

    .car-card {{
        background: {t['card_bg']};
        border: 1.5px solid {t['border']};
        border-radius: 16px;
        overflow: hidden;
        transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
        box-shadow: {t['shadow']};
        margin-bottom: 0.6rem;
    }}

    .car-card:hover {{
        transform: translateY(-6px);
        box-shadow: {t['glow']};
        border-color: {t['accent']};
    }}

    .car-card-imgwrap {{
        width: 100%;
        height: 170px;
        overflow: hidden;
        background: {t['input_bg']};
    }}

    .car-card-imgwrap img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
        transition: transform 0.4s ease;
    }}

    .car-card:hover .car-card-imgwrap img {{
        transform: scale(1.08);
    }}

    .car-card-body {{
        padding: 0.9rem 1.05rem 1.05rem;
    }}

    .car-card-brand {{
        font-family: 'Rajdhani', sans-serif;
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: {t['accent']};
        margin-bottom: 0.1rem;
    }}

    .car-card-name {{
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.18rem;
        font-weight: 700;
        color: {t['text']};
        margin-bottom: 0.45rem;
        line-height: 1.15;
    }}

    .car-card-specs {{
        display: flex;
        gap: 0.5rem;
        margin-bottom: 0.5rem;
        flex-wrap: wrap;
    }}

    .car-spec-badge {{
        font-family: 'Rajdhani', sans-serif;
        font-size: 0.72rem;
        font-weight: 600;
        color: {t['text']};
        background: {t['input_bg']};
        border: 1px solid {t['border']};
        border-radius: 6px;
        padding: 0.18rem 0.5rem;
        white-space: nowrap;
    }}

    .car-card-tagline {{
        font-size: 0.8rem;
        color: {t['subtext']};
        margin: 0;
    }}
    </style>
    """,
        unsafe_allow_html=True,
    )


def tela_garagem(t):
    col_a, col_b = st.columns([3, 1])
    with col_a:
        st.markdown('<p class="apex-eyebrow">Garagem pessoal</p>', unsafe_allow_html=True)
        st.markdown(
            f'<h1 class="apex-title" style="text-align:left;font-size:1.9rem;">'
            f"Bem-vindo, {st.session_state.usuario} 🏁</h1>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="apex-subtitle" style="text-align:left;">Escolha o veículo que deseja explorar hoje</p>',
            unsafe_allow_html=True,
        )
    with col_b:
        st.button("Sair", key="btn_logout", on_click=fazer_logout)

    st.markdown('<div class="apex-divider" style="margin-left:0;"></div>', unsafe_allow_html=True)

    cartao_css(t)

    cols = st.columns(2)
    for i, carro in enumerate(VEICULOS):
        with cols[i % 2]:
            st.markdown(
                f"""
                <div class="car-card">
                    <div class="car-card-imgwrap">
                        <img src="{carro['imagem']}" alt="{carro['nome']}" />
                    </div>
                    <div class="car-card-body">
                        <div class="car-card-brand">{carro['marca']}</div>
                        <div class="car-card-name">{carro['nome']}</div>
                        <div class="car-card-specs">
                            <span class="car-spec-badge">⚙️ {carro['potencia']}</span>
                            <span class="car-spec-badge">⏱ {carro['zero_a_cem']}</span>
                            <span class="car-spec-badge">🏎 {carro['vmax']}</span>
                        </div>
                        <p class="car-card-tagline">{carro['destaque']}</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Selecionar este veículo", key=f"select_{i}"):
                st.session_state.veiculo_selecionado = carro["nome"]

    if st.session_state.veiculo_selecionado:
        escolhido = next(
            (c for c in VEICULOS if c["nome"] == st.session_state.veiculo_selecionado), None
        )
        if escolhido:
            st.success(
                f"Você selecionou o **{escolhido['nome']}** — {escolhido['potencia']}, "
                f"0–100 km/h em {escolhido['zero_a_cem']}. Boa pilotagem! 🏎️"
            )


# ── Roteamento ────────────────────────────────────────────────────
if st.session_state.logado:
    tela_garagem(THEME)
else:
    tela_autenticacao()
