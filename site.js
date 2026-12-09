(function () {
  // mobile menu
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // proverb archive: search + theme filter
  var q = document.getElementById('q'), list = document.getElementById('pvs');
  if (q && list) {
    var cards = [].slice.call(list.querySelectorAll('.pv')), theme = 'all', count = document.getElementById('count');
    var run = function () {
      var t = q.value.trim().toLowerCase(), n = 0;
      cards.forEach(function (c) {
        var ok = (theme === 'all' || c.dataset.theme === theme) && (!t || c.dataset.text.indexOf(t) > -1);
        c.hidden = !ok; if (ok) n++;
      });
      count.textContent = n + (n === 1 ? ' proverb' : ' proverbs');
    };
    q.addEventListener('input', run);
    [].forEach.call(document.querySelectorAll('.chip'), function (ch) {
      ch.addEventListener('click', function () {
        document.querySelector('.chip.on').classList.remove('on');
        ch.classList.add('on'); theme = ch.dataset.f; run();
      });
    });
    run();
  }

  // chat chooser
  var wb = document.querySelector('.wa-wrap .wa-float'), wm = document.getElementById('wa-menu');
  if (wb && wm) {
    wb.addEventListener('click', function (e) { e.stopPropagation(); wm.hidden = !wm.hidden; wb.setAttribute('aria-expanded', wm.hidden ? 'false' : 'true'); });
    document.addEventListener('click', function (e) { if (!wm.hidden && !wm.contains(e.target)) { wm.hidden = true; wb.setAttribute('aria-expanded', 'false'); } });
  }

  // skills filter
  var sk = document.getElementById('sk');
  if (sk) [].forEach.call(document.querySelectorAll('.sk-chips .chip'), function (ch) {
    ch.addEventListener('click', function () {
      document.querySelector('.sk-chips .chip.on').classList.remove('on'); ch.classList.add('on');
      [].forEach.call(sk.children, function (c) { c.hidden = ch.dataset.f !== 'all' && c.dataset.cat !== ch.dataset.f; });
    });
  });

  // tsumo bank search
  var bq = document.getElementById('bq');
  if (bq) {
    var items = [].slice.call(document.querySelectorAll('.bank-list li')), secs = [].slice.call(document.querySelectorAll('.bank-l')), bc = document.getElementById('bcount');
    var brun = function () {
      var t = bq.value.trim().toLowerCase(), n = 0;
      items.forEach(function (li) { var ok = !t || li.dataset.text.indexOf(t) > -1; li.hidden = !ok; if (ok) n++; });
      secs.forEach(function (s) { s.hidden = !s.querySelector('li:not([hidden])'); });
      bc.textContent = t ? n + (n === 1 ? ' match' : ' matches') : items.length + ' proverbs';
    };
    bq.addEventListener('input', brun); brun();
  }

  // proverb of the week (changes every week)
  var box = document.getElementById('pv-week');
  if (box) {
    fetch('proverbs.json').then(function (r) { return r.json(); }).then(function (all) {
      var p = all[Math.floor(Date.now() / 604800000) % all.length];
      box.querySelector('.pvw-sn').textContent = p[0];
      box.querySelector('.pvw-en').textContent = '“' + p[1] + '”';
      box.querySelector('.pvw-mean').textContent = p[2];
    }).catch(function () {});
  }

  // quote form -> WhatsApp message
  var f = document.getElementById('quote-form');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(f);
    var msg = 'Hello EchoRoots, I would like a quote.\n\nName: ' + d.get('name') + '\nService: ' + d.get('service') +
      (d.get('budget') ? '\nBudget: $' + d.get('budget') : '') + '\n\n' + d.get('details');
    window.open('https://wa.me/' + f.dataset.wa + '?text=' + encodeURIComponent(msg), '_blank');
  });
})();
// shop category filter
(function(){var g=document.getElementById('shopgrid');if(!g)return;[].forEach.call(document.querySelectorAll('.sh-chips .chip'),function(ch){ch.addEventListener('click',function(){document.querySelector('.sh-chips .chip.on').classList.remove('on');ch.classList.add('on');[].forEach.call(g.children,function(c){c.hidden=ch.dataset.f!=='all'&&c.dataset.cat!==ch.dataset.f;});});});})();
