
from mysql.connector import pooling

dbconfig = {
    "host": "free02.123host.vn",
    "user": "wxuszrya_notification_service",
    "password": "12345678",
    "database": "wxuszrya_notification_service",
    "autocommit": True
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="lps_pool",
    pool_size=6,
    **dbconfig
)

def get_db_connection():
    return connection_pool.get_connection()
