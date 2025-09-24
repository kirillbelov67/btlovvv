from flask import Flask 
from flask import render_template,request
import sqlite3

app = Flask(__name__)

#создаум подключение к базе данных ( файл называется "my_database.db")
connection = sqlite3.connect('my_database.db',check_same_thread=False)
cursor = connection.cursor()

def productDB():
    listDB=cursor.execute('SELECT * FROM product')
    return listDB.fetchall()

def productDB(id):
    listDB=cursor.execute('SELECT * FROM product where id='+id)
    return listDB.fetchall()

@app.route('/')
def index():
    shop = productDB()
    return render_template("index.html", shop=shop)


@app.route('/discountsandpromotions') #скидки и акции
def discountsandpromotions():
    shop = productDB()
    return render_template("discountsandpromotions.html",shop=shop)

@app.route('/menclothing')
def menclothing():
    shop = productDB()
    return render_template("menclothing.html",shop=shop)
    

@app.route('/womenclothing') #женская одежда
def womenclothing():
     shop = productDB()
     return render_template("womenclothing.html",shop=shop)

@app.route('/proba')
def proba():
     shop = productDB()
     return render_template("proba.html",shop=shop)


@app.route('/childrenclothing') #детская одежда
def childrenclothing():
     shop = productDB()
     return render_template("childrenclothing.html", shop=shop)

@app.route("/cart/<id>") #корзина
def cart(id):
     shop = product_oneDB(id)
     print
     return render_template("cart.html", shop=shop)

@app.route('/shops' ) 
def shops():
    return render_template("shops.html")

@app.route('/user/<username>')
def user_profile(username):
    return render_template("user_profil.html")


if __name__ == '__main__':  #точка входа нашей программы
    print("сервер запущен") #проверка точки входа
    app.run(debug=True)
