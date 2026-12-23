// Airheads Lite website: the phone menu, the help centre search and the delete-your-account form.
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');
  root.classList.add('js');

  // Header bar: fixed at the top, solid navy once the page has scrolled or the phone menu is open
  var bar = document.getElementById('bar');
  var setBar = function () {
    if (bar) bar.classList.toggle('solid', window.scrollY > 8 || bar.querySelector('.nav.open') !== null);
  };
  setBar();
  window.addEventListener('scroll', setBar, { passive: true });

  // Phone menu
  var nav = document.querySelector('.nav');
  var menu = document.querySelector('.menu');
  if (nav && menu) {
    var close = function () { nav.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); setBar(); };
    menu.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menu.setAttribute('aria-expanded', open ? 'true' : 'false');
      setBar();
    });
    nav.querySelectorAll('.navlinks a').forEach(function (a) { a.addEventListener('click', close); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { close(); menu.focus(); } });
  }

  // "On this page" list: mark the section being read
  var toc = document.querySelectorAll('.toc a[href^="#"]');
  if (toc.length && 'IntersectionObserver' in window) {
    var links = {};
    toc.forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var seen = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { seen[e.target.id] = e.isIntersecting; });
      var first = Object.keys(links).find(function (id) { return seen[id]; });
      if (!first) return;
      toc.forEach(function (a) { a.classList.remove('here'); a.removeAttribute('aria-current'); });
      links[first].classList.add('here');
      links[first].setAttribute('aria-current', 'true');
    }, { rootMargin: '-88px 0px -60% 0px' });
    Object.keys(links).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  // Help centre: open a question named in the address, and search
  var qs = Array.prototype.slice.call(document.querySelectorAll('.help-qs details'));
  if (qs.length) {
    var openFromHash = function () {
      var id = decodeURIComponent(location.hash.slice(1));
      var el = id && document.getElementById(id);
      if (el && el.tagName === 'DETAILS') { el.open = true; el.scrollIntoView(); }
    };
    openFromHash();
    window.addEventListener('hashchange', openFromHash);

    var input = document.getElementById('help-q');
    var found = document.getElementById('found');
    var sections = Array.prototype.slice.call(document.querySelectorAll('.help-sec'));
    var text = qs.map(function (d) { return d.textContent.toLowerCase().replace(/\s+/g, ' '); });
    var run = function () {
      var words = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      var hits = 0;
      qs.forEach(function (d, i) {
        var hit = words.every(function (w) { return text[i].indexOf(w) !== -1; });
        d.hidden = !hit;
        if (words.length) d.open = hit;
        if (hit) hits++;
      });
      if (!words.length) qs.forEach(function (d) { d.open = false; });
      sections.forEach(function (s) { s.hidden = !s.querySelector('details:not([hidden])'); });
      if (!words.length) { found.textContent = ''; return; }
      if (hits) { found.textContent = hits === 1 ? '1 answer matches your search.' : hits + ' answers match your search.'; return; }
      found.innerHTML = 'No answers match your search. Try another word, or email <a href="mailto:hello@airheads.app">hello@airheads.app</a>.';
    };
    var timer;
    input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(run, 150); });
    input.form.addEventListener('submit', function (e) {
      e.preventDefault(); run();
      var first = qs.find(function (d) { return !d.hidden; });
      if (first && input.value.trim()) first.querySelector('summary').focus();
    });
  }

  // Delete your account: request form
  var del = document.getElementById('delete-form');
  if (del) {
    var status = document.getElementById('delete-status');
    var button = del.querySelector('button');
    del.addEventListener('submit', function (e) {
      e.preventDefault();
      var email = del.email.value.trim();
      status.className = 'status';
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
        status.className = 'status bad';
        status.textContent = 'Please enter the email address you signed up with.';
        del.email.focus();
        return;
      }
      button.disabled = true;
      fetch('/api/delete-request', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ email: email, website: del.website.value })
      }).then(function (r) { return r.ok ? r.json() : { ok: false }; }).catch(function () { return { ok: false }; }).then(function (res) {
        button.disabled = false;
        if (res && res.ok) {
          status.className = 'status ok';
          status.textContent = 'Thank you. Your request has reached us. We will email ' + email + ' to check it came from you before anything is deleted.';
          del.reset();
        } else {
          status.className = 'status bad';
          status.innerHTML = 'Sorry, your request could not be sent. Please email <a href="mailto:hello@airheads.app?subject=Delete%20my%20Airheads%20Lite%20account">hello@airheads.app</a> from the address you signed up with instead.';
        }
      });
    });
  }
  // Launch list: the home page section and the pop-up share one form script
  var store = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { window.localStorage.setItem(k, v); } catch (e) { /* private mode: the pop-up just shows again */ } }
  };
  var DAY = 864e5;
  var pop = document.getElementById('pop');
  function hidePop(remember) {
    if (!pop || pop.hidden) return;
    pop.hidden = true;
    if (remember) store.set('lite-pop-closed', String(Date.now()));
  }
  document.querySelectorAll('.notify-form').forEach(function (form) {
    var status = form.querySelector('.status');
    var button = form.querySelector('button[type="submit"]');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var email = form.email.value.trim();
      status.className = 'status';
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
        status.className = 'status bad';
        status.textContent = 'Please enter your email address.';
        form.email.focus();
        return;
      }
      if (!form.consent.checked) {
        status.className = 'status bad';
        status.textContent = 'Please tick the box to say we may email you.';
        form.consent.focus();
        return;
      }
      button.disabled = true;
      fetch('/api/notify', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ email: email, consent: true, source: form.getAttribute('data-source'), website: form.website.value })
      }).then(function (r) { return r.ok ? r.json() : { ok: false }; }).catch(function () { return { ok: false }; }).then(function (res) {
        button.disabled = false;
        if (res && res.ok) {
          status.className = 'status ok';
          status.textContent = 'Nearly there. We have emailed ' + email + '. Tap the link in that email to join the launch list.';
          form.reset();
          store.set('lite-pop-done', String(Date.now()));
        } else {
          status.className = 'status bad';
          status.innerHTML = 'Sorry, that did not go through. Please try again, or email <a href="mailto:hello@airheads.app?subject=Launch%20list">hello@airheads.app</a> and we will add you.';
        }
      });
    });
  });
  if (pop) {
    var closed = Number(store.get('lite-pop-closed')) || 0;
    var done = store.get('lite-pop-done');
    var skip = done || Date.now() - closed < 30 * DAY || location.hash === '#notify' || /\/(delete-account|launch-list-thanks)/.test(location.pathname);
    pop.querySelector('.pop-x').addEventListener('click', function () { hidePop(true); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden && pop.contains(document.activeElement)) hidePop(true); });
    if (!skip) {
      var shown = false;
      var show = function () {
        if (shown) return;
        shown = true;
        window.removeEventListener('scroll', onScroll);
        // Not over the page's own launch-list section
        var inline = document.getElementById('notify');
        if (inline) {
          var r = inline.getBoundingClientRect();
          if (r.top < window.innerHeight && r.bottom > 0) return;
        }
        pop.hidden = false;
        pop.classList.add('in');
      };
      var onScroll = function () {
        var max = document.documentElement.scrollHeight - window.innerHeight;
        if (max > 0 && window.scrollY / max > 0.45) show();
      };
      window.addEventListener('scroll', onScroll, { passive: true });
      setTimeout(show, 20000);
    }
    // The page's own launch-list section is in view: put the pop-up away so the two never overlap
    var inlineSec = document.getElementById('notify');
    if (inlineSec && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        if (entries[0].isIntersecting && !pop.contains(document.activeElement)) hidePop(false);
      }).observe(inlineSec);
    }
  }
  // Blog templates: the Copy button copies the message text, and says Copied
  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var el = document.getElementById(b.getAttribute('data-copy'));
      if (!el || !navigator.clipboard) return;
      var text = Array.prototype.map.call(el.querySelectorAll('p'), function (p) { return p.innerText; }).join('\n\n');
      navigator.clipboard.writeText(text).then(function () {
        b.textContent = 'Copied';
        setTimeout(function () { b.textContent = 'Copy'; }, 2000);
      }, function () {});
    });
  });
})();
