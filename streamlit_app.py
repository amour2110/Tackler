"""
Task Tackler - Streamlit Version
A powerful task management and productivity app built with Streamlit
"""

import streamlit as st
import pandas as pd
import json
import datetime
import time
import random
from typing import List, Dict, Any
import plotly.express as px
import plotly.graph_objects as go
from streamlit_option_menu import option_menu

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #2b0066 0%, #7b1fa2 60%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #9b4dff, #ffd400);
        padding: 1.5rem;
        border-radius: 12px;
        color: #2b004e;
        text-align: center;
        font-weight: bold;
    }
    
    .task-item {
        background: rgba(155, 77, 255, 0.1);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 4px solid #9b4dff;
    }
    
    .completed-task {
        opacity: 0.6;
        text-decoration: line-through;
    }
    
    .quote-box {
        background: linear-gradient(135deg, #ffd400, #ffea61);
        padding: 1.5rem;
        border-radius: 12px;
        color: #2b004e;
        font-style: italic;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'tasks' not in st.session_state:
    st.session_state.tasks = []
if 'notes' not in st.session_state:
    st.session_state.notes = []
if 'streak' not in st.session_state:
    st.session_state.streak = {'count': 0, 'last': None}
if 'achievements' not in st.session_state:
    st.session_state.achievements = []
if 'settings' not in st.session_state:
    st.session_state.settings = {
        'theme': 'dark',
        'notifications': True,
        'auto_save': True
    }

# Sample data for demo
if not st.session_state.tasks:
    st.session_state.tasks = [
        {'id': 1, 'title': 'Welcome to Task Tackler!', 'completed': False, 'created': datetime.datetime.now(), 'priority': 'High'},
        {'id': 2, 'title': 'Set up your first project', 'completed': False, 'created': datetime.datetime.now(), 'priority': 'Medium'},
        {'id': 3, 'title': 'Explore the features', 'completed': True, 'created': datetime.datetime.now() - datetime.timedelta(days=1), 'priority': 'Low'},
    ]

if not st.session_state.notes:
    st.session_state.notes = [
        {'id': 1, 'title': 'Project Ideas', 'content': 'Brainstorm new features for the app', 'created': datetime.datetime.now()},
        {'id': 2, 'title': 'Meeting Notes', 'content': 'Discuss UI improvements with team', 'created': datetime.datetime.now() - datetime.timedelta(hours=2)},
    ]

# Utility functions
def save_data():
    """Save all data to session state"""
    pass  # In a real app, this would save to a database

def add_task(title: str, priority: str = "Medium"):
    """Add a new task"""
    new_task = {
        'id': len(st.session_state.tasks) + 1,
        'title': title,
        'completed': False,
        'created': datetime.datetime.now(),
        'priority': priority
    }
    st.session_state.tasks.append(new_task)
    save_data()

def toggle_task(task_id: int):
    """Toggle task completion status"""
    for task in st.session_state.tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            break
    save_data()

def delete_task(task_id: int):
    """Delete a task"""
    st.session_state.tasks = [task for task in st.session_state.tasks if task['id'] != task_id]
    save_data()

def add_note(title: str, content: str):
    """Add a new note"""
    new_note = {
        'id': len(st.session_state.notes) + 1,
        'title': title,
        'content': content,
        'created': datetime.datetime.now()
    }
    st.session_state.notes.append(new_note)
    save_data()

def get_random_quote():
    """Get a random motivational quote"""
    quotes = [
        "Bright goals, brighter wins.",
        "Progress, not perfection.",
        "Every expert was once a beginner.",
        "The only way to do great work is to love what you do.",
        "Success is the sum of small efforts repeated day in and day out.",
        "Don't watch the clock; do what it does. Keep going.",
        "The future belongs to those who believe in the beauty of their dreams.",
        "It is during our darkest moments that we must focus to see the light."
    ]
    return random.choice(quotes)

# Main header
st.markdown("""
<div class="main-header">
    <h1>🎯 Task Tackler</h1>
    <p>Bright days, focused nights ✨</p>
</div>
""", unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    st.image("https://via.placeholder.com/150x150/9b4dff/ffd400?text=TT", width=100)
    
    selected = option_menu(
        menu_title="Navigation",
        options=["Dashboard", "Tasks", "Notes", "Timer", "Analytics", "Settings"],
        icons=["house", "list-task", "sticky", "clock", "graph-up", "gear"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "#fafafa"},
            "icon": {"color": "#9b4dff", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "left",
                "margin": "0px",
                "--hover-color": "#eee",
            },
            "nav-link-selected": {"background-color": "#9b4dff"},
        }
    )

# Dashboard page
if selected == "Dashboard":
    st.header("📊 Dashboard")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        completed_tasks = len([task for task in st.session_state.tasks if task['completed']])
        st.metric("Completed Tasks", completed_tasks)
    
    with col2:
        pending_tasks = len([task for task in st.session_state.tasks if not task['completed']])
        st.metric("Pending Tasks", pending_tasks)
    
    with col3:
        st.metric("Current Streak", st.session_state.streak['count'])
    
    with col4:
        st.metric("Total Notes", len(st.session_state.notes))
    
    # Recent tasks
    st.subheader("📋 Recent Tasks")
    recent_tasks = sorted(st.session_state.tasks, key=lambda x: x['created'], reverse=True)[:5]
    
    for task in recent_tasks:
        status = "✅" if task['completed'] else "⏳"
        priority_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}[task['priority']]
        st.write(f"{status} {priority_color} {task['title']}")
    
    # Motivational quote
    st.markdown(f"""
    <div class="quote-box">
        <h3>💪 Daily Motivation</h3>
        <p>"{get_random_quote()}"</p>
    </div>
    """, unsafe_allow_html=True)

# Tasks page
elif selected == "Tasks":
    st.header("✅ Task Management")
    
    # Add new task
    with st.expander("➕ Add New Task", expanded=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            new_task_title = st.text_input("Task Title", placeholder="Enter your task...")
        with col2:
            priority = st.selectbox("Priority", ["Low", "Medium", "High"])
        
        if st.button("Add Task", type="primary"):
            if new_task_title:
                add_task(new_task_title, priority)
                st.success("Task added successfully!")
                st.rerun()
    
    # Task list
    st.subheader("📝 Your Tasks")
    
    if not st.session_state.tasks:
        st.info("No tasks yet. Add your first task above!")
    else:
        for task in st.session_state.tasks:
            with st.container():
                col1, col2, col3 = st.columns([1, 6, 1])
                
                with col1:
                    if st.button("✅" if task['completed'] else "⏳", key=f"toggle_{task['id']}"):
                        toggle_task(task['id'])
                        st.rerun()
                
                with col2:
                    priority_emoji = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}[task['priority']]
                    task_class = "completed-task" if task['completed'] else ""
                    st.markdown(f"""
                    <div class="task-item {task_class}">
                        <strong>{priority_emoji} {task['title']}</strong><br>
                        <small>Created: {task['created'].strftime('%Y-%m-%d %H:%M')}</small>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    if st.button("🗑️", key=f"delete_{task['id']}"):
                        delete_task(task['id'])
                        st.rerun()

# Notes page
elif selected == "Notes":
    st.header("🗒️ Notes")
    
    # Add new note
    with st.expander("➕ Add New Note", expanded=True):
        note_title = st.text_input("Note Title", placeholder="Enter note title...")
        note_content = st.text_area("Note Content", placeholder="Write your note here...", height=100)
        
        if st.button("Save Note", type="primary"):
            if note_title and note_content:
                add_note(note_title, note_content)
                st.success("Note saved successfully!")
                st.rerun()
    
    # Notes list
    st.subheader("📚 Your Notes")
    
    if not st.session_state.notes:
        st.info("No notes yet. Add your first note above!")
    else:
        for note in reversed(st.session_state.notes):
            with st.expander(f"📝 {note['title']} - {note['created'].strftime('%Y-%m-%d')}"):
                st.write(note['content'])
                st.caption(f"Created: {note['created'].strftime('%Y-%m-%d %H:%M')}")

# Timer page
elif selected == "Timer":
    st.header("⏱️ Focus Timer")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Pomodoro Timer")
        
        # Timer controls
        col_a, col_b, col_c = st.columns(3)
        
        with col_a:
            if st.button("🍅 Start (25 min)", type="primary", use_container_width=True):
                st.session_state.timer_running = True
                st.session_state.timer_start = time.time()
                st.session_state.timer_duration = 25 * 60  # 25 minutes
        
        with col_b:
            if st.button("☕ Short Break (5 min)", use_container_width=True):
                st.session_state.timer_running = True
                st.session_state.timer_start = time.time()
                st.session_state.timer_duration = 5 * 60  # 5 minutes
        
        with col_c:
            if st.button("🛌 Long Break (15 min)", use_container_width=True):
                st.session_state.timer_running = True
                st.session_state.timer_start = time.time()
                st.session_state.timer_duration = 15 * 60  # 15 minutes
        
        # Timer display
        if 'timer_running' in st.session_state and st.session_state.timer_running:
            elapsed = time.time() - st.session_state.timer_start
            remaining = max(0, st.session_state.timer_duration - elapsed)
            
            minutes = int(remaining // 60)
            seconds = int(remaining % 60)
            
            st.metric("Time Remaining", f"{minutes:02d}:{seconds:02d}")
            
            # Progress bar
            progress = (st.session_state.timer_duration - remaining) / st.session_state.timer_duration
            st.progress(progress)
            
            if remaining <= 0:
                st.success("🎉 Time's up! Great work!")
                st.session_state.timer_running = False
                st.balloons()
        else:
            st.info("Select a timer duration to start")
    
    with col2:
        st.subheader("Quick Actions")
        
        if st.button("✅ Complete Current Task", use_container_width=True):
            st.success("Task completed! 🎉")
        
        if st.button("📝 Add Quick Note", use_container_width=True):
            st.info("Use the Notes section to add detailed notes")

# Analytics page
elif selected == "Analytics":
    st.header("📈 Analytics & Insights")
    
    # Task completion chart
    st.subheader("Task Completion Over Time")
    
    if st.session_state.tasks:
        # Create sample data for the last 7 days
        dates = []
        completed = []
        
        for i in range(7):
            date = datetime.datetime.now() - datetime.timedelta(days=6-i)
            dates.append(date.strftime('%Y-%m-%d'))
            # Simulate some completion data
            completed.append(random.randint(0, 5))
        
        df = pd.DataFrame({
            'Date': dates,
            'Completed Tasks': completed
        })
        
        fig = px.line(df, x='Date', y='Completed Tasks', title='Daily Task Completion')
        st.plotly_chart(fig, use_container_width=True)
    
    # Priority distribution
    st.subheader("Task Priority Distribution")
    
    if st.session_state.tasks:
        priority_counts = {}
        for task in st.session_state.tasks:
            priority = task['priority']
            priority_counts[priority] = priority_counts.get(priority, 0) + 1
        
        fig = px.pie(
            values=list(priority_counts.values()),
            names=list(priority_counts.keys()),
            title="Tasks by Priority"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Productivity metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Completion Rate", f"{len([t for t in st.session_state.tasks if t['completed']]) / max(len(st.session_state.tasks), 1) * 100:.1f}%")
    
    with col2:
        st.metric("Average Tasks per Day", f"{len(st.session_state.tasks) / 7:.1f}")

# Settings page
elif selected == "Settings":
    st.header("⚙️ Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Appearance")
        theme = st.selectbox("Theme", ["Dark", "Light"], index=0)
        notifications = st.checkbox("Enable Notifications", value=True)
        auto_save = st.checkbox("Auto Save", value=True)
    
    with col2:
        st.subheader("Data Management")
        
        if st.button("📤 Export Data", use_container_width=True):
            data = {
                'tasks': st.session_state.tasks,
                'notes': st.session_state.notes,
                'streak': st.session_state.streak,
                'achievements': st.session_state.achievements,
                'export_date': datetime.datetime.now().isoformat()
            }
            
            json_str = json.dumps(data, indent=2, default=str)
            st.download_button(
                label="Download Data",
                data=json_str,
                file_name=f"task-tackler-backup-{datetime.datetime.now().strftime('%Y%m%d')}.json",
                mime="application/json"
            )
        
        if st.button("🗑️ Clear All Data", use_container_width=True):
            if st.session_state.get('confirm_clear', False):
                st.session_state.tasks = []
                st.session_state.notes = []
                st.session_state.streak = {'count': 0, 'last': None}
                st.session_state.achievements = []
                st.success("All data cleared!")
                st.session_state.confirm_clear = False
            else:
                st.session_state.confirm_clear = True
                st.warning("Click again to confirm clearing all data")
    
    # Save settings
    if st.button("💾 Save Settings", type="primary"):
        st.session_state.settings = {
            'theme': theme.lower(),
            'notifications': notifications,
            'auto_save': auto_save
        }
        st.success("Settings saved!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>Task Tackler v2.0 - Built with ❤️ using Streamlit</p>
    <p>Bright days, focused nights ✨</p>
</div>
""", unsafe_allow_html=True)
