from app.core.config import settings
import psycopg2

def get_conn():
    return psycopg2.connect(settings.DATABASE_URL)