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

@app.route("/delete/<int:id>")
def delete(id):
    con=sq.connect("flask.db")
    cur=con.cursor()
    cur.execute("delete from register where id=?",[id])
    
    con.commit()
    
    return redirect(url_for("viewdata"))

@app.route("/update/<int:id>")
def update(id):
    
    con=sq.connect("flask.db")
    cur=con.cursor()
    cur.execute("select * from register where id=?",[id])
    data=cur.fetchone()
    
    con.commit()
    return render_template("update.html",data=data)
 
@app.route("/profilesave", methods =["GET","POST"])   
def profilesave():
    if request.method=="POST":
        id=request.form["id"]
        fn=request.form["name"]
        em=request.form["email"]
        ps=request.form["password"]
        cn=request.form["contact"]
        
        con=sq.connect("flask.db")
        cur=con.cursor()
        cur.execute("update register set name=?, email=?, password=?, contact=?  where id =?",[fn,em,ps,cn,id])
        
        con.commit()
        con.close()
        
        return redirect(url_for("viewdata"))
    else:
        return "something went wrong"
    
    
@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/logincheck", methods=["GET","POST"])
def logincheck():
    if request.method=="POST":
        un = request.form["email"]
        ps = request.form["password"]
        
        con= sq.connect("flask.db")
        cur= con.cursor()
        cur.execute("select * from register where email =? and password=?",[un,ps])
        data=cur.fetchall()
        
        if data:
            # return redirect(url_for("dashboard"))
            return "<script> window.alert('login Successfully');window.location.href='/dashboard';</script>"
        else:
            # return redirect(url_for("login"))
            return "<script> window.alert('login Failed');window.location.href='/login';</script>"
    
    else:
        return "Something went wrong"

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/logout")
def logout():
    return redirect(url_for("login"))

    
if __name__=="__main__":
    app.run(debug=True)