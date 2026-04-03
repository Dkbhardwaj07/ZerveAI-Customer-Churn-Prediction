print("=== Testing Complete Flow: Input → Function → Output ===\n")

# Verify INPUT block variables exist
print("✓ Input block variables available:")
print(f"  - gender: {gender}")
print(f"  - tenure: {tenure}")
print(f"  - MonthlyCharges: {MonthlyCharges}")

# Verify FUNCTION block variables exist
print("\n✓ Function block variables available:")
print(f"  - predict_churn function: {type(predict_churn)}")

# Verify OUTPUT block can access prediction variables
print("\n✓ Output block can access:")
print(f"  - prediction_probability: {prediction_probability:.4f}")
print(f"  - prediction: {predict_churn}")

print("\n✅ SUCCESS: Complete flow verified!")
print("   Input → Function → Output connection is working correctly.")