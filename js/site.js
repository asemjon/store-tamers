/* Store Tamers: demo cards and contact form */
(function () {
  'use strict';

  /* Where the contact form sends. GitHub Pages has no server, so the form
     opens the visitor's email app with the message filled in. */
  var CONTACT_EMAIL = ''; // e.g. 'hello@yourdomain.com'

  var reduceMotion = window.matchMedia &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Hero demo: steps through the status cards, like the design canvas did */
  document.querySelectorAll('.demo').forEach(function (demo) {
    var steps = Array.prototype.slice.call(demo.querySelectorAll('.demo-step'));
    if (!steps.length) return;
    var cursor = demo.querySelector('.demo-cursor');
    var live = demo.querySelector('.demo-live');
    var step = 0;
    var timers = [];

    function later(ms, fn) { timers.push(setTimeout(fn, ms)); }
    function stop() { timers.forEach(clearTimeout); timers = []; }
    function setCursor(cls) { if (cursor) cursor.className = 'demo-cursor ' + cls; }
    function show(n) {
      step = n;
      steps.forEach(function (el, i) { el.hidden = i !== n; });
    }
    function advance() { show((step + 1) % steps.length); }
    function click() {
      setCursor('is-in is-press');
      demo.classList.add('is-pressing');
      later(220, function () {
        advance();
        setCursor('is-in');
        demo.classList.remove('is-pressing');
      });
    }
    function cycle() {
      stop();
      setCursor('is-out');
      later(800, function () { setCursor('is-in'); });
      later(2200, click);
      later(7200, click);
      later(8400, function () { setCursor('is-out'); });
      later(10400, cycle);
    }

    demo.addEventListener('click', function (e) {
      if (!e.target.closest('[data-next]')) return;
      stop();
      advance();
      setCursor('is-out');
      demo.classList.remove('is-pressing');
      if (live) {
        var title = steps[step].querySelector('.widget-title');
        live.textContent = title ? title.textContent : '';
      }
    });

    show(0);
    if (!reduceMotion) cycle();
  });

  /* Contact form: validate, then open an email to CONTACT_EMAIL */
  document.querySelectorAll('form[data-contact]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var sentBox = form.querySelector('.form-sent');
      if (!CONTACT_EMAIL) {
        if (sentBox) {
          sentBox.querySelector('.form-ok').textContent =
            'The contact form isn’t connected yet. Please check back soon.';
          sentBox.hidden = false;
        }
        return;
      }
      var data = new FormData(form);
      var needs = { build: 'A new store', care: 'Help with my store', agency: 'White label' };
      var subject = 'Store Tamers enquiry: ' + (needs[data.get('need')] || 'General');
      var body = [
        'I need: ' + (needs[data.get('need')] || ''),
        'Name: ' + data.get('name'),
        'Email: ' + data.get('email'),
        'Store: ' + (data.get('store') || '-'),
        '',
        data.get('message')
      ].join('\n');
      window.location.href = 'mailto:' + CONTACT_EMAIL +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);
      var sent = form.querySelector('.form-sent');
      if (sent) {
        sent.querySelector('.form-ok').textContent =
          'Your email app should open with the message ready to send. If it doesn’t, write to ' + CONTACT_EMAIL + '.';
        sent.hidden = false;
      }
    });
  });
})();

/* near-screen: load each section's photos shortly before it scrolls into view */
(function () {
  var els = document.querySelectorAll('section:not(.near), [data-ph]:not(.near)');
  if (!('IntersectionObserver' in window)) { els.forEach(function (el) { el.classList.add('near'); }); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('near'); io.unobserve(e.target); } });
  }, { rootMargin: '900px 0px' });
  els.forEach(function (el) { io.observe(el); });
})();
