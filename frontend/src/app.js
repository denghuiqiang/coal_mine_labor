// Minimal SPA for alerts panel. This mirrors functionality in templates/alerts_panel.html
(function(){
  const root = document.getElementById('app');
  root.innerHTML = `
    <div style="margin-bottom:12px">
      <input id="username" placeholder="用户名" style="width:160px;margin-right:8px" />
      <input id="password" type="password" placeholder="密码" style="width:160px;margin-right:8px" />
      <button id="login">登录</button>
      <button id="logout">登出</button>
      <span id="status" style="margin-left:12px;color:green"></span>
    </div>
    <div id="alerts"></div>
  `;

  async function loadAlerts(){
    try{
      const resp = await axios.get('/api/alerts/records/');
      const list = resp.data.results || resp.data || [];
      const container = document.getElementById('alerts');
      if(!list.length) { container.innerHTML = '<p>暂无告警。</p>'; return; }
      container.innerHTML = list.map(a => {
        const sev = (a.severity||'low').toLowerCase();
        const resolved = a.status === 'resolved';
        const resolveBtn = resolved ? '<button disabled>已处理</button>' : `<button data-id="${a.id}" class="resolve">处理</button>`;
        return `<div class="alert-row" id="alert-${a.id}"><div><strong class="severity-${sev}">${a.alert_type}</strong> — <small>${new Date(a.trigger_time).toLocaleString()}</small></div><div>${a.details}</div><div style="margin-top:6px">${resolveBtn}</div></div>`
      }).join('');
      document.querySelectorAll('.resolve').forEach(b=> b.addEventListener('click', async ev=>{
        const id = ev.target.getAttribute('data-id');
        try{ await axios.put(`/api/alerts/records/${id}/resolve/`, { resolution: 'Resolved via SPA' }); loadAlerts(); }catch(e){ alert('请先登录或检查权限'); }
      }));
    }catch(e){ document.getElementById('alerts').innerText = '加载告警失败：' + e; }
  }

  function setToken(token){ if(token){ localStorage.setItem('api_token', token); axios.defaults.headers.common['Authorization'] = 'Bearer ' + token; document.getElementById('status').innerText = '已登录'; } else { localStorage.removeItem('api_token'); delete axios.defaults.headers.common['Authorization']; document.getElementById('status').innerText = ''; } }

  document.getElementById('login').addEventListener('click', async ()=>{
    const u = document.getElementById('username').value; const p = document.getElementById('password').value;
    try{ const r = await axios.post('/api/token/', { username: u, password: p }); setToken(r.data.access); if(r.data.refresh) localStorage.setItem('refresh_token', r.data.refresh); }catch(e){ alert('登录失败'); }
  });
  document.getElementById('logout').addEventListener('click', ()=> setToken(null));

  (function(){ const t = localStorage.getItem('api_token'); if(t) setToken(t); })();
  loadAlerts(); setInterval(loadAlerts, 30000);
})();
