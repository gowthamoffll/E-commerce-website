# Maison — Django E-Commerce

A fully functioning e-commerce website built with Django.

## Quick Start

```bash
cd ecommerce
pip install django pillow
python manage.py runserver
```

Visit: http://127.0.0.1:8000

## Admin Panel
URL: http://127.0.0.1:8000/admin
Username: `admin`  
Password: `admin123`

## Features
- Product catalog with categories, search & filtering
- Product detail pages with related products
- Shopping cart (session-based for guests, user-linked for logged-in)
- Full checkout flow with shipping address
- Order tracking with status updates
- User registration, login & profile
- Django Admin for managing products, orders & users
- Sale prices with discount % badges
- Stock management
- 14 sample products across 6 categories pre-loaded

## Project Structure
```
ecommerce/
├── core/          # Settings & main URLs
├── store/         # Products & categories
├── cart/          # Cart & cart items
├── orders/        # Checkout & orders
├── accounts/      # Auth (register/login)
├── templates/     # All HTML templates
└── static/css/    # Stylesheet
```

## Pages
| URL | Description |
|-----|-------------|
| `/` | Homepage with hero, categories, featured & new arrivals |
| `/products/` | Full product listing with sidebar filters |
| `/product/<slug>/` | Product detail page |
| `/category/<slug>/` | Category filtered listing |
| `/cart/` | Shopping cart |
| `/orders/checkout/` | Checkout form |
| `/orders/my-orders/` | User order history |
| `/accounts/login/` | Login |
| `/accounts/register/` | Register |
| `/admin/` | Django Admin |
