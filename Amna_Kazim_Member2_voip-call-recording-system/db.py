import pymysql
from config import DB_HOST, DB_USER, DB_PASS, DB_NAME

def get_db():
    return pymysql.connect(unix_socket="/var/run/mysqld/mysqld.sock", user=DB_USER, password=DB_PASS,
                           database=DB_NAME, cursorclass=pymysql.cursors.DictCursor)
