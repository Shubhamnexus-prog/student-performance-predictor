import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import pickle

dataset = pd.read_csv(r"C:\Users\SHUBHAM\Downloads\archive\student_performance_dataset.csv")

print(dataset.columns)
print(dataset.head())

X = dataset[['Study_Hours_per_Week',
             'Attendance_Rate',
             'Past_Exam_Scores']]
y = dataset['Final_Exam_Score']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
lr = LinearRegression()
lr.fit(X_train, y_train)

# Prediction
y_pred = lr.predict(X_test)

# Accuracy
score = r2_score(y_test, y_pred)

print("R2 Score:", round(score, 2))


prediction = lr.predict([[20, 90, 75]])

print("Predicted Score:", round(prediction[0], 2))



# Save model
with open("student_marks_model.pkl", "wb") as file:
    pickle.dump(lr, file)

print("Model Saved Successfully!")


