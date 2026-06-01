from flask import Flask, request, jsonify, session, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date, timedelta
from werkzeug.security import generate_password_hash, check_password_hash
import os
import sys

# 确定基础目录
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
    WEB_FOLDER = os.path.join(BASE_DIR, 'web')
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    WEB_FOLDER = os.path.join(BASE_DIR, '..', 'web')

app = Flask(__name__, static_folder=WEB_FOLDER, static_url_path='')
app.config['SECRET_KEY'] = 'dev-secret-key-12345'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///timesheet.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
CORS(app, supports_credentials=True)
db = SQLAlchemy(app)

# 首页路由 - 提供前端页面
@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    employee_id = db.Column(db.String(50), unique=True, nullable=False)
    department = db.Column(db.String(100))
    position = db.Column(db.String(100))
    role = db.Column(db.String(20), default='member')
    hourly_rate = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.now)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    code = db.Column(db.String(100), unique=True, nullable=False)
    manager_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    status = db.Column(db.String(20), default='active')
    budget = db.Column(db.Float, default=0.0)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.now)

    manager = db.relationship('User', backref='managed_projects')

class Timesheet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey('project.id'), nullable=False)
    work_date = db.Column(db.Date, nullable=False)
    task_description = db.Column(db.Text, nullable=False)
    hours = db.Column(db.Float, nullable=False)
    work_type = db.Column(db.String(50), default='R&D-D')
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.now)

    user = db.relationship('User', backref='timesheets')
    project = db.relationship('Project', backref='timesheets')

def init_db():
    with app.app_context():
        db.create_all()
        
        if not User.query.filter_by(username='admin').first():
            admin = User(
                username='admin',
                name='系统管理员',
                employee_id='ADMIN001',
                department='管理部',
                position='系统管理员',
                role='admin',
                hourly_rate=100.0
            )
            admin.set_password('admin123')
            db.session.add(admin)
            
            member = User(
                username='user1',
                name='张三',
                employee_id='EMP001',
                department='研发部',
                position='开发工程师',
                role='member',
                hourly_rate=50.0
            )
            member.set_password('123456')
            db.session.add(member)
            
            manager = User(
                username='manager',
                name='李经理',
                employee_id='MGR001',
                department='研发部',
                position='项目经理',
                role='manager',
                hourly_rate=80.0
            )
            manager.set_password('123456')
            db.session.add(manager)
            
            project1 = Project(
                name='新一代智能AI助手',
                code='PRJ001',
                manager_id=3,
                status='active',
                budget=1000000.0,
                start_date=date(2024, 1, 1),
                end_date=date(2024, 12, 31),
                description='智能AI助手研发项目'
            )
            db.session.add(project1)
            
            project2 = Project(
                name='内部管理系统升级',
                code='PRJ002',
                manager_id=3,
                status='active',
                budget=500000.0,
                start_date=date(2024, 6, 1),
                description='内部管理系统升级项目'
            )
            db.session.add(project2)
            
            db.session.commit()

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(username=data.get('username')).first()
    if user and user.check_password(data.get('password')):
        session['user_id'] = user.id
        return jsonify({
            'success': True,
            'user': {
                'id': user.id,
                'username': user.username,
                'name': user.name,
                'role': user.role,
                'department': user.department
            }
        })
    return jsonify({'success': False, 'message': '用户名或密码错误'}), 401

@app.route('/api/logout', methods=['POST'])
def logout():
    session.pop('user_id', None)
    return jsonify({'success': True})

@app.route('/api/current-user')
def current_user():
    if 'user_id' not in session:
        return jsonify({'success': False}), 401
    user = User.query.get(session['user_id'])
    return jsonify({
        'success': True,
        'user': {
            'id': user.id,
            'username': user.username,
            'name': user.name,
            'role': user.role,
            'department': user.department,
            'employee_id': user.employee_id
        }
    })

@app.route('/api/users')
def get_users():
    users = User.query.all()
    return jsonify([{
        'id': u.id,
        'username': u.username,
        'name': u.name,
        'employee_id': u.employee_id,
        'department': u.department,
        'position': u.position,
        'role': u.role,
        'hourly_rate': u.hourly_rate
    } for u in users])

@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.json
    user = User(
        username=data['username'],
        name=data['name'],
        employee_id=data['employee_id'],
        department=data.get('department'),
        position=data.get('position'),
        role=data.get('role', 'member'),
        hourly_rate=data.get('hourly_rate', 0)
    )
    user.set_password(data.get('password', '123456'))
    db.session.add(user)
    db.session.commit()
    return jsonify({'success': True, 'id': user.id})

@app.route('/api/projects')
def get_projects():
    projects = Project.query.all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'code': p.code,
        'manager_id': p.manager_id,
        'manager_name': p.manager.name if p.manager else None,
        'status': p.status,
        'budget': p.budget,
        'start_date': p.start_date.strftime('%Y-%m-%d') if p.start_date else None,
        'end_date': p.end_date.strftime('%Y-%m-%d') if p.end_date else None,
        'description': p.description
    } for p in projects])

@app.route('/api/projects', methods=['POST'])
def create_project():
    data = request.json
    project = Project(
        name=data['name'],
        code=data['code'],
        manager_id=data.get('manager_id'),
        status=data.get('status', 'active'),
        budget=data.get('budget', 0),
        start_date=datetime.strptime(data['start_date'], '%Y-%m-%d').date() if data.get('start_date') else None,
        end_date=datetime.strptime(data['end_date'], '%Y-%m-%d').date() if data.get('end_date') else None,
        description=data.get('description')
    )
    db.session.add(project)
    db.session.commit()
    return jsonify({'success': True, 'id': project.id})

@app.route('/api/timesheets')
def get_timesheets():
    user_id = request.args.get('user_id')
    project_id = request.args.get('project_id')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = Timesheet.query
    
    if user_id:
        query = query.filter_by(user_id=int(user_id))
    if project_id:
        query = query.filter_by(project_id=int(project_id))
    if start_date:
        query = query.filter(Timesheet.work_date >= datetime.strptime(start_date, '%Y-%m-%d').date())
    if end_date:
        query = query.filter(Timesheet.work_date <= datetime.strptime(end_date, '%Y-%m-%d').date())
    
    timesheets = query.order_by(Timesheet.work_date.desc()).all()
    
    return jsonify([{
        'id': t.id,
        'user_id': t.user_id,
        'user_name': t.user.name,
        'project_id': t.project_id,
        'project_name': t.project.name,
        'work_date': t.work_date.strftime('%Y-%m-%d'),
        'task_description': t.task_description,
        'hours': t.hours,
        'work_type': t.work_type,
        'status': t.status
    } for t in timesheets])

@app.route('/api/timesheets', methods=['POST'])
def create_timesheet():
    try:
        data = request.json
        print('接收到的数据:', data)
        
        # 处理日期格式，支持 ISO 格式
        work_date_str = data['work_date']
        if 'T' in work_date_str:
            work_date = datetime.fromisoformat(work_date_str.split('T')[0]).date()
        else:
            work_date = datetime.strptime(work_date_str, '%Y-%m-%d').date()
        
        timesheet = Timesheet(
            user_id=int(data['user_id']),
            project_id=int(data['project_id']),
            work_date=work_date,
            task_description=data['task_description'],
            hours=float(data['hours']),
            work_type=data.get('work_type', 'R&D-D')
        )
        db.session.add(timesheet)
        db.session.commit()
        return jsonify({'success': True, 'id': timesheet.id})
    except Exception as e:
        print('错误:', str(e))
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/timesheets/<int:id>', methods=['PUT'])
def update_timesheet(id):
    try:
        data = request.json
        print('更新工时:', data)
        timesheet = Timesheet.query.get_or_404(id)
        
        if 'project_id' in data:
            timesheet.project_id = int(data['project_id'])
        if 'task_description' in data:
            timesheet.task_description = data['task_description']
        if 'hours' in data:
            timesheet.hours = float(data['hours'])
        if 'work_type' in data:
            timesheet.work_type = data['work_type']
        if 'status' in data:
            timesheet.status = data['status']
        if 'work_date' in data:
            work_date_str = data['work_date']
            if 'T' in work_date_str:
                timesheet.work_date = datetime.fromisoformat(work_date_str.split('T')[0]).date()
            else:
                timesheet.work_date = datetime.strptime(work_date_str, '%Y-%m-%d').date()
        
        db.session.commit()
        return jsonify({'success': True})
    except Exception as e:
        print('更新失败:', str(e))
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/timesheets/<int:id>', methods=['DELETE'])
def delete_timesheet(id):
    timesheet = Timesheet.query.get_or_404(id)
    db.session.delete(timesheet)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/reports/dashboard')
def dashboard_report():
    today = date.today()
    first_day = today.replace(day=1)
    
    total_timesheets = Timesheet.query.filter(Timesheet.work_date >= first_day).count()
    total_hours = db.session.query(db.func.sum(Timesheet.hours)).filter(Timesheet.work_date >= first_day).scalar() or 0
    
    project_hours = db.session.query(
        Project.name,
        db.func.sum(Timesheet.hours).label('total')
    ).join(Timesheet).filter(Timesheet.work_date >= first_day).group_by(Project.id).all()
    
    user_hours = db.session.query(
        User.name,
        db.func.sum(Timesheet.hours).label('total')
    ).join(Timesheet).filter(Timesheet.work_date >= first_day).group_by(User.id).all()
    
    return jsonify({
        'total_timesheets': total_timesheets,
        'total_hours': round(total_hours, 2),
        'project_hours': [{'name': p[0], 'hours': round(p[1], 2)} for p in project_hours],
        'user_hours': [{'name': u[0], 'hours': round(u[1], 2)} for u in user_hours]
    })

if __name__ == '__main__':
    init_db()
    
    # 自动打开浏览器
    def open_browser():
        import webbrowser
        import time
        time.sleep(1.5)
        webbrowser.open('http://127.0.0.1:5000')
    
    if not os.environ.get('WERKZEUG_RUN_MAIN'):
        import threading
        threading.Thread(target=open_browser, daemon=True).start()
    
    print("=" * 50)
    print("   研发工时管理系统")
    print("=" * 50)
    print("")
    print("   访问地址: http://127.0.0.1:5000")
    print("")
    print("   测试账号:")
    print("     管理员:  admin / admin123")
    print("     员工:    user1 / 123456")
    print("     经理:    manager / 123456")
    print("")
    print("   按 Ctrl+C 停止服务")
    print("=" * 50)
    print("")
    
    app.run(debug=False, host='127.0.0.1', port=5000)
