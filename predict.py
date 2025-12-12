from settings import *
import numpy as np
import pandas as pd
import pickle
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error, mean_absolute_percentage_error

def predict():
    # Loading Data
    data = FILE.read_csv(CONFIG['files']['live_data'])
    # Loading Scaler
    with open(CONFIG['scaler']['path'], '+br') as file:
        scaler = pickle.load(file)
    # Loading Model
    with open(CONFIG['model']['path'], '+br') as file:
        model = pickle.load(file)
    # Transforming Data
    data.age.fillna(data.age.median(), inplace=True)
    data.gender.fillna((data.gender.mode()[0]), inplace=True)
    data.children.fillna(data.children.mode()[0], inplace=True)
    data.medical_history.fillna('No history', inplace=True)
    data.family_medical_history.fillna('No history', inplace=True)
    data.occupation.fillna(data.occupation.mode()[0], inplace=True)
    
    # Orginal encoding for gender and smoker
    data.gender = data.gender.map({'male': 1, 'female': 0})
    data.smoker = data.smoker.map({'yes': 1, 'no': 0})

    # One hot encoding
    data = pd.get_dummies(data=data, columns=data.select_dtypes(include=['object']).columns).replace({True: 1, False: 0})

    data = data[['age', 'gender', 'bmi', 'children', 'smoker',
       'region_northeast', 'region_northwest', 'region_southeast',
       'region_southwest', 'medical_history_Diabetes',
       'medical_history_Heart disease', 'medical_history_High blood pressure',
       'medical_history_No history', 'family_medical_history_Diabetes',
       'family_medical_history_Heart disease',
       'family_medical_history_High blood pressure',
       'family_medical_history_No history', 'exercise_frequency_Frequently',
       'exercise_frequency_Never', 'exercise_frequency_Occasionally',
       'exercise_frequency_Rarely', 'occupation_Blue collar',
       'occupation_Student', 'occupation_Unemployed',
       'occupation_White collar', 'coverage_level_Basic',
       'coverage_level_Premium', 'coverage_level_Standard', 'charges']]
    X = data.copy(deep=True)
    Y = X.pop('charges')
    X = scaler.transform(X)
    # Predict
    predictions = model.predict(X)
    # Evaluate
    print(f"R2 Score: {r2_score(Y, np.exp(predictions))}")
    print(f"MAE: {mean_absolute_error(Y, np.exp(predictions))}")
    print(f"MSE: {mean_squared_error(Y, np.exp(predictions))}")
    print(f"MAPE: {mean_absolute_percentage_error(Y, np.exp(predictions))}")
    # Exporing results
    data['predictions'] = np.exp(predictions)
    FILE.save_csv(data, CONFIG['files']['predictions'])

if __name__ == '__main__':
    predict()