# 🚀 Quick Start Guide - EMS Impulse

## Prerequisites

Before running the application, ensure you have:

1. **Python 3.8+** installed
   - Download from: https://www.python.org/downloads/
   - ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation

2. **Node.js 16+** and npm installed
   - Download from: https://nodejs.org/
   - ✅ Already installed (npm is working)

## 🎯 Step-by-Step Setup

### **Step 1: Install Python** (If not already installed)

1. Go to https://www.python.org/downloads/
2. Download Python 3.11 or later
3. Run the installer
4. ✅ **CHECK "Add Python to PATH"**
5. Click "Install Now"
6. Verify installation:
   ```bash
   py --version
   ```

### **Step 2: Setup Backend**

Open a terminal in the project root and run:

```bash
# Navigate to backend
cd backend

# Create virtual environment
py -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the Flask server
py app.py
```

The backend will start on: **http://localhost:5000**

### **Step 3: Setup Frontend**

Open a **NEW** terminal (keep backend running) and run:

```bash
# Navigate to frontend
cd frontend

# Dependencies are already installed ✅
# If you need to reinstall:
# npm install

# Start the development server
npm run dev
```

The frontend will start on: **http://localhost:3000**

## 🔐 Login Credentials

### Full-Access Admin
- **Username**: `admin`
- **Password**: `admin123`
- **Role**: Select "Full-access Admin"

### Limited-Access Staff
- **Username**: `staff`
- **Password**: `staff123`
- **Role**: Select "Limited-access Account"

## 📱 Access the Application

1. Open your browser
2. Go to: **http://localhost:3000**
3. You'll see the login page
4. Enter credentials and select role
5. Click "Login"

## 🎨 Features to Explore

### 1. **Dashboard**
- View member statistics
- Search and filter members
- Add new members
- Edit member information
- View member status (Active, Expiring Soon, Inactive)

### 2. **Starting Evaluation**
- Select a member
- Add evaluation data (weight, height, body fat, muscle mass)
- View evaluation history

### 3. **Exercise Program**
- Create workout programs for members
- Set program duration
- Add exercise lists
- View program history

### 4. **Control Panel**
- System management interface
- Database controls
- User management
- Reports and logs

### 5. **Appointment**
- Monthly calendar view
- Create appointments
- Schedule consultations, training, evaluations
- Track appointment status

## 🛠️ Troubleshooting

### Backend Issues

**Problem**: Python not found
```bash
# Solution: Install Python and add to PATH
# Or use the py launcher:
py app.py
```

**Problem**: Module not found
```bash
# Solution: Make sure virtual environment is activated
venv\Scripts\activate
pip install -r requirements.txt
```

**Problem**: Port 5000 already in use
```bash
# Solution: Change port in app.py (last line)
app.run(debug=True, port=5001)
# Also update frontend vite.config.js proxy target
```

### Frontend Issues

**Problem**: npm command not found
```bash
# Solution: Install Node.js from nodejs.org
```

**Problem**: Port 3000 already in use
```bash
# Solution: The dev server will automatically use next available port
# Or specify port:
npm run dev -- --port 3001
```

**Problem**: API connection failed
```bash
# Solution: Make sure backend is running on port 5000
# Check backend terminal for errors
```

## 📊 Sample Data

The application comes with pre-loaded sample data:

- **4 Sample Members** with different statuses
- **2 Admin Accounts** (full-access and limited-access)
- Member statuses are automatically updated based on subscription dates

## 🔄 Resetting the Database

To start fresh:

1. Stop the backend server (Ctrl+C)
2. Delete `backend/ems_impulse.db`
3. Restart the backend server
4. Database will be recreated with sample data

## 📝 Development Tips

### Hot Reload
- Frontend: Changes auto-reload ✅
- Backend: Changes auto-reload in debug mode ✅

### Debugging
- Frontend: Use browser DevTools (F12)
- Backend: Check terminal output for errors

### API Testing
- Use browser DevTools Network tab
- Or use Postman/Insomnia
- API runs on: http://localhost:5000/api

## 🎯 Next Steps

1. ✅ Login with admin credentials
2. ✅ Explore the dashboard
3. ✅ Add a new member
4. ✅ Create an evaluation
5. ✅ Schedule an appointment
6. ✅ Create an exercise program

## 📚 Additional Resources

- **Full Documentation**: See `README.md`
- **Architecture Details**: See `ARCHITECTURE_ANALYSIS.md`
- **Backend API**: See `backend/README.md`

## 🆘 Need Help?

If you encounter issues:

1. Check both terminal windows for error messages
2. Ensure both servers are running
3. Clear browser cache and reload
4. Check that ports 3000 and 5000 are not blocked
5. Verify Python and Node.js are properly installed

## ✅ Success Checklist

- [ ] Python installed and in PATH
- [ ] Node.js and npm installed
- [ ] Backend dependencies installed
- [ ] Frontend dependencies installed ✅
- [ ] Backend server running on port 5000
- [ ] Frontend server running on port 3000
- [ ] Can access login page
- [ ] Can login successfully
- [ ] Can view dashboard

---

**Enjoy using EMS Impulse! ⚡**
