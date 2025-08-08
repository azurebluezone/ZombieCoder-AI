# 🏗️ ZombieCoder AI - Project Structure

## 📁 **Root Directory Structure**

```
C:\zombiecoder-ai\
├── 📁 server/                 # Main AI Server (Flask)
├── 📁 admin/                  # Admin Panel (Next.js)
├── 📁 database/               # Database files & scripts
├── 📁 docs/                   # 📚 Documentation Hub
│   ├── 📁 server/            # Server documentation
│   ├── 📁 admin/             # Admin panel docs
│   ├── 📁 frontend/          # Frontend documentation
│   ├── 📁 planning/          # Project planning docs
│   └── 📁 html/              # HTML dashboards
├── 📁 lancer/                # Launcher scripts
├── 📁 .venv/                 # Python virtual environment
├── 🐍 run.py                 # Smart launcher
└── 🗄️ mysql_import.py        # Database import script
```

## 🎯 **Key Components**

### **🚀 Main Server (`server/`)**
- **Flask-based AI server**
- **Port:** 5000
- **Features:** AI chat, voice processing, API endpoints
- **Access:** http://localhost:5000

### **⚙️ Admin Panel (`admin/`)**
- **Next.js React application**
- **Port:** 3000
- **Features:** System monitoring, configuration, backup
- **Access:** http://localhost:3000

### **🗄️ Database (`database/`)**
- **MySQL configuration**
- **SQLite databases**
- **Backup scripts**

### **📚 Documentation (`docs/`)**
- **Organized by component**
- **Installation guides**
- **API documentation**
- **HTML dashboards**

## 🌐 **Access URLs**

| Service | URL | Description |
|---------|-----|-------------|
| **Main Server** | http://localhost:5000 | AI Chat & API |
| **Admin Panel** | http://localhost:3000 | System Management |
| **Dashboard** | docs/html/dashboard.html | Status Monitor |
| **phpMyAdmin** | http://localhost/phpmyadmin | Database Management |

## 🚀 **Quick Start**

### **1. Smart Launcher**
```bash
python run.py
```

### **2. Manual Start**
```bash
# Server
cd server && python app.py

# Admin Panel
cd admin && npm run dev
```

## 📋 **File Organization**

### **📁 docs/server/**
- Installation guides
- API documentation
- Server configuration

### **📁 docs/admin/**
- Admin panel guides
- UI component docs
- Configuration files

### **📁 docs/frontend/**
- Frontend documentation
- Component libraries
- Styling guides

### **📁 docs/planning/**
- Project roadmaps
- Feature planning
- Development notes

### **📁 docs/html/**
- HTML dashboards
- Status pages
- Monitoring tools

## 🔧 **Development Workflow**

1. **Documentation First** - All docs in `docs/`
2. **Component Separation** - Each component in its folder
3. **Clear Naming** - Descriptive folder names
4. **Easy Navigation** - Logical file organization

## 📝 **Best Practices**

- ✅ **Keep root clean** - Only essential files
- ✅ **Organize by function** - Related files together
- ✅ **Document everything** - Clear documentation
- ✅ **Version control** - Git-friendly structure
- ✅ **Easy deployment** - Simple folder structure

---

**🎯 Goal:** Clean, organized, and maintainable project structure following industry best practices. 