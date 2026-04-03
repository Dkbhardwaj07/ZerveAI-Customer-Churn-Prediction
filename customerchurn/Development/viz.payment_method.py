import plotly.graph_objects as go

# Payment method analysis
payment_stats = df.groupby('PaymentMethod')['Churn'].agg(['mean', 'count'])
payment_stats['churn_pct'] = payment_stats['mean'] * 100
payment_stats = payment_stats.reset_index()

fig_payment = go.Figure()

fig_payment.add_trace(go.Bar(
    x=payment_stats['PaymentMethod'],
    y=payment_stats['count'],
    name='Total Customers',
    marker_color='lightblue',
    yaxis='y',
    text=payment_stats['count'],
    textposition='auto'
))

fig_payment.add_trace(go.Scatter(
    x=payment_stats['PaymentMethod'],
    y=payment_stats['churn_pct'],
    name='Churn Rate %',
    marker_color='red',
    yaxis='y2',
    mode='lines+markers',
    line=dict(width=3)
))

fig_payment.update_layout(
    title='Payment Method: Customer Count vs Churn Rate',
    xaxis=dict(title='Payment Method'),
    yaxis=dict(title='Number of Customers', side='left'),
    yaxis2=dict(title='Churn Rate (%)', side='right', overlaying='y'),
    width=800,
    height=500,
    showlegend=True
)

fig_payment.show()
print(f'Payment methods: {len(payment_stats)}')