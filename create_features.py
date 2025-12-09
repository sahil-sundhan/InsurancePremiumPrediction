from settings import *
import pandas as pd

def create_features():
    try:
        data = FILE.read_csv(CONFIG['files']['processed_data'])
        # Ordinal encoding for gender and smoker
        data.gender = data.gender.map({'male': 1, 'female': 0})
        data.smoker = data.smoker.map({'yes': 1, 'no': 0})
        # One Hot encoding for categorical variables
        data = pd.get_dummies(data, columns=data.select_dtypes(include=['object']).columns).replace({True: 1, False: 0})
        # Rearranging features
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
            'coverage_level_Premium', 'coverage_level_Standard', 'charges'
            ]]
        FILE.save_csv(data, CONFIG['files']['featured_data'])
    except Exception as E:
        print(f"Error occured while creating features data: {E}")

if __name__ == '__main__':
    create_features()