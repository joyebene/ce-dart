(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var cfg = window.CEDRAT_CONFIG || {};

  /* Desktop dropdowns: hover, button, keyboard, Escape */
  var items = $$('.nav-item');
  function setOpen(item, open) {
    item.classList.toggle('open', open);
    var b = $('button', item);
    if (b) b.setAttribute('aria-expanded', String(open));
  }
  items.forEach(function (item) {
    var btn = $('button', item), timer, hoverAt = 0;
    if (!btn) return;
    function only() { items.forEach(function (o) { setOpen(o, o === item); }); }
    item.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { clearTimeout(timer); hoverAt = Date.now(); only(); } });
    item.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') timer = setTimeout(function () { setOpen(item, false); }, 160); });
    btn.addEventListener('click', function () {
      if (item.classList.contains('open') && Date.now() - hoverAt > 600) setOpen(item, false); else only();
    });
    item.addEventListener('focusout', function (e) { if (!item.contains(e.relatedTarget)) setOpen(item, false); });
    item.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setOpen(item, false); btn.focus(); } });
  });
  document.addEventListener('click', function (e) {
    items.forEach(function (i) { if (!i.contains(e.target)) setOpen(i, false); });
  });

  /* Mobile drawer with focus containment */
  var drawer = $('#drawer'), opener = $('#menu-open');
  if (drawer && opener) {
    var others = $$('body > *').filter(function (n) { return n !== drawer && n.tagName !== 'SCRIPT'; });
    var toggle = function (open) {
      drawer.classList.toggle('open', open);
      opener.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
      others.forEach(function (n) { n.inert = open; });
      (open ? $('#menu-close') : opener).focus({ preventScroll: true });
    };
    opener.addEventListener('click', function () { toggle(true); });
    $('#menu-close').addEventListener('click', function () { toggle(false); });
    drawer.addEventListener('keydown', function (e) { if (e.key === 'Escape') toggle(false); });
    matchMedia('(min-width: 1100px)').addEventListener('change', function (m) {
      if (m.matches && drawer.classList.contains('open')) toggle(false);
    });
  }

  /* Back to top */
  var top = $('#to-top');
  if (top) {
    var onScroll = function () { top.hidden = window.scrollY < 700; };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
    top.addEventListener('click', function () { window.scrollTo({ top: 0 }); $('#main').focus({ preventScroll: true }); });
  }

  /* Publication search and category filter */
  var list = $('#pub-list');
  if (list) {
    var q = $('#pub-search'), chips = $$('[data-filter]'), count = $('#pub-count'), empty = $('#pub-empty');
    var norm = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    var cat = 'all';
    var apply = function () {
      var term = norm(q.value.trim()), n = 0;
      $$('[data-cat]', list).forEach(function (row) {
        var show = (cat === 'all' || row.dataset.cat === cat) && norm(row.textContent).indexOf(term) > -1;
        row.hidden = !show;
        if (show) n++;
      });
      count.textContent = n + (n === 1 ? ' entry' : ' entries');
      empty.hidden = n > 0;
    };
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        cat = c.dataset.filter;
        chips.forEach(function (o) { o.setAttribute('aria-pressed', String(o === c)); });
        apply();
      });
    });
    q.addEventListener('input', apply);
    apply();
  }

  /* Forms. Nothing is reported as sent unless a configured endpoint accepts it. */
  function post(url, form) {
    return fetch(url, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw new Error(r.status); });
  }
  var contact = $('#contact-form');
  if (contact) {
    var type = new URLSearchParams(location.search).get('type');
    var sel = contact.elements.category;
    if (type) $$('option', sel).forEach(function (o) { if (o.dataset.key === type) sel.value = o.value; });
    var live = /^https:\/\//.test(cfg.formEndpoint || '');
    var submit = $('button[type="submit"]', contact), out = $('#contact-status');
    if (live) { submit.textContent = 'Send message'; $('#contact-mode').hidden = true; }
    contact.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = contact.elements;
      if (f.website.value) return; // honeypot
      if (!live) {
        var body = f.message.value + '\n\n' + f.name.value + '\n' + f.email.value +
          (f.organisation.value ? '\n' + f.organisation.value : '');
        location.href = 'mailto:cedratsecretariat@gmail.com?subject=' +
          encodeURIComponent(sel.value + ': ' + f.name.value) + '&body=' + encodeURIComponent(body);
        out.textContent = 'Your message has not been sent yet. Press send in your email app. If no app opened, email cedratsecretariat@gmail.com directly.';
        return;
      }
      submit.disabled = true; out.textContent = 'Sending…';
      post(cfg.formEndpoint, contact)
        .then(function () { contact.reset(); out.textContent = 'Thank you. Your message has been sent.'; })
        .catch(function () { out.textContent = 'The message could not be sent. Please email cedratsecretariat@gmail.com.'; })
        .then(function () { submit.disabled = false; });
    });
  }
  $$('.newsletter').forEach(function (form) {
    var out = $('[role="status"]', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!/^https:\/\//.test(cfg.newsletterEndpoint || '')) {
        out.textContent = 'Signup is not open yet, so your address has not been saved.';
        return;
      }
      post(cfg.newsletterEndpoint, form)
        .then(function () { form.reset(); out.textContent = 'Thank you. Please check your inbox.'; })
        .catch(function () { out.textContent = 'Signup failed. Please try again later.'; });
    });
  });
})();
