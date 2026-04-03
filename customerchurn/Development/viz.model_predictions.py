import plotly.express as px
import pandas as pd

# Generate predictions on test set
test_predictions = model.predict_proba(X_test)[:, 1]
test_pred_df = pd.DataFrame({
    'probability': test_predictions,
    'actual_churn': y_test.values
})
test_pred_df['actual_label'] = test_pred_df['actual_churn'].map({0: 'Not Churned', 1: 'Churned'})

# Probability distribution by actual outcome
fig_model = px.histogram(
    test_pred_df,
    x='probability',
    color='actual_label',
    nbins=40,
    title='Model Prediction Probability Distribution',
    labels={'probability': 'Churn Probability', 'actual_label': 'Actual Outcome'},
    color_discrete_map={'Not Churned': '#2ecc71', 'Churned': '#e74c3c'},
    barmode='overlay',
    opacity=0.7,
    width=800,
    height=500
)

fig_model.add_vline(x=0.5, line_dash="dash", line_color="black", 
                    annotation_text="Decision Threshold (0.5)")

fig_model.show()
print(f'Test samples: {len(test_pred_df)}')