# EMS Impulse Backend - Flask API

## Setup Instructions

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## Default Admin Credentials

**Full Access Admin:**
- Username: `admin`
- Password: `admin123`
- Role: `full-access`

**Limited Access Staff:**
- Username: `staff`
- Password: `staff123`
- Role: `limited-access`

## API Endpoints

### Authentication
- `POST /api/auth/login` - Login
- `POST /api/auth/register` - Register new admin

### Members
- `GET /api/members` - Get all members (with search and filter)
- `POST /api/members` - Create new member
- `GET /api/members/<id>` - Get member details
- `PUT /api/members/<id>` - Update member
- `DELETE /api/members/<id>` - Delete member (full-access only)

### Evaluations
- `GET /api/evaluations/<member_id>` - Get member evaluations
- `POST /api/evaluations` - Create new evaluation

### Exercise Programs
- `GET /api/programs/<member_id>` - Get member programs
- `POST /api/programs` - Create new program

### Appointments
- `GET /api/appointments` - Get appointments (with date filter)
- `POST /api/appointments` - Create new appointment
- `PUT /api/appointments/<id>` - Update appointment

### Dashboard
- `GET /api/stats` - Get dashboard statistics
