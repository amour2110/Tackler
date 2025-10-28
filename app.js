/* app.js - Task Tackler Hybrid PWA logic (localStorage + UI + PWA hooks + Cloud Sync) */

/* Utilities */
const $ = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
const toast = (msg, ms=2200) => {
  const t = $('#toast');
  t.textContent = msg; t.style.display = 'block'; t.style.opacity='1';
  setTimeout(()=>{ t.style.opacity='0'; setTimeout(()=> t.style.display='none',300); }, ms);
};

/* Enhanced utilities */
const generateId = () => 'id_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
const formatTime = (timestamp) => new Date(timestamp).toLocaleString();
const isOnline = () => navigator.onLine;

function formatDateKey(d){
  const D = new Date(d);
  return `${D.getFullYear()}-${String(D.getMonth()+1).padStart(2,'0')}-${String(D.getDate()).padStart(2,'0')}`;
}
function daysBetween(a,b){
  const A = new Date(formatDateKey(a));
  const B = new Date(formatDateKey(b));
  return Math.round((A - B) / (1000*60*60*24));
}

/* Persistence */
const storage = {
  get(k, fallback){ try{ return JSON.parse(localStorage.getItem(k)) ?? fallback } catch(e){ return fallback } },
  set(k,v){ localStorage.setItem(k, JSON.stringify(v)); }
};
const KEYS = { 
  TASKS:'tt_tasks', NOTES:'tt_notes', STREAK:'tt_streak', THEME:'tt_theme', 
  HISTORY:'tt_history', ACHIEVEMENTS:'tt_achievements', QUOTES:'tt_quotes',
  SETTINGS:'tt_settings', CLOUD_SYNC:'tt_cloud_sync'
};

/* State */
let currentDate = new Date();
let tasks = storage.get(KEYS.TASKS, []);
let notes = storage.get(KEYS.NOTES, []);
let streak = storage.get(KEYS.STREAK, {count:0, last:null});
let history = storage.get(KEYS.HISTORY, []);
let achievements = storage.get(KEYS.ACHIEVEMENTS, []);
let quotes = storage.get(KEYS.QUOTES, [
  "Bright goals, brighter wins.",
  "Progress, not perfection.",
  "Every expert was once a beginner.",
  "The only way to do great work is to love what you do.",
  "Success is the sum of small efforts repeated day in and day out."
]);
let settings = storage.get(KEYS.SETTINGS, {
  darkMode: true,
  compactMode: false,
  taskReminders: true,
  breakReminders: true,
  cloudSync: false
});

/* UI helpers */
function setActiveNav(target){
  $$('#sideNav .nav-link').forEach(a=>a.classList.remove('active'));
  const el = $(`#sideNav .nav-link[data-target="${target}"]`);
  if(el) el.classList.add('active');
}
function showSection(ev, id){
  ev?.preventDefault();
  $$('.content-section').forEach(s=>s.style.display='none');
  const el = document.getElementById(id);
  if(el) el.style.display = 'block';
  setActiveNav(id);
  $('#pageTitle').textContent = $(`#sideNav .nav-link[data-target="${id}"]`)?.textContent?.trim() || id;
  if(window.innerWidth <= 920) $('.sidebar')?.classList.remove('open');
  if(id === 'dashboard') generateCalendar('dashboardCalendar');
  if(id === 'calendar'){ generateCalendar('calendarMain'); $('#calendarMonth').textContent = currentDate.toLocaleString(undefined,{month:'long', year:'numeric'}); }
}

/* Sidebar toggle */
$('#openMobileSidebar')?.addEventListener('click', ()=> $('.sidebar').classList.toggle('open'));
$('#openSidebarBtn')?.addEventListener('click', ()=> $('.sidebar').classList.toggle('open'));

/* Theme: switch canvas style */
function setTheme(t){
  if(t === 'light') document.documentElement.style.setProperty('--bg-canvas','linear-gradient(135deg,#7b4bff,#ffd400)');
  else document.documentElement.style.setProperty('--bg-canvas','linear-gradient(135deg,#2b0066,#7b1fa2)');
  storage.set(KEYS.THEME, t);
}
setTheme(storage.get(KEYS.THEME,'dark'));
$('#themeToggle').addEventListener('click', ()=> { const cur = storage.get(KEYS.THEME,'dark') === 'dark' ? 'light' : 'dark'; setTheme(cur); toast('Theme switched'); });

/* Date badge */
function updateDateBadge(){ const now = new Date(); $('#dateNow').textContent = now.toLocaleDateString(); $('#todayBadge').textContent = `Today • ${now.toLocaleString(undefined, {weekday:'short'})}`; }
updateDateBadge(); setInterval(updateDateBadge, 60_000);

/* Calendar */
function generateCalendar(containerId){
  const container = document.getElementById(containerId); if(!container) return;
  container.innerHTML = '';
  const days = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  days.forEach(d=>{ const el = document.createElement('div'); el.className='cal-day header'; el.textContent = d; container.appendChild(el); });

  const year = currentDate.getFullYear(), month = currentDate.getMonth();
  const firstDay = new Date(year,month,1).getDay();
  const daysInMonth = new Date(year,month+1,0).getDate();

  for(let i=0;i<firstDay;i++){
    const prev = new Date(year, month, 0).getDate() - firstDay + 1 + i;
    const d = document.createElement('div'); d.className='cal-day other'; d.innerHTML = `<div class="cal-date">${prev}</div>`; container.appendChild(d);
  }

  for(let d=1; d<=daysInMonth; d++){
    const cell = document.createElement('div'); cell.className='cal-day';
    const dt = new Date(year, month, d);
    const key = formatDateKey(dt);
    const top = document.createElement('div'); top.className='cal-date'; top.textContent = d; cell.appendChild(top);

    const evWrap = document.createElement('div'); evWrap.className='cal-events';
    const dayTasks = tasks.filter(t => t.date === key);
    const dayNotes = notes.filter(n => n.date === key);
    dayTasks.slice(0,2).forEach(t => { const ev = document.createElement('div'); ev.className='cal-event'; ev.textContent = t.title; evWrap.appendChild(ev); });
    dayNotes.slice(0,1).forEach(n => { const ev = document.createElement('div'); ev.className='cal-event'; ev.textContent = '✎ ' + n.title; evWrap.appendChild(ev); });

    cell.appendChild(evWrap);

    if(key === formatDateKey(new Date())) cell.classList.add('today');
    cell.addEventListener('click', ()=> showDayDetails(key, dt));
    container.appendChild(cell);
  }

  // filler
  while(container.children.length < 49) { const f = document.createElement('div'); f.className='cal-day other'; container.appendChild(f); }
}

/* Day details */
function showDayDetails(dateKey, dateObj){
  const el = $('#dayDetails');
  const dTasks = tasks.filter(t=>t.date === dateKey);
  const dNotes = notes.filter(n=>n.date === dateKey);
  el.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:center">
      <div><strong>${(new Date(dateObj)).toDateString()}</strong></div>
      <div class="muted">${dTasks.length} tasks • ${dNotes.length} notes</div>
    </div>
    <div style="display:flex;gap:12px;margin-top:10px">
      <div style="flex:1">
        <h4>Tasks</h4>
        ${dTasks.map(t=>`<div class="task-item ${t.done?'done':''}"><input type="checkbox" ${t.done?'checked':''} data-id="${t.id}" class="day-toggle" /> <div style="margin-left:8px;font-weight:700">${t.title}</div></div>`).join('') || '<div class="muted">No tasks</div>'}
      </div>
      <div style="flex:1">
        <h4>Notes</h4>
        ${dNotes.map(n=>`<div class="note"><strong>${n.title}</strong><div style="margin-top:6px;color:var(--muted)">${n.body||''}</div></div>`).join('') || '<div class="muted">No notes</div>'}
      </div>
    </div>
  `;
  $$('.day-toggle').forEach(ch => ch.addEventListener('change', e => { const id = e.target.dataset.id; toggleTaskDone(id, e.target.checked, true); }));
}

/* Tasks/Notes render */
function renderTasks(){
  const wrap = $('#tasksList'); wrap.innerHTML = '';
  tasks.sort((a,b)=> (a.done - b.done) || (new Date(a.created) - new Date(b.created)));
  tasks.forEach(t=>{
    const el = document.createElement('div'); el.className = 'task-item' + (t.done ? ' done':'');
    el.innerHTML = `
      <input type="checkbox" ${t.done?'checked':''} data-id="${t.id}" class="task-toggle" />
      <div style="flex:1">
        <div style="font-weight:900">${t.title}</div>
        <div style="font-size:12px;color:var(--muted)">${t.date||''} ${t.due? '• Due '+t.due : ''}</div>
      </div>
      <div class="task-actions">
        <button class="small-btn edit-btn" data-id="${t.id}">Edit</button>
        <button class="small-btn del-btn" data-id="${t.id}">Del</button>
      </div>
    `;
    wrap.appendChild(el);
  });

  $$('.task-toggle').forEach(ch => ch.addEventListener('change', e => { toggleTaskDone(e.target.dataset.id, e.target.checked); }));
  $$('.edit-btn').forEach(b => b.addEventListener('click', e => {
    const id = b.dataset.id; const t = tasks.find(x=>x.id===id); if(!t) return;
    const newTitle = prompt('Edit task', t.title);
    if(newTitle !== null){ t.title = newTitle.trim(); saveTasks(); toast('Task updated'); }
  }));
  $$('.del-btn').forEach(b => b.addEventListener('click', e => {
    const id = b.dataset.id; if(confirm('Delete task?')){ tasks = tasks.filter(x=>x.id!==id); saveTasks(); toast('Deleted'); }
  }));
}

function renderNotes(){
  const wrap = $('#notesList'); wrap.innerHTML = '';
  if(notes.length === 0){ wrap.innerHTML = `<div class="muted">No notes yet</div>`; return; }
  notes.forEach(n=>{
    const card = document.createElement('div'); card.className='note card';
    card.innerHTML = `<div style="display:flex;justify-content:space-between;align-items:flex-start"><strong>${n.title}</strong>
      <div style="display:flex;gap:6px"><button class="small-btn note-edit" data-id="${n.id}">Edit</button><button class="small-btn note-del" data-id="${n.id}">Del</button></div></div>
      <div style="margin-top:8px;color:var(--muted)">${n.body||''}</div>`;
    wrap.appendChild(card);
  });
  $$('.note-edit').forEach(b => b.addEventListener('click', e => {
    const id = e.target.dataset.id; const n = notes.find(x=>x.id===id); if(!n) return;
    const nb = prompt('Edit note body', n.body || ''); if(nb !== null){ n.body = nb; saveNotes(); toast('Note updated'); }
  }));
  $$('.note-del').forEach(b => b.addEventListener('click', e => {
    const id = e.target.dataset.id; if(confirm('Delete note?')){ notes = notes.filter(x=>x.id!==id); saveNotes(); toast('Deleted'); }
  }));
}

/* Add/save helpers */
function saveTasks(){ storage.set(KEYS.TASKS, tasks); renderTasks(); renderUpcoming(); generateCalendar('dashboardCalendar'); generateCalendar('calendarMain'); }
function saveNotes(){ storage.set(KEYS.NOTES, notes); renderNotes(); generateCalendar('dashboardCalendar'); generateCalendar('calendarMain'); }
function saveStreak(){ storage.set(KEYS.STREAK, streak); updateStreakUI(); }

/* Add/toggle task */
function addTask(title, date=null){
  if(!title || !title.trim()) return;
  const id = 't_'+Date.now();
  const d = date ? formatDateKey(date) : formatDateKey(new Date());
  tasks.push({id, title: title.trim(), date: d, done: false, created: Date.now()});
  saveTasks(); toast('Task added');
}
function toggleTaskDone(id, done, silent=false){
  const t = tasks.find(x=>x.id===id); if(!t) return;
  t.done = !!done;
  if(t.done && t.date === formatDateKey(new Date())) tryAwardStreak(formatDateKey(new Date()));
  saveTasks();
  if(!silent) toast(t.done ? 'Nice! Task done' : 'Marked incomplete');
}

/* Upcoming & history */
function renderUpcoming(){
  const out = $('#upcomingList'); out.innerHTML = '';
  const list = tasks.filter(t => !t.done).slice(0,6);
  if(list.length === 0){ out.innerHTML = `<div class="muted">No upcoming tasks</div>`; return; }
  list.forEach(t => {
    const item = document.createElement('div'); item.className='item';
    item.innerHTML = `<div><strong>${t.title}</strong><div class="muted" style="font-size:12px">${t.date||''}</div></div><div><button class="small-btn do-btn" data-id="${t.id}">Do</button></div>`;
    out.appendChild(item);
  });
  $$('.do-btn').forEach(b => b.addEventListener('click', e => {
    const id = e.target.dataset.id; toggleTaskDone(id, true); toast('Great work!');
  }));
}

function renderHistory(){
  const tb = $('#historyTbody'); tb.innerHTML = '';
  (history.slice(-6).reverse()||[]).forEach(h => {
    const tr = document.createElement('tr'); tr.innerHTML = `<td>${h.date}</td><td>${h.subject}</td><td>${h.hours}h</td>`;
    tb.appendChild(tr);
  });
}

/* Notes add */
function addNote(title, body=''){
  const id = 'n_'+Date.now();
  notes.push({id, title, body, date: formatDateKey(new Date())});
  saveNotes(); toast('Note saved');
}

/* Streak logic */
function updateStreakUI(){ $('#streakCount').textContent = streak.count || 0; $('#motivationStreak').textContent = streak.count || 0; $('#streakLast').textContent = streak.last ? `Last: ${streak.last}` : 'No check-ins yet'; }
function tryAwardStreak(todayKey){
  if(!streak.last){ streak.count = 1; streak.last = todayKey; saveStreak(); toast('Streak started! 🔥'); return; }
  const diff = daysBetween(todayKey, streak.last);
  if(diff === 0) return; else if(diff === 1){ streak.count = (streak.count||0) + 1; streak.last = todayKey; saveStreak(); toast(`Streak: ${streak.count} 🔥`); }
  else { streak.count = 1; streak.last = todayKey; saveStreak(); toast('Streak reset & started'); }
}
$('#checkInBtn').addEventListener('click', ()=> tryAwardStreak(formatDateKey(new Date())));
$('#resetStreakBtn').addEventListener('click', ()=> { if(confirm('Reset streak?')){ streak = {count:0,last:null}; saveStreak(); toast('Streak reset'); } });

/* Timer */
let timerInterval = null; let timerSeconds = 25*60;
function updateTimerDisplay(){ $('#timerDisplay').textContent = `${String(Math.floor(timerSeconds/60)).padStart(2,'0')}:${String(timerSeconds%60).padStart(2,'0')}`; }
$('#timerStart').addEventListener('click', ()=>{
  if(timerInterval) return;
  timerInterval = setInterval(()=>{ if(timerSeconds>0){ timerSeconds--; updateTimerDisplay(); } else { clearInterval(timerInterval); timerInterval=null; toast('Focus session complete 🎉'); tryAwardStreak(formatDateKey(new Date())); } }, 1000);
});
$('#timerPause').addEventListener('click', ()=>{ clearInterval(timerInterval); timerInterval=null; });
$('#timerReset').addEventListener('click', ()=>{ clearInterval(timerInterval); timerInterval=null; timerSeconds = 25*60; updateTimerDisplay(); });
$('#shortBreak').addEventListener('click', ()=> { timerSeconds = 5*60; updateTimerDisplay(); toast('Short break'); });
$('#longBreak').addEventListener('click', ()=> { timerSeconds = 15*60; updateTimerDisplay(); toast('Long break'); });
updateTimerDisplay();

/* Wiring add & search */
$('#addTaskBtn').addEventListener('click', ()=> { const v = $('#taskInput').value; if(!v.trim()) return; addTask(v); $('#taskInput').value=''; });
$('#addQuick').addEventListener('click', ()=> { const v = $('#quickTask').value; if(!v.trim()) return; addTask(v); $('#quickTask').value=''; });
$('#addNoteBtn').addEventListener('click', ()=> {
  const title = $('#noteTitle').value || `Note ${notes.length+1}`; const body = prompt('Note body (optional)') || '';
  addNote(title, body); $('#noteTitle').value=''; 
});
$('#globalSearch').addEventListener('input', e => {
  const q = e.target.value.toLowerCase().trim();
  if(!q){ renderTasks(); renderNotes(); return; }
  $('#tasksList').innerHTML = tasks.filter(t => t.title.toLowerCase().includes(q)).map(t => `<div class="task-item ${t.done?'done':''}"><input type="checkbox" ${t.done?'checked':''}/> <div style="margin-left:8px">${t.title}</div></div>`).join('');
  $('#notesList').innerHTML = notes.filter(n => (n.title+(n.body||'')).toLowerCase().includes(q)).map(n=>`<div class="note card"><strong>${n.title}</strong><div style="margin-top:6px;color:var(--muted)">${n.body||''}</div></div>`).join('');
});

/* Renderers & init */
function initialRender(){
  renderTasks(); renderNotes(); renderUpcoming(); renderHistory(); generateCalendar('dashboardCalendar'); generateCalendar('calendarMain'); updateStreakUI(); setActiveNav('dashboard');
}
initialRender();

/* Calendar nav */
$('#prevMonth').addEventListener('click', ()=> { currentDate.setMonth(currentDate.getMonth()-1); generateCalendar('calendarMain'); $('#calendarMonth').textContent = currentDate.toLocaleString(undefined,{month:'long', year:'numeric'}); });
$('#nextMonth').addEventListener('click', ()=> { currentDate.setMonth(currentDate.getMonth()+1); generateCalendar('calendarMain'); $('#calendarMonth').textContent = currentDate.toLocaleString(undefined,{month:'long', year:'numeric'}); });

/* Normalize & seed */
(function seed(){
  let changed = false;
  tasks.forEach(t=>{ if(!t.date){ t.date = formatDateKey(new Date()); changed = true; }});
  notes.forEach(n=>{ if(!n.date){ n.date = formatDateKey(new Date()); changed = true; }});
  if(changed) { storage.set(KEYS.TASKS, tasks); storage.set(KEYS.NOTES, notes); }
  if(tasks.length === 0 && notes.length === 0){
    addTask('Welcome! Start your first task', formatDateKey(new Date()));
    notes.push({id:'n_demo', title:'Pro tip', body:'Tap Check-in when you accomplish something today!', date:formatDateKey(new Date())});
    saveNotes();
  }
  if(history.length === 0){
    history = [{date:'2025-10-20',subject:'System Fundamentals',hours:3},{date:'2025-10-21',subject:'Application Devt.',hours:4}];
    storage.set(KEYS.HISTORY, history);
  }
})();

/* Service Worker registration (PWA) */
if('serviceWorker' in navigator){
  window.addEventListener('load', async () => {
    try {
      const reg = await navigator.serviceWorker.register('/service-worker.js');
      console.log('SW registered', reg);
    } catch (err) {
      console.warn('SW register failed', err);
    }
  });
}

/* Make nav links work */
$$('#sideNav .nav-link').forEach(a => a.addEventListener('click', e => showSection(e, a.dataset.target)));
$$('#bottomNav .nav-link').forEach(a => a.addEventListener('click', e => showSection(e, a.dataset.target)));

/* New Hybrid Features */

/* Data Export/Import */
function exportData() {
  const data = {
    tasks, notes, streak, history, achievements, quotes, settings,
    exportDate: new Date().toISOString(),
    version: '2.0'
  };
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `task-tackler-backup-${formatDateKey(new Date())}.json`;
  a.click();
  URL.revokeObjectURL(url);
  toast('Data exported successfully!');
}

function importData() {
  const input = document.createElement('input');
  input.type = 'file';
  input.accept = '.json';
  input.onchange = (e) => {
    const file = e.target.files[0];
    if (!file) return;
    
    const reader = new FileReader();
    reader.onload = (e) => {
      try {
        const data = JSON.parse(e.target.result);
        if (confirm('This will replace all current data. Continue?')) {
          tasks = data.tasks || [];
          notes = data.notes || [];
          streak = data.streak || {count:0, last:null};
          history = data.history || [];
          achievements = data.achievements || [];
          quotes = data.quotes || quotes;
          settings = data.settings || settings;
          
          // Save all data
          Object.keys(KEYS).forEach(key => {
            const value = data[key.toLowerCase().replace('tt_', '')] || 
                         (key === 'TASKS' ? tasks : 
                          key === 'NOTES' ? notes :
                          key === 'STREAK' ? streak :
                          key === 'HISTORY' ? history :
                          key === 'ACHIEVEMENTS' ? achievements :
                          key === 'QUOTES' ? quotes :
                          key === 'SETTINGS' ? settings : null);
            if (value !== null) storage.set(KEYS[key], value);
          });
          
          initialRender();
          toast('Data imported successfully!');
        }
      } catch (err) {
        toast('Invalid file format!');
      }
    };
    reader.readAsText(file);
  };
  input.click();
}

function clearAllData() {
  if (confirm('This will permanently delete ALL data. This cannot be undone!')) {
    if (confirm('Are you absolutely sure?')) {
      localStorage.clear();
      location.reload();
    }
  }
}

/* Cloud Sync Simulation */
function updateSyncStatus() {
  const status = settings.cloudSync ? 'Sync: Cloud' : 'Sync: Local';
  $('#syncStatus').textContent = status;
}

function enableCloudSync() {
  settings.cloudSync = true;
  storage.set(KEYS.SETTINGS, settings);
  updateSyncStatus();
  $('#syncInfo').textContent = 'Cloud sync enabled (simulated)';
  toast('Cloud sync enabled!');
}

function syncNow() {
  if (!settings.cloudSync) {
    toast('Enable cloud sync first!');
    return;
  }
  
  // Simulate sync
  toast('Syncing...');
  setTimeout(() => {
    toast('Sync complete!');
  }, 2000);
}

/* Achievements System */
function checkAchievements() {
  const newAchievements = [];
  
  // First task achievement
  if (tasks.length >= 1 && !achievements.find(a => a.id === 'first_task')) {
    newAchievements.push({
      id: 'first_task',
      title: 'Getting Started',
      description: 'Created your first task',
      icon: '🎯',
      date: Date.now()
    });
  }
  
  // Streak achievements
  if (streak.count >= 3 && !achievements.find(a => a.id === 'streak_3')) {
    newAchievements.push({
      id: 'streak_3',
      title: 'On Fire',
      description: '3-day streak!',
      icon: '🔥',
      date: Date.now()
    });
  }
  
  if (streak.count >= 7 && !achievements.find(a => a.id === 'streak_7')) {
    newAchievements.push({
      id: 'streak_7',
      title: 'Week Warrior',
      description: '7-day streak!',
      icon: '💪',
      date: Date.now()
    });
  }
  
  // Task completion achievements
  const completedTasks = tasks.filter(t => t.done).length;
  if (completedTasks >= 10 && !achievements.find(a => a.id === 'task_10')) {
    newAchievements.push({
      id: 'task_10',
      title: 'Task Master',
      description: 'Completed 10 tasks',
      icon: '✅',
      date: Date.now()
    });
  }
  
  achievements.push(...newAchievements);
  if (newAchievements.length > 0) {
    storage.set(KEYS.ACHIEVEMENTS, achievements);
    renderAchievements();
    newAchievements.forEach(achievement => {
      toast(`Achievement unlocked: ${achievement.title}!`);
    });
  }
}

function renderAchievements() {
  const container = $('#achievementsList');
  container.innerHTML = '';
  
  achievements.slice(-5).reverse().forEach(achievement => {
    const el = document.createElement('div');
    el.className = 'achievement-item';
    el.innerHTML = `
      <span class="achievement-icon">${achievement.icon}</span>
      <div>
        <div class="achievement-text">${achievement.title}</div>
        <div class="muted" style="font-size:12px">${achievement.description}</div>
      </div>
    `;
    container.appendChild(el);
  });
}

/* Quote System */
function getRandomQuote() {
  return quotes[Math.floor(Math.random() * quotes.length)];
}

function updateQuote() {
  $('#dailyQuote').textContent = `"${getRandomQuote()}"`;
}

/* Settings Management */
function loadSettings() {
  $('#darkModeToggle').checked = settings.darkMode;
  $('#compactModeToggle').checked = settings.compactMode;
  $('#taskRemindersToggle').checked = settings.taskReminders;
  $('#breakRemindersToggle').checked = settings.breakReminders;
}

function saveSettings() {
  settings.darkMode = $('#darkModeToggle').checked;
  settings.compactMode = $('#compactModeToggle').checked;
  settings.taskReminders = $('#taskRemindersToggle').checked;
  settings.breakReminders = $('#breakRemindersToggle').checked;
  storage.set(KEYS.SETTINGS, settings);
  
  // Apply theme changes
  if (settings.darkMode) {
    setTheme('dark');
  } else {
    setTheme('light');
  }
  
  toast('Settings saved!');
}

/* Event Listeners for New Features */
$('#exportDataBtn')?.addEventListener('click', exportData);
$('#importDataBtn')?.addEventListener('click', importData);
$('#clearDataBtn')?.addEventListener('click', clearAllData);
$('#enableSyncBtn')?.addEventListener('click', enableCloudSync);
$('#syncNowBtn')?.addEventListener('click', syncNow);
$('#newQuoteBtn')?.addEventListener('click', updateQuote);

// Settings event listeners
$('#darkModeToggle')?.addEventListener('change', saveSettings);
$('#compactModeToggle')?.addEventListener('change', saveSettings);
$('#taskRemindersToggle')?.addEventListener('change', saveSettings);
$('#breakRemindersToggle')?.addEventListener('change', saveSettings);

/* Enhanced initialization */
function enhancedInitialRender() {
  initialRender();
  renderAchievements();
  updateQuote();
  loadSettings();
  updateSyncStatus();
  checkAchievements();
}

// Replace the old initialRender call
enhancedInitialRender();

/* small global exposure for debugging */
window.tt = { addTask, tasks, notes, streak, exportData, importData, achievements };
