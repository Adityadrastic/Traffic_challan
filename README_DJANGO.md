
# Traffic_challan (Django Version)

A comprehensive Django-based web application for managing traffic fines and violations. This system provides role-based access control for different user types including Traffic Police Admin, Traffic Police Officers, Vehicle Drivers, and Motor Traffic Department personnel.

## Features

### 🚦 **Core Functionality**
- **User Authentication & Authorization**: Secure login system with role-based access control
- **Dashboard Management**: Separate dashboards for each user type with relevant statistics
- **Fine Management**: Issue, track, and manage traffic fines electronically
- **Driver Management**: Comprehensive driver registration and license management
- **Revenue License Management**: Vehicle registration and license tracking
- **Reporting & Analytics**: Detailed reports and statistics for administrative purposes

### 👥 **User Roles**

#### **Traffic Police Admin**
- Manage traffic police officers
- View all drivers and their information
- Monitor pending and paid fines
- Access comprehensive system statistics
- Manage fine ticket provisions

#### **Traffic Police Officer (TPO)**
- Issue new fines to drivers
- Check driver's past fine history
- Verify revenue licenses
- View fines issued by the officer

#### **Vehicle Driver**
- View pending and paid fines
- Access fine provision details
- Monitor license expiry dates
- Track fine payment status

#### **Motor Traffic Department (MTD)**
- Register new drivers
- Manage driver information
- Handle revenue license registrations
- Monitor driver statistics

## 🛠️ **Technology Stack**

- **Backend**: Django 5.2.6
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Authentication**: Django's built-in authentication system
- **Forms**: Django Forms with validation
- **Admin Interface**: Django Admin with custom configurations

## 📋 **Prerequisites**

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

## 🚀 **Installation & Setup**

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Traffic-Fine-Management-System-main
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🔐 **Default Login Credentials**

### **Admin User**
- Email: `stfmssample@gmail.com`
- Password: `password123`

### **Traffic Police Officer**
- Email: `P55555@stfms.com`
- Password: `password123`

### **Driver**
- Email: `B4500800@gmail.com`
- Password: `password123`

### **MTD User**
- Email: `mtd@stfms.com`
- Password: `password123`

## 📁 **Project Structure**

```
stfms/
├── accounts/                 # User management app
│   ├── models.py            # User models (Admin, TPO, Driver, MTD)
│   ├── views.py             # Authentication and user management views
│   ├── forms.py             # User registration and profile forms
│   └── admin.py             # Django admin configuration
├── fines/                   # Fine management app
│   ├── models.py            # Fine and ticket models
│   ├── views.py             # Fine management views
│   ├── forms.py             # Fine issuance forms
│   └── admin.py             # Fine admin configuration
├── dashboard/               # Dashboard app
│   ├── views.py             # Dashboard views for all user types
│   └── urls.py              # Dashboard URL routing
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   ├── home.html            # Home page
│   ├── accounts/            # Authentication templates
│   ├── dashboard/           # Dashboard templates
│   ├── fines/               # Fine management templates
│   └── includes/            # Reusable template components
├── static/                  # Static files
│   ├── css/                 # Stylesheets
│   ├── js/                  # JavaScript files
│   └── img/                 # Images
├── stfms/                   # Project settings
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py              # WSGI configuration
├── manage.py                # Django management script
└── requirements.txt          # Python dependencies
```

## 🗄️ **Database Models**

### **User Management**
- `User`: Custom user model with role-based access
- `Admin`: Traffic police admin profiles
- `TPO`: Traffic police officer profiles
- `Driver`: Vehicle driver profiles
- `MTD`: Motor traffic department profiles
- `RevenueLicense`: Vehicle revenue license information

### **Fine Management**
- `FineTicket`: Fine provision templates
- `IssuedFine`: Individual fine records

## 🔧 **Configuration**

### **Environment Variables**
Create a `.env` file in the project root:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
```

### **Database Configuration**
The default configuration uses SQLite. For production, update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🚀 **Deployment**

### **Production Settings**
1. Set `DEBUG = False` in `settings.py`
2. Configure production database
3. Set up static file serving
4. Configure web server (Nginx/Apache)
5. Use production WSGI server (Gunicorn/uWSGI)

### **Docker Deployment**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["gunicorn", "stfms.wsgi:application"]
```

## 🧪 **Testing**

Run the test suite:
```bash
python manage.py test
```

## 📊 **API Endpoints**

The system includes REST API endpoints for:
- User authentication
- Fine management
- Driver information
- Revenue license verification

## 🔒 **Security Features**

- CSRF protection
- SQL injection prevention
- XSS protection
- Role-based access control
- Secure password handling
- Session management

## 📱 **Mobile Responsiveness**

The application is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

## 🎨 **Customization**

### **Styling**
- Modify `static/css/main.css` for custom styles
- Update Bootstrap theme variables
- Customize dashboard colors and layouts

### **Functionality**
- Add new user roles in `accounts/models.py`
- Extend fine types in `fines/models.py`
- Customize dashboard views in `dashboard/views.py`

## 🐛 **Troubleshooting**

### **Common Issues**

1. **Migration Errors**
   ```bash
   python manage.py makemigrations --empty app_name
   python manage.py migrate --fake app_name
   ```

2. **Static Files Not Loading**
   ```bash
   python manage.py collectstatic
   ```

3. **Database Connection Issues**
   - Check database settings in `settings.py`
   - Verify database server is running
   - Check database credentials

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 **License**

This project is licensed under the MIT License.

## 👥 **Support**

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## 🔄 **Migration from PHP**

This Django version maintains full compatibility with the original PHP system:
- Same database schema
- Identical user roles and permissions
- Compatible fine management workflow
- Preserved business logic

## 📈 **Performance Optimization**

- Database query optimization
- Caching strategies
- Static file compression
- CDN integration for production

## 🔍 **Monitoring & Logging**

- Django debug toolbar for development
- Logging configuration for production
- Performance monitoring
- Error tracking

---

**Note**: This Django version is a complete rewrite of the original PHP system, maintaining all functionality while providing a modern, scalable, and maintainable codebase.
