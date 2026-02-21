import os
import psycopg2
from psycopg2 import pool
from contextlib import contextmanager

# Database configuration (defaults to local dev setup)
DB_CONFIG = {
    "dbname": os.getenv("DB_NAME", "postgres"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "abcde"),
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
}

class DatabaseManager:
    _connection_pool = None

    @classmethod
    def get_pool(cls):
        if cls._connection_pool is None:
            cls._connection_pool = pool.ThreadedConnectionPool(
                minconn=1,
                maxconn=10,
                **DB_CONFIG
            )
        return cls._connection_pool

    @classmethod
    @contextmanager
    def get_connection(cls):
        pool = cls.get_pool()
        conn = pool.getconn()
        try:
            yield conn
        finally:
            pool.putconn(conn)

def execute_query(query, params=None, fetch=True):
    with DatabaseManager.get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)
            if fetch:
                return cur.fetchall()
            conn.commit()
            return None

def execute_script(file_path):
    with open(file_path, 'r') as f:
        script = f.read()
    
    with DatabaseManager.get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(script)
            conn.commit()
