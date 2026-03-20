from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'shoptech_secret_key_2024'

# ── In-memory "database" (replace with SQLite/MySQL for production) ──────────
USERS = {}  # { username: { password, email } }

PRODUCTS = [
    {"id": 1, "name": "Sony WH-1000XM5", "category": "Audio", "price": 34999, "rating": 4.8, "reviews": 2341, "badge": "Best Seller", "desc": "Industry-leading noise cancellation with 30-hour battery life and premium sound quality.", "img": "headphones1"},
    {"id": 2, "name": "Samsung 4K OLED Monitor", "category": "Displays", "price": 89999, "rating": 4.7, "reviews": 987, "badge": "New", "desc": "27-inch 4K OLED panel with 144Hz refresh rate, perfect for gaming and creative work.", "img": "monitor1"},
    {"id": 3, "name": "Apple AirPods Pro (2nd Gen)", "category": "Audio", "price": 24999, "rating": 4.9, "reviews": 5678, "badge": "Top Rated", "desc": "Active noise cancellation, adaptive audio, and up to 30 hours total battery with case.", "img": "earbuds1"},
    {"id": 4, "name": "Logitech MX Master 3S", "category": "Peripherals", "price": 8999, "rating": 4.7, "reviews": 3210, "badge": "", "desc": "Ultra-fast MagSpeed scroll, 8K DPI sensor, and silent clicks for peak productivity.", "img": "mouse1"},
    {"id": 5, "name": "Keychron Q1 Pro", "category": "Peripherals", "price": 12999, "rating": 4.6, "reviews": 1543, "badge": "Popular", "desc": "Wireless QMK/VIA mechanical keyboard with gasket mount and premium build quality.", "img": "keyboard1"},
    {"id": 6, "name": "GoPro HERO12 Black", "category": "Cameras", "price": 39999, "rating": 4.8, "reviews": 2109, "badge": "", "desc": "5.3K video, HyperSmooth 6.0 stabilization, and waterproof to 10m without a case.", "img": "camera1"},
    {"id": 7, "name": "Anker PowerBank 26800mAh", "category": "Power", "price": 4499, "rating": 4.5, "reviews": 8901, "badge": "Best Value", "desc": "Triple USB-C output with 65W PD fast charging. Powers laptops, phones, and tablets.", "img": "powerbank1"},
    {"id": 8, "name": "Raspberry Pi 5 (8GB)", "category": "Computing", "price": 7999, "rating": 4.9, "reviews": 432, "badge": "New", "desc": "2-3x faster than Pi 4, PCIe 2.0 connector, and improved I/O for makers and developers.", "img": "pi1"},
]

# ── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def home():
    featured = PRODUCTS[:4]
    return render_template('index.html', products=featured)

@app.route('/products')
def products():
    category = request.args.get('category', 'All')
    search = request.args.get('search', '').lower()
    filtered = PRODUCTS
    if category != 'All':
        filtered = [p for p in filtered if p['category'] == category]
    if search:
        filtered = [p for p in filtered if search in p['name'].lower() or search in p['desc'].lower()]
    categories = ['All'] + sorted(set(p['category'] for p in PRODUCTS))
    return render_template('products.html', products=filtered, categories=categories, selected=category, search=search)

@app.route('/product/<int:pid>')
def product_detail(pid):
    product = next((p for p in PRODUCTS if p['id'] == pid), None)
    if not product:
        return redirect(url_for('products'))
    related = [p for p in PRODUCTS if p['category'] == product['category'] and p['id'] != pid][:3]
    return render_template('product_detail.html', product=product, related=related)

@app.route('/cart')
def cart():
    cart_items = session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart_items.items():
        p = next((x for x in PRODUCTS if x['id'] == int(pid)), None)
        if p:
            subtotal = p['price'] * qty
            total += subtotal
            items.append({**p, 'qty': qty, 'subtotal': subtotal})
    return render_template('cart.html', items=items, total=total)

@app.route('/add_to_cart/<int:pid>', methods=['POST'])
def add_to_cart(pid):
    cart = session.get('cart', {})
    qty = int(request.form.get('qty', 1))
    cart[str(pid)] = cart.get(str(pid), 0) + qty
    session['cart'] = cart
    flash(f'Item added to cart!', 'success')
    return redirect(request.referrer or url_for('products'))

@app.route('/remove_from_cart/<int:pid>')
def remove_from_cart(pid):
    cart = session.get('cart', {})
    cart.pop(str(pid), None)
    session['cart'] = cart
    return redirect(url_for('cart'))

@app.route('/update_cart', methods=['POST'])
def update_cart():
    cart = session.get('cart', {})
    for key, val in request.form.items():
        if key.startswith('qty_'):
            pid = key.replace('qty_', '')
            try:
                qty = int(val)
                if qty <= 0:
                    cart.pop(pid, None)
                else:
                    cart[pid] = qty
            except ValueError:
                pass
    session['cart'] = cart
    return redirect(url_for('cart'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        session['cart'] = {}
        flash('Order placed successfully! Thank you for shopping with ShopTech.', 'success')
        return redirect(url_for('order_success'))
    cart_items = session.get('cart', {})
    items, total = [], 0
    for pid, qty in cart_items.items():
        p = next((x for x in PRODUCTS if x['id'] == int(pid)), None)
        if p:
            subtotal = p['price'] * qty
            total += subtotal
            items.append({**p, 'qty': qty, 'subtotal': subtotal})
    return render_template('checkout.html', items=items, total=total)

@app.route('/order-success')
def order_success():
    return render_template('order_success.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = USERS.get(username)
        if user and user['password'] == password:
            session['user'] = username
            flash(f'Welcome back, {username}!', 'success')
            return redirect(url_for('home'))
        flash('Invalid username or password.', 'error')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm', '')
        if username in USERS:
            flash('Username already taken.', 'error')
        elif password != confirm:
            flash('Passwords do not match.', 'error')
        elif len(password) < 6:
            flash('Password must be at least 6 characters.', 'error')
        else:
            USERS[username] = {'password': password, 'email': email}
            session['user'] = username
            flash(f'Account created! Welcome, {username}!', 'success')
            return redirect(url_for('home'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))

@app.context_processor
def inject_cart_count():
    cart = session.get('cart', {})
    count = sum(cart.values())
    user = session.get('user')
    return dict(cart_count=count, current_user=user)
s
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
