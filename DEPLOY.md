# 🚀 Deployment Guide - Simple E-Commerce Store

This guide provides instructions for deploying the Simple E-Commerce Store to production environments.

## ⚠️ Pre-Deployment Checklist

Before deploying, ensure you've completed these steps:

- [ ] All tests pass locally
- [ ] No DEBUG mode enabled
- [ ] All static files collected
- [ ] Database migrations applied
- [ ] Admin account created
- [ ] Environment variables configured
- [ ] SECRET_KEY changed
- [ ] ALLOWED_HOSTS configured
- [ ] HTTPS/SSL certificate obtained
- [ ] Database backups configured

---

## 🌐 Deploying to Heroku

Heroku is a popular platform for deploying Django applications with minimal configuration.

### Prerequisites

1. Create a Heroku account at [heroku.com](https://www.heroku.com/)
2. Install Heroku CLI from [heroku.com/cli](https://devcenter.heroku.com/articles/heroku-cli)

### Step 1: Create Required Files

#### Create `Procfile` in project root:

```
web: gunicorn ecommerce_store.wsgi
```

#### Create `runtime.txt` in project root:

```
python-3.11.6
```

#### Update `requirements.txt` to include production dependencies:

```bash
pip install gunicorn psycopg2-binary whitenoise
pip freeze > requirements.txt
```

### Step 2: Update Django Settings

Edit `ecommerce_store/settings.py`:

```python
# At the top
import dj_database_url
import os
from pathlib import Path

# ... existing code ...

# Set DEBUG based on environment
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

# Update ALLOWED_HOSTS
ALLOWED_HOSTS = ['yourdomain.herokuapp.com', 'www.yourdomain.herokuapp.com']

# Add whitenoise for static files
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Add this
    'django.contrib.sessions.middleware.SessionMiddleware',
    # ... rest of middleware
]

# Static files configuration for production
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Database configuration for Heroku
DATABASES = {
    'default': dj_database_url.config(default='sqlite:///db.sqlite3')
}

# Security settings for production
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    'default-src': ("'self'",),
}
```

### Step 3: Initialize Git Repository

```bash
# Initialize git
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit for Heroku deployment"
```

### Step 4: Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create your-app-name

# Set environment variables
heroku config:set SECRET_KEY="your-secret-key-here"
heroku config:set DEBUG="False"

# Push to Heroku
git push heroku main

# Run migrations
heroku run python manage.py migrate

# Create superuser
heroku run python manage.py createsuperuser

# Collect static files
heroku run python manage.py collectstatic --noinput

# Open application
heroku open
```

### Heroku PostgreSQL Database (Optional)

```bash
# Add PostgreSQL addon
heroku addons:create heroku-postgresql:hobby-dev

# The DATABASE_URL will be set automatically
# Migrations will work with the new database
```

### View Heroku Logs

```bash
heroku logs --tail
```

---

## 🐧 Deploying to PythonAnywhere

PythonAnywhere is another popular platform for Python web applications.

### Step 1: Create Account

1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com/)
2. Verify your email

### Step 2: Upload Project

#### Option A: Upload ZIP file

1. Compress project folder
2. Login to PythonAnywhere
3. Go to "Files" tab
4. Upload ZIP file
5. Extract files

#### Option B: Use Git

1. Go to "Console" tab
2. Run:
```bash
git clone <your-repository-url>
```

### Step 3: Create Virtual Environment

In PythonAnywhere console:

```bash
cd mysite
mkvirtualenv --python=/usr/bin/python3.9 myenv
pip install -r requirements.txt
```

### Step 4: Configure Web App

1. Go to "Web" tab
2. Add new web app
3. Select "Django"
4. Point to your project location
5. Configure WSGI file

### Step 5: Configure Database

Edit WSGI configuration to use PostgreSQL if needed.

### Step 6: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 7: Set Environment Variables

In PythonAnywhere web app settings, add environment variables:
```
SECRET_KEY = your-secret-key-here
DEBUG = False
```

---

## 🌍 Deploying to AWS

### Step 1: Create EC2 Instance

1. Sign up for AWS
2. Create EC2 instance (Ubuntu 20.04 or similar)
3. Configure security groups

### Step 2: Connect to Instance

```bash
ssh -i your-key.pem ubuntu@your-instance-ip
```

### Step 3: Install Dependencies

```bash
# Update system
sudo apt update
sudo apt upgrade -y

# Install Python and pip
sudo apt install python3-pip python3-venv -y

# Install nginx
sudo apt install nginx -y

# Install PostgreSQL
sudo apt install postgresql postgresql-contrib -y
```

### Step 4: Deploy Application

```bash
# Clone repository
git clone <your-repository-url>
cd Simple\ E-commerce\ store

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn

# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate
python manage.py createsuperuser
```

### Step 5: Configure Gunicorn

Create `/home/ubuntu/ecommerce/gunicorn_config.py`:

```python
import multiprocessing

bind = "127.0.0.1:8000"
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
max_requests = 1000
timeout = 30
```

### Step 6: Configure Nginx

Edit `/etc/nginx/sites-available/default`:

```nginx
upstream gunicorn {
    server 127.0.0.1:8000;
}

server {
    listen 80 default_server;
    listen [::]:80 default_server;

    server_name _;

    client_max_body_size 10M;

    location /static/ {
        alias /home/ubuntu/ecommerce/staticfiles/;
    }

    location /media/ {
        alias /home/ubuntu/ecommerce/media/;
    }

    location / {
        proxy_pass http://gunicorn;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Restart Nginx:
```bash
sudo systemctl restart nginx
```

### Step 7: Create Systemd Service

Create `/etc/systemd/system/gunicorn.service`:

```ini
[Unit]
Description=Gunicorn service for ecommerce store
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/ecommerce
ExecStart=/home/ubuntu/ecommerce/venv/bin/gunicorn \
    --config /home/ubuntu/ecommerce/gunicorn_config.py \
    ecommerce_store.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable gunicorn
sudo systemctl start gunicorn
```

---

## 📱 Deploying to Vercel (Frontend Only)

If you want to separate frontend and API:

### Step 1: Export as API

Configure Django to serve only API endpoints.

### Step 2: Deploy to Vercel

Follow Vercel documentation for deploying Next.js or static sites.

---

## 🔒 Production Checklist

### Security

- [ ] HTTPS/SSL configured
- [ ] DEBUG = False
- [ ] SECRET_KEY changed and strong
- [ ] ALLOWED_HOSTS configured correctly
- [ ] CSRF_TRUSTED_ORIGINS configured
- [ ] SECURE_SSL_REDIRECT = True
- [ ] SESSION_COOKIE_SECURE = True
- [ ] CSRF_COOKIE_SECURE = True
- [ ] X-Frame-Options configured
- [ ] Content Security Policy set

### Performance

- [ ] Static files collected
- [ ] Database indexed
- [ ] Caching configured
- [ ] CDN configured (optional)
- [ ] Gzip compression enabled
- [ ] Database optimized

### Monitoring

- [ ] Error tracking (Sentry recommended)
- [ ] Performance monitoring
- [ ] Log aggregation
- [ ] Uptime monitoring
- [ ] Database backups

### Maintenance

- [ ] Regular Django updates
- [ ] Regular dependency updates
- [ ] Regular security audits
- [ ] Backup strategy
- [ ] Disaster recovery plan

---

## 📊 Monitoring Production

### Set Up Error Tracking (Sentry)

1. Sign up at [sentry.io](https://sentry.io/)
2. Install: `pip install sentry-sdk`
3. Add to settings.py:

```python
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

sentry_sdk.init(
    dsn="your-sentry-dsn",
    integrations=[DjangoIntegration()],
    traces_sample_rate=1.0,
    send_default_pii=False
)
```

### Enable Logging

Add to settings.py:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': 'debug.log',
        },
    },
    'root': {
        'handlers': ['file'],
        'level': 'INFO',
    },
}
```

---

## 🔄 Continuous Integration/Deployment

### GitHub Actions

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Heroku
        uses: akhileshns/heroku-deploy@v3.12.12
        with:
          heroku_api_key: ${{secrets.HEROKU_API_KEY}}
          heroku_app_name: "your-app-name"
          heroku_email: "your-email@example.com"
```

---

## 📈 Scaling Recommendations

### For Small Traffic (< 1000 daily users)
- Heroku free tier or hobby-dev
- SQLite or small PostgreSQL instance
- Single dyno

### For Medium Traffic (1000-100k daily users)
- Heroku Standard or Professional
- PostgreSQL Standard or Premium
- Multiple dynos with load balancing
- Redis for caching

### For Large Traffic (> 100k daily users)
- Dedicated servers (AWS, DigitalOcean, etc.)
- PostgreSQL with replication
- Redis cluster
- CDN for static files
- Database read replicas

---

## 🆘 Troubleshooting

### 502 Bad Gateway (Heroku)
- Check app logs: `heroku logs --tail`
- Restart dyno: `heroku restart`

### Static Files Not Loading
- Run: `python manage.py collectstatic --noinput`
- Check STATIC_ROOT and STATIC_URL
- Verify web server configuration

### Database Connection Error
- Check DATABASE_URL environment variable
- Verify database is running
- Check security groups/firewalls

### Memory Issues
- Increase dyno size
- Optimize database queries
- Implement caching

---

## 📚 Additional Resources

- [Django Deployment Documentation](https://docs.djangoproject.com/en/stable/howto/deployment/)
- [Heroku Django Guide](https://devcenter.heroku.com/articles/django-app-configuration)
- [PythonAnywhere Documentation](https://help.pythonanywhere.com/)
- [AWS Lightsail Django Guide](https://aws.amazon.com/getting-started/hands-on/host-a-wordpress-blog/)

---

**Last Updated**: 2024
**Version**: 1.0.0
