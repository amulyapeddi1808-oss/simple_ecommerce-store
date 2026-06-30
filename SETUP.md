# 🚀 Complete Setup Guide - Simple E-Commerce Store

This guide provides step-by-step instructions to set up and run the Simple E-Commerce Store project on your local machine.

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher** - Download from [python.org](https://www.python.org/downloads/)
- **pip** - Usually comes with Python
- **Git** (optional) - For cloning the repository
- **Text Editor/IDE** - VS Code, PyCharm, Sublime Text, etc.

### Verify Python Installation

Open your terminal/command prompt and run:

```bash
python --version
# or
python3 --version
```

You should see version 3.8 or higher.

---

## 🛠️ Step-by-Step Setup Instructions

### Step 1: Navigate to Project Directory

Open your terminal/command prompt and navigate to the project folder:

```bash
# Navigate to the project directory
cd "path/to/Simple E-commerce store"

# Or if you're already in a parent directory
cd Simple\ E-commerce\ store
```

**Note**: On Windows, use backslashes or forward slashes. Example:
```bash
cd "G:\codealpha internship\Simple E-commerce store"
```

---

### Step 2: Create Virtual Environment

A virtual environment isolates project dependencies from your system Python.

#### On Windows:
```bash
python -m venv venv
```

#### On macOS/Linux:
```bash
python3 -m venv venv
```

**What this does**: Creates a `venv` folder containing the isolated Python environment.

---

### Step 3: Activate Virtual Environment

This command activates the virtual environment. You must do this every time you work on the project.

#### On Windows:
```bash
venv\Scripts\activate
```

#### On macOS/Linux:
```bash
source venv/bin/activate
```

**How to verify**: Your terminal prompt should change to show `(venv)` prefix:
```
(venv) C:\path\to\project>
# or
(venv) user@machine ~/path/to/project $
```

**To deactivate** (when you're done working):
```bash
deactivate
```

---

### Step 4: Install Python Dependencies

Make sure you're in the project directory and virtual environment is activated, then run:

```bash
pip install -r requirements.txt
```

This command installs:
- Django 4.2.7
- Pillow 10.1.0

**Expected output**: You'll see lines like:
```
Collecting Django==4.2.7
Downloading Django-4.2.7-py3-none-any.whl
...
Successfully installed Django-4.2.7 Pillow-10.1.0
```

**To verify installation**:
```bash
pip list
```

You should see Django and Pillow in the list.

---

### Step 5: Create Database

Django uses a database to store all data. We'll create and configure SQLite (which comes with Django).

#### Create Migrations (Convert models to database schema)

```bash
python manage.py makemigrations
```

**Expected output**:
```
Migrations for 'store':
  store/migrations/0001_initial.py
    - Create model Category
    - Create model Product
    - Create model Cart
    - Create model CartItem
    - Create model Order
    - Create model OrderItem
```

#### Apply Migrations (Create tables in database)

```bash
python manage.py migrate
```

**Expected output**:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, store
Running migrations:
  Applying store.0001_initial... OK
  ...
```

**What this does**: Creates `db.sqlite3` file with all necessary database tables.

---

### Step 6: Create Admin (Superuser) Account

The superuser account allows you to access the admin panel and manage products, orders, etc.

```bash
python manage.py createsuperuser
```

You'll be prompted to enter:

1. **Username**: 
   ```
   Username: admin
   ```
   (Or use any username you prefer)

2. **Email**:
   ```
   Email address: admin@example.com
   ```
   (Or use your email)

3. **Password**:
   ```
   Password: 
   ```
   (Enter a secure password - it won't show as you type)

4. **Password confirmation**:
   ```
   Password (again):
   ```
   (Re-enter the password)

5. **Success message**:
   ```
   Superuser created successfully.
   ```

**Remember these credentials** - you'll use them to login to the admin panel.

---

### Step 7: Run Development Server

This starts the application and makes it accessible in your browser.

```bash
python manage.py runserver
```

**Expected output**:
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
December 30, 2024 - 10:00:00
Django version 4.2.7, using settings 'ecommerce_store.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

---

### Step 8: Access the Application

Open your web browser and navigate to:

- **Homepage**: `http://127.0.0.1:8000/`
- **Admin Panel**: `http://127.0.0.1:8000/admin/`
- **Products**: `http://127.0.0.1:8000/products/`
- **Cart**: `http://127.0.0.1:8000/cart/`

**Login to Admin Panel**:
1. Go to `http://127.0.0.1:8000/admin/`
2. Enter your superuser credentials
3. Click "Log in"

---

## 📝 Adding Sample Products

To add sample products for testing:

### Via Admin Panel (Easy)

1. Login to admin panel: `http://127.0.0.1:8000/admin/`
2. Click **"+ Add"** next to **Categories**
3. Enter a category name (e.g., "Electronics", "Books", "Clothing")
4. Click **"Save"**
5. Now click **"+ Add"** next to **Products**
6. Fill in product details:
   - **Name**: Product name
   - **Description**: Product description
   - **Category**: Select from dropdown
   - **Price**: Enter price (e.g., 999.99)
   - **Discount**: Enter discount percentage (e.g., 10)
   - **Stock**: Enter available quantity
   - **Image**: Upload a product image
   - **Is Featured**: Check if you want it on homepage
7. Click **"Save"**

### Via Django Shell (Advanced)

```bash
python manage.py shell
```

Then in the Python shell:

```python
from store.models import Category, Product
from django.core.files.base import ContentFile

# Create category
category = Category.objects.create(name="Electronics", description="Electronic items")

# Create product
product = Product.objects.create(
    name="Laptop",
    description="High-performance laptop",
    category=category,
    price=50000,
    discount=10,
    stock=5,
    is_featured=True
)

exit()
```

---

## 🧪 Testing the Application

### Test Registration & Login

1. Go to `http://127.0.0.1:8000/register/`
2. Create a new account with:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `TestPass123` (must have uppercase, number, 8+ chars)
3. Login at `http://127.0.0.1:8000/login/`

### Test Product Browsing

1. Go to `http://127.0.0.1:8000/products/`
2. Filter by category
3. Search for products
4. Click product to see details

### Test Shopping Cart

1. Login to your account
2. Go to a product detail page
3. Set quantity and click "Add to Cart"
4. Go to `http://127.0.0.1:8000/cart/`
5. Update quantities or remove items

### Test Checkout

1. From cart, click "Proceed to Checkout"
2. Fill in delivery information
3. Select payment method
4. Click "Place Order"
5. See order confirmation

---

## 🛑 Stopping the Server

To stop the development server, press:

```bash
CTRL + C  # On Windows, macOS, and Linux
```

Or use the keyboard shortcut shown in the terminal.

---

## 📂 Project Structure Reference

```
Simple E-commerce store/
├── manage.py                 # Main Django management script
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
├── SETUP.md                 # This file
│
├── ecommerce_store/         # Project configuration
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL routing
│   └── ...
│
├── store/                   # Main application
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Form classes
│   ├── urls.py              # App URL routing
│   ├── admin.py             # Admin configuration
│   ├── templates/           # HTML templates
│   ├── static/              # CSS, JavaScript, images
│   └── migrations/          # Database migrations
│
├── media/                   # User uploaded files (product images)
├── venv/                    # Virtual environment (created by you)
└── db.sqlite3               # Database file (created by migrations)
```

---

## ⚙️ Important Commands Reference

### Project Management

```bash
# Start development server
python manage.py runserver

# Start on specific port
python manage.py runserver 8001

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Open Django shell
python manage.py shell

# Collect static files (for production)
python manage.py collectstatic

# Run tests
python manage.py test

# Check for issues
python manage.py check
```

### Virtual Environment

```bash
# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Deactivate
deactivate

# List installed packages
pip list

# Install package
pip install package_name

# Uninstall package
pip uninstall package_name
```

---

## 🐛 Troubleshooting

### Issue: "python: command not found"
**Solution**: 
- Python not installed or not in PATH
- Try `python3` instead
- Add Python to system PATH

### Issue: "No module named 'django'"
**Solution**:
- Activate virtual environment: `venv\Scripts\activate`
- Reinstall packages: `pip install -r requirements.txt`

### Issue: "No such table: store_product"
**Solution**:
- Run migrations: `python manage.py migrate`

### Issue: "Port 8000 already in use"
**Solution**:
- Use different port: `python manage.py runserver 8001`
- Or kill the process using port 8000

### Issue: Images not showing
**Solution**:
- Ensure media folder exists: `media/products/`
- Check file permissions
- Upload new product image from admin

### Issue: "SyntaxError: invalid syntax"
**Solution**:
- Ensure Python version is 3.8+
- Check file encoding (should be UTF-8)
- Review code for syntax errors

### Issue: "CSRF token missing"
**Solution**:
- Ensure `{% csrf_token %}` in form templates
- Clear browser cookies and cache
- Restart development server

---

## 🔐 Security Notes for Production

Before deploying to production:

1. **Change SECRET_KEY** in `settings.py`
2. **Set DEBUG = False** in `settings.py`
3. **Update ALLOWED_HOSTS** with your domain
4. **Use PostgreSQL** instead of SQLite
5. **Set up HTTPS** and SSL certificate
6. **Use environment variables** for sensitive data
7. **Implement proper authentication** for admin
8. **Regular security updates** for Django and dependencies

---

## 📚 Additional Resources

- **Django Documentation**: https://docs.djangoproject.com/
- **Bootstrap Documentation**: https://getbootstrap.com/docs/
- **Python Documentation**: https://docs.python.org/3/
- **MDN Web Docs**: https://developer.mozilla.org/

---

## ✅ Checklist

- [ ] Python installed and working
- [ ] Project directory set up
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] Database migrations created
- [ ] Migrations applied
- [ ] Superuser created
- [ ] Development server running
- [ ] Can access homepage
- [ ] Can login to admin panel
- [ ] Sample products added
- [ ] Can browse products
- [ ] Can register new user
- [ ] Can add items to cart
- [ ] Can place order

---

## 🎉 You're Ready!

Congratulations! Your e-commerce store is now set up and running. Start exploring and customizing your application!

If you encounter any issues, refer to the Troubleshooting section or check the main README.md file.

**Happy coding! 🚀**
