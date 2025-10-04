import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="ClinicValuation Pro", layout="wide")
st.title("🏥 ClinicValuation Pro")
st.markdown("Valuation profissional para clínicas multidisciplinares de neurodesenvolvimento.")

# ==============================
# DADOS DA CLÍNICA
# ==============================
st.header("1. Dados da Clínica")
col1, col2 = st.columns(2)
with col1:
    st.subheader("Equipe Profissional")
    psicologos = st.number_input("Psicólogos", min_value=0, value=3)
    fonos = st.number_input("Fonoaudiólogos", min_value=0, value=2)
    terapeutas_oc = st.number_input("Terapeutas Ocupacionais", min_value=0, value=2)
    neuropediatras = st.number_input("Neuropediatras", min_value=0, value=1)
    outros = st.number_input("Outros Profissionais", min_value=0, value=1)
    
    st.subheader("Estrutura")
    salas_atendimento = st.number_input("Salas de Atendimento", min_value=1, value=6)
    tem_sala_sensorial = st.checkbox("Sala Sensorial", value=True)
    valor_equipamentos = st.number_input("Valor de Equipamentos (R$)", min_value=0.0, value=200000.0)

with col2:
    st.subheader("Valores por Sessão")
    valor_psicologo = st.number_input("Valor médio sessão Psicólogo (R$)", min_value=0.0, value=220.0)
    valor_fono = st.number_input("Valor médio sessão Fono (R$)", min_value=0.0, value=200.0)
    valor_terapeuta_oc = st.number_input("Valor médio sessão TO (R$)", min_value=0.0, value=210.0)
    valor_neuropediatra = st.number_input("Valor médio consulta Neuropediatra (R$)", min_value=0.0, value=400.0)
    valor_outros = st.number_input("Valor médio sessão Outros (R$)", min_value=0.0, value=180.0)
    
    st.subheader("Operação")
    sessoes_psicologo = st.number_input("Sessões/mês por Psicólogo", min_value=0, value=80)
    sessoes_fono = st.number_input("Sessões/mês por Fono", min_value=0, value=75)
    sessoes_terapeuta_oc = st.number_input("Sessões/mês por TO", min_value=0, value=70)
    sessoes_neuropediatra = st.number_input("Consultas/mês por Neuropediatra", min_value=0, value=40)
    sessoes_outros = st.number_input("Sessões/mês por Outros", min_value=0, value=65)
    
    lista_espera = st.number_input("Pacientes na Lista de Espera", min_value=0, value=40)
    taxa_ocupacao_salas = st.slider("Taxa de Ocupação das Salas (%)", 0, 100, 80) / 100

# ==============================
# CUSTOS E ESTRUTURA
# ==============================
st.header("2. Custos e Estrutura")
col3, col4 = st.columns(2)
with col3:
    custos_profissionais_percent = st.slider("Custos com Profissionais (%)", 0, 100, 40) / 100
    despesas_admin_percent = st.slider("Despesas Administrativas (%)", 0, 100, 15) / 100
    impostos_percent = st.slider("Impostos (%)", 0, 30, 12) / 100

with col4:
    tem_imovel = st.radio("Imóvel próprio?", ("Não", "Sim"), horizontal=True)
    if tem_imovel == "Sim":
        valor_imovel = st.number_input("Valor de mercado do imóvel (R$)", min_value=0.0, value=800000.0)
    else:
        valor_imovel = 0.0
        aluguel_mensal = st.number_input("Aluguel mensal (R$)", min_value=0.0, value=10000.0)
    
    divida_fiscal = st.number_input("Dívidas fiscais (R$)", min_value=0.0, value=0.0)
    divida_financeira = st.number_input("Dívidas financeiras (R$)", min_value=0.0, value=0.0)

# ==============================
# CÁLCULOS
# ==============================
# Receita
receita_psicologos = psicologos * sessoes_psicologo * valor_psicologo
receita_fonos = fonos * sessoes_fono * valor_fono
receita_terapeutas_oc = terapeutas_oc * sessoes_terapeuta_oc * valor_terapeuta_oc
receita_neuropediatras = neuropediatras * sessoes_neuropediatra * valor_neuropediatra
receita_outros = outros * sessoes_outros * valor_outros
receita_total = receita_psicologos + receita_fonos + receita_terapeutas_oc + receita_neuropediatras + receita_outros

# Custos
aluguel_anual = aluguel_mensal * 12 if tem_imovel == "Não" else 0
custos_profissionais = receita_total * custos_profissionais_percent
despesas_admin = receita_total * despesas_admin_percent
ebitda_contabil = receita_total - custos_profissionais - despesas_admin - aluguel_anual

total_profissionais = psicologos + fonos + terapeutas_oc + neuropediatras + outros
total_pacientes = lista_espera + (total_profissionais * 60)  # Estimativa

st.header("3. Ajuste de EBITDA")
col_adj1, col_adj2, col_adj3, col_adj4 = st.columns(4)
desp_nao_rec = col_adj1.number_input("Despesas não recorrentes", value=0.0)
pro_labore_exc = col_adj2.number_input("Pró-labore excedente", value=0.0)
multas = col_adj3.number_input("Multas e juros", value=0.0)
receitas_nao_rec = col_adj4.number_input("Receitas não recorrentes", value=0.0)

ebitda_ajustado = ebitda_contabil + desp_nao_rec + pro_labore_exc + multas - receitas_nao_rec

# ==============================
# VALUATION POR MÉTODOS
# ==============================
multiplo_ebitda = st.slider("Múltiplo de EBITDA", 3.0, 8.0, 5.0, step=0.5)
valor_ebitda = ebitda_ajustado * multiplo_ebitda

# Valor da equipe (R$ 60k–100k por profissional qualificado)
valor_equipe = total_profissionais * 80000

# Valor patrimonial
valor_patrimonial = valor_imovel + valor_equipamentos

# Valor total EBITDA+Equipe
valor_bruto_ebitda = valor_ebitda + valor_equipe + valor_patrimonial

# DCF
st.header("4. Parâmetros para DCF")
col_dcf1, col_dcf2, col_dcf3 = st.columns(3)
taxa_crescimento = col_dcf1.slider("Crescimento anual de pacientes (%)", 0.0, 20.0, 8.0) / 100
periodo_explicito = col_dcf2.slider("Período explícito (anos)", 3, 10, 5)
wacc = col_dcf3.slider("WACC (%)", 8.0, 20.0, 12.0) / 100

# Projeção DCF
fcf_atual = ebitda_ajustado * (1 - impostos_percent)
fcf_projetado = []
valor_terminal = 0
for ano in range(1, periodo_explicito + 1):
    fcf_ano = fcf_atual * ((1 + taxa_crescimento) ** ano)
    fcf_projetado.append(fcf_ano)
    if ano == periodo_explicito:
        valor_terminal = fcf_ano * (1 + 0.025) / (wacc - 0.025)

vp_fcf = sum(fcf_projetado[i] / ((1 + wacc) ** (i + 1)) for i in range(len(fcf_projetado)))
vp_terminal = valor_terminal / ((1 + wacc) ** periodo_explicito)
valor_dcf = vp_fcf + vp_terminal

# Valor final combinado
valor_final_combinado = (valor_bruto_ebitda + valor_dcf) / 2

# ==============================
# RESULTADOS
# ==============================
st.subheader("📋 Valuation por Método")
valuation_data = {
    "Método": [
        "EBITDA + Equipe + Patrimônio",
        "DCF (Fluxo de Caixa)",
        "Valor Final Sugerido"
    ],
    "Valor (R$)": [
        f"R$ {valor_bruto_ebitda:,.0f}",
        f"R$ {valor_dcf:,.0f}",
        f"R$ {valor_final_combinado:,.0f}"
    ]
}
df_valuation = pd.DataFrame(valuation_data)
st.dataframe(df_valuation, use_container_width=True)

# ==============================
# GRÁFICOS
# ==============================
st.subheader("📊 Distribuição da Receita por Profissional")
receita_data = {
    "Profissional": ["Psicólogos", "Fonos", "TO", "Neuropediatras", "Outros"],
    "Receita": [receita_psicologos, receita_fonos, receita_terapeutas_oc, receita_neuropediatras, receita_outros]
}
df_receita = pd.DataFrame(receita_data)
fig = px.pie(df_receita, values='Receita', names='Profissional', title='Distribuição da Receita')
st.plotly_chart(fig, use_container_width=True)

# ==============================
# TEASER
# ==============================
st.subheader("📄 Teaser para Compradores")
teaser_text = f"""
Clínica multidisciplinar com {total_profissionais} profissionais qualificados,
{total_pacientes} pacientes atendidos/ano, receita de R$ {receita_total:,.0f} e EBITDA de R$ {ebitda_ajustado:,.0f}.
Equipe especializada em autismo, TDAH e TEA.
Valor final sugerido: R$ {valor_final_combinado:,.0f}.
"""
st.text_area("Copie e envie para potenciais compradores:", teaser_text, height=180)

# ==============================
# LINKS
# ==============================
st.markdown("---")
st.markdown("🔗 **[Gerenciar Clínicas no VPS](https://colegiopauliceia.com/clinic/)**")
