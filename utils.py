import hashlib
import random
import string
from datetime import datetime

def generate_case_id():
    return "CASE-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def generate_hash(file_bytes):
    return hashlib.sha256(file_bytes).hexdigest()

def normalize_score(value, min_val, max_val):
    if max_val - min_val == 0:
        return 0
    return max(0, min(100, ((value - min_val) / (max_val - min_val)) * 100))