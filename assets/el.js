/* English_Learning shared script: Google sign-in (Drive), word book store + sync, "add to word book" popup.
   Loaded on every page with <script src="/English_Learning/assets/el.js" defer></script>. */
(function () {
  'use strict';
  var CLIENT_ID = '';            // Google OAuth client ID (Web). Empty = Drive sync off.
  var SCOPE = 'https://www.googleapis.com/auth/drive.file';
  var WB_FILE = 'english_learning_wordbook.json';
  var LSK = 'eng:wordbook', LTK = 'eng:gtoken', LFID = 'eng:wordbookFileId';

  function lsGet(k, d) { try { var x = localStorage.getItem(k); return x ? JSON.parse(x) : d; } catch (e) { return d; } }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  /* ---------------- Google auth ---------------- */
  var gisLoading = null, tokenClient = null, pending = [];
  function loadGIS() {
    if (window.google && google.accounts && google.accounts.oauth2) return Promise.resolve();
    if (gisLoading) return gisLoading;
    gisLoading = new Promise(function (res, rej) {
      var s = document.createElement('script'); s.src = 'https://accounts.google.com/gsi/client'; s.async = true;
      s.onload = res; s.onerror = function () { gisLoading = null; rej(new Error('無法載入 Google 登入')); };
      document.head.appendChild(s);
    });
    return gisLoading;
  }
  function token() { var t = lsGet(LTK, null); return t && t.exp > Date.now() + 60000 ? t.at : null; }
  function signIn() {          // must be called from a click
    if (!CLIENT_ID) return Promise.reject(new Error('還沒設定 Google Client ID'));
    return loadGIS().then(function () {
      return new Promise(function (res, rej) {
        if (!tokenClient) tokenClient = google.accounts.oauth2.initTokenClient({
          client_id: CLIENT_ID, scope: SCOPE,
          callback: function (r) {
            var cbs = pending; pending = [];
            if (r.error) { cbs.forEach(function (c) { c[1](new Error(r.error)); }); return; }
            lsSet(LTK, { at: r.access_token, exp: Date.now() + (r.expires_in || 3600) * 1000 });
            cbs.forEach(function (c) { c[0](r.access_token); });
          },
          error_callback: function (e) { var cbs = pending; pending = []; cbs.forEach(function (c) { c[1](new Error(e.type || 'login')); }); }
        });
        pending.push([res, rej]);
        tokenClient.requestAccessToken({ prompt: lsGet(LTK, null) ? '' : 'consent' });
      });
    });
  }
  function api(path, opt) {
    var t = token(); if (!t) return Promise.reject(new Error('NOAUTH'));
    opt = opt || {}; opt.headers = Object.assign({ Authorization: 'Bearer ' + t }, opt.headers || {});
    return fetch(path, opt).then(function (r) {
      if (r.status === 401) { localStorage.removeItem(LTK); throw new Error('NOAUTH'); }
      if (!r.ok) throw new Error('Drive ' + r.status);
      return r;
    });
  }
  var DRV = 'https://www.googleapis.com/drive/v3/files', UP = 'https://www.googleapis.com/upload/drive/v3/files';
  function findFile(name, parent) {
    var q = "name='" + name.replace(/'/g, "\\'") + "' and trashed=false" + (parent ? " and '" + parent + "' in parents" : '');
    return api(DRV + '?q=' + encodeURIComponent(q) + '&fields=files(id,name)&spaces=drive').then(function (r) { return r.json(); })
      .then(function (j) { return j.files && j.files[0] ? j.files[0].id : null; });
  }
  function folder(path) {      // 'Headway錄音/U03' -> id (creates as needed)
    var parts = path.split('/').filter(Boolean), p = Promise.resolve(null);
    parts.forEach(function (name) {
      p = p.then(function (parent) {
        var q = "name='" + name.replace(/'/g, "\\'") + "' and mimeType='application/vnd.google-apps.folder' and trashed=false" + (parent ? " and '" + parent + "' in parents" : '');
        return api(DRV + '?q=' + encodeURIComponent(q) + '&fields=files(id)').then(function (r) { return r.json(); }).then(function (j) {
          if (j.files && j.files[0]) return j.files[0].id;
          return api(DRV + '?fields=id', { method: 'POST', headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name: name, mimeType: 'application/vnd.google-apps.folder', parents: parent ? [parent] : [] }) })
            .then(function (r) { return r.json(); }).then(function (f) { return f.id; });
        });
      });
    });
    return p;
  }
  function upload(name, blob, parentId, mime, fileId) {
    if (fileId) return api(UP + '/' + fileId + '?uploadType=media&fields=id', { method: 'PATCH', headers: { 'Content-Type': mime }, body: blob }).then(function (r) { return r.json(); });
    var meta = { name: name, mimeType: mime }; if (parentId) meta.parents = [parentId];
    var fd = new FormData();
    fd.append('metadata', new Blob([JSON.stringify(meta)], { type: 'application/json' }));
    fd.append('file', blob, name);
    return api(UP + '?uploadType=multipart&fields=id,name', { method: 'POST', body: fd }).then(function (r) { return r.json(); });
  }

  /* ---------------- word book store ---------------- */
  // item: {w, ctx, src, url, t (added ms), u (updated ms), st (0 new,1 learning,2 known), del (bool)}
  function key(w) { return w.toLowerCase().replace(/[’']/g, "'").trim(); }
  function all() { return lsGet(LSK, {}); }
  function list() { var a = all(); return Object.keys(a).map(function (k) { return a[k]; }).filter(function (i) { return !i.del; }).sort(function (x, y) { return y.t - x.t; }); }
  function save(a) { lsSet(LSK, a); listeners.forEach(function (f) { try { f(); } catch (e) {} }); scheduleSync(); }
  function add(w, ctx) {
    var a = all(), k = key(w), now = Date.now(), sec = nearestSection();
    var it = a[k] && !a[k].del ? a[k] : { w: w.trim(), t: now, st: 0 };
    if (ctx) it.ctx = ctx;
    it.src = srcName(); it.url = location.pathname + (sec ? '#' + sec : ''); it.u = now; it.del = false;
    a[k] = it; save(a); return it;
  }
  function update(w, patch) { var a = all(), k = key(w); if (!a[k]) return; Object.assign(a[k], patch, { u: Date.now() }); save(a); }
  function remove(w) { update(w, { del: true }); }
  function has(w) { var i = all()[key(w)]; return !!(i && !i.del); }
  function merge(remote) {
    var a = all(), changed = false;
    Object.keys(remote || {}).forEach(function (k) {
      var r = remote[k], l = a[k];
      if (!l || (r.u || 0) > (l.u || 0)) { a[k] = r; changed = true; }
    });
    return { a: a, changed: changed };
  }
  var listeners = [], syncTimer = null, syncing = null, syncState = { last: lsGet('eng:wordbookSync', 0), err: '' };
  function scheduleSync() { if (!token()) return; clearTimeout(syncTimer); syncTimer = setTimeout(function () { sync().catch(function () {}); }, 1500); }
  function sync() {
    if (syncing) return syncing;
    if (!token()) return Promise.reject(new Error('NOAUTH'));
    syncing = (function () {
      var fid = lsGet(LFID, null);
      var getId = fid ? Promise.resolve(fid) : findFile(WB_FILE);
      return getId.then(function (id) {
        var rem = id ? api(DRV + '/' + id + '?alt=media').then(function (r) { return r.json(); }).catch(function () { return { items: {} }; }) : Promise.resolve({ items: {} });
        return rem.then(function (j) {
          var m = merge(j.items || {});
          lsSet(LSK, m.a);
          var body = new Blob([JSON.stringify({ version: 1, updated: new Date().toISOString(), items: m.a })], { type: 'application/json' });
          return upload(WB_FILE, body, null, 'application/json', id).then(function (f) {
            lsSet(LFID, f.id || id); syncState.last = Date.now(); syncState.err = ''; lsSet('eng:wordbookSync', syncState.last);
            listeners.forEach(function (f2) { try { f2(); } catch (e) {} });
          });
        });
      });
    })().catch(function (e) {
      if (String(e.message).indexOf('404') >= 0) localStorage.removeItem(LFID);
      syncState.err = e.message; throw e;
    }).finally(function () { syncing = null; });
    return syncing;
  }

  /* ---------------- helpers ---------------- */
  function srcName() {
    var h = document.querySelector('header h1'), t = document.title || '';
    return (t.split('｜')[0] + (h ? '｜' + h.textContent.trim() : '')).slice(0, 80);
  }
  function nearestSection() {
    var sel = window.getSelection && window.getSelection();
    var n = sel && sel.anchorNode; if (n && n.nodeType === 3) n = n.parentNode;
    var s = n && n.closest ? n.closest('section[id],[id^=s]') : null;
    return s ? s.id : '';
  }
  function sentenceAround(text, node) {
    var el = node && node.nodeType === 3 ? node.parentNode : node;
    el = el && el.closest ? (el.closest('p,li,.en,.qq,.ans div,.line,td,.mc,.stem,.opt,div') || el) : el;
    var full = (el && el.textContent || '').replace(/\s+/g, ' ').trim();
    if (!full) return '';
    var parts = full.match(/[^.!?。！？]+[.!?。！？]*/g) || [full];
    var lw = text.toLowerCase();
    for (var i = 0; i < parts.length; i++) if (parts[i].toLowerCase().indexOf(lw) >= 0) return parts[i].trim().slice(0, 300);
    return full.slice(0, 300);
  }
  var voice = null;
  function pickVoice() {
    if (!('speechSynthesis' in window)) return null;
    var vs = speechSynthesis.getVoices().filter(function (v) { return /^en[-_](US|GB)/i.test(v.lang); });
    var pref = ['Samantha', 'Google US English', 'Ava', 'Allison', 'Daniel', 'Karen'];
    for (var i = 0; i < pref.length; i++) for (var j = 0; j < vs.length; j++) if (vs[j].name.indexOf(pref[i]) >= 0) return vs[j];
    return vs[0] || null;
  }
  if ('speechSynthesis' in window) { speechSynthesis.onvoiceschanged = function () { voice = pickVoice(); }; voice = pickVoice(); }
  var aud = null;
  function say(text, mp3, rate) {
    if (aud) { aud.pause(); aud = null; }
    if ('speechSynthesis' in window) speechSynthesis.cancel();
    if (mp3) { aud = new Audio(mp3); aud.playbackRate = rate || 1; aud.play().catch(function () { say(text, null, rate); }); return; }
    if (!('speechSynthesis' in window)) return;
    var u = new SpeechSynthesisUtterance(text); u.lang = 'en-US'; if (voice) u.voice = voice; u.rate = rate || 1; speechSynthesis.speak(u);
  }

  /* ---------------- "add to word book" popup ---------------- */
  var css = '.elwb-btn{position:absolute;z-index:9999;background:#1f2328;color:#fff;border:0;border-radius:18px;padding:7px 13px;font:600 14px -apple-system,"PingFang TC",sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25);cursor:pointer;white-space:nowrap}' +
    '.elwb-btn.in{background:#2f6f5e}' +
    '.elwb-toast{position:fixed;left:50%;top:14px;transform:translateX(-50%);z-index:10000;background:#1f2328;color:#fff;padding:8px 16px;border-radius:20px;font:14px -apple-system,"PingFang TC",sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25);opacity:0;transition:opacity .2s;pointer-events:none}' +
    '.elwb-toast.on{opacity:1}' +
    '.elwb-fab{position:fixed;left:14px;bottom:16px;z-index:60;background:#fff;border:1px solid #e4e2dc;border-radius:20px;padding:6px 12px;font:13px -apple-system,"PingFang TC",sans-serif;color:#1f2328;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.08)}';
  function ui() {
    if (document.getElementById('elwb-css')) return;
    var st = document.createElement('style'); st.id = 'elwb-css'; st.textContent = css; document.head.appendChild(st);
    var btn = document.createElement('button'); btn.className = 'elwb-btn'; btn.type = 'button'; btn.style.display = 'none'; document.body.appendChild(btn);
    var toast = document.createElement('div'); toast.className = 'elwb-toast'; document.body.appendChild(toast);
    if (!/\/單字本\/|%E5%96%AE%E5%AD%97%E6%9C%AC/.test(location.pathname)) {
      var fab = document.createElement('a'); fab.className = 'elwb-fab'; fab.href = '/English_Learning/%E5%96%AE%E5%AD%97%E6%9C%AC/';
      var upd = function () { fab.textContent = '📒 單字本 ' + list().length; }; upd(); listeners.push(upd); document.body.appendChild(fab);
      if (document.querySelector('.transport') && matchMedia('(max-width:720px)').matches) fab.style.bottom = '112px';
    }
    var cur = null, tmr = null;
    function hide() { btn.style.display = 'none'; cur = null; }
    function show() {
      var sel = window.getSelection(); if (!sel || sel.isCollapsed || !sel.rangeCount) { hide(); return; }
      var a = sel.anchorNode && (sel.anchorNode.nodeType === 3 ? sel.anchorNode.parentNode : sel.anchorNode);
      if (a && a.closest && a.closest('input,textarea,.elwb-btn,[contenteditable]')) { hide(); return; }
      var text = sel.toString().replace(/\s+/g, ' ').trim().replace(/^[^A-Za-z]+|[^A-Za-z.]+$/g, '').replace(/\.$/, '');
      if (!text || !/^[A-Za-z][A-Za-z'’\- ]{0,40}$/.test(text) || text.split(' ').length > 5) { hide(); return; }
      cur = { w: text, ctx: sentenceAround(text, sel.anchorNode) };
      var r = sel.getRangeAt(0).getBoundingClientRect();
      var inb = has(text);
      btn.textContent = inb ? '✓ 已在單字本' : '＋ 加入單字本';
      btn.className = 'elwb-btn' + (inb ? ' in' : '');
      btn.style.display = 'block';
      var touch = matchMedia('(pointer:coarse)').matches;
      var top = window.scrollY + r.bottom + (touch ? 30 : 8), left = window.scrollX + r.left + r.width / 2 - btn.offsetWidth / 2;
      left = Math.max(window.scrollX + 8, Math.min(left, window.scrollX + document.documentElement.clientWidth - btn.offsetWidth - 8));
      btn.style.top = top + 'px'; btn.style.left = left + 'px';
    }
    document.addEventListener('selectionchange', function () { clearTimeout(tmr); tmr = setTimeout(show, 250); });
    btn.addEventListener('mousedown', function (e) { e.preventDefault(); });
    btn.addEventListener('click', function (e) {
      e.preventDefault(); e.stopPropagation(); if (!cur) return;
      var w = cur.w;
      if (!has(w)) { add(w, cur.ctx); flash('已加入「' + w + '」　單字本共 ' + list().length + ' 個'); }
      else flash('「' + w + '」已經在單字本裡');
      hide(); try { window.getSelection().removeAllRanges(); } catch (e2) {}
    });
    function flash(m) { toast.textContent = m; toast.classList.add('on'); clearTimeout(toast._t); toast._t = setTimeout(function () { toast.classList.remove('on'); }, 1800); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ui); else ui();
  if (token()) setTimeout(function () { sync().catch(function () {}); }, 800);

  window.EL = {
    clientId: function () { return CLIENT_ID; }, signedIn: function () { return !!token(); }, signIn: signIn, signOut: function () { localStorage.removeItem(LTK); },
    api: api, folder: folder, upload: upload, findFile: findFile,
    wb: { list: list, add: add, update: update, remove: remove, has: has, sync: sync, state: syncState, onChange: function (f) { listeners.push(f); }, key: key },
    say: say
  };
})();
