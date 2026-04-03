import plotly.graph_objects as go
import plotly.express as px

# Churn distribution
churn_counts = df['Churn'].value_counts()
churn_labels = ['Not Churned', 'Churned']

fig_churn = go.Figure(data=[go.Pie(
    labels=churn_labels,
    values=churn_counts.values,
    hole=0.4,
    marker=dict(colors=['#2ecc71', '#e74c3c'])
)])

fig_churn.update_layout(
    title='Customer Churn Distribution',
    width=500,
    height=400
)

fig_churn.show()
print(f'Total customers: {len(df)}')