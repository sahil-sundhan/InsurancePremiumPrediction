import sqlalchemy
import os
import pandas as pd

class Sqlite():
    
    def __init__(self, url):
        self._engine = sqlalchemy.create_engine(f"sqlite:///{os.path.abspath(url)}")
    
    def read_table(self, table):
        df = pd.read_sql_table(table, self._engine)
        return df