# EMS Impulse - Gym Admin Dashboard

A professional, full-stack admin dashboard for EMS Impulse gym with role-based authentication, member management, evaluations, exercise programs, and appointment scheduling.

## 🏗️ Architecture Overview

This application follows the **MVVM (Model-View-ViewModel)** pattern for clean separation of concerns:

### **Backend (Flask - Python)**
- **Models**: SQLAlchemy ORM models for database entities
- **Controllers**: Flask routes handling HTTP requests
- **Services**: Business logic layer (implicit in routes)
- **Database**: SQLite for development (easily switchable to PostgreSQL/MySQL)

### **Frontend (Vue.js 3)**
- **Views**: Vue components representing pages
- **ViewModels**: Business logic and state management classes
- **Services**: API communication layer
- **Stores**: Pinia stores for global state (auth, members)
- **Components**: Reusable UI components

## 📁 Project Structure

```
ems-impulse/
├── backend/
│   ├── app.py                 # Flask application with routes and models
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables
│   └── README.md             # Backend documentation
│
└── frontend/
    ├── src/
    │   ├── main.js           # Vue app entry point
    │   ├── App.vue           # Root component
    │   ├── style.css         # Global styles (TailwindCSS)
    │   │
    │   ├── router/
    │   │   └── index.js      # Vue Router configuration
    │   │
    │   ├── stores/           # Pinia stores (State Management)
    │   │   ├── auth.js       # Authentication state
    │   │   └── members.js    # Members state
    │   │
    │   ├── services/         # API Layer
    │   │   └── api.service.js # Axios API client
    │   │
    │   ├── viewmodels/       # Business Logic Layer (MVVM)
    │   │   ├── DashboardViewModel.js
    │   │   └── AppointmentViewModel.js
    │   │
    │   ├── views/            # Page Components
    │   │   ├── Login.vue
    │   │   ├── Dashboard.vue
    │   │   ├── Evaluation.vue
    │   │   ├── ExerciseProgram.vue
    │   │   ├── Control.vue
    │   │   └── Appointment.vue
    │   │
    │   ├── layouts/          # Layout Components
    │   │   └── DashboardLayout.vue
    │   │
    │   └── components/       # Reusable Components
    │       ├── MemberModal.vue
    │       └── AppointmentModal.vue
    │
    ├── package.json          # Node dependencies
    ├── vite.config.js        # Vite configuration
    ├── tailwind.config.js    # TailwindCSS configuration
    └── postcss.config.js     # PostCSS configuration
```

## 🎯 MVVM Pattern Implementation

### **Model (Backend)**
```python
# SQLAlchemy models define data structure
class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100))
    # ... other fields
```

### **View (Frontend - Vue Components)**
```vue
<!-- Views display data and handle user interactions -->
<template>
  <div>
    <button @click="viewModel.createMember()">Add Member</button>
    <div v-for="member in viewModel.members.value">
      {{ member.full_name }}
    </div>
  </div>
</template>
```

### **ViewModel (Frontend - Business Logic)**
```javascript
// ViewModels contain business logic and state
export class DashboardViewModel {
  constructor() {
    this.members = ref([])
    this.loading = ref(false)
  }
  
  async fetchMembers() {
    this.loading.value = true
    const response = await apiService.getMembers()
    this.members.value = response.data
    this.loading.value = false
  }
}
```

### **Service Layer**
```javascript
// Services handle API communication
class ApiService {
  async getMembers(params) {
    return this.client.get('/members', { params })
  }
}
```

## 🚀 Features

### **Authentication & Authorization**
- ✅ Secure JWT-based authentication
- ✅ Role-based access control (Full-access & Limited-access)
- ✅ Protected routes with authentication guards

### **Dashboard**
- ✅ Real-time statistics (Total, Active, Expiring, Inactive members)
- ✅ Member search and filtering
- ✅ Status indicators (Active, Inactive, Expiring Soon)
- ✅ CRUD operations for members
- ✅ Color-coded member status badges

### **Starting Evaluation**
- ✅ Create and manage member evaluations
- ✅ Track weight, height, body fat, muscle mass
- ✅ Evaluation history for each member
- ✅ Notes and observations

### **Exercise Program**
- ✅ Create personalized workout programs
- ✅ Program scheduling (start/end dates)
- ✅ Exercise lists and descriptions
- ✅ Program history tracking

### **Control Panel**
- ✅ System management interface
- ✅ Database management
- ✅ User management
- ✅ Reports and activity logs
- ✅ System information display

### **Appointment Calendar**
- ✅ Monthly calendar view
- ✅ Create and manage appointments
- ✅ Appointment types (Consultation, Training, Evaluation)
- ✅ Status tracking (Scheduled, Completed, Cancelled)
- ✅ Daily appointment list

## 🎨 Design Features

- ✅ **Dark Mode Theme** with electric blue accents
- ✅ **Fully Responsive** (Mobile & Desktop)
- ✅ **Smooth Animations** and transitions
- ✅ **Modern UI** with TailwindCSS
- ✅ **Lucide Icons** for consistent iconography
- ✅ **Collapsible Sidebar** for better space utilization

## 🛠️ Technology Stack

### **Backend**
- **Flask** - Python web framework
- **Flask-SQLAlchemy** - ORM for database operations
- **Flask-JWT-Extended** - JWT authentication
- **Flask-CORS** - Cross-origin resource sharing
- **SQLite** - Database (development)

### **Frontend**
- **Vue.js 3** - Progressive JavaScript framework
- **Vue Router** - Client-side routing
- **Pinia** - State management
- **Axios** - HTTP client
- **TailwindCSS** - Utility-first CSS framework
- **Lucide Vue** - Icon library
- **date-fns** - Date manipulation
- **Vite** - Build tool and dev server

## 📦 Installation & Setup

### **Backend Setup**

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the application:
```bash
python app.py
```

Backend will run on `http://localhost:5000`

### **Frontend Setup**

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run development server:
```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

## 🔐 Default Credentials

### **Full-Access Admin**
- Username: `admin`
- Password: `admin123`
- Role: `full-access`

### **Limited-Access Staff**
- Username: `staff`
- Password: `staff123`
- Role: `limited-access`

## 📊 API Endpoints

### **Authentication**
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - Register new admin

### **Members**
- `GET /api/members` - Get all members
- `POST /api/members` - Create member
- `GET /api/members/:id` - Get member details
- `PUT /api/members/:id` - Update member
- `DELETE /api/members/:id` - Delete member (full-access only)

### **Evaluations**
- `GET /api/evaluations/:member_id` - Get member evaluations
- `POST /api/evaluations` - Create evaluation

### **Programs**
- `GET /api/programs/:member_id` - Get member programs
- `POST /api/programs` - Create program

### **Appointments**
- `GET /api/appointments` - Get appointments
- `POST /api/appointments` - Create appointment
- `PUT /api/appointments/:id` - Update appointment

### **Statistics**
- `GET /api/stats` - Get dashboard statistics

## 🔄 Data Flow (MVVM)

```
User Interaction (View)
        ↓
    ViewModel
        ↓
    Service Layer
        ↓
    API Request
        ↓
    Flask Backend
        ↓
    Database (Model)
        ↓
    Response
        ↓
    Service Layer
        ↓
    ViewModel
        ↓
    View Update
```

## 🎯 Key Benefits of MVVM Architecture

1. **Separation of Concerns**: Clear boundaries between UI, business logic, and data
2. **Testability**: ViewModels can be tested independently
3. **Reusability**: ViewModels can be shared across multiple views
4. **Maintainability**: Changes in one layer don't affect others
5. **Scalability**: Easy to add new features without breaking existing code

## 🔮 Future Enhancements

- [ ] Email notifications for expiring subscriptions
- [ ] Payment integration
- [ ] Member mobile app
- [ ] Advanced reporting and analytics
- [ ] File upload for evaluations and programs
- [ ] Multi-language support
- [ ] Dark/Light theme toggle
- [ ] Export data to PDF/Excel

## 📝 License

© 2024 EMS Impulse. All Rights Reserved.

## 👨‍💻 Development Notes

- The application uses JWT tokens stored in localStorage
- All API requests include the JWT token in the Authorization header
- The backend automatically updates member status based on subscription dates
- The frontend uses reactive state management with Vue 3 Composition API
- TailwindCSS warnings about @tailwind and @apply directives are normal and will be processed correctly

---

**Built with ⚡ by EMS Impulse Development Team**
