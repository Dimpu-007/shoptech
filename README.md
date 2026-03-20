# ⚡ ShopTech — Online Shopping System
### Final Year Project | Python Flask + HTML/CSS

---

## 📁 Project Structure

```
shoptech/
├── app.py                  ← Flask backend (all routes & logic)
├── requirements.txt        ← Python dependencies
├── templates/
│   ├── base.html           ← Base layout (navbar, footer, flash)
│   ├── index.html          ← Home / Landing page
│   ├── products.html       ← Product listing with category filter
│   ├── product_detail.html ← Single product page
│   ├── cart.html           ← Shopping cart
│   ├── checkout.html       ← Checkout form
│   ├── order_success.html  ← Order confirmation
│   ├── login.html          ← Login page
│   └── register.html       ← Registration page
└── static/
    ├── css/style.css       ← Full dark-modern stylesheet
    └── js/main.js          ← Flash auto-dismiss, UX helpers
```

---

## 🚀 How to Run

**1. Install Python (3.9+)**

**2. Install dependencies:**
```bash
pip install -r requirements.txt
```

**3. Run the app:**
```bash
python app.py
```

**4. Open in browser:**
```
http://127.0.0.1:5000
```

---

## ✅ Features

| Feature              | Details                                       |
|----------------------|-----------------------------------------------|
| 🏠 Home Page         | Hero section, featured products, stats strip  |
| 🛍️ Product Listing   | Category filter, search, product cards        |
| 📄 Product Detail    | Full info, add to cart, related products      |
| 🛒 Shopping Cart     | Qty update, remove, live subtotals            |
| 💳 Checkout          | Shipping + payment form, GST calculation      |
| ✅ Order Success      | Confirmation page with order ID               |
| 👤 Auth              | Register, Login, Logout with session          |
| 🔔 Flash Messages    | Success / error / info toasts                 |

---

## 🛠️ Tech Stack

- **Backend:** Python 3 + Flask
- **Frontend:** HTML5 + CSS3 (no frameworks)
- **Database:** In-memory dict (upgradeable to SQLite/MySQL)
- **Sessions:** Flask session (server-side)

---

## 📌 Notes for Examiner

- Authentication uses Flask sessions (stateless, secure)
- Cart state is stored in server-side session
- Products are stored in-memory — easily replaceable with SQLite using `flask-sqlalchemy`
- All pages are responsive (mobile-friendly)
- Clean MVC-style separation: routes in `app.py`, views in `templates/`, styles in `static/`
