import yaml
import os

class Yml():
    
    def __init__(self, path):
        self._path = os.path.abspath(path)
        self._yaml = dict()

    def load_yaml(self):
        try:
            with open(self._path, 'r') as file:
                self._yaml = yaml.safe_load(file)
                return self._yaml
        except FileNotFoundError:
            print(f"Error: '{self._path}' not found. Please ensure the file exists.")
        except yaml.YAMLError as e:
            print(f"Error parsing YAML file: {e}")