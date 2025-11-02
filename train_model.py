import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

np.random.seed(42)

n_samples = 5000

data = {
    'applicant_income': np.random.randint(100000, 20000000, n_samples),
    'loan_amount': np.random.randint(500000, 100000000, n_samples),
    'property_value': np.random.randint(1000000, 500000000, n_samples),
    'employment_type': np.random.choice(['Salaried', 'Self-Employed', 'Business', 'Freelancer'], n_samples),
    'credit_score': np.random.randint(300, 850, n_samples)
}

df = pd.DataFrame(data)

df['loan_to_income_ratio'] = df['loan_amount'] / df['applicant_income']
df['loan_to_value_ratio'] = df['loan_amount'] / df['property_value']

def determine_eligibility(row):
    score = 0
    
    if row['credit_score'] >= 700:
        score += 3
    elif row['credit_score'] >= 650:
        score += 2
    elif row['credit_score'] >= 600:
        score += 1
    
    if row['loan_to_income_ratio'] <= 3:
        score += 2
    elif row['loan_to_income_ratio'] <= 5:
        score += 1
    
    if row['loan_to_value_ratio'] <= 0.7:
        score += 2
    elif row['loan_to_value_ratio'] <= 0.85:
        score += 1
    
    if row['employment_type'] in ['Salaried', 'Business']:
        score += 1
    
    if row['applicant_income'] >= 8000000:
        score += 1
    
    return 1 if score >= 6 else 0

df['loan_status'] = df.apply(determine_eligibility, axis=1)

le = LabelEncoder()
df['employment_type_encoded'] = le.fit_transform(df['employment_type'])

joblib.dump(le, 'employment_encoder.pkl')

X = df[['applicant_income', 'loan_amount', 'property_value', 'employment_type_encoded', 'credit_score']]
y = df['loan_status']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print(f"Model Training Complete!")
print(f"Model Accuracy: {accuracy * 100:.2f}%")
print(f"Total Samples: {n_samples}")
print(f"Approved Loans: {sum(y)} ({sum(y)/len(y)*100:.1f}%)")
print(f"Rejected Loans: {len(y) - sum(y)} ({(len(y) - sum(y))/len(y)*100:.1f}%)")

joblib.dump(model, 'loan_model.pkl')
print("\nModel saved as 'loan_model.pkl'")
print("Employment encoder saved as 'employment_encoder.pkl'")
