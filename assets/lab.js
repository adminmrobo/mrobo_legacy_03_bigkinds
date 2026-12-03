/* M-Robo 레거시 연구실 — 공통 도구 (외부 라이브러리 없음) */
(function () {
  'use strict';
  var CREW = {
    doctor: { name: '박사', img: 'doctor' },
    haru: { name: '조수 하루', img: 'haru' },
    jupanbot: { name: '주판봇', img: 'jupanbot' },
    fruitfly: { name: '초파리 연구원', img: 'fruitfly' },
    sia: { name: '인턴 시아', img: 'sia' },
    moa: { name: '인턴 모아', img: 'moa' }
  };
  var FACE = { happy: 'E01', explain: 'E07', think: 'E09', cheer: 'E12', calm: 'E13' };
  var ROOT = document.currentScript.src.replace(/lab\.js.*$/, '');

  function el(t, c, txt) { var e = document.createElement(t); if (c) e.className = c; if (txt != null) e.textContent = txt; return e; }
  function face(who, f) { return ROOT + 'chars/' + CREW[who].img + '_' + (FACE[f] || 'E13') + '.webp'; }

  /* <div class="talk" data-talk='[["doctor","explain","..."], ...]'></div> 를 말풍선으로 바꾼다 */
  function talks() {
    document.querySelectorAll('[data-talk]').forEach(function (box) {
      var lines = JSON.parse(box.getAttribute('data-talk'));
      box.removeAttribute('data-talk');
      lines.forEach(function (l) {
        var s = el('div', 'say'), im = el('img'); im.src = face(l[0], l[1]); im.alt = CREW[l[0]].name; im.loading = 'lazy';
        var b = el('div', 'bub'); b.appendChild(el('b', '', CREW[l[0]].name)); b.appendChild(document.createTextNode(l[2]));
        s.appendChild(im); s.appendChild(b); box.appendChild(s);
      });
    });
    document.querySelectorAll('img[data-crew]').forEach(function (im) {
      var p = im.getAttribute('data-crew').split(':'); im.src = face(p[0], p[1]); im.alt = im.alt || CREW[p[0]].name;
    });
  }

  /* 확인 퀴즈: <div class="q" data-answer="1"><p>질문</p><button>보기</button>…<p class="ex" hidden>해설</p></div> */
  function quiz() {
    document.querySelectorAll('.quiz .q').forEach(function (q) {
      var ans = +q.getAttribute('data-answer'), bs = q.querySelectorAll('button'), ex = q.querySelector('.ex');
      bs.forEach(function (b, i) {
        b.type = 'button';
        b.addEventListener('click', function () {
          bs.forEach(function (x) { x.classList.remove('right', 'wrong'); });
          b.classList.add(i === ans ? 'right' : 'wrong');
          if (ex) { ex.hidden = false; ex.firstChild && (ex.dataset.v = i === ans ? '1' : '0'); }
        });
      });
    });
  }

  function getJSON(u) { return fetch(u, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status + ' ' + u); return r.json(); }); }

  /* 선 그래프(SVG). pts: [{x:라벨, y:값}], marks: 표시할 x 라벨 목록 */
  function lineChart(pts, opt) {
    opt = opt || {};
    var W = 720, H = 240, P = 36, ys = pts.map(function (p) { return p.y; });
    var lo = Math.min.apply(null, ys), hi = Math.max.apply(null, ys); if (hi === lo) { hi += 1; lo -= 1; }
    var pad = (hi - lo) * 0.08; lo -= pad; hi += pad;
    function X(i) { return P + (W - 2 * P) * (pts.length === 1 ? 0.5 : i / (pts.length - 1)); }
    function Y(v) { return H - P + (P * 2 - H) * (v - lo) / (hi - lo); }
    var d = pts.map(function (p, i) { return (i ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(p.y).toFixed(1); }).join('');
    var s = '<svg class="chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + (opt.label || '그래프') + '">';
    [lo + (hi - lo) * 0.1, (lo + hi) / 2, hi - (hi - lo) * 0.1].forEach(function (v) {
      s += '<line x1="' + P + '" x2="' + (W - P) + '" y1="' + Y(v) + '" y2="' + Y(v) + '" stroke="#e3e7ef"/>' +
        '<text x="' + (P - 4) + '" y="' + (Y(v) + 4) + '" font-size="11" text-anchor="end" fill="#566078">' + fmt(v) + '</text>';
    });
    (opt.marks || []).forEach(function (m) {
      var i = pts.findIndex(function (p) { return p.x === m.x; }); if (i < 0) return;
      s += '<line x1="' + X(i) + '" x2="' + X(i) + '" y1="' + P / 2 + '" y2="' + (H - P) + '" stroke="#c0392b" stroke-dasharray="4 3"/>' +
        '<text x="' + X(i) + '" y="' + (P / 2 - 2) + '" font-size="11" text-anchor="middle" fill="#c0392b">' + m.label + '</text>';
    });
    s += '<path d="' + d + '" fill="none" stroke="' + (opt.color || '#2f5f9e') + '" stroke-width="2.2"/>';
    s += '<text x="' + P + '" y="' + (H - 10) + '" font-size="11" fill="#566078">' + pts[0].x + '</text>' +
      '<text x="' + (W - P) + '" y="' + (H - 10) + '" font-size="11" text-anchor="end" fill="#566078">' + pts[pts.length - 1].x + '</text>';
    return s + '</svg>';
  }
  function fmt(v) { var a = Math.abs(v); return a >= 1e4 ? Math.round(v).toLocaleString('ko-KR') : a >= 100 ? v.toFixed(0) : v.toFixed(2); }

  var PAL = ['#2f5f9e', '#e07b39', '#4d7a2a', '#a33d6b', '#1f8a8a', '#a07d12', '#7a5fb0'];
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* 막대 그래프. opt.ymin 이 있으면 세로축을 그 값에서 시작(일부러 틀린 그래프를 보여 줄 때) */
  function barChart(labels, values, opt) {
    opt = opt || {};
    var W = 360, H = 220, P = 40, lo = opt.ymin != null ? opt.ymin : Math.min(0, Math.min.apply(null, values));
    var hi = Math.max.apply(null, values.concat([lo + 1])); hi += (hi - lo) * 0.08;
    function Y(v) { return H - P + (2 * P - H) * (v - lo) / (hi - lo); }
    var bw = (W - 2 * P) / labels.length, s = '<svg class="chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(opt.label || '막대 그래프') + '">';
    s += '<line x1="' + P + '" x2="' + (W - P) + '" y1="' + Y(Math.max(lo, 0)) + '" y2="' + Y(Math.max(lo, 0)) + '" stroke="#566078"/>';
    s += '<text x="' + (P - 4) + '" y="' + (Y(lo) + 4) + '" font-size="11" text-anchor="end" fill="' + (opt.ymin ? '#c0392b' : '#566078') + '">' + fmt(lo) + '</text>';
    values.forEach(function (v, i) {
      var x = P + bw * i + bw * 0.2, y0 = Y(Math.max(lo, 0)), y1 = Y(v);
      s += '<rect x="' + x + '" y="' + Math.min(y0, y1) + '" width="' + bw * 0.6 + '" height="' + Math.max(1, Math.abs(y1 - y0)) + '" fill="' + (opt.colors ? opt.colors[i] : PAL[i % PAL.length]) + '" rx="3"/>' +
        '<text x="' + (x + bw * 0.3) + '" y="' + (Math.min(y0, y1) - 4) + '" font-size="11" text-anchor="middle" fill="#1d2433">' + fmt(v) + '</text>' +
        '<text x="' + (x + bw * 0.3) + '" y="' + (H - P + 16) + '" font-size="12" text-anchor="middle" fill="#566078">' + esc(labels[i]) + '</text>';
    });
    return s + '</svg>';
  }
  /* 묶음 막대: series = [{name, values}] */
  function groupChart(labels, series, opt) {
    opt = opt || {};
    var W = 520, H = 240, P = 44, all = [];
    series.forEach(function (sr) { all = all.concat(sr.values); });
    var lo = Math.min(0, Math.min.apply(null, all)), hi = Math.max(0, Math.max.apply(null, all)); var pad = (hi - lo) * 0.1 || 1; hi += pad; if (lo < 0) lo -= pad;
    function Y(v) { return H - P + (2 * P - H) * (v - lo) / (hi - lo); }
    var gw = (W - 2 * P) / labels.length, bw = gw * 0.7 / series.length;
    var s = '<svg class="chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(opt.label || '묶음 막대 그래프') + '">';
    s += '<line x1="' + P + '" x2="' + (W - P) + '" y1="' + Y(0) + '" y2="' + Y(0) + '" stroke="#566078"/>';
    labels.forEach(function (l, i) {
      series.forEach(function (sr, j) {
        var v = sr.values[i], x = P + gw * i + gw * 0.15 + bw * j, y0 = Y(0), y1 = Y(v);
        s += '<rect x="' + x + '" y="' + Math.min(y0, y1) + '" width="' + (bw - 2) + '" height="' + Math.max(1, Math.abs(y1 - y0)) + '" fill="' + PAL[j] + '" rx="2"/>' +
          '<text x="' + (x + bw / 2) + '" y="' + (v >= 0 ? Math.min(y0, y1) - 3 : Math.max(y0, y1) + 11) + '" font-size="10" text-anchor="middle" fill="#1d2433">' + fmt(v) + '</text>';
      });
      s += '<text x="' + (P + gw * i + gw / 2) + '" y="' + (H - P + 18) + '" font-size="12" text-anchor="middle" fill="#566078">' + esc(l) + '</text>';
    });
    series.forEach(function (sr, j) { s += '<rect x="' + (P + j * 130) + '" y="8" width="12" height="12" fill="' + PAL[j] + '"/><text x="' + (P + 16 + j * 130) + '" y="18" font-size="12" fill="#1d2433">' + esc(sr.name) + '</text>'; });
    return s + '</svg>';
  }
  /* 원그래프: 음수 값은 그릴 수 없어 빠진다(그 사실도 함께 보여 줌) */
  function pieChart(labels, values, opt) {
    opt = opt || {};
    var W = 360, H = 220, cx = 110, cy = 110, r = 90, tot = 0, dropped = [];
    values.forEach(function (v, i) { if (v > 0) tot += v; else dropped.push(labels[i]); });
    var s = '<svg class="chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(opt.label || '원그래프') + '">', a = -Math.PI / 2, k = 0;
    values.forEach(function (v, i) {
      if (v <= 0) return;
      var b = a + 2 * Math.PI * v / tot, large = b - a > Math.PI ? 1 : 0;
      var x1 = cx + r * Math.cos(a), y1 = cy + r * Math.sin(a), x2 = cx + r * Math.cos(b), y2 = cy + r * Math.sin(b);
      s += (b - a >= 2 * Math.PI - 1e-9) ? '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="' + PAL[i % PAL.length] + '"/>' :
        '<path d="M' + cx + ' ' + cy + 'L' + x1 + ' ' + y1 + 'A' + r + ' ' + r + ' 0 ' + large + ' 1 ' + x2 + ' ' + y2 + 'Z" fill="' + PAL[i % PAL.length] + '" stroke="#fff"/>';
      s += '<rect x="220" y="' + (24 + k * 22) + '" width="12" height="12" fill="' + PAL[i % PAL.length] + '"/><text x="238" y="' + (34 + k * 22) + '" font-size="12" fill="#1d2433">' + esc(labels[i]) + ' ' + (v / tot * 100).toFixed(1) + '%</text>';
      a = b; k++;
    });
    dropped.forEach(function (l) { s += '<text x="220" y="' + (34 + k * 22) + '" font-size="12" fill="#c0392b">' + esc(l) + ': 그릴 수 없음(음수)</text>'; k++; });
    return s + '</svg>';
  }
  /* writer가 돌려준 charts 배열을 그린다 */
  function drawCharts(charts) {
    return charts.map(function (c) {
      var g = c.type === 'bar' ? barChart(c.labels, c.values, { ymin: c.ymin || null, label: c.title })
        : c.type === 'group' ? groupChart(c.labels, c.series, { label: c.title })
        : c.type === 'pie' ? pieChart(c.labels, c.values, { label: c.title })
        : lineChart(c.points, { label: c.title, marks: c.mark ? [{ x: c.mark, label: '공시' }] : [] });
      return '<figure class="fig"><figcaption>' + esc(c.title) + '</figcaption>' + g + (c.error ? '<p class="figerr">그래프 오류: ' + esc(c.error) + '</p>' : '') + '</figure>';
    }).join('');
  }

  window.Lab = { el: el, face: face, getJSON: getJSON, lineChart: lineChart, barChart: barChart, groupChart: groupChart, pieChart: pieChart, drawCharts: drawCharts, esc: esc, fmt: fmt };
  document.addEventListener('DOMContentLoaded', function () { talks(); quiz(); });
})();
