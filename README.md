# Team Task Manager - Full-Stack Application

A complete project and task management system with team collaboration, role-based access control, and real-time task tracking.

## 🚀 Features

- **User Authentication**: Secure signup/login with JWT tokens
- **Project Management**: Create, edit, and delete projects
- **Team Collaboration**: Add team members with role-based permissions (Admin/Member)
- **Task Management**: Create, assign, update, and track task status
- **Dashboard**: Quick overview of assigned tasks, statistics, and overdue items
- **Task Tracking**: Set priorities, due dates, and track progress
- **Status Management**: Track tasks through Todo → In Progress → Done
- **Role-Based Access Control**: Admin can manage projects and members; Members can view and update tasks

## 🏗️ Tech Stack

**Backend:**
- Flask (Python web framework)
- MongoDB (NoSQL database)
- Flask-JWT-Extended (JWT authentication)
- PyMongo (MongoDB driver)

**Frontend:**
- React 18 (UI framework)
- React Router (navigation)
- Axios (HTTP client)
- Vite (build tool)

**Deployment:**
- Railway (cloud deployment platform)

## 📋 Prerequisites

- Node.js 16+ and npm
- Python 3.8+
- MongoDB instance (local or cloud)
- Git

## 🛠️ Local Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd team-task-manager
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Configure Environment Variables
Create a `.env` file in the `backend` directory:

```env
FLASK_ENV=development
FLASK_APP=app.py
JWT_SECRET_KEY=your-super-secret-key-change-this
MONGODB_URI=mongodb://localhost:27017/task_manager
DEBUG=True
```

#### Start Backend Server
```bash
python app.py
```
The backend will run on `http://localhost:5000`

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will run on `http://localhost:3000`

## 📚 API Documentation

### Authentication Routes

#### Signup
```http
POST /api/auth/signup
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "John Doe"
}

Response (201):
{
  "message": "User created successfully",
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}

Response (200):
{
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "name": "John Doe",
    "role": "Member",
    "created_at": "2024-01-15T10:30:00"
  }
}
```

#### Get Current User
```http
GET /api/auth/me
Authorization: Bearer <access_token>

Response (200):
{
  "id": "507f1f77bcf86cd799439011",
  "email": "user@example.com",
  "name": "John Doe",
  "role": "Member",
  "created_at": "2024-01-15T10:30:00"
}
```

### Project Routes

#### Get All User Projects
```http
GET /api/projects
Authorization: Bearer <access_token>

Response (200):
{
  "projects": [
    {
      "id": "507f1f77bcf86cd799439012",
      "name": "Website Redesign",
      "description": "Redesign the company website",
      "owner_id": "507f1f77bcf86cd799439011",
      "members": [
        {
          "user_id": "507f1f77bcf86cd799439011",
          "role": "Admin"
        }
      ],
      "created_at": "2024-01-15T10:30:00",
      "updated_at": "2024-01-15T10:30:00"
    }
  ]
}
```

#### Create Project
```http
POST /api/projects
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Website Redesign",
  "description": "Redesign the company website"
}

Response (201):
{
  "message": "Project created successfully",
  "project": { ... }
}
```

#### Get Project Details
```http
GET /api/projects/:projectId
Authorization: Bearer <access_token>

Response (200):
{
  "id": "507f1f77bcf86cd799439012",
  "name": "Website Redesign",
  ...
}
```

#### Update Project (Admin Only)
```http
PUT /api/projects/:projectId
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Updated Project Name",
  "description": "Updated description"
}

Response (200):
{
  "message": "Project updated successfully",
  "project": { ... }
}
```

#### Delete Project (Admin Only)
```http
DELETE /api/projects/:projectId
Authorization: Bearer <access_token>

Response (200):
{
  "message": "Project deleted successfully"
}
```

#### Add Member to Project (Admin Only)
```http
POST /api/projects/:projectId/members
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "user_email": "member@example.com",
  "role": "Member"
}

Response (200):
{
  "message": "Member added successfully",
  "project": { ... }
}
```

#### Remove Member from Project (Admin Only)
```http
DELETE /api/projects/:projectId/members/:userId
Authorization: Bearer <access_token>

Response (200):
{
  "message": "Member removed successfully",
  "project": { ... }
}
```

### Task Routes

#### Get Project Tasks
```http
GET /api/projects/:projectId/tasks
Authorization: Bearer <access_token>

Response (200):
{
  "tasks": [
    {
      "id": "507f1f77bcf86cd799439013",
      "title": "Design homepage",
      "description": "Create mockups for the new homepage",
      "project_id": "507f1f77bcf86cd799439012",
      "assigned_to_id": "507f1f77bcf86cd799439014",
      "created_by_id": "507f1f77bcf86cd799439011",
      "status": "In Progress",
      "priority": "High",
      "due_date": "2024-02-15T00:00:00",
      "created_at": "2024-01-15T10:30:00",
      "updated_at": "2024-01-15T11:00:00"
    }
  ]
}
```

#### Create Task
```http
POST /api/projects/:projectId/tasks
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "Design homepage",
  "description": "Create mockups for the new homepage",
  "assigned_to_id": "507f1f77bcf86cd799439014",
  "priority": "High",
  "due_date": "2024-02-15"
}

Response (201):
{
  "message": "Task created successfully",
  "task": { ... }
}
```

#### Update Task
```http
PUT /api/tasks/:taskId
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "priority": "Medium",
  "due_date": "2024-02-20",
  "assigned_to_id": "507f1f77bcf86cd799439014"
}

Response (200):
{
  "message": "Task updated successfully",
  "task": { ... }
}
```

#### Update Task Status
```http
PATCH /api/tasks/:taskId/status
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "status": "Done"
}

Response (200):
{
  "message": "Task status updated successfully",
  "task": { ... }
}
```

Valid statuses: `Todo`, `In Progress`, `Done`

#### Delete Task (Creator Only)
```http
DELETE /api/tasks/:taskId
Authorization: Bearer <access_token>

Response (200):
{
  "message": "Task deleted successfully"
}
```

### Dashboard Route

#### Get Dashboard Statistics
```http
GET /api/dashboard
Authorization: Bearer <access_token>

Response (200):
{
  "stats": {
    "total_assigned": 5,
    "completed": 2,
    "in_progress": 2,
    "todo": 1,
    "overdue": 1
  },
  "assigned_tasks": [ ... ],
  "overdue_tasks": [ ... ],
  "total_created": 12
}
```

## 🚀 Deployment on Railway

### Prerequisites
- Railway account (https://railway.app)
- GitHub account with your code pushed

### Deployment Steps

1. **Connect Repository**
   - Go to Railway.app
   - Click "New Project"
   - Select "Deploy from GitHub"
   - Authorize and select your repository

2. **Configure MongoDB**
   - In Railway project, click "Add Service"
   - Select "MongoDB"
   - Railway will create a MongoDB instance automatically

3. **Configure Backend Service**
   - Railway automatically detects Python and creates a service
   - Go to the service settings
   - Set environment variables:
     ```
     FLASK_ENV=production
     JWT_SECRET_KEY=<generate-a-strong-secret-key>
     MONGODB_URI=<railway-mongodb-uri>
     ```

4. **Build and Deploy**
   - Update your `Procfile` to build the React app first:
     ```
     web: bash build.sh && cd backend && gunicorn app:app
     ```
   - Push changes to GitHub
   - Railway will automatically deploy

5. **Custom Domain (Optional)**
   - In Railway project settings, add a custom domain
   - Configure DNS records

## 🧪 Testing

### Manual API Testing with Curl

```bash
# Signup
curl -X POST http://localhost:5000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123",
    "name": "Test User"
  }'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }'

# Get projects (use token from login response)
curl -X GET http://localhost:5000/api/projects \
  -H "Authorization: Bearer <your-access-token>"
```

## 📁 Project Structure

```
team-task-manager/
├── backend/
│   ├── models/
│   │   ├── user.py
│   │   ├── project.py
│   │   └── task.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── projects.py
│   │   └── tasks.py
│   ├── middleware/
│   │   └── auth.py
│   ├── utils/
│   │   └── validators.py
│   ├── app.py
│   ├── config.py
│   ├── database.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   │   └── client.js
│   │   ├── context/
│   │   │   └── AuthContext.jsx
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Signup.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Projects.jsx
│   │   │   └── ProjectDetail.jsx
│   │   ├── components/
│   │   │   ├── Navigation.jsx
│   │   │   └── TaskCard.jsx
│   │   ├── App.jsx
│   │   └── App.css
│   ├── package.json
│   └── vite.config.js
├── Procfile
├── build.sh
└── README.md
```

## 🔐 Security Notes

- Passwords are hashed using bcrypt
- JWT tokens expire after 7 days
- All API routes require authentication (except signup/login)
- Role-based access control for sensitive operations
- Input validation on all endpoints
- CORS configured for frontend domain

## 🐛 Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB is running locally: `mongod`
- Or update `MONGODB_URI` to use MongoDB Atlas cloud URL

### Port Already in Use
- Backend: Change port in `app.py` run() call
- Frontend: Vite will use next available port

### CORS Errors
- Ensure CORS is enabled in Flask app
- Check frontend API URL in `src/api/client.js`

### Token Validation Errors
- Verify JWT_SECRET_KEY is set in .env
- Check token format: `Bearer <token>`

## 📞 Support

For issues or questions, please create a GitHub issue in the repository.

## 📄 License

MIT License - feel free to use this project for learning and development.

## 🎯 Future Enhancements

- Task comments and activity log
- File attachments for tasks
- Task filtering and advanced search
- Email notifications
- User profile customization
- Recurring tasks
- Task dependencies
- Time tracking
- Analytics and reporting

---

**Happy Task Managing! 🎉**
