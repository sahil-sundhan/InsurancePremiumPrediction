from settings import *
from sklearn.ensemble import RandomForestRegressor
import numpy as np
import pickle
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error, mean_absolute_percentage_error
import json

def evaluate():
    # Metrics
    metrics = {
        'log_scale': {},
        'original_scale': {}
        }
    # Loading Model
    with open(CONFIG['model']['path'], 'br') as file:
        model = pickle.load(file)
    
    # Loading Scaler
    with open(CONFIG['scaler']['path'], 'br') as file:
        scaler = pickle.load(file)

    # Reading Data
    training_data = FILE.read_csv(CONFIG['files']['training_data'])
    testing_data = FILE.read_csv(CONFIG['files']['testing_data'])
    
    x_train = training_data.copy(deep=True)
    x_test = testing_data.copy(deep=True)

    y_train = x_train.pop('charges')
    y_test = x_test.pop('charges')

    # Scaling
    x_train = scaler.transform(x_train)
    x_test = scaler.transform(x_test)

    # Log Transforming Dependent Variable
    y_train = np.log(y_train)
    y_test = np.log(y_test)

    # Predicting
    y_train_pred = model.predict(x_train)
    y_test_pred = model.predict(x_test)

    # Evaluating
    # Log Scale
        # r2_score
    metrics['log_scale'].update({'r2_score': {'training': r2_score(y_train, y_train_pred), 'testing': r2_score(y_test, y_test_pred)}})
        # mean squared error
    metrics['log_scale'].update({'mse': {'training': mean_squared_error(y_train, y_train_pred), 'testing': mean_squared_error(y_test, y_test_pred)}})
        # mean absolute error
    metrics['log_scale'].update({'mae': {'training': mean_absolute_error(y_train, y_train_pred), 'testing': mean_absolute_error(y_test, y_test_pred)}})
        # mean absolute percentage error
    metrics['log_scale'].update({'mape': {'training': mean_absolute_percentage_error(y_train, y_train_pred), 'testing': mean_absolute_percentage_error(y_test, y_test_pred)}})

    # Actual Scale
        # r2_score
    metrics['original_scale'].update({'r2_score': {'training': r2_score(training_data.charges, np.exp(y_train_pred)), 'testing': r2_score(testing_data.charges, np.exp(y_test_pred))}})
        # mean squared error
    metrics['original_scale'].update({'mse': {'training': mean_squared_error(training_data.charges, np.exp(y_train_pred)), 'testing': mean_squared_error(testing_data.charges, np.exp(y_test_pred))}})
        # mean absolute error
    metrics['original_scale'].update({'mae': {'training': mean_absolute_error(training_data.charges, np.exp(y_train_pred)), 'testing': mean_absolute_error(testing_data.charges, np.exp(y_test_pred))}})
        # mean absolute percentage error
    metrics['original_scale'].update({'mape': {'training': mean_absolute_percentage_error(training_data.charges, np.exp(y_train_pred)), 'testing': mean_absolute_percentage_error(testing_data.charges, np.exp(y_test_pred))}})

    with open(CONFIG['metrics']['path'], 'w') as file:
        json.dump(metrics, file)

if __name__ == '__main__':
    evaluate()