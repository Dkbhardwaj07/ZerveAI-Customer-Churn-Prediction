import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

# Create comprehensive dashboard with multiple charts
dashboard_fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Churn Distribution', 'Churn by Contract Type', 
                    'Tenure Distribution', 'Monthly Charges by Churn'),
    specs=[[{'type': 'pie'}, {'type': 'bar'}],
           [{'type': 'histogram'}, {'type': 'box'}]]
)

# 1. Churn Distribution (Pie)
churn_counts = df['Churn'].value_counts()
dashboard_fig.add_trace(
    go.Pie(labels=['Not Churned', 'Churned'], values=churn_counts.values,
           marker=dict(colors=['#2ecc71', '#e74c3c'])),
    row=1, col=1
)

# 2. Contract Type vs Churn (Bar)
contract_data = df.groupby(['Contract', 'Churn']).size().unstack()
dashboard_fig.add_trace(
    go.Bar(name='Not Churned', x=contract_data.index, y=contract_data[0],
           marker_color='#2ecc71'),
    row=1, col=2
)
dashboard_fig.add_trace(
    go.Bar(name='Churned', x=contract_data.index, y=contract_data[1],
           marker_color='#e74c3c'),
    row=1, col=2
)

# 3. Tenure Distribution (Histogram)
dashboard_fig.add_trace(
    go.Histogram(x=df[df['Churn']==0]['tenure'], name='Not Churned',
                 marker_color='#2ecc71', opacity=0.7),
    row=2, col=1
)
dashboard_fig.add_trace(
    go.Histogram(x=df[df['Churn']==1]['tenure'], name='Churned',
                 marker_color='#e74c3c', opacity=0.7),
    row=2, col=1
)

# 4. Monthly Charges by Churn (Box)
dashboard_fig.add_trace(
    go.Box(y=df[df['Churn']==0]['MonthlyCharges'], name='Not Churned',
           marker_color='#2ecc71'),
    row=2, col=2
)
dashboard_fig.add_trace(
    go.Box(y=df[df['Churn']==1]['MonthlyCharges'], name='Churned',
           marker_color='#e74c3c'),
    row=2, col=2
)

dashboard_fig.update_layout(
    title_text='Customer Churn Analysis Dashboard',
    height=800,
    width=1200,
    showlegend=True
)

dashboard_fig.show()
print('Interactive dashboard created successfully')