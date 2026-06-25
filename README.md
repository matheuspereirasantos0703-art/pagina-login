# APEX Garage

Sistema de login em Streamlit com tema roxo (#6441A5), suporte a modo
claro/escuro e, após o login, uma garagem com cards de veículos de alta
performance (Porsche 911 GT3 RS, Dodge Challenger SRT Hellcat, Jeep Grand
Cherokee Trackhawk e Lamborghini Aventador SVJ).

## Arquivos
- `app.py` — tela de login/cadastro e tela da garagem (rotas controladas por `st.session_state`)
- `theme.py` — paleta de cores, tipografia e CSS compartilhado entre as telas
- `vehicles.py` — dados e imagens dos veículos exibidos nos cards
- `main.py` — lógica de autenticação e persistência dos usuários (`data/usuarios.json`)

## Como executar
```bash
pip install streamlit
streamlit run app.py
```

As imagens dos veículos são carregadas via Wikimedia Commons, então é
necessário acesso à internet ao abrir o app.

## Fluxo
1. Cadastre um usuário (ou use um já existente) na tela inicial.
2. Faça login — você será redirecionado automaticamente para a Garagem.
3. Clique em "Selecionar este veículo" em qualquer card para ver a confirmação com as especificações.
4. Use o botão "Sair" para voltar à tela de login, e o alternador no canto superior direito para trocar entre os modos claro/escuro.
