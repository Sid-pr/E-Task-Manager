import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { projectsAPI, tasksAPI } from '../api/client';
import { useAuth } from '../context/AuthContext';
import TaskCard from '../components/TaskCard';
import './ProjectDetail.css';

export default function ProjectDetail() {
  const { projectId } = useParams();
  const { user } = useAuth();
  const [project, setProject] = useState(null);
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showTaskForm, setShowTaskForm] = useState(false);
  const [showMemberForm, setShowMemberForm] = useState(false);
  const [taskForm, setTaskForm] = useState({
    title: '',
    description: '',
    priority: 'Medium',
    due_date: '',
  });
  const [memberForm, setMemberForm] = useState({ userEmail: '' });
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    fetchProject();
    fetchTasks();
  }, [projectId]);

  const fetchProject = async () => {
    try {
      const res = await projectsAPI.getById(projectId);
      setProject(res.data);
    } catch (err) {
      setError('Failed to load project');
    }
  };

  const fetchTasks = async () => {
    try {
      const res = await tasksAPI.getProjectTasks(projectId);
      setTasks(res.data.tasks);
      setLoading(false);
    } catch (err) {
      setError('Failed to load tasks');
      setLoading(false);
    }
  };

  const handleCreateTask = async (e) => {
    e.preventDefault();
    setSubmitting(true);

    try {
      await tasksAPI.create(
        projectId,
        taskForm.title,
        taskForm.description,
        null,
        taskForm.priority,
        taskForm.due_date
      );
      setTaskForm({ title: '', description: '', priority: 'Medium', due_date: '' });
      setShowTaskForm(false);
      fetchTasks();
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to create task');
    } finally {
      setSubmitting(false);
    }
  };

  const handleAddMember = async (e) => {
    e.preventDefault();
    setSubmitting(true);

    try {
      await projectsAPI.addMember(projectId, memberForm.userEmail, 'Member');
      setMemberForm({ userEmail: '' });
      setShowMemberForm(false);
      fetchProject();
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to add member');
    } finally {
      setSubmitting(false);
    }
  };

  const isAdmin = project && project.members.find(m => m.user_id === user?.id)?.role === 'Admin';

  if (loading) return <div className="project-detail">Loading...</div>;
  if (!project) return <div className="project-detail">Project not found</div>;

  return (
    <div className="project-detail">
      <h1>{project.name}</h1>
      <p className="description">{project.description}</p>

      {error && <div className="error-message">{error}</div>}

      <div className="project-sections">
        <div className="section">
          <div className="section-header">
            <h2>Tasks</h2>
            <button onClick={() => setShowTaskForm(!showTaskForm)} className="btn-primary">
              {showTaskForm ? 'Cancel' : '+ New Task'}
            </button>
          </div>

          {showTaskForm && (
            <form className="task-form" onSubmit={handleCreateTask}>
              <input
                type="text"
                placeholder="Task Title"
                value={taskForm.title}
                onChange={(e) => setTaskForm({ ...taskForm, title: e.target.value })}
                required
              />
              <textarea
                placeholder="Description"
                value={taskForm.description}
                onChange={(e) => setTaskForm({ ...taskForm, description: e.target.value })}
              />
              <select
                value={taskForm.priority}
                onChange={(e) => setTaskForm({ ...taskForm, priority: e.target.value })}
              >
                <option value="Low">Low Priority</option>
                <option value="Medium">Medium Priority</option>
                <option value="High">High Priority</option>
              </select>
              <input
                type="date"
                value={taskForm.due_date}
                onChange={(e) => setTaskForm({ ...taskForm, due_date: e.target.value })}
              />
              <button type="submit" disabled={submitting}>
                {submitting ? 'Creating...' : 'Create Task'}
              </button>
            </form>
          )}

          <div className="tasks-list">
            {tasks.length === 0 ? (
              <p className="empty-message">No tasks yet</p>
            ) : (
              tasks.map((task) => (
                <TaskCard key={task.id} task={task} onUpdate={fetchTasks} />
              ))
            )}
          </div>
        </div>

        <div className="section">
          <div className="section-header">
            <h2>Team ({project.members.length})</h2>
            {isAdmin && (
              <button onClick={() => setShowMemberForm(!showMemberForm)} className="btn-primary">
                {showMemberForm ? 'Cancel' : '+ Add Member'}
              </button>
            )}
          </div>

          {showMemberForm && isAdmin && (
            <form className="member-form" onSubmit={handleAddMember}>
              <input
                type="email"
                placeholder="Member Email"
                value={memberForm.userEmail}
                onChange={(e) => setMemberForm({ ...memberForm, userEmail: e.target.value })}
                required
              />
              <button type="submit" disabled={submitting}>
                {submitting ? 'Adding...' : 'Add Member'}
              </button>
            </form>
          )}

          <div className="members-list">
            {project.members.map((member) => (
              <div key={member.user_id} className="member-item">
                <span>{member.user_id}</span>
                <span className="role">{member.role}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
