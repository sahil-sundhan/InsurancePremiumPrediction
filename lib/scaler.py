from sklearn.preprocessing import MinMaxScaler, StandardScaler
import os
import pickle

class Scaler:
    def __init__(self, type=0):
        if type == 0:
            self._scaler = StandardScaler()
        elif type == 1:
            self._scaler = MinMaxScaler()
    
    def scale_training_data(self, df):
        return self._scaler.fit_transform(df)
    
    def scale_test_data(self, df):
        return self._scaler.transform(df)
    
    def dump_scaler(self, path):
        with open(path, 'wb') as file:
            pickle.dump(self._scaler, file)