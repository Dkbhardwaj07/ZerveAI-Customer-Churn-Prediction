import plotly.express as px

# Create tenure vs churn scatter plot
tenure_churn_df = df.copy()
tenure_churn_df['Churn_Label'] = tenure_churn_df['Churn'].map({0: 'Not Churned', 1: 'Churned'})

fig_tenure = px.scatter(
    tenure_churn_df,
    x='tenure',
    y='MonthlyCharges',
    color='Churn_Label',
    title='Tenure vs Monthly Charges by Churn Status',
    labels={'tenure': 'Tenure (months)', 'MonthlyCharges': 'Monthly Charges ($)'},
    color_discrete_map={'Not Churned': '#2ecc71', 'Churned': '#e74c3c'},
    opacity=0.6,
    width=700,
    height=500
)

fig_tenure.show()
print(f'Visualizing {len(tenure_churn_df)} customers')