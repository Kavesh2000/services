from flask import Flask, request, jsonify, render_template, session, redirect
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import sqlite3
import os
import uuid
from functools import wraps
import json
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__, template_folder='templates', static_folder='static')
app.config['JSON_SORT_KEYS'] = False
CORS(app)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key')

# Database Configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'bank_tickets.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Models
class Ticket(db.Model):
    __tablename__ = 'tickets'
    
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.String(50), unique=True, nullable=False)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    customer_id = db.Column(db.String(100))
    user_id = db.Column(db.String(100))
    issue_type = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(20), default='New')
    priority = db.Column(db.String(20))
    department = db.Column(db.String(100), default='Customer Service')  # Auto-routed department
    attachments = db.Column(db.Text)  # JSON stored as text
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        attachments = []
        if self.attachments:
            try:
                attachments = json.loads(self.attachments)
            except:
                attachments = []
        
        return {
            'id': self.id,
            'ticket_id': self.ticket_id,
            'title': self.title,
            'description': self.description,
            'customer_id': self.customer_id,
            'user_id': self.user_id,
            'issue_type': self.issue_type,
            'status': self.status,
            'priority': self.priority,
            'department': self.department,
            'attachments': attachments,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.String(50), nullable=False)
    user_id = db.Column(db.String(100))
    action = db.Column(db.String(50), nullable=False)
    details = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'ticket_id': self.ticket_id,
            'user_id': self.user_id,
            'action': self.action,
            'details': self.details,
            'timestamp': self.timestamp.isoformat()
        }


class CustomerNotification(db.Model):
    __tablename__ = 'customer_notifications'
    
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.String(50), nullable=False)
    customer_id = db.Column(db.String(100), nullable=False)
    customer_email = db.Column(db.String(255))
    message = db.Column(db.Text)
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'ticket_id': self.ticket_id,
            'customer_id': self.customer_id,
            'customer_email': self.customer_email,
            'message': self.message,
            'sent_at': self.sent_at.isoformat()
        }


class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    full_name = db.Column(db.String(255), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), default='Agent')  # Admin, Agent, Supervisor
    department = db.Column(db.String(100), default='Support')
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'role': self.role,
            'department': self.department,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


# Helper Functions

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Authentication required'}), 401
        user = User.query.get(user_id)
        if not user or user.role != 'Admin':
            return jsonify({'error': 'Admin privileges required'}), 403
        return f(*args, **kwargs)
    return decorated

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    identifier = data.get('identifier')
    password = data.get('password')
    if not identifier or not password:
        return jsonify({'error': 'Missing credentials'}), 400

    # Allow login by username or email
    user = User.query.filter((User.username == identifier) | (User.email == identifier)).first()
    if not user or not check_password_hash(user.password, password):
        return jsonify({'error': 'Invalid username/email or password'}), 401

    # Set session
    session['user_id'] = user.id
    session['role'] = user.role
    return jsonify({'message': 'Login successful', 'user': user.to_dict()}), 200

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({'message': 'Logged out'}), 200

@app.route('/api/current-user', methods=['GET'])
def current_user():
    """Get current logged-in user info"""
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not authenticated'}), 401
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200

def generate_ticket_id():
    """Generate unique ticket ID in format TCK-YYYYMMDD-XXXX"""
    now = datetime.utcnow()
    date_str = now.strftime('%Y%m%d')
    random_str = str(uuid.uuid4()).split('-')[0].upper()[:4]
    return f"TCK-{date_str}-{random_str}"


def route_ticket_to_department(title, description):
    """
    Smart routing function that assigns tickets to departments based on keywords.
    Returns (department, base_priority) tuple.
    """
    # Combine title and description for keyword matching
    text = f"{title} {description}".lower()
    
    # Department routing keywords
    routing_rules = {
        'IT': {
            'keywords': ['login', 'crash', 'app', 'otp', 'printer', 'network', 'system', 'error', 'bug', 'fail', 'down', 'slow', 'timeout'],
            'priority': 'High'
        },
        'Security': {
            'keywords': ['fraud', 'unauthorized', 'lost', 'stolen', 'access', 'password', 'breach', 'suspicious', 'hacked', 'compromised'],
            'priority': 'Critical'
        },
        'Finance': {
            'keywords': ['deposit', 'withdraw', 'penalty', 'reversal', 'reconciliation', 'transaction', 'payment', 'charge', 'balance', 'refund'],
            'priority': 'Medium'
        },
        'Data Analysis / Operations': {
            'keywords': ['loan', 'account', 'delay', 'statement', 'report', 'processing', 'reconcile', 'history', 'data', 'query'],
            'priority': 'Medium'
        },
        'Customer Service': {
            'keywords': ['complaint', 'service', 'branch', 'escalate', 'feedback', 'issue', 'problem', 'help', 'support', 'question'],
            'priority': 'Medium'
        }
    }
    
    # Count keyword matches per department
    matches = {}
    for dept, rule in routing_rules.items():
        count = sum(1 for keyword in rule['keywords'] if keyword in text)
        if count > 0:
            matches[dept] = count
    
    # Return department with most matches, default to Customer Service
    if matches:
        best_dept = max(matches, key=matches.get)
        return best_dept, routing_rules[best_dept]['priority']
    
    return 'Customer Service', 'Medium'


def get_priority_by_issue_type_and_customer(issue_type, customer_category=None):
    """Auto-assign priority based on issue type and customer category"""
    priority_map = {
        'billing': 'Medium',
        'technical': 'High',
        'account': 'Medium',
        'fraud': 'Critical',
        'general': 'Low',
        'urgent': 'Critical',
        'complaint': 'High',
        'other': 'Low'
    }
    
    # Escalate priority if customer is premium
    priority = priority_map.get(issue_type.lower(), 'Low')
    
    if customer_category and customer_category.lower() == 'premium':
        priority_escalation = {
            'Low': 'Medium',
            'Medium': 'High',
            'High': 'Critical',
            'Critical': 'Critical'
        }
        priority = priority_escalation.get(priority, priority)
    
    return priority


def send_auto_response(customer_id, customer_email, ticket_id, created_at):
    """Send auto-response message to customer"""
    message = f"""
Dear Valued Customer,

Thank you for contacting Onit Microfinance Bank support.

We have successfully received your support request and assigned it a unique ticket number for tracking.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TICKET INFORMATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ticket ID: {ticket_id}
Created At: {created_at}
Status: New
Customer ID: {customer_id}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Our support team will review your request and provide assistance shortly. 
You can use your Ticket ID to track the progress of your request.

For urgent matters, please contact our support hotline.

Best regards,
Onit Microfinance Bank Support Team
support@onitmicrofinance.com | +1-800-ONIT-BANK

This is an automated message. Please do not reply to this email.
    """
    
    notification = CustomerNotification(
        ticket_id=ticket_id,
        customer_id=customer_id,
        customer_email=customer_email,
        message=message.strip()
    )
    db.session.add(notification)
    # Commit is handled by the calling function
    
    return notification.to_dict()


def write_audit_log(ticket_id, user_id, action, details=None):
    """Write audit log entry"""
    log_entry = AuditLog(
        ticket_id=ticket_id,
        user_id=user_id,
        action=action,
        details=details
    )
    db.session.add(log_entry)
    # Commit is handled by the calling function
    
    return log_entry.to_dict()


# Routes
@app.route('/')
def home():
    """Serve home page"""
    return render_template('home.html')


@app.route('/tickets')
def tickets():
    """Serve ticketing system page"""
    return render_template('index.html')


@app.route('/admin')
def admin():
    """Serve admin portal page - only for Admin users"""
    user_id = session.get('user_id')
    if not user_id:
        return redirect('/')
    user = User.query.get(user_id)
    if not user or user.role != 'Admin':
        return redirect('/')
    return render_template('admin.html')


@app.route('/api/users', methods=['GET'])
@admin_required
def get_users():
    """Get all users with optional filters"""
    try:
        # Get query parameters
        search = request.args.get('search', '').lower()
        role_filter = request.args.get('role', '')
        status_filter = request.args.get('status', '')
        
        query = User.query
        
        # Apply filters
        if search:
            query = query.filter(
                or_(
                    User.username.ilike(f'%{search}%'),
                    User.email.ilike(f'%{search}%'),
                    User.full_name.ilike(f'%{search}%')
                )
            )
        
        if role_filter and role_filter != 'All':
            query = query.filter_by(role=role_filter)
        
        if status_filter:
            is_active = status_filter == 'Active'
            query = query.filter_by(is_active=is_active)
        
        users = query.order_by(User.created_at.desc()).all()
        return jsonify([user.to_dict() for user in users]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users', methods=['POST'])
@admin_required
def create_user():
    """Create a new user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('username') or not data.get('email') or not data.get('full_name') or not data.get('password'):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Check if user already exists
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        # Create new user (hash password)
        new_user = User(
            username=data['username'],
            email=data['email'],
            full_name=data['full_name'],
            password=generate_password_hash(data['password']),
            role=data.get('role', 'Agent'),
            department=data.get('department', 'Support'),
            is_active=data.get('is_active', True)
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return jsonify({'message': 'User created successfully', 'user': new_user.to_dict()}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['PUT'])
@admin_required
def update_user(user_id):
    """Update an existing user"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        # Check if new email/username already exists
        if 'email' in data and data['email'] != user.email:
            if User.query.filter_by(email=data['email']).first():
                return jsonify({'error': 'Email already exists'}), 400
        
        if 'username' in data and data['username'] != user.username:
            if User.query.filter_by(username=data['username']).first():
                return jsonify({'error': 'Username already exists'}), 400
        
        # Update fields
        if 'username' in data:
            user.username = data['username']
        if 'email' in data:
            user.email = data['email']
        if 'full_name' in data:
            user.full_name = data['full_name']
        if 'role' in data:
            user.role = data['role']
        if 'department' in data:
            user.department = data['department']
        if 'is_active' in data:
            user.is_active = data['is_active']

        # Update password if provided
        if 'password' in data and data['password']:
            user.password = generate_password_hash(data['password'])

        user.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({'message': 'User updated successfully', 'user': user.to_dict()}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['DELETE'])
@admin_required
def delete_user(user_id):
    """Delete a user"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'message': 'User deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/users/<int:user_id>/reset-password', methods=['POST'])
@admin_required
def reset_password(user_id):
    """Reset user password"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        new_password = data.get('new_password')
        
        if not new_password:
            return jsonify({'error': 'New password is required'}), 400
        
        user.password = generate_password_hash(new_password)
        user.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({'message': 'Password reset successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500



@app.route('/api/tickets', methods=['POST'])
def create_ticket():
    """
    Create a new ticket
    
    Request JSON:
    {
        "title": "string",
        "description": "string",
        "customer_id": "string",
        "user_id": "string",
        "issue_type": "string",
        "attachments": ["file1", "file2"],
        "customer_email": "email@example.com",
        "customer_category": "premium|standard"
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['title', 'description', 'issue_type']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Generate ticket ID
        ticket_id = generate_ticket_id()
        
        # Smart routing: assign department based on keywords in title and description
        client_department = data.get('department')
        if client_department:
            department = client_department
            routing_priority = None
        else:
            department, routing_priority = route_ticket_to_department(data['title'], data['description'])

        # Get priority based on issue type and customer category
        customer_category = data.get('customer_category')
        priority = get_priority_by_issue_type_and_customer(data['issue_type'], customer_category)
        
        # Prepare attachments
        attachments_json = json.dumps(data.get('attachments', []))
        
        # Create ticket
        ticket = Ticket(
            ticket_id=ticket_id,
            title=data['title'],
            description=data['description'],
            customer_id=data.get('customer_id'),
            user_id=data.get('user_id'),
            issue_type=data['issue_type'],
            status='New',
            priority=priority,
            department=department,
            attachments=attachments_json,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        db.session.add(ticket)
        db.session.flush()  # Get the ID before commit
        
        # Write audit log
        if client_department:
            audit_details = f"Ticket created by user {data.get('user_id')} for customer {data.get('customer_id')}. Assigned to {department} department by user."
        else:
            audit_details = f"Ticket created by user {data.get('user_id')} for customer {data.get('customer_id')}. Auto-routed to {department} department."
        write_audit_log(ticket_id, data.get('user_id'), 'Created', audit_details)
        
        # Send auto-response to customer
        customer_email = data.get('customer_email', f"{data.get('customer_id')}@bank.com")
        send_auto_response(
            data.get('customer_id'),
            customer_email,
            ticket_id,
            datetime.utcnow().isoformat()
        )
        
        db.session.commit()
        
        response_data = ticket.to_dict()
        response_data['message'] = 'Ticket created successfully'
        
        return jsonify(response_data), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/tickets', methods=['GET'])
def get_tickets():
    """Get all tickets"""
    try:
        tickets = Ticket.query.all()
        return jsonify([ticket.to_dict() for ticket in tickets]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/tickets/<ticket_id>', methods=['GET'])
def get_ticket(ticket_id):
    """Get a specific ticket by ticket_id"""
    try:
        ticket = Ticket.query.filter_by(ticket_id=ticket_id).first()
        if not ticket:
            return jsonify({'error': 'Ticket not found'}), 404
        return jsonify(ticket.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/tickets/<ticket_id>', methods=['PUT'])
def update_ticket(ticket_id):
    """Update a ticket"""
    try:
        ticket = Ticket.query.filter_by(ticket_id=ticket_id).first()
        if not ticket:
            return jsonify({'error': 'Ticket not found'}), 404
        
        data = request.get_json()
        
        # Update allowed fields
        allowed_fields = ['title', 'description', 'status', 'priority', 'issue_type']
        for field in allowed_fields:
            if field in data:
                setattr(ticket, field, data[field])
        
        user_id = data.get('user_id')
        action = f"Updated {', '.join([f for f in allowed_fields if f in data])}"
        write_audit_log(ticket_id, user_id, action)
        
        db.session.commit()
        
        return jsonify(ticket.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@app.route('/api/audit-logs/<ticket_id>', methods=['GET'])
def get_audit_logs(ticket_id):
    """Get audit logs for a specific ticket"""
    try:
        logs = AuditLog.query.filter_by(ticket_id=ticket_id).order_by(AuditLog.timestamp.desc()).all()
        return jsonify([log.to_dict() for log in logs]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/notifications/<ticket_id>', methods=['GET'])
def get_notifications(ticket_id):
    """Get notifications sent for a specific ticket"""
    try:
        notifications = CustomerNotification.query.filter_by(ticket_id=ticket_id).all()
        return jsonify([notif.to_dict() for notif in notifications]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'API is running',
        'service': 'Onit Microfinance Bank - Ticket Management System',
        'version': '1.0.0',
        'timestamp': datetime.utcnow().isoformat()
    }), 200


# Initialize database
def init_db():
    """Initialize database tables"""
    with app.app_context():
        db.create_all()
        # Create default test users if they don't exist
        try:
            # Admin user
            if not User.query.filter_by(username='admin').first():
                admin = User(
                    username='admin',
                    email='admin@onit.local',
                    full_name='System Administrator',
                    password=generate_password_hash('AdminPass123!'),
                    role='Admin',
                    department='Operations',
                    is_active=True
                )
                db.session.add(admin)

            # Supervisor user
            if not User.query.filter_by(username='supervisor').first():
                sup = User(
                    username='supervisor',
                    email='supervisor@onit.local',
                    full_name='Team Supervisor',
                    password=generate_password_hash('SuperPass123!'),
                    role='Supervisor',
                    department='Support',
                    is_active=True
                )
                db.session.add(sup)

            # Agent user
            if not User.query.filter_by(username='agent').first():
                agent = User(
                    username='agent',
                    email='agent@onit.local',
                    full_name='Support Agent',
                    password=generate_password_hash('AgentPass123!'),
                    role='Agent',
                    department='Support',
                    is_active=True
                )
                db.session.add(agent)

            db.session.commit()
        except Exception:
            db.session.rollback()

        print("Database tables created successfully")


if __name__ == '__main__':
    init_db()
    app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)
