from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from flask import session

app=Flask(__name__)
app.secret_key = "secret123" 
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///ram.db'

db =SQLAlchemy(app)

#create a class

class user(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    course = db.Column(db.String(100))


with app.app_context():
    db.create_all()

@app.route('/')
def home():

    if not session.get('login'):
        return redirect('/login')
    return render_template("index.html")

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        if username == "admin" and password == "123":

            session['login']= True
            return redirect('/')
    return render_template('login.html')




@app.route('/add' ,methods=['GET','POST'])
def add():
    if request.method=='POST':
        name=request.form['name']
        age=request.form['age']
        course=request.form['course']

        s= user(name=name, age=age,course=course)
        db.session.add(s)
        db.session.commit()
        return redirect('/')
    return render_template("add.html")
   
@app.route('/update', methods=["GET", "POST"])
def update():
    if request.method == 'POST':
        sid = request.form['id']
        newname= request.form['name']
        newage=request.form['age']
        newcourse=request.form['Course']

        s=user.query.get(sid)
        if s:
            s.name=newname
            s.age=newage
            s.course=newcourse
            db.session.commit()
        return redirect('/')
    return render_template('update.html')

@app.route('/delete', methods=['GET' , 'POST'])
def delete():
    if request.method=='POST':
        sid=request.form['id']

        s= user.query.get(sid)
        if s:
            db.session.delete(s)
            db.session.commit()
        return redirect('/')
    return render_template('delete.html')
        


if __name__=="__main__":

    app.run(debug=True)
