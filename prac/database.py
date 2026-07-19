import pymysql

def get_db():
    conn = pymysql.connect(
        host='db',
        port=3306,
        user='root',
        password='1234',
        database='prac',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

    return conn