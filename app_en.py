import streamlit as st
import pandas as pd
import base64

# Função para gerar logos e ícones em Base64 para exibição no Streamlit
def render_header_with_icon(image_path, title_text, icon_width=35):
    """Converte a imagem para Base64 e renderiza o título com o ícone alinhado."""
    with open(image_path, "rb") as image_file:
        img_base64 = base64.b64encode(image_file.read()).decode()
    
    st.markdown(
        f"""
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 10px;">
            <img src="data:image/png;base64,{img_base64}" width="{icon_width}" style="vertical-align: middle;">
            <h3 style="margin: 0;">{title_text}</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

# Função para gerar imagens e banners em Base64 para exibição no Streamlit
def render_full_image(image_path: str, border_radius: int = 12):
    """Converte uma imagem para Base64 e renderiza em largura total sem ícone de ampliar."""
    with open(image_path, "rb") as image_file:
        img_base64 = base64.b64encode(image_file.read()).decode("utf-8")

    st.markdown(
        f"""
        <img
            src="data:image/jpeg;base64,{img_base64}"
            style="
                width: 100%;
                border-radius: {border_radius}px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
                display: block;
            "
        />
        """,
        unsafe_allow_html=True,
    )


def set_sidebar_background(image_path: str):
    """Aplica uma imagem de fundo em Base64 na sidebar com camada escura para legibilidade."""
    with open(image_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode("utf-8")

    st.markdown(
        f"""
        <style>
        [data-testid="stSidebar"] > div:first-child {{
            background-image:
                linear-gradient(
                    180deg,
                    rgba(11, 21, 36, 0.82) 0%,
                    rgba(11, 21, 36, 0.88) 55%,
                    rgba(9, 17, 30, 0.94) 100%
                ),
                url("data:image/jpeg;base64,{img_b64}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            border-right: 1px solid rgba(56, 163, 255, 0.28);
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

#Background for Projects page
st.set_page_config(layout="wide")

def get_base64_image(image_path: str) -> str:
  with open(image_path, "rb") as img_file:
    return base64.b64encode(img_file.read()).decode()


bg_base64 = get_base64_image("images/projects_template.jpeg")

st.markdown(
    f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-color: #0C1824;
        background-image: url("data:image/jpeg;base64,{bg_base64}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    /* Mantém o fundo próprio da sidebar sem ser coberto pela imagem principal */
    [data-testid="stSidebar"] {{
        background-color: #132638;
        background-image: none;
    }}

    /* Opcional: torna o topo transparente para não criar uma faixa sólida indesejada */
    [data-testid="stHeader"] {{
        background: transparent;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

@st.dialog("Professional Certifications")
def show_certificates():
    st.write("View certificates of completed courses and training programs:")
    
    # Exemplo de exibição dos certificados (substitua pelos nomes reais dos seus ficheiros de imagem)
    st.image("images/sql_data_science.png", caption="SQL for Data Science – Coursera")
    st.image("images/sql_problem_solving.png", caption="SQL Problem Solving – Coursera")
    st.image("images/sql_capstone_project.png", caption="SQL for Data Science Capstone Project – Coursera")
    
    if st.button("Close"):
        st.rerun()


# Configuração da página
st.set_page_config(
    page_title="João Silva | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilização CSS personalizada (Fonte Bebas Neue + Estilo FC88 + Ícones e Destaques)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600;800&display=swap');

    /* Ocultar cabeçalho nativo do Streamlit */
    header[data-testid="stHeader"] {
        background-color: transparent !important;
        z-index: 1;
    }
    
    .stAppDeployButton, #MainMenu, footer {
        visibility: hidden;
        display: none !important;
    }

    /* 1. ESTILIZAÇÃO COMPLETA DA SIDEBAR */
    section[data-testid="stSidebar"] {
        background-color: #1e293b !important;
        border-right: 2px solid #334155 !important;
    }

    /* Margem uniforme para alinhar MENU e botões pelo mesmo eixo esquerdo */
    section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
        padding-left: 1.25rem !important;
        padding-right: 1.25rem !important;
    }

    /* Cabeçalho MENU + ícone */
    .menu-header-row {
        display: flex;
        align-items: center;
        gap: 12px;
        margin: 0 0 18px 0;
        padding: 0;
    }

    .menu-title {
        font-family: 'Bebas Neue', sans-serif !important;
        font-size: 2.8rem !important;
        color: #ffffff !important;
        letter-spacing: 2px !important;
        line-height: 1 !important;
        margin: 0 !important;
        padding: 0 !important;
        text-transform: uppercase !important;
    }

    /* Garante que o contentor do botão ocupa toda a largura disponível */
    section[data-testid="stSidebar"] .stElementContainer:has(.stButton),
    section[data-testid="stSidebar"] .stButton {
        width: 100% !important;
        max-width: 100% !important;
    }

    /* Botões do Menu na Sidebar */
    section[data-testid="stSidebar"] .stButton > button {
        width: 100% !important;
        min-width: 100% !important;
        display: flex !important;
        justify-content: flex-start !important;
        align-items: center !important;
        background-color: transparent !important;
        color: #f8fafc !important;
        font-family: 'Bebas Neue', cursive, sans-serif !important;
        font-size: 2.2rem !important;
        letter-spacing: 2.5px !important;
        text-transform: uppercase !important;
        border: none !important;
        border-bottom: 2px dashed #38bdf8 !important;
        border-radius: 0 !important;
        padding: 10px 0 !important;
        margin: 0 0 12px 0 !important;
        transition: all 0.25s ease !important;
    }

    /* Alinha o texto interno do botão à esquerda sem recuo extra */
    section[data-testid="stSidebar"] .stButton > button > div,
    section[data-testid="stSidebar"] .stButton > button [data-testid="stMarkdownContainer"],
    section[data-testid="stSidebar"] .stButton > button p {
        width: 100% !important;
        text-align: left !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    /* Efeito Hover na Sidebar */
    section[data-testid="stSidebar"] .stButton > button:hover {
        color: #38bdf8 !important;
        padding-left: 10px !important;
        border-bottom: 2px solid #38bdf8 !important;
        background-color: rgba(15, 23, 42, 0.65) !important;
    }

    /* Botão de abrir/fechar sidebar (cobre seletores atuais do Streamlit) */
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stExpandSidebarButton"] button,
    section[data-testid="stSidebar"] [data-testid="baseButton-headerNoPadding"],
    section[data-testid="stSidebar"] [data-testid="baseButton-header"],
    .stApp header button {
        background-color: #ffffff !important;
        border: 1px solid #38bdf8 !important;
        border-radius: 8px !important;
        padding: 4px !important;
        opacity: 1 !important;
    }

    [data-testid="stSidebarCollapseButton"] svg,
    [data-testid="stExpandSidebarButton"] svg,
    section[data-testid="stSidebar"] [data-testid="baseButton-headerNoPadding"] svg,
    .stApp header button svg {
        color: #ffffff !important;
        fill: #ffffff !important;
        stroke: #ffffff !important;
}
    /* Background geral escuro */
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
        font-family: 'Inter', sans-serif;
    }
    
    /* Títulos principais */
    h1, h2, h3 {
        color: #ffffff !important;
        font-family: 'Bebas Neue', sans-serif !important;
        letter-spacing: 1px !important;
    }
    
    /* Badge de status */
    .badge {
        background-color: #0284c7;
        color: white;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: bold;
    }

    /* Subtítulo Destaque */
    .subtitle-text {
        font-size: 1.25rem;
        color: #ffffff;
        font-weight: 500;
        margin-top: -10px;
        margin-bottom: 10px;
    }

    /* Frase de Impacto */
    .impact-text {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 1.8rem;
        color: #29B6FF;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-top: 10px;
        margin-bottom: 20px;
    }
    
    /* Cartões de métricas e listas */
    .metric-card {
        background-color: #1e293b;
        padding: 18px;
        border-radius: 10px;
        border-left: 4px solid #38bdf8;
        margin-bottom: 15px;
        color: #f8fafc;
    }

    /* Expander Estilizado */
    div[data-testid="stExpander"] {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }

    div[data-testid="stExpander"] details summary {
        background-color: #1e293b !important;
        color: #ffffff !important;
        padding: 12px !important;
        border-radius: 8px !important;
    }

    div[data-testid="stExpander"] details summary p {
        color: #38bdf8 !important;
        font-weight: bold !important;
        font-size: 1.05em !important;
    }

    div[data-testid="stExpander"] details {
        background-color: #0f172a !important;
        border-radius: 8px !important;
        padding: 15px;
    }
    /* Estilização e correção do hover nos botões de link (LinkedIn e GitHub) */
    .stApp div[data-testid="stLinkButton"] a {
        background-color: #1e293b !important;
        color: #38bdf8 !important;
        border: 1px solid #38bdf8 !important;
        transition: all 0.3s ease !important;
    }

    .stApp div[data-testid="stLinkButton"] a:hover {
        background-color: #38bdf8 !important;
        color: #0f172a !important;
        border-color: #38bdf8 !important;
    }

    .stApp div[data-testid="stLinkButton"] a:hover * {
        color: #0f172a !important;
    }

    /* Cor branca para os labels dos componentes (Selectbox, Inputs de Texto e Textareas) */
    .stSelectbox label, .stTextInput label, .stTextArea label {
        color: #f8fafc !important;
        font-weight: 600 !important;
    }

    /* Estilização e cor do texto do botão de Enviar do formulário */
    .stFormSubmitButton button {
        background-color: #38bdf8 !important;
        color: #0f172a !important;
        font-weight: bold !important;
        border: none !important;
    }

    .stFormSubmitButton button:hover {
        background-color: #0284c7 !important;
        color: #ffffff !important;
    }

    /* Estilização corrigida para botões normais e de link no corpo da página */
    .stMainBlockContainer .stButton button,
    .stApp div[data-testid="stLinkButton"] a {
        background-color: #1e293b !important;
        color: #38bdf8 !important;
        border: 1px solid #38bdf8 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        width: 100% !important;
        padding: 0.5rem 1rem !important;
    }

    /* Efeito Hover (ao passar o rato) */
    .stMainBlockContainer .stButton button:hover,
    .stApp div[data-testid="stLinkButton"] a:hover {
        background-color: #38bdf8 !important;
        color: #0f172a !important;
        border-color: #38bdf8 !important;
    }

</style>
""", unsafe_allow_html=True)

# --- NAVEGAÇÃO LATERAL (ESTILO FC88) ---
set_sidebar_background("images/sidebar.jpeg")
with open("images/menu_1.png", "rb") as f:
    menu_img = base64.b64encode(f.read()).decode()

st.sidebar.markdown(
    f"""
    <div class="menu-header-row">
        <img src="data:image/png;base64,{menu_img}" width="42" style="display:block; flex-shrink:0;">
        <span class="menu-title">MENU</span>
    </div>
    """,
    unsafe_allow_html=True,
)

if 'menu_opcao' not in st.session_state:
    st.session_state.menu_opcao = "Início & Bio"

if st.sidebar.button("01. ABOUT ME", key="btn_bio"):
    st.session_state.menu_opcao = "Início & Bio"

if st.sidebar.button("02. SKILLS", key="btn_comp"):
    st.session_state.menu_opcao = "Competências"

if st.sidebar.button("03. PROJECTS", key="btn_proj"):
    st.session_state.menu_opcao = "Projetos"

if st.sidebar.button("04. CONTACT", key="btn_cont"):
    st.session_state.menu_opcao = "Contacto"

menu = st.session_state.menu_opcao

# --- 1. INÍCIO & BIO ---
if menu == "Início & Bio":

    st.markdown(
        """
        <style>
        /* Aproxima os botões do bloco superior */
        [data-testid="stHorizontalBlock"] {
            margin-top: -8px;
        }

        /* Estilo unificado para botão e link_button */
        [data-testid="stButton"] > button,
        [data-testid="stLinkButton"] > a {
            background: rgba(15, 32, 52, 0.85);
            color: #E6F1FF;
            border: 1px solid rgba(56, 163, 255, 0.45);
            border-radius: 10px;
            padding: 0.65rem 1.2rem;
            font-weight: 600;
            transition: all 0.2s ease;
        }

        [data-testid="stButton"] > button:hover,
        [data-testid="stLinkButton"] > a:hover {
            background: rgba(24, 54, 88, 0.95);
            border-color: #38A3FF;
            color: #FFFFFF;
            transform: translateY(-1px);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    render_full_image("images/banner.jpeg")
    st.divider()
    render_full_image("images/about_me.jpeg")
    st.divider()

    c1, c2 = st.columns([1, 1], gap="medium")
    with c1:
        # Ao clicar, abre o pop-up com os certificados em vez de ir para o LinkedIn
        if st.button("🎓 View Certifications", use_container_width=True):
            show_certificates()
    with c2:
        st.link_button("💻 GitHub", "https://github.com/litomanen", use_container_width=True)

# --- 2. COMPETÊNCIAS ---
elif menu == "Competências":
    render_full_image("images/skills.jpeg")

# --- 3. PROJETOS ---
elif menu == "Projetos":
    st.title("Data Analytics Projects")
    st.write("Filter projects by primary technology:")
    
    categoria = st.selectbox(
        "Filter by Technology:",
        ["All", "SQL", "Machine Learning", "Power BI", "Pandas & Python", "Excel"]
    )
    
    st.divider()

    # 1. PROJETO SQL & ANÁLISE DE E-COMMERCE
    if categoria in ["All", "SQL"]:
        render_header_with_icon("images/logo_sql.png", "E-Commerce Sales & Satisfaction Analysis (Olist, 99k Orders)")
        st.caption("**Stack:** SQL (SQLite) | Joins | Views | Data Cleaning | Python (Plotly) | Public dataset: Olist Brazilian E-Commerce")
        
        st.write("""
        End-to-end SQL analysis of a Brazilian marketplace: schema validation, data cleaning,
        and the link between revenue, payment behaviour and customer satisfaction.
        """)

        st.markdown("""
                        <style>
                        [data-testid="stMetricValue"],
                        [data-testid="stMetricValue"] * { color: #ffffff !important; }
                        [data-testid="stMetricLabel"],
                        [data-testid="stMetricLabel"] * { color: #cbd5e1 !important; }
                        </style>
                    """, unsafe_allow_html=True)
        
        k1, k2, k3, k4, k5 = st.columns(5)
        k1.metric("Orders analysed", "99,441")
        k2.metric("Revenue paid by credit card", "78.3%")
        k3.metric("Avg. instalments", "3.5")
        k4.metric("Avg. delivery time", "12.6 days")
        k5.metric("Late deliveries", "8.0 %")

        st.image("images/olist_top_categories.png",
                caption="Top categories by revenue: orders, average review score and % negative reviews (SQL output)",
                use_container_width=True
                )
        
        with st.expander("🔍 Project Details: Method, Findings & Recommendations", expanded=False):
            st.markdown("#### 1. Method")
            st.write("""
                    * Loaded 9 CSV tables into SQLite and validated primary/foreign keys (100% integrity on 6 of 7 relationships).
                    * Built cleaned SQL views: 610 products without category fixed, review duplicates removed, timestamps standardised.
                    * Queried revenue, ticket size, payment mix and category quality with multi-table joins.
                    """)

            st.markdown("#### 2. Key Findings")
            st.write("""
                        * **Scale:** 99,441 orders (96,478 delivered, 97%), about R$ 16.0M in payments.
                        * **Payments:** credit cards generate **78.3%** of revenue with **3.5 instalments** on average. Bank slip is **17.9%**.
                        * **Revenue vs. satisfaction:** `bed_bath_table` has R$ 1.03M in revenue but **18.9%** negative reviews, against **13.7%** for the top-revenue category (`health_beauty`).
                        * **Growth:** monthly orders grew from 750 (Jan 2017) to about 7,300 (Nov 2017, Black Friday peak).
                        * **Delivery vs. satisfaction:** orders delivered more than 7 days late average a review score of **1.73** (**78%** negative), versus **4.29** (**9%**) for on-time orders. The 8% of orders delivered late generate about 34% of all negative reviews.
                    """)

            st.markdown("#### 3. Strategic Recommendations")
            st.write("""
                    * **Target the severe-delay tail:** orders delivered more than 7 days late are 3.4% of deliveries but drive about 21% of negative reviews. Monitoring carriers and sellers on this tail is the highest-impact lever.
                    * **Review delivery estimates:** satisfaction drops sharply once the promised date is missed (4.29 → 3.18 stars), so more realistic estimated dates may reduce negative reviews.
                    * **Investigate high-revenue, low-satisfaction categories:** `bed_bath_table`, `furniture_decor` and `computers_accessories` exceed 18% negative reviews. Next step: check whether late deliveries explain it.
                    """)

            st.markdown("---")
            st.link_button("💻 View GitHub Repository", "https://github.com/litomanen/E-Commerce_Analytics_Olist")

    st.divider()
    # 2. PROJETO MACHINE LEARNING
    if categoria in ["All", "Machine Learning"]:
        render_header_with_icon("images/ML_logo.png", "Employee Attrition Prediction (Logistic Regression)")
        st.caption("**Stack:** Python | Scikit-Learn | Pandas | StandardScaler | Logistic Regression | Decision Tree | Random Forest | Joblib | Public (fictional) dataset: IBM HR Analytics")

        st.write("""
        Predicts which employees are at risk of leaving so HR can act early. Three models were compared and
        selected on recall, because missing a leaver costs more than an extra 1-on-1 meeting.
        """)

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Employees analysed", "1,470")
        k2.metric("Attrition rate", "16.1%")
        k3.metric("Recall (5-fold CV)", "71% ± 4", help="62% on the 294-employee hold-out")
        k4.metric("ROC-AUC (5-fold CV)", "0.82")

        st.image("images/churn_confusion_matrix.png",
                caption="Logistic Regression on 294 test employees: 29 leavers caught, 18 missed, 55 false alarms",
                width=480)

        with st.expander("🔍 Project Details: Method, Results & Limitations", expanded=False):
            st.markdown("#### 1. Business Problem")
            st.write("Turnover brings recruitment, training and know-how costs. The goal was to flag employees at risk before they resign.")

            st.markdown("#### 2. Data & Preparation")
            st.write("""
            - **Data:** 1,470 employees (1,233 stayed, 237 left: **83.88% / 16.12%**).
            - **Cleaning:** dropped 4 constant or ID columns; one-hot encoding for categoricals.
            - **No leakage:** `StandardScaler` fitted on the training set only; stratified 80/20 split.
            - **Imbalance:** `class_weight='balanced'`; evaluation on recall, F1 and ROC-AUC rather than accuracy.
            """)

            st.markdown("#### 3. Model Comparison (hold-out and 5-fold CV)")
            df_resultados = pd.DataFrame({
                "Model": ["Logistic Regression", "Decision Tree (depth 5)", "Random Forest (depth 6)"],
                "Precision(hold-out)": ["0.35", "0.36", "0.50"],
                "Recall(hold-out)": ["61.7%", "53.2%", "34.0%"],
                "ROC-AUC (5-fold CV)": ["0.824 ± 0.024", "0.697 ± 0.028", "0.794 ± 0.024"],
                "Recall (5-fold CV)": ["0.71 ± 0.04", "0.57 ± 0.05", "0.43 ± 0.03"],
                "Recall train → test": ["79.5% → 61.7%", "72.6% → 53.2%", "81.6% → 34.0%"]
            })
            st.dataframe(df_resultados, use_container_width=True, hide_index=True)

            st.markdown("""
                <div style="background:#12263f; border-left:4px solid #38bdf8; padding:1rem 1.2rem;
                border-radius:8px; color:#e2e8f0; line-height:1.6;">
                <b>Selected model: Logistic Regression.</b> Highest recall in 5-fold cross-validation (71% vs 57% and 43%) and the best ROC-AUC (0.82).
                Random Forest reaches 84% accuracy on the hold-out, the same as predicting that nobody leaves, but catches only 34% of leavers at the default threshold.
                On the hold-out, alerts are 2.2x more likely to be real leavers than a random pick (35% precision vs 16% base rate), but about 2 in 3 alerts are false alarms.
                </div>
            """, unsafe_allow_html=True)

            st.markdown("" "")
            st.image("images/churn_model_comparison.png",
                        caption="5-fold stratified cross-validation: recall and ROC-AUC (mean ± std)",
                        use_container_width=True)

            st.markdown("#### 4. What Is Associated With Attrition")
            st.write("""
            * **Overtime:** **30.5%** attrition with overtime vs **10.4%** without.
            * **Early career:** the decision tree's first split is **2.5 years** of total experience.
            * **Experienced staff:** overtime and monthly income are the decisive splits in the decision tree.
            * **Model coefficients:** overtime, frequent business travel and years since last promotion increase risk; total experience, years with the same manager and job/environment satisfaction reduce it. These are associations, not causes.
            """)

            st.image("images/churn_drivers.png", use_container_width=True)

            st.markdown("#### 5. Limitations")
            st.write("""
            * Hold-out test of 294 employees (47 leavers): the 62% recall is roughly 47–74% at 95% confidence. 5-fold cross-validated recall is **71% ± 4**, the more reliable figure.
            * Fictional public dataset; the model is exported (`joblib`) but not deployed.
            """)

            st.markdown("---")
            st.link_button("💻 View Complete GitHub Repository", "https://github.com/litomanen/hr_attrition_prediction/tree/main/ML")


        st.divider()

    # 3. PROJETO POWER BI
    if categoria in ["All", "Power BI"]:
        render_header_with_icon("images/PowerBI_logo.png", "Power BI Showcase: Building Portfolio Dashboard")
        st.caption("**Stack:** Power BI | DAX | Azure Maps | Drillthrough | Bookmarks | Synthetic dataset (500 buildings)")

        st.write("""
        Three-page interactive report built to showcase Power BI end to end: a map with drillthrough to a building
        detail page, and a bookmark-driven analysis page covering risk, energy efficiency and CO₂.
        """)

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Buildings", "500")
        k2.metric("Incidents (5 years)", "252")
        k3.metric("Rated D–E", "45.8%")
        k4.metric("Pre-2000 needing renovation", "65.55%")

        tabs = st.tabs(["Map & navigation", "Risk", "Energy", "Environment", "Building detail"])
        imgs = ["pbi_home.jpeg", "pbi_risk.png", "pbi_energy.jpeg", "pbi_environment.png", "pbi_building_detail.jpeg"]
        for tab, img in zip(tabs, imgs):
            with tab:
                st.image(f"images/{img}", use_container_width=True)

        with st.expander("🔍 What this project demonstrates", expanded=False):
            st.write("""
            * **Navigation:** 3 pages, drillthrough from the map to a building page, and a bookmark navigator for the 3 analysis views.
            * **Visuals:** Azure Maps, scatter, 100% stacked column, gauge, KPI cards, tables and decade slicers.
            * **DAX:** 7 documented measures using variables, `CALCULATE`, `DISTINCTCOUNT`, `DIVIDE` and context control with `ALL`.
            * **Design:** custom background, buttons and consistent typography.
            """)
            st.code("""% Pre-2000 Needing Renovation =
                    VAR Pre2000 =
                    CALCULATE(DISTINCTCOUNT(building_data[building_id]), building_data[year_built] < 2000)
                    VAR Pre2000Renovation =
                    CALCULATE(DISTINCTCOUNT(building_data[building_id]),
                    building_data[year_built] < 2000, building_data[renovation_needed] = "Yes")
                    RETURN DIVIDE(Pre2000Renovation, Pre2000, 0)

                    % Buildings by Rating =
                    DIVIDE(
                    DISTINCTCOUNT(building_data[building_id]),
                    CALCULATE(DISTINCTCOUNT(building_data[building_id]), ALL(building_data[energy_rating]))
                )""", language="sql")

            st.markdown("""
        <div style="background:#12263f; border-left:4px solid #38bdf8; padding:1rem 1.2rem; border-radius:8px;
                    color:#e2e8f0; line-height:1.6; margin:1.5rem 0 2rem 0;">
        <b>Data note:</b> the 500-building dataset is synthetic and was provided as a practice exercise in a Power BI course. The report design, DAX measures and navigation were built by me; figures are illustrative and not real portfolio results.
        </div>
        """, unsafe_allow_html=True)

        _, col_lnk1, col_lnk2, _ = st.columns([1, 2, 2, 1])
        with col_lnk1:
            st.link_button("💻 View GitHub Repository",
                           "https://github.com/litomanen/PowerBI_Building_Management",
                           use_container_width=True)
        with col_lnk2:
            st.link_button("📖 DAX Documentation",
                           "https://github.com/litomanen/PowerBI_Building_Management/blob/main/dax/dax_measures_reference.md",
                           use_container_width=True)
        st.write("")
        st.divider()

    # 4. PROJETO DE GESTÃO DE ABSENTISMO INDUSTRIAL (MOD)
    if categoria in ["All", "Pandas & Python"]:
        render_header_with_icon("images/python_logo.png", "Industrial Absenteeism Analytics (Direct Labor, 51 Employees)")
        st.caption("**Stack:** Python | Pandas | Streamlit | Plotly | Pareto Analysis | Real data, anonymized")

        st.write("""
        Interactive Streamlit dashboard built on three years of real attendance records from a food-production site:
        cleaning messy time data, quantifying absenteeism by cause, and finding where the hours are lost.
        """)

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Absenteeism rate", "8.45%", help="16,739 absence hours out of 197,992 planned (Jan 2024 – Sep 2026)")
        k2.metric("Medical leave share", "80.5%", help="of all absence hours")
        k3.metric("Friday vs Mon–Thu", "10.4% vs 8.0%")
        k4.metric("80% of hours come from", "16 of 51 staff")

        st.image("images/absenteeism_trend.png", use_container_width=True)
        c1, c2 = st.columns(2)
        c1.image("images/absenteeism_by_category.png", use_container_width=True)
        c2.image("images/absenteeism_weekday.png", use_container_width=True)
        st.image("images/absenteeism_pareto.png", use_container_width=True)

        st.markdown("#### Key Findings")
        st.write("""
        * **Medical leave dominates:** 80.5% of absence hours. Unjustified and other justified absences together are only about 0.9% of planned hours, so the lever is long-term sick leave, not discretionary absence.
        * **Friday effect:** absenteeism is 10.4% on Fridays vs 8.0% Monday–Thursday.
        * **Concentration:** 16 of 51 employees (31%) account for 80% of absence hours, less concentrated than the classic 80/20 rule. Three long-term leaves make up 44.5% of medical-leave hours.
        * **Department gap:** Production 9.2% vs Cleaning 1.2%.
        * **Trend:** 7.43% (2024) → 8.39% (2025) → 9.35% (2026, Jan–Sep) in the available records.
        """)

        st.markdown("""
        <div style="background:#12263f; border-left:4px solid #38bdf8; padding:1rem 1.2rem; border-radius:8px; color:#e2e8f0; line-height:1.6;">
        <b>Data note:</b> real attendance records, cleaned and anonymized (random employee IDs). Employees who left the company are missing from the source records, so earlier years are incomplete and the upward trend may be overstated.
        </div>
        """, unsafe_allow_html=True)

        with st.expander("🔍 How it was built: ETL & dashboard", expanded=False):
            st.write("""
            * **Time cleaning:** converted malformed time values (e.g. `1900-01-01 08:00`) into decimal hours (`float64`).
            * **Standardisation:** string normalisation, accent removal and a consistent set of absence categories; Production Back Office records excluded to focus on direct labor.
            * **Dashboard:** year/month filters, absence-by-type chart, employee ranking and Pareto curve, plus year-over-year change in percentage points.
            * **Stack:** `Python`, `Pandas`, `Streamlit`, `Plotly`.
            """)

        st.link_button("Open the interactive dashboard",
            "https://absencemanagementmanufacturing-kyxhy7nqphmag9v6gon2n6.streamlit.app/",
            use_container_width=True)
        st.divider()

    # 5. PROJETO EXCEL
    if categoria in ["All", "Excel"]:
        render_header_with_icon("images/excel_logo.png", "Film Waste Audit & Costing Model: Automatic Bagging Lines (VFFS)")
        st.caption("**Stack:** Advanced Excel | Pivot Tables & Charts | Slicers | GETPIVOTDATA | Structured Tables | Synthetic dataset")

        st.write("""
        Excel audit and costing model for plastic film rejected on automatic bagging lines: it turns production records
        into the cost of waste by product, month and cause, in an interactive four-page dashboard.
        """)

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Film waste cost", "€16,972")
        k2.metric("Film wasted", "123,845 m")
        k3.metric("Non-conforming packs", "7.4%", help="397,453 of 5.37M packs")
        k4.metric("Waste cost per bag", "€0.0034")

        tabs = st.tabs(["General analysis", "Non-conformance costs", "Non-conformance breakdown","Totals"])
        imgs = [("vffs_general.jpeg", "General analysis page"),
                ("vffs_costs.jpeg", "Cost of non-conforming bags by product and monthly trend"),
                ("vffs_non_conformances.jpeg", "Non-conformance breakdown and packaging waste vs. days since last maintenance"),
                ("vffs_totals.png", "Conforming vs non-conforming packs by product")]
        for tab, (img, cap) in zip(tabs, imgs):
            with tab:
                st.image(f"images/{img}", caption=cap + " (dashboard in Portuguese)", use_container_width=True)

        with st.expander("🔍 Model output & what it demonstrates", expanded=False):
            st.write("""
            **Model output (synthetic data, Oct 2023 – Sep 2026, 13 products)**
            * Rejected film: **€16,972** (123,845 m), with film cost per metre as the costing basis.
            * **Weight deviations are 86.5%** of non-conforming packs; damaged packs 10% and printing 3.5%.
            * Waste cost is evenly spread: no single product exceeds 11% of the total.
            * Simulated maintenance scenario: the non-conformance rate rises from 5.8% (≤15 days since maintenance) to 9.4% (45–60 days). It illustrates the test the model would run with real plant data.

            **Excel skills shown**
            * Structured tables, lookups and calculated columns (`custo = metres × film cost per metre`).
            * 8 PivotTables, 17 charts, 3 slicers linked across pages, and KPIs fed by `GETPIVOTDATA`.
            * Four dashboard sheets with navigation buttons.
            """)

        st.markdown("""
        <div style="background:#12263f; border-left:4px solid #38bdf8; padding:1rem 1.2rem; border-radius:8px;
                    color:#e2e8f0; line-height:1.6; margin:1.5rem 0 2rem 0;">
        <b>Data note:</b> the production dataset (1,792 records) is synthetic, generated from my 15 years of experience in food production. Figures illustrate the costing model and are not measurements from a specific plant.
        </div>
        """, unsafe_allow_html=True)

        _, col_lnk, _ = st.columns([1, 2, 1])
        with col_lnk:
            st.link_button("💻 View GitHub Repository", "https://github.com/litomanen/excel_vffs_waste_dashboard", use_container_width=True)
        st.write("")
        st.divider()

# --- 4. CONTACTO ---
elif menu == "Contacto":
    st.title("✉️ Contact")
    st.write("Do you have a collaboration opportunity or project? Get in touch with me directly:")
    
    st.write("")
    
    # Styled direct contact card
    col_c1, col_c2 = st.columns([1, 1])
    
    with col_c1:
        st.markdown('<div class="metric-card"><b>📧 Professional E-mail</b><br>john_lito@hotmail.com</div>', unsafe_allow_html=True)
        st.link_button("Send Direct E-mail", "mailto:john_lito@hotmail.com?subject=Contact%20via%20Portfolio%20-%20Data%20Analyst&body=Hello%20João,%0D%0A%0D%0AI%20saw%20your%20portfolio%20and%20would%20like%20to%20get%20in%20touch%20regarding...")
    
    with col_c2:
        st.markdown('<div class="metric-card"><b>🌐 Professional Network</b><br>GitHub (Projects)</div>', unsafe_allow_html=True)
        st.link_button("Access GitHub (Repositories)", "https://github.com/litomanen")