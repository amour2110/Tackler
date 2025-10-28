# Task Tackler v2.0 - Hybrid Productivity App

A powerful, multi-platform task management and productivity application built with modern web technologies and Python.

## 🌟 Features

### Core Features
- ✅ **Task Management** - Create, edit, complete, and organize tasks
- 📝 **Notes System** - Take and organize notes with rich content
- ⏱️ **Focus Timer** - Pomodoro technique timer with break reminders
- 📊 **Analytics Dashboard** - Track productivity and completion rates
- 🏆 **Achievement System** - Gamify your productivity journey
- 💪 **Motivation Zone** - Daily quotes and streak tracking

### Hybrid Capabilities
- 🌐 **Progressive Web App (PWA)** - Install on any device
- ☁️ **Cloud Sync** - Synchronize data across devices
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- 🔄 **Data Export/Import** - Backup and restore your data
- 🎨 **Customizable Themes** - Dark and light mode support

## 🚀 Quick Start

### Option 1: Web App (PWA)
1. Open `index.html` in your web browser
2. Install as PWA when prompted
3. Start managing your tasks!

### Option 2: Streamlit App
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```bash
   streamlit run streamlit_app.py
   ```
3. Open your browser to `http://localhost:8501`

### Option 3: Backend API
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the FastAPI backend:
   ```bash
   python backend.py
   ```
3. API will be available at `http://localhost:8000`
4. View API docs at `http://localhost:8000/docs`

## 📁 Project Structure

```
Task-Tackler2/
├── index.html              # Main PWA interface
├── app.js                  # PWA JavaScript logic
├── style.css               # PWA styling
├── manifest.json           # PWA manifest
├── service-worker.js       # PWA service worker
├── offline.html            # Offline fallback page
├── streamlit_app.py        # Streamlit web app
├── backend.py              # FastAPI backend API
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🛠️ Technologies Used

### Frontend (PWA)
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with gradients and animations
- **JavaScript (ES6+)** - Interactive functionality
- **Service Workers** - Offline capabilities
- **Web App Manifest** - PWA installation

### Backend (Python)
- **Streamlit** - Interactive web application framework
- **FastAPI** - High-performance API framework
- **Pydantic** - Data validation and serialization
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive visualizations

## 📱 PWA Features

### Installation
- Add to home screen on mobile devices
- Install as desktop app on supported browsers
- Offline functionality with service worker

### Offline Support
- Tasks and notes work without internet
- Data syncs when connection is restored
- Graceful degradation for offline use

## 🎯 Usage Guide

### Task Management
1. **Add Tasks**: Use the quick add in dashboard or full form in tasks section
2. **Set Priority**: Choose High, Medium, or Low priority
3. **Mark Complete**: Click the checkbox to complete tasks
4. **Edit/Delete**: Use action buttons to modify tasks

### Focus Timer
1. **Pomodoro**: 25-minute focused work sessions
2. **Short Break**: 5-minute breaks between sessions
3. **Long Break**: 15-minute breaks after 4 pomodoros
4. **Track Progress**: Visual progress bar and time remaining

### Notes System
1. **Create Notes**: Add title and content
2. **Organize**: Notes are sorted by creation date
3. **Search**: Use global search to find specific notes
4. **Export**: Backup your notes with data export

### Analytics
1. **Completion Rate**: Track your task completion percentage
2. **Priority Distribution**: See how you prioritize tasks
3. **Streak Tracking**: Monitor your consistency
4. **Productivity Trends**: Visual charts of your progress

## 🔧 Configuration

### Settings
- **Theme**: Switch between dark and light modes
- **Notifications**: Enable/disable task reminders
- **Cloud Sync**: Toggle cloud synchronization
- **Auto Save**: Automatic data saving

### Data Management
- **Export**: Download all data as JSON
- **Import**: Restore data from backup file
- **Clear**: Reset all data (with confirmation)

## 🌐 API Endpoints

### Tasks
- `GET /tasks` - Get all tasks
- `POST /tasks` - Create new task
- `GET /tasks/{id}` - Get specific task
- `PUT /tasks/{id}` - Update task
- `DELETE /tasks/{id}` - Delete task
- `PATCH /tasks/{id}/toggle` - Toggle completion

### Notes
- `GET /notes` - Get all notes
- `POST /notes` - Create new note
- `GET /notes/{id}` - Get specific note
- `PUT /notes/{id}` - Update note
- `DELETE /notes/{id}` - Delete note

### Analytics
- `GET /analytics/summary` - Get productivity summary
- `GET /analytics/tasks-by-priority` - Task priority distribution

### Data
- `GET /export` - Export all data
- `POST /import` - Import data
- `GET /search?query=term` - Search tasks and notes

## 🎨 Customization

### Themes
- **Dark Mode**: Purple gradient with yellow accents
- **Light Mode**: Bright gradient with high contrast
- **Custom**: Modify CSS variables for custom themes

### Styling
- Edit `style.css` for visual customization
- Modify color schemes in `:root` variables
- Adjust spacing and typography as needed

## 🔒 Data Privacy

- All data stored locally by default
- No data sent to external servers
- Optional cloud sync (simulated)
- Full data export/import capabilities

## 🚀 Deployment

### PWA Deployment
1. Upload all files to web server
2. Ensure HTTPS is enabled
3. Configure service worker for offline support
4. Test PWA installation

### Streamlit Deployment
1. Deploy to Streamlit Cloud
2. Or use Docker with provided Dockerfile
3. Configure environment variables
4. Set up data persistence

### API Deployment
1. Deploy FastAPI to cloud provider
2. Set up database for production
3. Configure CORS for frontend
4. Implement authentication if needed

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Make your changes
4. Test thoroughly
5. Submit pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

- Check the documentation
- Open an issue on GitHub
- Contact the development team

## 🔮 Future Features

- [ ] Real-time collaboration
- [ ] Mobile app (React Native)
- [ ] Advanced analytics
- [ ] Team workspaces
- [ ] Integration with external tools
- [ ] AI-powered task suggestions
- [ ] Voice notes
- [ ] Calendar integration

---

**Task Tackler v2.0** - Bright days, focused nights ✨

Built with ❤️ using modern web technologies and Python.
