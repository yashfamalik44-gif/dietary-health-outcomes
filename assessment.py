import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the clinical dataset
print("Loading clinical dietary dataset...")
df = pd.read_csv("patient_data.csv")

# Display basic statistics
print("\n--- Dataset Summary ---")
print(df.describe())

# 1. Analyze BMI across different Diet Types
print("\nAnalyzing average BMI by Diet Type...")
bmi_by_diet = df.groupby('Diet_Type')['BMI'].mean().reset_index()
print(bmi_by_diet)

# Visualization 1: Diet Type vs BMI
plt.figure(figsize=(8, 5))
sns.barplot(x='Diet_Type', y='BMI', data=df, palette='viridis')
plt.title('Average BMI by Diet Type')
plt.ylabel('Body Mass Index (BMI)')
plt.xlabel('Diet Type')
plt.savefig('bmi_by_diet.png')
print("Saved plot: bmi_by_diet.png")

# 2. Correlation between Macronutrients and Clinical Markers
print("\nCalculating correlations...")
correlation_cols = ['Daily_Calories', 'Protein_g', 'Carbs_g', 'Fat_g', 'BMI', 'Fasting_Glucose', 'Cholesterol_LDL']
corr_matrix = df[correlation_cols].corr()

# Visualization 2: Correlation Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Matrix of Dietary Intake and Health Markers')
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
print("Saved plot: correlation_heatmap.png")

print("\nAnalysis complete. Visualizations have been saved to the current directory.")
