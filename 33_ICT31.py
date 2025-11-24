# --------------------------------------
# IMPORT LIBRARIES
# --------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# --------------------------------------
# LOAD THE DATASET
# --------------------------------------
df = pd.read_csv("sample_data.csv")  # Ensure the CSV is in your folder

# --------------------------------------
# BASIC EDA
# --------------------------------------
print("\nFIRST 5 ROWS:")
print(df.head())

print("\nDATA INFORMATION:")
print(df.info())

print("\nSTATISTICS SUMMARY:")
print(df.describe())

print("\nDEPARTMENT COUNTS:")
print(df['Department'].value_counts())

print("\nMISSING VALUES:")
print(df.isnull().sum())


# --------------------------------------
# SCATTER PLOT
# --------------------------------------
plt.scatter(df['Age'], df['Salary'])
plt.xlabel("Age")
plt.ylabel("Salary")
plt.title("Scatter Plot: Age vs Salary")
plt.show()

# --------------------------------------
# HISTOGRAM
# --------------------------------------
plt.hist(df["Age"], bins=5)
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")
plt.show()

# --------------------------------------
# PIE CHART
# --------------------------------------
dept_counts = df['Department'].value_counts()
plt.pie(dept_counts, labels=dept_counts.index, autopct='%1.1f%%')
plt.title("Department Distribution")
plt.show()

# --------------------------------------
# LINEAR REGRESSION
# --------------------------------------
# Selecting Feature (X) and Target (Y)
X = df[['Age']]       # Feature
y = df['Salary']      # Target

# Train-Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("\n--- LINEAR REGRESSION RESULTS ---")
print("Slope (Coefficient):", model.coef_[0])
print("Intercept:", model.intercept_)
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R² Score:", r2_score(y_test, y_pred))

# --------------------------------------
# REGRESSION LINE PLOT
# --------------------------------------
plt.scatter(df['Age'], df['Salary'], label='Actual Data')
plt.plot(df['Age'], model.predict(df[['Age']]), label='Regression Line', linewidth=2)
plt.xlabel("Age")
plt.ylabel("Salary")
plt.title("Linear Regression Line: Age vs Salary")
plt.legend()
plt.show()

# --------------------------------------
# PREDICT NEW VALUE
# --------------------------------------
new_age = [[30]]
pred_salary = model.predict(new_age)
print("\nPredicted Salary for Age 30:", pred_salary[0])
