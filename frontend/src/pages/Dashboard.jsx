import React, { useState, useEffect } from 'react';
import { tasksAPI } from '../api/client';
import TaskCard from '../components/TaskCard';
import './Dashboard.css';

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [tasks, setTasks] = useState([]);
  const [overdueTasks, setOverdueTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboard();
  }, []);

  const fetchDashboard = async () => {
    try {
      const res = await tasksAPI.getDashboard();
      setStats(res.data.stats);
      setTasks(res.data.assigned_tasks);
      setOverdueTasks(res.data.overdue_tasks);
      setError('');
    } catch (err) {
      setError('Failed to load dashboard');
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="dashboard">Loading...</div>;

  return (
    <div className="dashboard">
      <h1>Dashboard</h1>

      {error && <div className="error-message">{error}</div>}

      {stats && (
        <div className="stats-container">
          <div className="stat-card">
            <div className="stat-value">{stats.total_assigned}</div>
            <div className="stat-label">Total Assigned</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">{stats.in_progress}</div>
            <div className="stat-label">In Progress</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">{stats.completed}</div>
            <div className="stat-label">Completed</div>
          </div>
          <div className="stat-card overdue">
            <div className="stat-value">{stats.overdue}</div>
            <div className="stat-label">Overdue</div>
          </div>
        </div>
      )}

      {overdueTasks.length > 0 && (
        <div className="section">
          <h2>Overdue Tasks ({overdueTasks.length})</h2>
          <div className="tasks-list">
            {overdueTasks.map((task) => (
              <TaskCard key={task.id} task={task} />
            ))}
          </div>
        </div>
      )}

      <div className="section">
        <h2>My Tasks</h2>
        {tasks.length === 0 ? (
          <p className="empty-message">No tasks assigned yet</p>
        ) : (
          <div className="tasks-list">
            {tasks.map((task) => (
              <TaskCard key={task.id} task={task} onUpdate={fetchDashboard} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
