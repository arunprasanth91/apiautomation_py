from utilities.configurations import open_sql_connection, close_sql_connection
import json


def get_book_records_for_payload(author):
    conn = open_sql_connection("BooksDatabase", "user123", "passwd")
    cursor = conn.cursor()
    cursor.execute("select * from books where author = %s",(author))
    record = cursor.fetchall()
    close_sql_connection(cursor, conn)
    json_payload = json.dumps(record)
    return json_payload



