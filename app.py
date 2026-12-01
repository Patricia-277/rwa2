from flask import Flask, render_template, request
import pymysql #vidjeti hoce li mi zapravo trebati
from pymysql.err import MySQLError
from db import get_db_connection, close_db
from werkzeug.security import generate_password_hash, check_password_hash

#_________________________________________KonfiguracijA!!!!!!!!!!!!
app=Flask(__name__)
app.config.from_pyfile( 'app.config' )
app.teardown_appcontext( close_db )


#__________________________________________rute
@app.route('/', methods=['GET','POST'])
def index():
    if (request.method=='POST'):
        if (request.form.get('login')):
            return login_user()
        
        #elif(request.form.get('reqister')):
            #TODo, cini mi se da je todO rezervirana rijec u pythonu...?
    
    return render_template('index.html', poruka="")

#ulogiravanje već postojećeg korisnika
def login_user():
    username_form = request.form.get( 'username' )
    password_form = request.form.get( 'password' )

    if(not(username_form and password_form)):
        return render_template('index.html', poruka="Molimo Vas da unesete korisničko ime i lozinku")

    try:
        db=get_db_connection()
        cursor=db.cursor()
        cursor.execute('SELECT * FROM dz2_users WHERE username=%(username)s',{'username':username_form})

        if(cursor.rowcount!=1): #u bazi ne postoji taj username
            return render_template('index.html', poruka="Pogrešno korisničko ime ili lozinka")
            #ne želimo korisniku otkriti je li netočna lozinka ili username u slučaju pokušaja neovlaštenog pristupa

        #postoji uneseni username
        row=cursor.fetchone()
        password_hash=row['password_hash']
        if(check_password_hash(password_hash,password_form)):
            return("LOGIN USPJEŠAN") #samo za testiranje, kasnije napisati sto zapravo  treba
        else: #unesena lozinka nije ispravna
            return render_template('index.html',poruka="Pogrešno korisničko ime ili lozinka")

    except MySQLError as err:
        return render_template('index.html',poruka=err)