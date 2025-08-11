from flask import  Flask, render_template, request,redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ToDo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)    
    date_created = db.Column(db.DateTime, default=db.func.current_timestamp())

    def __repr__(self) -> str:
        return f"{self.sno} - {self.title}"
@app.route('/', methods=['GET', 'POST'])
def hello_world():
    if request.method == 'POST':
        title = request.form.get('title')
        desc = request.form.get('desc')
        ToDo = Todo(title=title, desc=desc)
        db.session.add(ToDo)
        db.session.commit()

    alltodo = Todo.query.all()
    return render_template('index.html', alltodo = alltodo)   

@app.route('/update/<int:sno>' ,methods=['GET', 'POST'])
def update(sno):
    if request.method == 'POST':
        title = request.form.get('title')
        desc = request.form.get('desc')
        todo = Todo.query.filter_by(sno=sno).first()
        todo.title = title
        todo.desc = desc
        db.session.commit()
        return redirect('/')
    todo = Todo.query.filter_by(sno=sno).first()
    return render_template('update.html', todo=todo)

@app.route('/delete/<int:sno>' )
def delete(sno):
    # todo_sno = request.args.get('todo_sno')
    todo = Todo.query.filter_by(sno=sno).first()
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('hello_world'))
@app.route('/Show')
def harry():
    Todolist = Todo.query.all()  # Fetch all tasks from the database
    print(Todolist)  # Print the list of tasks to the console
    return 'this is harry page'


if __name__ == "__main__":
    with app.app_context():  # ensures Flask app context is active
        db.create_all()      # creates ToDo.db and tables if they don't exist
    app.run(debug=True)

