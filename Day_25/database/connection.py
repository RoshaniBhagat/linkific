import psycopg2


def get_connection():

    return psycopg2.connect(
        host="localhost",
        port="5432",
        database="day25_etl",
        user="postgres",
        password="1234"
    )