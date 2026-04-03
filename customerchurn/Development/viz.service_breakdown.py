import plotly.express as px

# Internet service vs churn
service_data = df.groupby(['InternetService', 'Churn']).size().reset_index(name='customer_count')
service_data['Churn_Label'] = service_data['Churn'].map({0: 'Not Churned', 1: 'Churned'})

fig_service = px.bar(
    service_data,
    x='InternetService',
    y='customer_count',
    color='Churn_Label',
    title='Internet Service Type vs Customer Churn',
    labels={'customer_count': 'Number of Customers', 'InternetService': 'Internet Service Type'},
    color_discrete_map={'Not Churned': '#2ecc71', 'Churned': '#e74c3c'},
    barmode='group',
    width=700,
    height=500
)

fig_service.show()
print(f'Service types: {df["InternetService"].nunique()}')