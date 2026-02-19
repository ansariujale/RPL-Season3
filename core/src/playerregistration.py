import mysql.connector
from flask import jsonify
import dotenv
import os
from PIL import Image
import io

dotenv.load_dotenv()

def connectDb():
    HOST = os.getenv('HOST')
    DB_PASS = os.getenv('DB_PASS')
    USER = os.getenv('USER')
    DB = os.getenv('DATABASE')
    try:
        dbConnector = mysql.connector.connect(
            host= HOST,
            user= USER,
            password= DB_PASS,
            database= DB
        )

        if dbConnector.is_connected():
            return dbConnector
        else:
            print("Error while connecting to the db")

    except Exception as e:
        print(e)


def createNewUser(playerData):
    playername= playerData['name']
    age= playerData['age']
    password= playerData['password']
    player_type= playerData['player_type']
    team= playerData['team']
    profile = playerData['profile']

    QUERY = "INSERT INTO players (name, age, player_type, password, team, profile) VALUES (%s,%s,%s,%s,%s,%s)"
    try:
        connector = connectDb()
        cursor = connector.cursor()

        cursor.execute(QUERY, (playername, age, player_type, password, team, profile))

    except Exception as e:
        return e