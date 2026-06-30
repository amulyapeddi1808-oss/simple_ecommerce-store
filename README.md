# Simple E-Commerce Store

A beginner-friendly, professional e-commerce store built with Django, HTML5, CSS3, JavaScript, and Bootstrap 5. This project is perfect for learning full-stack web development and is suitable for internship submissions.

## 🎯 Project Overview

This e-commerce store provides a complete shopping experience with user authentication, product browsing, shopping cart management, and order placement functionality. The application features a clean, responsive design that works seamlessly across desktop, tablet, and mobile devices.

## ✨ Features

### User Authentication
- User registration with password validation
- Secure login/logout functionality
- Email and username login support
- Password strength requirements (minimum 8 characters, uppercase, number)

### Product Management
- Display all products with images
- Product categories with filtering
- Product search functionality
- Product details page with description
- Stock availability display
- Discount badges on discounted products
- Out of stock badges

### Shopping Cart
- Add products to cart
- Update product quantities
- Remove items from cart
- View cart summary
- Calculate subtotal and total

### Checkout & Orders
- Checkout form with delivery information validation
- Multiple payment methods (Cash on Delivery, Card, UPI)
- Order confirmation page
- Order details display
- Order item history

### Admin Panel
- Manage products (add, edit, delete)
- Manage categories
- Manage orders and order status
- User management
- Stock management
- Order tracking

### Design Features
- Modern responsive UI
- Bootstrap 5 styling
- Professional color palette
- Smooth animations and transitions
- Hover effects on cards and buttons
- Mobile-first design

## 🛠️ Technologies Used

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Custom styling and animations
- **Bootstrap 5** - Responsive design framework
- **JavaScript** - Interactive functionality and validations

### Backend
- **Python** - Programming language
- **Django 4.2.7** - Web framework
- **SQLite** - Database

### Media
- **Pillow** - Image processing library

## 📁 Project Structure

```
Simple E-commerce store/
│
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── README.md                    # This file
│
├── ecommerce_store/            # Main project configuration
│   ├── __init__.py
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
│
├── store/                       # Main application
│   ├── migrations/             # Database migrations
│   ├── templates/              # HTML templates
│   │   ├── base.html           # Base template with navbar & footer
│   │   ├── index.html          # Homepage
│   │   ├── products.html       # Product listing page
│   │   ├── product_detail.html # Product details page
│   │   ├── cart.html           # Shopping cart page
│   │   ├── checkout.html       # Checkout page
│   │   ├── order_success.html  # Order confirmation
│   │   ├── register.html       # User registration
│   │   ├── login.html          # User login
│   │   ├── 404.html            # 404 error page
│   │   └── 500.html            # 500 error page
│   │
│   ├── static/                 # Static files
│   │   ├── css/
│   │   │   └── style.css       # Custom CSS styles
│   │   ├── js/
│   │   │   └── script.js       # Custom JavaScript
│   │   └── images/             # Static images
│   │
│   ├── __init__.py
│   ├── models.py               # Database models
│   ├── views.py                # View functions
│   ├── forms.py                # Form classes
│   ├── urls.py                 # App URL patterns
│   ├── admin.py                # Admin configuration
│   └── apps.py                 # App configuration
│
├── media/                       # User uploaded files
│   └── products/               # Product images
│
└── db.sqlite3                  # SQLite database (created after migrations)
```

## 📊 Database Models

### 1. Category
- `name` - Category name
- `description` - Category description
- `created_at` - Creation timestamp

### 2. Product
- `name` - Product name
- `description` - Product description
- `category` - Foreign key to Category
- `price` - Product price
- `discount` - Discount percentage
- `stock` - Available stock
- `image` - Product image
- `is_featured` - Featured product flag
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### 3. Cart
- `user` - Foreign key to User
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### 4. CartItem
- `cart` - Foreign key to Cart
- `product` - Foreign key to Product
- `quantity` - Item quantity
- `added_at` - Addition timestamp

### 5. Order
- `user` - Foreign key to User
- `order_id` - Unique order identifier
- `customer_name` - Customer name
- `email` - Customer email
- `phone` - Customer phone
- `address` - Delivery address
- `city` - City
- `state` - State
- `pincode` - Pincode
- `total_price` - Total order price
- `payment_method` - Payment method (COD/Card/UPI)
- `status` - Order status (Pending/Processing/Shipped/Delivered/Cancelled)
- `created_at` - Order creation timestamp
- `updated_at` - Last update timestamp

### 6. OrderItem
- `order` - Foreign key to Order
- `product` - Foreign key to Product
- `quantity` - Item quantity
- `price` - Item price at time of order

## 🚀 Installation & Setup

### Step 1: Clone or Download the Project

```bash
# If cloning from repository
git clone <repository-url>
cd "Simple E-commerce store"
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv venv

# On macOS/Linux
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Create Database

```bash
# Create migrations for models
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

When prompted, enter:
- Username: `admin` (or your choice)
- Email: `admin@example.com` (or your email)
- Password: Enter a secure password
- Password confirmation: Re-enter the password

### Step 7: Collect Static Files (Optional, required for production)

```bash
python manage.py collectstatic --noinput
```

### Step 8: Run Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## 🎮 How to Use

### Accessing the Application

1. **Homepage**: `http://127.0.0.1:8000/`
   - View featured and latest products
   - Browse categories
   - Search for products

2. **Products Page**: `http://127.0.0.1:8000/products/`
   - View all products
   - Filter by category
   - Search products

3. **Product Details**: Click "View Details" on any product card
   - View full product information
   - See related products
   - Add to cart

4. **Shopping Cart**: `http://127.0.0.1:8000/cart/`
   - View cart items
   - Update quantities
   - Remove items
   - Proceed to checkout

5. **Checkout**: `http://127.0.0.1:8000/checkout/`
   - Enter delivery information
   - Select payment method
   - Place order

6. **Admin Panel**: `http://127.0.0.1:8000/admin/`
   - Login with superuser credentials
   - Manage products, categories, orders, users

### User Registration & Login

1. **Register**: Click "Register" in the navbar
   - Enter username, email, password
   - Password must contain: uppercase letter, number, 8+ characters

2. **Login**: Click "Login" in the navbar
   - Enter username/email and password
   - Click "Sign In"

3. **Add to Cart**: 
   - Must be logged in to add products to cart
   - Set quantity and click "Add to Cart"

4. **Checkout**:
   - Go to cart
   - Click "Proceed to Checkout"
   - Fill in delivery details
   - Select payment method
   - Click "Place Order"

## 🔧 Configuration

### Settings.py Configuration

The `ecommerce_store/settings.py` file contains important configuration:

- **DEBUG**: Set to `True` for development, `False` for production
- **ALLOWED_HOSTS**: Add your domain names here
- **DATABASES**: Database configuration
- **INSTALLED_APPS**: Registered Django apps
- **STATIC_URL**: Static files URL
- **MEDIA_URL**: Media files URL
- **MEDIA_ROOT**: Media files directory

### Adding Sample Products

1. Go to Admin Panel: `http://127.0.0.1:8000/admin/`
2. Login with superuser account
3. Click "Categories" and add categories
4. Click "Products" and add products with:
   - Name, description, category
   - Price, discount percentage, stock
   - Upload product image

## 📝 Important Notes

### Development Mode
- DEBUG = True (enabled for development)
- SQLite database is used (suitable for development/learning)
- Static and media files served by Django in development

### Production Deployment
Before deploying to production:
1. Set `DEBUG = False` in settings.py
2. Change `SECRET_KEY` to a random, secure key
3. Set `ALLOWED_HOSTS` to your domain
4. Use a production database (PostgreSQL recommended)
5. Use a production web server (Gunicorn + Nginx)
6. Configure static and media file serving
7. Enable HTTPS
8. Set up environment variables for sensitive data

## 🧪 Testing

### Test User Accounts
You can create test accounts through the registration page to test the checkout flow.

### Admin Testing
1. Login to admin panel
2. Add test products with various prices and discounts
3. Test product filtering and search
4. Create test orders

## 📱 Browser Compatibility

Tested and working on:
- ✅ Chrome (Latest)
- ✅ Firefox (Latest)
- ✅ Safari (Latest)
- ✅ Edge (Latest)
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## 🎨 Customization

### Changing Colors
Edit `store/static/css/style.css` and modify CSS variables:
```css
:root {
    --primary-color: #007bff;
    --success-color: #28a745;
    --danger-color: #dc3545;
}
```

### Adding New Features
1. Update models in `store/models.py`
2. Run migrations: `python manage.py makemigrations` and `python manage.py migrate`
3. Create views in `store/views.py`
4. Add URLs in `store/urls.py`
5. Create templates in `store/templates/`

### Modifying Templates
All templates are in `store/templates/` and extend from `base.html`. Modify HTML and Bootstrap classes as needed.

## 🐛 Troubleshooting

### Issue: "No such table" error
**Solution**: Run migrations
```bash
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: Collect static files
```bash
python manage.py collectstatic --noinput
```

### Issue: Image uploads not working
**Solution**: Ensure `media/` folder exists and has write permissions

### Issue: CSRF verification failed
**Solution**: Make sure CSRF token is included in forms (Django template tag `{% csrf_token %}`)

### Issue: "Port already in use"
**Solution**: Run on different port
```bash
python manage.py runserver 8001
```

## 🚢 Deployment

### Deploy to Heroku

1. Install Heroku CLI
2. Create `Procfile`:
   ```
   web: gunicorn ecommerce_store.wsgi
   ```
3. Create `runtime.txt`:
   ```
   python-3.11.6
   ```
4. Push to Heroku:
   ```bash
   heroku create your-app-name
   git push heroku main
   heroku run python manage.py migrate
   heroku run python manage.py createsuperuser
   ```

### Deploy to PythonAnywhere

1. Create account at pythonywhere.com
2. Upload files via Web UI or Git
3. Set up virtualenv
4. Configure web app settings
5. Set DEBUG = False

## 📚 Learning Resources

- [Django Official Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [Python Official Documentation](https://docs.python.org/3/)
- [MDN Web Docs](https://developer.mozilla.org/)

## 🔐 Security Considerations

- Never commit `db.sqlite3` or `.env` files to version control
- Change SECRET_KEY in production
- Use environment variables for sensitive data
- Implement HTTPS in production
- Validate all user inputs
- Use Django's built-in security features (CSRF protection, etc.)
- Keep Django and dependencies updated

## 📈 Future Enhancements

- [ ] Payment gateway integration (Stripe, Razorpay)
- [ ] Email notifications for orders
- [ ] Order tracking system
- [ ] Product reviews and ratings
- [ ] Wishlist functionality
- [ ] Advanced search filters
- [ ] Recommendation engine
- [ ] Admin dashboard analytics
- [ ] Multi-language support
- [ ] Two-factor authentication

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💼 Author

Created as a beginner-friendly e-commerce project for learning full-stack web development with Django.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📞 Support

For issues, questions, or suggestions:
- Create an issue in the repository
- Contact: support@eshop.com
- Phone: +1-800-123-4567

## ✅ Checklist for Internship Submission

- [x] Project setup and configuration
- [x] Database models designed and implemented
- [x] User authentication system
- [x] Product browsing and search
- [x] Shopping cart functionality
- [x] Order management
- [x] Admin panel
- [x] Responsive design (mobile, tablet, desktop)
- [x] Form validation
- [x] Error handling (404, 500 pages)
- [x] Code comments and documentation
- [x] Professional UI/UX
- [x] Complete README

---

**Last Updated**: 2024
**Version**: 1.0.0
**Status**: Ready for Production Learning
