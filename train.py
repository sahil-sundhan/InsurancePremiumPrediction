from settings import *
from sklearn.ensemble import RandomForestRegressor
import numpy as np
import pickle

def train_random_forest_regressor():
    data = read_data(0)
    x_train = data.copy(deep=True)
    y_train = x_train.pop('charges')
    
    # Scaler Object
    SCALER = Scaler(CONFIG['scaler']['type'])
    x_train = SCALER.scale_training_data(x_train)
    
    # Saving Scaler
    SCALER.dump_scaler(CONFIG['scaler']['path'])
    
    # Log Transform Dependent Variable
    y_train = np.log(y_train)
    
    # Train RandomForest Regressor
    model = RandomForestRegressor(n_estimators=PARAMS['RandomForest']['n_estimators'],
                              criterion=PARAMS['RandomForest']['criterion'],
                              max_depth=PARAMS['RandomForest']['max_depth'],
                              max_features=PARAMS['RandomForest']['max_features'],
                              min_samples_leaf=PARAMS['RandomForest']['min_samples_leaf'],
                              min_samples_split=PARAMS['RandomForest']['min_samples_split']
                              )
    model.fit(x_train, y_train)
    
    # Saving Model
    with open(CONFIG['model']['path'], 'wb+') as file:
        pickle.dump(model, file)


if __name__ == '__main__':
    train_random_forest_regressor()