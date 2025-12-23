# utils.py

import logging
import os
import re
import datetime

def get_current_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_current_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")

def get_current_month():
    return datetime.datetime.now().strftime("%Y-%m")

def get_current_year():
    return datetime.datetime.now().strftime("%Y")

def get_file_extension(file_path):
    return os.path.splitext(file_path)[1]

def validate_email(email):
    pattern = re.compile(r"[^@]+@[^@]+\.[^@]+")
    return bool(pattern.match(email))

def validate_password(password):
    return len(password) >= 8

def log_message(message, level="INFO"):
    logging.basicConfig(level=logging.INFO)
    logging.log(getattr(logging, level.upper()), message)

def safe_delete(file_path):
    try:
        os.remove(file_path)
    except OSError as e:
        logging.error(f"Failed to delete file {file_path}: {e}")

def safe_create_dir(dir_path):
    try:
        os.mkdir(dir_path)
    except OSError as e:
        logging.error(f"Failed to create directory {dir_path}: {e}")