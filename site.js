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

  // proverb of the week on the home page (changes every week)
  var box = document.getElementById('pv-week');
  if (box) {
    fetch('proverbs.json').then(function (r) { return r.json(); }).then(function (all) {
      var week = Math.floor(Date.now() / 604800000), p = all[week % all.length];
      box.querySelector('.pvw-sn').textContent = p[0];
      box.querySelector('.pvw-en').textContent = '“' + p[1] + '”';
      box.querySelector('.pvw-mean').textContent = p[2];
    }).catch(function () {});
  }
})();
