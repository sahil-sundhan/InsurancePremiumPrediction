import warnings
warnings.filterwarnings('ignore')

import os
import sys
#sys.path.insert(0, '../')


# import lib
from lib.dblib import Sqlite
from lib.yml import Yml
from lib.file import File
from lib.scaler import Scaler

# loading config.yml
CONFIG = Yml((os.path.abspath('./src/config.yaml'))).load_yaml()

# loading params.yml
PARAMS = Yml(os.path.abspath('./src/params.yaml')).load_yaml()

# db object
DB = Sqlite(CONFIG['database']['url'])



# file object
FILE = File()


def read_data(source=0):
    if source==0:
        data = FILE.read_csv(CONFIG['files']['training_data'])
    elif source==1:
        data = FILE.read_csv(CONFIG['files']['testing_data'])
    return data
