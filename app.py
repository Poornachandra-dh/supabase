from flask import Flask, render_template, request, redirect, url_for, session, flash
from supabase import create_client, Client
import os
from werkzeug.utils import secure_filename
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = 'supabase-py-flask-app-1234'  # Change this to a secure random key

# Supabase configuration
SUPABASE_URL = "https://yoacyajwkolrrimvydxo.supabase.co"  # Replace with your Supabase URL
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InlvYWN5YWp3a29scnJpbXZ5ZHhvIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjQ1MDQzMDQsImV4cCI6MjA4MDA4MDMwNH0.4QtHTUz-Arbu-7BqU_UUs8uSxMnILSJrNLCEJDl-IZM"  # Replace with your Supabase anon key

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# File upload configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        try:
            # Sign in with Supabase
            response = supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            
            session['user'] = {
                'id': response.user.id,
                'email': response.user.email
            }
            session['access_token'] = response.session.access_token
            
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
            
        except Exception as e:
            flash(f'Login failed: {str(e)}', 'error')
            return render_template('login.html')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return render_template('register.html')
        
        try:
            # Sign up with Supabase
            response = supabase.auth.sign_up({
                "email": email,
                "password": password
            })
            
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
            
        except Exception as e:
            flash(f'Registration failed: {str(e)}', 'error')
            return render_template('register.html')
    
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    try:
        # Fetch user's uploaded files from Supabase with auth token
        supabase.postgrest.auth(session['access_token'])
        response = supabase.table('files').select('*').eq('user_id', session['user']['id']).execute()
        files = response.data
        
        return render_template('dashboard.html', user=session['user'], files=files)
    except Exception as e:
        flash(f'Error fetching files: {str(e)}', 'error')
        return render_template('dashboard.html', user=session['user'], files=[])

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if 'file' not in request.files:
        flash('No file selected', 'error')
        return redirect(url_for('dashboard'))
    
    file = request.files['file']
    
    if file.filename == '':
        flash('No file selected', 'error')
        return redirect(url_for('dashboard'))
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        try:
            # Save file locally
            file.save(filepath)
            
            # Upload to Supabase Storage (optional)
            with open(filepath, 'rb') as f:
                supabase.storage.from_('files').upload(
                    path=f"{session['user']['id']}/{unique_filename}",
                    file=f,
                    file_options={"content-type": file.content_type}
                )
            
            # Store file metadata in database
            file_data = {
                'user_id': session['user']['id'],
                'filename': filename,
                'unique_filename': unique_filename,
                'file_size': os.path.getsize(filepath),
                'uploaded_at': datetime.now().isoformat()
            }
            
            # Use the access token for authenticated requests
            supabase.postgrest.auth(session['access_token'])
            supabase.table('files').insert(file_data).execute()
            
            flash('File uploaded successfully!', 'success')
            
        except Exception as e:
            flash(f'Upload failed: {str(e)}', 'error')
            if os.path.exists(filepath):
                os.remove(filepath)
    else:
        flash('File type not allowed', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    try:
        supabase.auth.sign_out()
    except:
        pass
    
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)