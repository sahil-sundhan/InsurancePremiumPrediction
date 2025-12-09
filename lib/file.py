import pandas as pd
import os

class File():
    def __init__(self):
        pass

    def save_csv(self, df, path, index=False):
        df.to_csv(os.path.abspath(path), index=index)
    
    def read_csv(self, path):
        return pd.read_csv(os.path.abspath(path))