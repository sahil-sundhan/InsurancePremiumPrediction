from settings import *

def transform():
    try:
        data = FILE.read_csv(CONFIG['files']['build_data'])
        data.age.fillna(data.age.median(), inplace=True)
        data.gender.fillna(data.gender.mode()[0], inplace=True)
        data.children.fillna(data.children.mode()[0], inplace=True)
        data.medical_history.fillna('No history', inplace=True)
        data.family_medical_history.fillna('No history', inplace=True)
        data.occupation.fillna(data.occupation.mode()[0], inplace=True)
        FILE.save_csv(data, CONFIG['files']['processed_data'])
    except Exception as E:
        print(f"Error occured while processing: {E}")
    

if __name__ == '__main__':
    transform()