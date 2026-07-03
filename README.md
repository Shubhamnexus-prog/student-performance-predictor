# Student Performance Predictor

A Machine Learning web application that predicts a student's final exam score based on study hours, attendance rate, and past exam scores.

## Project Overview

This project uses Linear Regression to predict student academic performance. The model is trained on historical student data and deployed through a Streamlit web application.

## Features

* Predict final exam scores instantly
* Interactive Streamlit web interface
* Machine Learning model using Scikit-learn
* Model saved and loaded using Pickle
* Easy-to-use and beginner-friendly project

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Streamlit
* Pickle

## Dataset Features

The model uses the following input features:

* Study_Hours_per_Week
* Attendance_Rate
* Past_Exam_Scores

Target Variable:

* Final_Exam_Score

## Project Structure

```text
Student-Performance-Predictor/
│
├── app.py
├── train_model.py
├── student_marks_model.pkl
├── student_info.csv
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/student-performance-predictor.git
```

Navigate to the project directory:

```bash
cd student-performance-predictor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Train the model:

```bash
python train_model.py
```

Launch the Streamlit application:

```bash
streamlit run app.py
```

## Example Input

* Study Hours per Week: 20
* Attendance Rate: 90
* Past Exam Score: 75

## Example Output

```text
Predicted Final Exam Score: 59.17
```

## Machine Learning Workflow

1. Data Collection
2. Data Preprocessing
3. Feature Selection
4. Train-Test Split
5. Model Training using Linear Regression
6. Model Evaluation
7. Model Serialization using Pickle
8. Streamlit Deployment

## Future Improvements

* Add multiple machine learning algorithms
* Improve model accuracy
* Deploy on Streamlit Community Cloud
* Add visual analytics dashboard
* Include more student performance factors

## Author

Shubham Gupta

## License

This project is open-source and available for educational purposes.
