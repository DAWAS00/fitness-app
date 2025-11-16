from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ems_impulse.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'jwt-secret-key-change-in-production'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

CORS(app)
db = SQLAlchemy(app)
jwt = JWTManager(app)

# Models
class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'full-access' or 'limited-access'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    birthdate = db.Column(db.Date, nullable=False)
    goals = db.Column(db.Text)
    join_date = db.Column(db.Date, nullable=False)
    subscription_end_date = db.Column(db.Date, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    subscription_type = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(20), default='active')  # active, inactive, expiring-soon
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Evaluation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), nullable=False)
    evaluation_date = db.Column(db.Date, nullable=False)
    weight = db.Column(db.Float)
    height = db.Column(db.Float)
    body_fat = db.Column(db.Float)
    muscle_mass = db.Column(db.Float)
    notes = db.Column(db.Text)
    file_path = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    member = db.relationship('Member', backref='evaluations')

class ExerciseProgram(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), nullable=False)
    program_name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    exercises = db.Column(db.Text)  # JSON string
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    file_path = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    member = db.relationship('Member', backref='programs')

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), nullable=False)
    appointment_date = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.Integer, default=60)  # minutes
    type = db.Column(db.String(50))  # consultation, training, evaluation
    notes = db.Column(db.Text)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, completed, cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    member = db.relationship('Member', backref='appointments')

# Routes
@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username_or_email = data.get('username')
    password = data.get('password')
    role = data.get('role')
    
    admin = Admin.query.filter(
        (Admin.username == username_or_email) | (Admin.email == username_or_email)
    ).first()
    
    if admin and check_password_hash(admin.password, password) and admin.role == role:
        access_token = create_access_token(identity={'id': admin.id, 'role': admin.role})
        return jsonify({
            'token': access_token,
            'admin': {
                'id': admin.id,
                'username': admin.username,
                'email': admin.email,
                'role': admin.role
            }
        }), 200
    
    return jsonify({'message': 'Invalid credentials'}), 401

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if Admin.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username already exists'}), 400
    
    if Admin.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists'}), 400
    
    hashed_password = generate_password_hash(data['password'])
    new_admin = Admin(
        username=data['username'],
        email=data['email'],
        password=hashed_password,
        role=data['role']
    )
    
    db.session.add(new_admin)
    db.session.commit()
    
    return jsonify({'message': 'Admin created successfully'}), 201

# Member Routes
@app.route('/api/members', methods=['GET'])
@jwt_required()
def get_members():
    search = request.args.get('search', '')
    status = request.args.get('status', '')
    
    query = Member.query
    
    if search:
        query = query.filter(Member.full_name.ilike(f'%{search}%'))
    
    if status:
        query = query.filter_by(status=status)
    
    members = query.all()
    
    # Update member status based on subscription end date
    today = datetime.now().date()
    for member in members:
        days_until_expiry = (member.subscription_end_date - today).days
        if days_until_expiry < 0:
            member.status = 'inactive'
        elif days_until_expiry <= 7:
            member.status = 'expiring-soon'
        else:
            member.status = 'active'
    
    db.session.commit()
    
    return jsonify([{
        'id': m.id,
        'full_name': m.full_name,
        'birthdate': m.birthdate.isoformat(),
        'goals': m.goals,
        'join_date': m.join_date.isoformat(),
        'subscription_end_date': m.subscription_end_date.isoformat(),
        'gender': m.gender,
        'subscription_type': m.subscription_type,
        'status': m.status,
        'phone': m.phone,
        'email': m.email
    } for m in members]), 200

@app.route('/api/members', methods=['POST'])
@jwt_required()
def create_member():
    data = request.get_json()
    
    new_member = Member(
        full_name=data['full_name'],
        birthdate=datetime.strptime(data['birthdate'], '%Y-%m-%d').date(),
        goals=data.get('goals', ''),
        join_date=datetime.strptime(data['join_date'], '%Y-%m-%d').date(),
        subscription_end_date=datetime.strptime(data['subscription_end_date'], '%Y-%m-%d').date(),
        gender=data['gender'],
        subscription_type=data['subscription_type'],
        phone=data.get('phone', ''),
        email=data.get('email', '')
    )
    
    db.session.add(new_member)
    db.session.commit()
    
    return jsonify({'message': 'Member created successfully', 'id': new_member.id}), 201

@app.route('/api/members/<int:member_id>', methods=['GET'])
@jwt_required()
def get_member(member_id):
    member = Member.query.get_or_404(member_id)
    
    return jsonify({
        'id': member.id,
        'full_name': member.full_name,
        'birthdate': member.birthdate.isoformat(),
        'goals': member.goals,
        'join_date': member.join_date.isoformat(),
        'subscription_end_date': member.subscription_end_date.isoformat(),
        'gender': member.gender,
        'subscription_type': member.subscription_type,
        'status': member.status,
        'phone': member.phone,
        'email': member.email
    }), 200

@app.route('/api/members/<int:member_id>', methods=['PUT'])
@jwt_required()
def update_member(member_id):
    member = Member.query.get_or_404(member_id)
    data = request.get_json()
    
    member.full_name = data.get('full_name', member.full_name)
    member.birthdate = datetime.strptime(data['birthdate'], '%Y-%m-%d').date() if 'birthdate' in data else member.birthdate
    member.goals = data.get('goals', member.goals)
    member.join_date = datetime.strptime(data['join_date'], '%Y-%m-%d').date() if 'join_date' in data else member.join_date
    member.subscription_end_date = datetime.strptime(data['subscription_end_date'], '%Y-%m-%d').date() if 'subscription_end_date' in data else member.subscription_end_date
    member.gender = data.get('gender', member.gender)
    member.subscription_type = data.get('subscription_type', member.subscription_type)
    member.phone = data.get('phone', member.phone)
    member.email = data.get('email', member.email)
    
    db.session.commit()
    
    return jsonify({'message': 'Member updated successfully'}), 200

@app.route('/api/members/<int:member_id>', methods=['DELETE'])
@jwt_required()
def delete_member(member_id):
    current_user = get_jwt_identity()
    if current_user['role'] != 'full-access':
        return jsonify({'message': 'Unauthorized'}), 403
    
    member = Member.query.get_or_404(member_id)
    db.session.delete(member)
    db.session.commit()
    
    return jsonify({'message': 'Member deleted successfully'}), 200

# Evaluation Routes
@app.route('/api/evaluations/<int:member_id>', methods=['GET'])
@jwt_required()
def get_evaluations(member_id):
    evaluations = Evaluation.query.filter_by(member_id=member_id).all()
    
    return jsonify([{
        'id': e.id,
        'member_id': e.member_id,
        'evaluation_date': e.evaluation_date.isoformat(),
        'weight': e.weight,
        'height': e.height,
        'body_fat': e.body_fat,
        'muscle_mass': e.muscle_mass,
        'notes': e.notes,
        'file_path': e.file_path
    } for e in evaluations]), 200

@app.route('/api/evaluations', methods=['POST'])
@jwt_required()
def create_evaluation():
    data = request.get_json()
    
    new_evaluation = Evaluation(
        member_id=data['member_id'],
        evaluation_date=datetime.strptime(data['evaluation_date'], '%Y-%m-%d').date(),
        weight=data.get('weight'),
        height=data.get('height'),
        body_fat=data.get('body_fat'),
        muscle_mass=data.get('muscle_mass'),
        notes=data.get('notes', ''),
        file_path=data.get('file_path', '')
    )
    
    db.session.add(new_evaluation)
    db.session.commit()
    
    return jsonify({'message': 'Evaluation created successfully', 'id': new_evaluation.id}), 201

# Exercise Program Routes
@app.route('/api/programs/<int:member_id>', methods=['GET'])
@jwt_required()
def get_programs(member_id):
    programs = ExerciseProgram.query.filter_by(member_id=member_id).all()
    
    return jsonify([{
        'id': p.id,
        'member_id': p.member_id,
        'program_name': p.program_name,
        'description': p.description,
        'exercises': p.exercises,
        'start_date': p.start_date.isoformat(),
        'end_date': p.end_date.isoformat() if p.end_date else None,
        'file_path': p.file_path
    } for p in programs]), 200

@app.route('/api/programs', methods=['POST'])
@jwt_required()
def create_program():
    data = request.get_json()
    
    new_program = ExerciseProgram(
        member_id=data['member_id'],
        program_name=data['program_name'],
        description=data.get('description', ''),
        exercises=data.get('exercises', ''),
        start_date=datetime.strptime(data['start_date'], '%Y-%m-%d').date(),
        end_date=datetime.strptime(data['end_date'], '%Y-%m-%d').date() if data.get('end_date') else None,
        file_path=data.get('file_path', '')
    )
    
    db.session.add(new_program)
    db.session.commit()
    
    return jsonify({'message': 'Program created successfully', 'id': new_program.id}), 201

# Appointment Routes
@app.route('/api/appointments', methods=['GET'])
@jwt_required()
def get_appointments():
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = Appointment.query
    
    if start_date:
        query = query.filter(Appointment.appointment_date >= datetime.strptime(start_date, '%Y-%m-%d'))
    
    if end_date:
        query = query.filter(Appointment.appointment_date <= datetime.strptime(end_date, '%Y-%m-%d'))
    
    appointments = query.all()
    
    return jsonify([{
        'id': a.id,
        'member_id': a.member_id,
        'member_name': a.member.full_name,
        'appointment_date': a.appointment_date.isoformat(),
        'duration': a.duration,
        'type': a.type,
        'notes': a.notes,
        'status': a.status
    } for a in appointments]), 200

@app.route('/api/appointments', methods=['POST'])
@jwt_required()
def create_appointment():
    data = request.get_json()
    
    new_appointment = Appointment(
        member_id=data['member_id'],
        appointment_date=datetime.strptime(data['appointment_date'], '%Y-%m-%dT%H:%M'),
        duration=data.get('duration', 60),
        type=data.get('type', 'training'),
        notes=data.get('notes', ''),
        status='scheduled'
    )
    
    db.session.add(new_appointment)
    db.session.commit()
    
    return jsonify({'message': 'Appointment created successfully', 'id': new_appointment.id}), 201

@app.route('/api/appointments/<int:appointment_id>', methods=['PUT'])
@jwt_required()
def update_appointment(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    data = request.get_json()
    
    appointment.status = data.get('status', appointment.status)
    appointment.notes = data.get('notes', appointment.notes)
    
    db.session.commit()
    
    return jsonify({'message': 'Appointment updated successfully'}), 200

# Dashboard Stats
@app.route('/api/stats', methods=['GET'])
@jwt_required()
def get_stats():
    total_members = Member.query.count()
    active_members = Member.query.filter_by(status='active').count()
    expiring_soon = Member.query.filter_by(status='expiring-soon').count()
    inactive_members = Member.query.filter_by(status='inactive').count()
    
    today = datetime.now().date()
    today_appointments = Appointment.query.filter(
        db.func.date(Appointment.appointment_date) == today
    ).count()
    
    return jsonify({
        'total_members': total_members,
        'active_members': active_members,
        'expiring_soon': expiring_soon,
        'inactive_members': inactive_members,
        'today_appointments': today_appointments
    }), 200

# Initialize database and create sample data
def init_db():
    with app.app_context():
        db.create_all()
        
        # Create default admin if not exists
        if not Admin.query.filter_by(username='admin').first():
            admin = Admin(
                username='admin',
                email='admin@emsimpulse.com',
                password=generate_password_hash('admin123'),
                role='full-access'
            )
            db.session.add(admin)
        
        # Create limited access admin
        if not Admin.query.filter_by(username='staff').first():
            staff = Admin(
                username='staff',
                email='staff@emsimpulse.com',
                password=generate_password_hash('staff123'),
                role='limited-access'
            )
            db.session.add(staff)
        
        # Create sample members
        if Member.query.count() == 0:
            sample_members = [
                Member(
                    full_name='John Smith',
                    birthdate=datetime(1990, 5, 15).date(),
                    goals='Weight loss and muscle gain',
                    join_date=datetime(2024, 1, 1).date(),
                    subscription_end_date=datetime(2024, 12, 31).date(),
                    gender='Male',
                    subscription_type='Premium Annual',
                    phone='+1234567890',
                    email='john.smith@email.com'
                ),
                Member(
                    full_name='Sarah Johnson',
                    birthdate=datetime(1995, 8, 22).date(),
                    goals='Fitness and toning',
                    join_date=datetime(2024, 6, 1).date(),
                    subscription_end_date=datetime(2024, 11, 25).date(),
                    gender='Female',
                    subscription_type='Monthly',
                    phone='+1234567891',
                    email='sarah.j@email.com'
                ),
                Member(
                    full_name='Mike Davis',
                    birthdate=datetime(1988, 3, 10).date(),
                    goals='Strength training',
                    join_date=datetime(2023, 9, 15).date(),
                    subscription_end_date=datetime(2024, 9, 14).date(),
                    gender='Male',
                    subscription_type='Quarterly',
                    phone='+1234567892',
                    email='mike.davis@email.com'
                ),
                Member(
                    full_name='Emma Wilson',
                    birthdate=datetime(1992, 11, 5).date(),
                    goals='Overall fitness',
                    join_date=datetime(2024, 10, 1).date(),
                    subscription_end_date=datetime(2025, 10, 1).date(),
                    gender='Female',
                    subscription_type='Premium Annual',
                    phone='+1234567893',
                    email='emma.w@email.com'
                )
            ]
            
            for member in sample_members:
                db.session.add(member)
        
        db.session.commit()
        print("Database initialized with sample data!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
