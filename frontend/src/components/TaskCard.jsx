import React, { useState } from 'react';
import { tasksAPI } from '../api/client';
import './TaskCard.css';

export default function TaskCard({ task, onUpdate }) {
  const [status, setStatus] = useState(task.status);
  const [isUpdating, setIsUpdating] = useState(false);
  const [error, setError] = useState('');

  const handleStatusChange = async (newStatus) => {
    setIsUpdating(true);
    try {
      await tasksAPI.updateStatus(task.id, newStatus);
      setStatus(newStatus);
      setError('');
      if (onUpdate) onUpdate();
    } catch (err) {
      setError('Failed to update status');
    } finally {
      setIsUpdating(false);
    }
  };

  const handleDelete = async () => {
    if (!confirm('Delete this task?')) return;

    try {
      await tasksAPI.delete(task.id);
      if (onUpdate) onUpdate();
    } catch (err) {
      setError('Failed to delete task');
    }
  };

  const isOverdue = task.due_date && new Date(task.due_date) < new Date() && status !== 'Done';

  return (
    <div className={`task-card ${isOverdue ? 'overdue' : ''}`}>
      <div className="task-header">
        <h4>{task.title}</h4>
        <span className={`priority ${task.priority.toLowerCase()}`}>{task.priority}</span>
      </div>

      <p className="task-description">{task.description}</p>

      {isOverdue && <div className="overdue-badge">Overdue</div>}

      {task.due_date && (
        <p className="due-date">
          Due: {new Date(task.due_date).toLocaleDateString()}
        </p>
      )}

      <div className="task-footer">
        <select
          value={status}
          onChange={(e) => handleStatusChange(e.target.value)}
          disabled={isUpdating}
          className="status-select"
        >
          <option value="Todo">Todo</option>
          <option value="In Progress">In Progress</option>
          <option value="Done">Done</option>
        </select>

        <button onClick={handleDelete} className="btn-delete">
          Delete
        </button>
      </div>

      {error && <p className="task-error">{error}</p>}
    </div>
  );
}
