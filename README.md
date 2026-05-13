# 🎨 Django Portfolio Website — Full Stack Premium

## 📁 Project Folder Structure

```
portfolio_project/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
│
├── portfolio_project/          ← Django Project Config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── portfolio/                  ← Main App
│   ├── models.py               ← Database Models
│   ├── views.py                ← View Functions
│   ├── urls.py                 ← URL Routes
│   ├── forms.py                ← Django Forms
│   ├── admin.py                ← Admin Config
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css       ← All CSS Styles
│   │   └── js/
│   │       └── main.js         ← All JavaScript
│   │
│   └── templates/
│       ├── portfolio/
│       │   ├── base.html       ← Public Base Template
│       │   └── index.html      ← Main Portfolio Page
│       └── admin_panel/
│           ├── base_admin.html ← Admin Base Template
│           ├── login.html
│           ├── dashboard.html
│           ├── settings.html
│           ├── projects.html
│           ├── project_form.html
│           ├── skills.html
│           ├── skill_form.html
│           ├── certificates.html
│           ├── certificate_form.html
│           ├── messages.html
│           ├── message_detail.html
│           └── confirm_delete.html
│
└── media/                      ← User uploaded files
    ├── profile/
    ├── resume/
    ├── projects/
    └── certificates/
```

---

## ⚙️ Installation & Setup (Step by Step — Thanglish Guide)

### Step 1: Python Install Pannunga
```bash
# Python 3.10+ irukka confirm pannunga
python --version
```

### Step 2: Project Folder Create Pannunga
```bash
mkdir my_portfolio
cd my_portfolio
```

### Step 3: Virtual Environment Create Pannunga
```bash
# Virtual environment create panni activate pannunga
python -m venv venv

# Windows-la:
venv\Scripts\activate

# Mac/Linux-la:
source venv/bin/activate
```

### Step 4: Required Packages Install Pannunga
```bash
pip install django pillow
```

**Or use requirements.txt:**
```bash
pip install -r requirements.txt
```

### Step 5: Django Project Start Pannunga
```bash
django-admin startproject portfolio_project
cd portfolio_project
python manage.py startapp portfolio
```

### Step 6: Settings Configure Pannunga
`settings.py`-la ivai add pannunga:
```python
INSTALLED_APPS = [
    # ... default apps ...
    'portfolio',          # ← Ipdi add pannunga
]

# Media files config
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Static files config
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'portfolio' / 'static']
```

### Step 7: Database Migrations Run Pannunga
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Admin User Create Pannunga
```bash
python manage.py createsuperuser
# Username: admin
# Password: your_password
```

### Step 9: Static Files Collect Pannunga
```bash
python manage.py collectstatic
```

### Step 10: Server Start Pannunga
```bash
python manage.py runserver
```

Browser-la open pannunga: **http://127.0.0.1:8000/**

---

## 🔐 Admin Panel Access

| URL | Purpose |
|-----|---------|
| http://127.0.0.1:8000/ | Public Portfolio |
| http://127.0.0.1:8000/admin-panel/login/ | Admin Login |
| http://127.0.0.1:8000/admin-panel/dashboard/ | Admin Dashboard |
| http://127.0.0.1:8000/django-admin/ | Django Built-in Admin |

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

---

## 📦 Requirements File

`requirements.txt`:
```
Django>=4.2
Pillow>=10.0
```

---

## 📧 Email Configuration

`settings.py`-la email config pannunga:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_gmail@gmail.com'
EMAIL_HOST_PASSWORD = 'your_app_password'  # Gmail App Password use pannunga
DEFAULT_FROM_EMAIL = 'your_gmail@gmail.com'
```

**Gmail App Password Generate Pannunga:**
1. Google Account → Security → 2-Step Verification Enable pannunga
2. App Passwords → "Mail" select pannunga → Password copy pannunga
3. Antha password-a `EMAIL_HOST_PASSWORD`-la paste pannunga

---

## 🗺️ Google Maps Embed

Admin Panel → Settings → Map Embed URL-la paste pannunga:
```html
<iframe src="https://www.google.com/maps/embed?pb=..." width="600" height="450" style="border:0;" allowfullscreen="" loading="lazy"></iframe>
```

---

## ✨ Features Summary

### Public Portfolio Features:
- ✅ Hero section with animated typing effect
- ✅ Dark/Light mode toggle (localStorage persist)
- ✅ Smooth scroll navigation with active link highlight
- ✅ Animated skill progress bars (IntersectionObserver)
- ✅ About section with tabbed content (Skills/Education/Experience)
- ✅ Projects grid with AJAX filter + search
- ✅ Services cards with hover effects
- ✅ Certificates with popup modal preview
- ✅ AJAX contact form with validation + toast notifications
- ✅ Google Maps embed
- ✅ Scroll-to-top button
- ✅ Page loader animation
- ✅ Responsive mobile navbar with hamburger menu
- ✅ Floating hero stat badges
- ✅ Morphing hero image animation

### Admin Panel Features:
- ✅ Secure login/logout (Django auth)
- ✅ Dashboard with stats overview
- ✅ Site settings (name, bio, image, resume, social links)
- ✅ Projects CRUD (add/edit/delete + image upload)
- ✅ Skills CRUD (name, percentage, category, icon)
- ✅ Certificates CRUD (image upload)
- ✅ Messages viewer (read/unread status)
- ✅ Dark mode in admin panel

---

## 🎨 Design System

| Token | Value |
|-------|-------|
| Primary Color | `#e94560` (Red-Pink) |
| Secondary Color | `#0f3460` (Dark Blue) |
| Font Heading | Playfair Display (Serif) |
| Font Body | DM Sans (Sans-serif) |
| Border Radius | 16px (cards), 8px (inputs) |
| Card Shadow | `0 8px 32px rgba(0,0,0,0.08)` |

---

## 🚀 Production Deployment

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn portfolio_project.wsgi:application --bind 0.0.0.0:8000

# For Nginx + SSL, use certbot:
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| Python 3.10+ | Backend Language |
| Django 4.2+ | Web Framework |
| SQLite | Database (dev) |
| JavaScript (ES6+) | Frontend Logic |
| CSS3 + Custom Properties | Styling |
| Font Awesome 6 | Icons |
| Google Fonts | Typography |
| Pillow | Image Processing |

---

*Built with ❤️ using Django — Tamil Developer Vibes 🙏*
