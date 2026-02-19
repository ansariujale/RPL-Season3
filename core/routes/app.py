import os
from flask import Flask,render_template, make_response, redirect
import flask

app = Flask(__name__)


@app.route('/')
def homepage():
    return render_template('index.html')


@app.route('/playerregistration', methods=['GET'])
def playerregistration():
    return render_template('playerregistration.html')

@app.route('/teams',methods=['GET'])
def showTeamsPage():
    return render_template('team.html')

@app.route('/players', methods=['GET'])
def showPlayersPage():
    return render_template('players.html')

@app.route('/rules', methods=['GET'])
def showRules():
    return render_template('rules.html')

@app.route('/auctionregistration', methods=['GET'])
def showAuctionRegistration():
    return render_template('auctionregistration.html')

if __name__=="__main__":
    app.run(port=8000, debug=True)
    # print(index)