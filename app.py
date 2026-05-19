import random
from flask import Flask, render_template, request, redirect
import sqlite3
app = Flask(__name__)

# Create Database Table
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS foods(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    image TEXT,
    category TEXT
)
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT,
    phone TEXT
)
''')
cursor.execute('''
CREATE TABLE IF NOT EXISTS foods(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    image TEXT,
    category TEXT
)
''')

conn.commit()
conn.close()


@app.route('/')
def home():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM foods")

    foods = cursor.fetchall()

    conn.close()

    return render_template('index.html', foods=foods)


@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            return "Login Successful!"
        else:
            return "Invalid Username or Password"

    return render_template('login.html')
@app.route('/cart')
def cart():
    return render_template('cart.html')
@app.route('/order', methods=['GET', 'POST'])
def order():

    if request.method == 'POST':

        name = request.form['name']
        address = request.form['address']
        phone = request.form['phone']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO orders(name, address, phone) VALUES(?, ?, ?)",
            (name, address, phone)
        )

        conn.commit()
        conn.close()

        return "Order Placed Successfully!"

    return render_template('order.html')
@app.route('/admin')
def admin():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT name, address, phone FROM orders")

    orders = cursor.fetchall()

    conn.close()

    return render_template('admin.html', orders=orders)
@app.route('/add_food', methods=['GET','POST'])
def add_food():

    if request.method == 'POST':

        name = request.form['name']
        price = request.form['price']
        image = request.form['image']
        category = request.form['category']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO foods(name,price,image,category) VALUES(?,?,?,?)",
            (name,price,image,category)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_food.html')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(username, password) VALUES(?, ?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return "Registration Successful!"

    return render_template('register.html')
@app.route('/delete_food/<int:id>')
def delete_food(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM foods WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')
@app.route('/payment')
def payment():
    return render_template('payment.html')
@app.route('/success')
def success():

    order_id = random.randint(10000,99999)

    return render_template('success.html', order_id=order_id)
@app.route('/admin_orders')
def admin_orders():

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")

    orders = cursor.fetchall()

    conn.close()

    return render_template('admin_orders.html', orders=orders)
@app.route('/update_status/<int:id>/<status>')
def update_status(id, status):

    conn = sqlite3.connect('database.db')

    cursor = conn.cursor()

    cursor.execute(
        "UPDATE orders SET status=? WHERE id=?",
        (status, id)
    )

    conn.commit()

    conn.close()

    return redirect('/admin_orders')
if __name__ == '__main__':
    app.run(debug=True)