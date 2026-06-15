import os

def safe_create_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)