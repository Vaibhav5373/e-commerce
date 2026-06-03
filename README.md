# 🛒 Haegl E-Commerce

A full-featured e-commerce web application built with **Django 6**, featuring product management, cart, wishlist, order tracking, and a REST API with JWT authentication.

---

## ✨ Features

### 👤 User
- Register & Login / Logout
- Browse products
- Add to Cart & Wishlist (with AJAX live updates)
- Update cart quantity or remove items
- Checkout with shipping address & phone number
- View order history & order details

### 🔧 Admin
- Admin dashboard (product count, user count)
- Add, Edit, Delete products
- View all orders
- Update order status & tracking info (Pending → Shipped → Delivered etc.)

### 🔌 REST API (JWT)
| Endpoint | Method | Description |
|---|---|---|
| `/api/login/` | POST | Get JWT access + refresh token |
| `/api/refresh/` | POST | Refresh access token |
| `/api/protected/` | GET | Test JWT auth (requires token) |
| `/api/products/` | GET | List all products |

---

## 🛠️ Tech Stack

- **Backend:** Django 6, Django REST Framework
- **Auth:** JWT via `djangorestframework-simplejwt`
- **Database:** SQLite3 (development)
- **Frontend:** HTML, CSS, JavaScript (AJAX)

---

## 🚀 Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/Vaibhav5373/e-commerce.git
cd e-commerce
```

### 2. Create & activate a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create a superuser (admin)
```bash
python manage.py createsuperuser
```

### 6. Start the server
```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000**

---

## 📁 Project Structure

```
haegl/
├── haegl/               # Project settings, URLs, WSGI
├── new_app/             # Main app
│   ├── models.py        # Product, Cart, Wishlist, Order, OrderItem, CustomUser
│   ├── views.py         # All views (template + API)
│   ├── serializers.py   # DRF serializers
│   ├── urls.py          # URL routes
│   └── templates/       # HTML templates
├── static/              # CSS, JS, images
├── manage.py
└── requirements.txt
```

---

## 🔐 Environment Variables

For production, set these in a `.env` file (never commit it):

```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
```

---

## 📦 Deployment

This project is ready to deploy on **Railway** or **Render**.

See deployment steps below or check the live demo.

---

## 👨‍💻 Author

**Vaibhav** — [github.com/Vaibhav5373](https://github.com/Vaibhav5373)
