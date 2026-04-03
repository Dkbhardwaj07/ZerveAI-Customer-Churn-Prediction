import plotly.express as px
import pandas as pd

# Contract type vs churn rate
contract_churn = df.groupby('Contract')['Churn'].agg(['sum', 'count'])
contract_churn['churn_rate'] = (contract_churn['sum'] / contract_churn['count']) * 100
contract_churn = contract_churn.reset_index()

fig_contract = px.bar(
    contract_churn,
    x='Contract',
    y='churn_rate',
    title='Churn Rate by Contract Type',
    labels={'churn_rate': 'Churn Rate (%)', 'Contract': 'Contract Type'},
    color='churn_rate',
    color_continuous_scale='Reds',
    text='churn_rate',
    width=600,
    height=450
)

fig_contract.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
fig_contract.show()
print(f'Contract types analyzed: {len(contract_churn)}')