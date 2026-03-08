import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

sns.set()

@st.cache_data
def carregar_dados():
    sinasc = pd.read_csv(r"\Users\miler\Desktop\EBACK- GPT\Modulo 15\Pratique\SINASC_RO_2019.csv")
    sinasc.columns = sinasc.columns.str.strip()
    sinasc['DTNASC'] = pd.to_datetime(sinasc['DTNASC'])
    return sinasc

def plota_pivot_table(df, value, index, func, ylabel, xlabel, opcao='nada'):
    plt.close('all')
    fig, ax = plt.subplots(figsize=[15, 5])

    if opcao == 'nada':
        pd.pivot_table(df, values=value, index=index, aggfunc=func).plot(ax=ax)
    elif opcao == 'unstack':
        pd.pivot_table(df, values=value, index=index, aggfunc=func).unstack().plot(ax=ax)
    elif opcao == 'sort':
        pd.pivot_table(df, values=value, index=index, aggfunc=func).sort_values(value).plot(ax=ax)

    ax.set_ylabel(ylabel)
    ax.set_xlabel(xlabel)
    st.pyplot(fig)
    return None

st.set_page_config(
    page_title='SINASC Rondônia',
    page_icon='https://upload.wikimedia.org/wikipedia/commons/e/ea/Flag_map_of_Rondonia.png',
    layout='wide'
)

st.write('# Análise SINASC')

sinasc = carregar_dados()

min_data = sinasc['DTNASC'].min()
max_data = sinasc['DTNASC'].max()

st.write(min_data)
st.write(max_data)

data_inicial = st.sidebar.date_input(
    'Data inicial',
    value=min_data,
    min_value=min_data,
    max_value=max_data
)

data_final = st.sidebar.date_input(
    'Data final',
    value=max_data,
    min_value=min_data,
    max_value=max_data
)

st.sidebar.write('Data inicial = ', data_inicial)
st.sidebar.write('Data final = ', data_final)

if data_final < data_inicial:
    st.error("Data final deve ser maior que a inicial")
else:
    sinasc = sinasc[
        (sinasc['DTNASC'] <= pd.to_datetime(data_final)) &
        (sinasc['DTNASC'] >= pd.to_datetime(data_inicial))
    ]

    plota_pivot_table(sinasc, 'IDADEMAE', 'DTNASC', 'mean', 'média idade mãe por data', 'data nascimento')
    plota_pivot_table(sinasc, 'IDADEMAE', ['DTNASC', 'SEXO'], 'mean', 'média idade mãe', 'data nascimento', 'unstack')
    plota_pivot_table(sinasc, 'PESO', ['DTNASC', 'SEXO'], 'mean', 'média peso bebê', 'data nascimento', 'unstack')
    plota_pivot_table(sinasc, 'PESO', 'ESCMAE', 'median', 'peso mediano', 'escolaridade mãe', 'sort')
    plota_pivot_table(sinasc, 'APGAR1', 'GESTACAO', 'mean', 'apgar1 médio', 'gestação', 'sort')

    plota_pivot_table(sinasc, 'APGAR5', 'GESTACAO', 'mean', 'apgar5 médio', 'gestação', 'sort')
    plota_pivot_table(sinasc, 'PESO', 'GESTACAO', 'mean', 'peso médio', 'gestação', 'sort')
    plota_pivot_table(sinasc, 'IDADEMAE', 'GESTACAO', 'mean', 'idade média da mãe', 'gestação', 'sort')
    plota_pivot_table(sinasc, 'IDADEPAI', 'GESTACAO', 'mean', 'idade média do pai', 'gestação', 'sort')
    plota_pivot_table(sinasc, 'PESO', 'CONSULTAS', 'mean', 'peso médio', 'consultas', 'sort')

    plota_pivot_table(sinasc, 'APGAR1', 'CONSULTAS', 'mean', 'apgar1 médio', 'consultas', 'sort')
    plota_pivot_table(sinasc, 'APGAR5', 'CONSULTAS', 'mean', 'apgar5 médio', 'consultas', 'sort')
    plota_pivot_table(sinasc, 'IDADEMAE', 'CONSULTAS', 'mean', 'idade média da mãe', 'consultas', 'sort')
    plota_pivot_table(sinasc, 'PESO', 'PARTO', 'mean', 'peso médio', 'tipo de parto', 'sort')
    plota_pivot_table(sinasc, 'APGAR1', 'PARTO', 'mean', 'apgar1 médio', 'tipo de parto', 'sort')

    plota_pivot_table(sinasc, 'APGAR5', 'PARTO', 'mean', 'apgar5 médio', 'tipo de parto', 'sort')
    plota_pivot_table(sinasc, 'PESO', 'SEXO', 'mean', 'peso médio', 'sexo')
    plota_pivot_table(sinasc, 'APGAR1', 'SEXO', 'mean', 'apgar1 médio', 'sexo')
    plota_pivot_table(sinasc, 'APGAR5', 'SEXO', 'mean', 'apgar5 médio', 'sexo')
    plota_pivot_table(sinasc, 'IDADEMAE', 'ESCMAE', 'mean', 'idade média da mãe', 'escolaridade mãe', 'sort')


