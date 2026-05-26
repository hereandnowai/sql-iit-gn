import mysql.connector
import pandas as pd

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': ''
}

def get_connection():
    config = DB_CONFIG.copy()
    config['database'] = 'sql_teaching'
    return mysql.connector.connect(**config)

def init_db():
    conn = 