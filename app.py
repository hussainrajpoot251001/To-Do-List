from flask import Flask , render_template , request , redirect, flash , session ,jsonify
from model import db, User , Todo
from auth.authentic import auth_bp 
app = Flask(__name__)
app.secret_key = 'your_secret_key' 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///default.db'  # Default database URI
app.config['SQLALCHEMY_BINDS'] = {
    'todo': 'sqlite:///todo.db',
    'user': 'sqlite:///user.db'
}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
with app.app_context():
    db.create_all()
app.register_blueprint(auth_bp, url_prefix='/auth')


@app.route('/')
def index():
    return redirect('/auth/')

@app.route('/home', methods=['GET', 'POST'])
def home():
    if 'email' in session:
        email = session['email']
        user = User.query.filter_by(email=email).first()
        if not user:
            flash("User not found!")
            return redirect('/auth/login')
    if request.method == 'POST':
        print('post')
        title=request.form['title']
        desc=request.form['desc']
        todo = Todo(title=title, desc=desc , completed=False)
        print('the todo.completed ', todo.completed)
        db.session.add(todo)
        db.session.commit()

    all_todo = Todo.query.all()
    return render_template('index.html', todos=all_todo)


@app.route('/update/<int:sno>', methods=['GET', 'POST'])
def update(sno):
    if request.method=='POST':
        title=request.form['title']
        desc=request.form['desc']
        todo = Todo.query.filter_by(sno=sno).first()
        todo.title= title
        todo.desc= desc
        db.session.commit()
        return redirect('/home')
    todo = Todo.query.filter_by(sno=sno).first()
    return render_template('update.html', todo=todo )


@app.route('/delete/<int:sno>')
def delete(sno):
    todo = Todo.query.filter_by(sno=sno).first()
    print(f"Trying to delete todo with sno: {sno}")

    if todo is None:
        return f"No todo found with sno {sno}", 404 
    db.session.delete(todo)
    db.session.commit()
    return redirect('/home')

@app.route("/toggle/<int:sno>", methods=['GET', 'POST'])
def toggle_status(sno):
    data = request.get_json()
    completed = data.get("completed", False)

    todo = Todo.query.get_or_404(sno)
    todo.completed = completed  # Update completed status
    db.session.commit()

    return jsonify({
        "message": "Status updated",
        "sno": sno,
        "completed": todo.completed
    })
    
if __name__ == '__main__':
    app.run(debug=True)
