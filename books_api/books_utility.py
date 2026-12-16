from utilities.configurations import open_sql_connection, close_sql_connection
import json
import os
from dotenv import load_dotenv

load_dotenv()


def get_book_records_for_payload(author):
    conn = open_sql_connection("BooksDatabase", os.getenv("DB_USER"), os.getenv("DB_PASSWORD"))
    cursor = conn.cursor()
    cursor.execute("select * from books where author = %s",(author))
    record = cursor.fetchall()
    close_sql_connection(cursor, conn)
    json_payload = json.dumps(record)
    return json_payload



