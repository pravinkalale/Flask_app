import sqlite3 as sq 
from flask import *
app=Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/regi")
def regi():
    return render_template("regi.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/gallary")
def gallary():
    return render_template("gallery.html")

@app.route("/formsave",methods=["GET","POST"])
def formsave():
    if request.method=="POST":
        fn = request.form["name"]
        em = request.form["email"]
        ps = request.form["password"] 
        cn = request.form["contact"]
        
        con=sq.connect("flask.db")
        cur=con.cursor()
        cur.execute("insert into register(name, email, password, contact) values(?,?,?,?)",[fn,em,ps,cn])
        
        con.commit()
        con.close()
        return redirect(url_for("viewdata"))
    else:
        return "Something went wrong"
    
@app.route("/viewdata") 
def viewdata():
    con=sq.connect("flask.db")
    cur=con.cursor()
    data=cur.execute("select * from register order by id desc")
    # data=cur.fetchall()
    con.commit()
    return render_template("viewdata.html",data=data)


    
if __name__=="__main__":
    app.run(debug=True)