# ShopEase – Online Shopping Website

## About the Project
ShopEase is a simple online shopping website developed using Python and Django as part of my CodeAlpha internship project.

It allows users to browse products, add items to their cart, place orders, and view their order history.

## Technologies Used
- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Development Tool:** Visual Studio Code

## Features
1. User Registration
2. User Login and Logout
3. Product Listing
4. Add Products to Cart
5. Update Product Quantities
6. Remove Items from Cart
7. Automatic Total Price Calculation
8. Checkout and Order Placement
9. Order Management through Django Admin
10. Customer Order History

## Project Structure

```text
CodeAlpha_Ecommerce/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── store/
│   ├── migrations/
│   ├── templates/
│   │   └── store/
│   │       ├── home.html
│   │       ├── cart.html
│   │       ├── checkout.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── success.html
│   │       └── order_history.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd CodeAlpha_Ecommerce
```

### 3. Create a Virtual Environment

```bash
py -3.11 -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Django

```bash
python -m pip install django
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

### 8. Open the Website

Visit:

http://127.0.0.1:8000/

## Admin Panel

To access the Django Admin Panel:

```bash
python manage.py createsuperuser
```

Then visit:

http://127.0.0.1:8000/admin/

## Project Objective

The main objective of this project is to understand Django web development, database operations, user authentication, shopping cart functionality, and order management.

## Developed As

**CodeAlpha Internship Project – E-commerce Website**

---

**Thank you for visiting ShopEase!**
