/* Reusable dynamic components: unified updates feed and official social embeds. */
(function () {
  'use strict';
  var cfg = window.CEDRAT_CONFIG || {};
  var safe = function (u) { return typeof u === 'string' && /^https:\/\//i.test(u); };
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  /* 1. Remote updates are added above the built-in ones. On any failure the built-in list stays. */
  var feed = document.getElementById('feed');
  if (feed && safe(cfg.feedEndpoint)) {
    var ctl = new AbortController();
    setTimeout(function () { ctl.abort(); }, 6000);
    fetch(cfg.feedEndpoint, { signal: ctl.signal })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (items) {
        var limit = Number(feed.dataset.limit) || 30;
        items.slice(0, limit).reverse().forEach(function (it) {
          if (!it || !it.title || !safe(it.url)) return;
          var li = el('li', 'border-t border-current/20 py-6');
          li.dataset.type = 'social';
          li.appendChild(el('p', 'text-sm opacity-75', [it.source, it.when].filter(Boolean).join(', ')));
          var a = el('a', 'mt-1 block font-display text-xl leading-snug hover:underline', it.title);
          a.href = it.url; a.rel = 'noopener';
          li.appendChild(a);
          if (it.summary) li.appendChild(el('p', 'mt-2 max-w-[60ch] opacity-80', it.summary));
          feed.prepend(li);
        });
        while (feed.dataset.limit && feed.children.length > limit) feed.lastElementChild.remove();
      })
      .catch(function () {
        var note = document.getElementById('feed-note');
        if (note) note.hidden = false;
      });
  }

  /* 2. Official embeds. Third-party code loads only after the visitor asks for it. */
  var host = document.getElementById('social-embeds');
  if (!host) return;
  var s = cfg.social || {};
  function frame(src, title) {
    var f = el('iframe', 'h-[500px] w-full border-0 bg-white');
    f.src = src; f.title = title; f.loading = 'lazy';
    return f;
  }
  var channels = [
    { name: 'Facebook', url: s.facebookPageUrl, load: function (box) {
      box.appendChild(frame('https://www.facebook.com/plugins/page.php?tabs=timeline&width=340&height=500&href=' + encodeURIComponent(s.facebookPageUrl), 'CeDRAT on Facebook'));
    } },
    { name: 'X', url: s.xProfileUrl, load: function (box) {
      var a = el('a', 'twitter-timeline', 'Posts by CeDRAT on X');
      a.href = s.xProfileUrl; a.dataset.height = '500';
      box.appendChild(a);
      var sc = el('script'); sc.src = 'https://platform.twitter.com/widgets.js'; sc.async = true;
      document.body.appendChild(sc);
    } },
    { name: 'Instagram', url: (s.instagramPostUrls || [])[0], load: function (box) {
      s.instagramPostUrls.filter(safe).forEach(function (u) {
        box.appendChild(frame(u.split('?')[0].replace(/\/?$/, '/') + 'embed', 'CeDRAT post on Instagram'));
      });
    } },
    { name: 'LinkedIn', url: (s.linkedinEmbedUrls || [])[0], load: function (box) {
      s.linkedinEmbedUrls.filter(safe).forEach(function (u) { box.appendChild(frame(u, 'CeDRAT post on LinkedIn')); });
    } }
  ];
  channels.forEach(function (c) {
    var box = host.querySelector('[data-channel="' + c.name + '"]');
    if (!box || !safe(c.url)) return;
    box.textContent = '';
    box.appendChild(el('h3', 'd3 mb-4', c.name));
    var link = el('a', 'link mb-4', 'Open ' + c.name);
    link.href = c.url; link.rel = 'noopener';
    var btn = el('button', 'btn btn-line mb-4 mr-5', 'Load ' + c.name + ' posts');
    btn.type = 'button';
    btn.addEventListener('click', function () { btn.remove(); c.load(box); });
    box.appendChild(btn); box.appendChild(link);
    box.appendChild(el('p', 'text-sm text-ink-soft', 'Loading posts connects your browser to ' + c.name + '. If nothing appears, use the link.'));
  });
})();
