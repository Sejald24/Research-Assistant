import os
from pathlib import Path
import logging

#logging string
logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')


list_of_files = [
    f"backend/__init__.py",
    f"backend/routes/__init__.py",
    f"backend/routes/flask.py",
    f"backend/services/__init__.py",
    f"backend/services/model_service.py",
    f"backend/services/data_service.py",
    f"frontend/templates/index.html",
    f"frontend/static/css/style.css",
    f"frontend/static/js/app.js",
    "setup.py",
    ".gitignore",
    f"notebook/trails.ipynb",
    "main.py",
    "app.py",
    "README.md",
    "requirements.txt",
    "LICENSE"


]


for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)


    if filedir !="":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory; {filedir} for the file: {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating empty file: {filepath}")


    else:
        logging.info(f"{filename} is already exists")