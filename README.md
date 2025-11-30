# Flask File Upload Application with Supabase

A modern, secure file upload application built with Flask and Supabase. This application provides user authentication, file management, and cloud storage integration.

## 🚀 Features

- **User Authentication**: Secure registration and login system powered by Supabase Auth
- **File Upload**: Upload files with support for multiple file types (txt, pdf, images, documents)
- **Cloud Storage**: Automatic file storage in Supabase Storage buckets
- **File Management**: View and manage your uploaded files in a user-friendly dashboard
- **Session Management**: Secure session handling with Flask sessions
- **Modern UI**: Beautiful, responsive user interface with gradient designs
- **File Validation**: File type and size validation (16MB max)

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.8 or higher
- pip (Python package manager)
- A Supabase account and project ([Sign up here](https://supabase.com))

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Poornachandra-dh/supabase.git
   cd supabase
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv env
   ```

3. **Activate the virtual environment**
   
   On Windows:
   ```bash
   env\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source env/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Configuration

1. **Set up your Supabase project**
   - Create a new project at [Supabase](https://supabase.com)
   - Go to Project Settings > API
   - Copy your Project URL and anon/public key

2. **Configure the application**
   
   Open `app.py` and update the following:
   ```python
   SUPABASE_URL = "your-supabase-project-url"
   SUPABASE_KEY = "your-supabase-anon-key"
   ```

3. **Set up Supabase Storage**
   - In your Supabase dashboard, go to Storage
   - Create a new bucket named `files`
   - Set the bucket to public or configure RLS policies as needed

4. **Set up the database table**
   
   In your Supabase SQL Editor, run:
   ```sql
   CREATE TABLE files (
       id BIGSERIAL PRIMARY KEY,
       user_id UUID NOT NULL,
       filename TEXT NOT NULL,
       unique_filename TEXT NOT NULL,
       file_size BIGINT NOT NULL,
       uploaded_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
   );
   ```

5. **Configure environment variables (Optional)**
   
   For better security, consider using environment variables:
   ```python
   import os
   from dotenv import load_dotenv
   
   load_dotenv()
   
   SUPABASE_URL = os.getenv('SUPABASE_URL')
   SUPABASE_KEY = os.getenv('SUPABASE_KEY')
   app.secret_key = os.getenv('SECRET_KEY')
   ```
   
   Create a `.env` file:
   ```
   SUPABASE_URL=your-supabase-url
   SUPABASE_KEY=your-supabase-key
   SECRET_KEY=your-secret-key
   ```

## 🎯 Usage

1. **Start the Flask application**
   ```bash
   python app.py
   ```

2. **Access the application**
   - Open your browser and navigate to `http://localhost:5000`
   - Register a new account or login with existing credentials
   - Upload files through the dashboard

3. **File Upload**
   - Click "Choose File" and select a file
   - Click "Upload" to upload the file
   - Files are automatically saved to Supabase Storage and metadata is stored in the database

## 📁 Project Structure

```
supabase/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .gitignore            # Git ignore file
├── templates/            # HTML templates
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   └── dashboard.html    # Dashboard page
└── uploads/              # Local file storage (optional)
```

## 🔧 Technologies Used

- **Flask 3.0.0**: Web framework
- **Supabase 2.10.0**: Backend-as-a-Service (Authentication, Storage, Database)
- **Werkzeug 3.0.1**: WSGI utilities
- **python-dotenv 1.0.0**: Environment variable management
- **httpx 0.27.0**: HTTP client library

## 🔒 Security Considerations

- **Secret Key**: Change the `app.secret_key` in production to a secure random key
- **Environment Variables**: Use environment variables for sensitive data
- **File Validation**: Files are validated for type and size before upload
- **Secure Filenames**: Uses `secure_filename()` to prevent directory traversal attacks
- **Session Security**: Flask sessions are used for secure user state management

## 📝 API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Redirects to login or dashboard |
| GET/POST | `/login` | User login |
| GET/POST | `/register` | User registration |
| GET | `/dashboard` | User dashboard with file list |
| POST | `/upload` | File upload endpoint |
| GET | `/logout` | User logout |

## 🎨 Features in Detail

### Authentication
- Email and password-based authentication
- Session-based user management
- Secure logout functionality

### File Upload
- Supported file types: txt, pdf, png, jpg, jpeg, gif, doc, docx
- Maximum file size: 16MB
- Unique filename generation to prevent conflicts
- Automatic upload to Supabase Storage

### Dashboard
- View all uploaded files
- Display file metadata (name, size, upload date)
- User-specific file listing
- Flash messages for user feedback

## 🐛 Troubleshooting

### Common Issues

1. **Import Error**: Make sure the virtual environment is activated and dependencies are installed
2. **Supabase Connection Error**: Verify your Supabase URL and API key are correct
3. **Storage Upload Fails**: Ensure the `files` bucket exists in Supabase Storage
4. **Database Error**: Make sure the `files` table is created in your Supabase database

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Poornachandra-dh**

- GitHub: [@Poornachandra-dh](https://github.com/Poornachandra-dh)

## 🙏 Acknowledgments

- [Flask](https://flask.palletsprojects.com/) - The web framework used
- [Supabase](https://supabase.com/) - The backend platform
- All contributors who help improve this project

## 📞 Support

If you have any questions or issues, please open an issue on the [GitHub repository](https://github.com/Poornachandra-dh/supabase/issues).

---

⭐ If you find this project helpful, please consider giving it a star!

