import configparser
import mysql.connector
import os

def return_config_parser():
    config = configparser.ConfigParser()
    config.read(os.getcwd() +'\\apiautomation_py\\utilities\\properties.ini')
    return config


def open_sql_connection(database, user, password):
    conn = mysql.connector.connect(
        host="localhost",
        user=user,
        passwd=password,
        database=database
    )
    return conn


def close_sql_connection(cursor, conn):
    cursor.close()
    conn.close()



