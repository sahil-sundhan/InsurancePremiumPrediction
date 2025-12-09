from settings import *
from sklearn.model_selection import train_test_split

def split_data():
    try:
        data = FILE.read_csv(CONFIG['files']['featured_data'])
        training_data, testing_data = train_test_split(data, train_size=CONFIG['split']['train_size'], 
                                                    test_size=CONFIG['split']['test_size'], 
                                                    random_state=CONFIG['split']['random_state'])
        FILE.save_csv(training_data, CONFIG['files']['training_data'], index=False)
        FILE.save_csv(testing_data, CONFIG['files']['testing_data'], index=False)
    except Exception as E:
        print(f"Error occured while splitting data - {E}")

if __name__ == '__main__':
    split_data()