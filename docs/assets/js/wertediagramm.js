/* Wertediagramm: Eingegebene Werte von Zahlenfragen erscheinen als Punkte in einem Diagramm.
 *
 *   <div class="wertediagramm" data-diagramm="name" data-x-titel="…" data-y-titel="…"
 *        data-x-max="10" data-y-max="200" data-frage="Text, solange ein Punkt fehlt"
 *        data-erkenntnis="Zeile 1|Zeile 2"></div>
 *   <div class="numeric-question" data-diagramm="name" data-diagramm-x="4" …></div>
 *
 * Ein Punkt ist hohl, solange der Wert nur eingetippt ist, und gefüllt, sobald die Frage richtig beantwortet ist.
 * Sind mindestens zwei Punkte richtig, dann erscheint die Gerade durch den Ursprung.
 *
 * Mit data-fest="x:y;x:y" stehen bekannte Punkte von Anfang an im Bild (z. B. die Vorspannkraft bei 0 MPa).
 * Dann zeigt das Diagramm den Verlauf statt der Ursprungsgeraden: gestrichelt die Gerade durch die ersten beiden
 * Punkte („wenn es gerade weiterginge“, Text aus data-gerade), darüber der Linienzug durch alle Punkte.
 */
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  var B = 440, H = 300, L = 62, R = 16, O = 18, U = 48;      // Bildgröße und Ränder
  var GRAU = '#7A858B', LINIE = '#2E3639', CYAN = '#009EE3', FEIN = '#E2E8EC', DUNKEL = '#022541';

  function el(name, attrs, text) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    return e;
  }
  // Leerzeichen als Tausendertrenner (79 326) entfernen wie in answer-checker.js, sonst liest parseFloat nur 79
  function zahl(s) { var v = parseFloat(String(s || '').replace(/[\s\u00a0\u202f]/g, '').replace(',', '.')); return isFinite(v) ? v : null; }
  function text(v) { return String(v).replace('.', ','); }
  function geloest(qid) {
    try {
      var best = JSON.parse(localStorage.getItem('answer_best_' + qid) || 'null');
      return (best && best.points > 0) || localStorage.getItem('answer_done_' + qid) === '1';
    } catch (e) { return false; }
  }
  function schritt(max) {                                     // runde Achsenteilung, etwa vier bis fünf Striche
    var roh = max / 4, p = Math.pow(10, Math.floor(Math.log(roh) / Math.LN10)), m = roh / p;
    return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p;
  }

  function aufbauen(box) {
    if (box.dataset.fertig) return;
    var name = box.dataset.diagramm;
    var fragen = [].slice.call(document.querySelectorAll('.numeric-question[data-diagramm="' + name + '"]'));
    if (!fragen.length || !fragen[0].dataset.qid) return;      // Fragen noch nicht eingerichtet
    box.dataset.fertig = '1';
    var xmax = zahl(box.dataset.xMax) || 10, ymax = zahl(box.dataset.yMax) || 100;
    function X(x) { return L + (B - L - R) * x / xmax; }
    function Y(y) { return H - U - (H - U - O) * Math.min(y, ymax * 1.04) / ymax; }

    var svg = el('svg', { viewBox: '0 0 ' + B + ' ' + H, role: 'img', 'aria-label': box.dataset.yTitel + ' über ' + box.dataset.xTitel });
    var g = el('g', { 'font-family': 'Source Sans Pro, sans-serif', 'font-size': 14, fill: LINIE });
    svg.appendChild(g);
    var dx = schritt(xmax), dy = schritt(ymax), v;
    for (v = 0; v <= xmax + 1e-9; v += dx) {
      g.appendChild(el('line', { x1: X(v), y1: Y(0), x2: X(v), y2: O, stroke: FEIN }));
      g.appendChild(el('text', { x: X(v), y: Y(0) + 18, 'text-anchor': 'middle' }, text(+v.toFixed(6))));
    }
    for (v = 0; v <= ymax + 1e-9; v += dy) {
      g.appendChild(el('line', { x1: L, y1: Y(v), x2: B - R, y2: Y(v), stroke: FEIN }));
      g.appendChild(el('text', { x: L - 8, y: Y(v) + 5, 'text-anchor': 'end' }, text(+v.toFixed(6))));
    }
    g.appendChild(el('path', { d: 'M' + L + ',' + O + ' V' + Y(0) + ' H' + (B - R), fill: 'none', stroke: LINIE, 'stroke-width': 1.5 }));
    g.appendChild(el('text', { x: (L + B - R) / 2, y: H - 8, 'text-anchor': 'middle', 'font-weight': 600, fill: DUNKEL }, box.dataset.xTitel));
    g.appendChild(el('text', { x: 16, y: (O + H - U) / 2, 'text-anchor': 'middle', 'font-weight': 600, fill: DUNKEL,
      transform: 'rotate(-90 16 ' + (O + H - U) / 2 + ')' }, box.dataset.yTitel));
    var lage = el('g', {});
    g.appendChild(lage);
    box.appendChild(svg);

    function notiz(zeilen, x, y, anker) {
      zeilen.forEach(function (z, i) {
        lage.appendChild(el('text', { x: x, y: y + 18 * i, 'text-anchor': anker, 'font-style': 'italic', 'font-size': 15, fill: GRAU }, z));
      });
    }

    function zeichnen() {
      while (lage.firstChild) lage.removeChild(lage.firstChild);
      var fest = [], offen = null, vor = [];
      (box.dataset.fest || '').split(';').forEach(function (s) {
        var a = s.split(':'), x = zahl(a[0]), y = zahl(a[1]);
        if (x === null || y === null) return;
        vor.push([x, y]);
        lage.appendChild(el('circle', { cx: X(x), cy: Y(y), r: 6, fill: DUNKEL }));
        lage.appendChild(el('text', { x: X(x) + 10, y: Y(y) + 16, 'font-weight': 700, fill: DUNKEL }, text(y)));
      });
      fragen.forEach(function (q) {
        var qid = q.dataset.qid, x = zahl(q.dataset.diagrammX), feld = q.querySelector('.numeric-answer-input');
        var ok = geloest(qid), wert = feld ? zahl(feld.value) : null;
        if (ok && wert !== null) { try { localStorage.setItem('wd_wert_' + qid, String(wert)); } catch (e) { } }
        if (ok && wert === null) wert = zahl(localStorage.getItem('wd_wert_' + qid));
        if (wert === null) { if (!ok && offen === null) offen = x; return; }
        if (ok) fest.push([x, wert]);
        lage.appendChild(el('line', { x1: X(x), y1: Y(0), x2: X(x), y2: Y(wert), stroke: ok ? CYAN : GRAU, 'stroke-dasharray': '3 4' }));
        lage.appendChild(el('circle', { cx: X(x), cy: Y(wert), r: 6, fill: ok ? CYAN : '#fff', stroke: ok ? CYAN : GRAU, 'stroke-width': 2 }));
        lage.appendChild(el('text', { x: X(x) + 10, y: Y(wert) + 16, 'font-weight': 700, fill: ok ? DUNKEL : GRAU }, text(wert)));
      });
      if (vor.length) {                                        // Verlauf mit festen Punkten
        var pkt = vor.concat(fest).sort(function (a, b) { return a[0] - b[0]; });
        if (pkt.length >= 2) {
          var st = (pkt[1][1] - pkt[0][1]) / (pkt[1][0] - pkt[0][0]);
          lage.insertBefore(el('line', { x1: X(pkt[0][0]), y1: Y(pkt[0][1]), x2: X(xmax), y2: Y(pkt[0][1] + st * (xmax - pkt[0][0])),
            stroke: GRAU, 'stroke-width': 2, 'stroke-dasharray': '7 5' }), lage.firstChild);
          if (box.dataset.gerade) notiz(box.dataset.gerade.split('|'), B - R - 6, Y(pkt[0][1] + st * (xmax - pkt[0][0])) + 40, 'end');
        }
        if (pkt.length >= 3) {
          lage.insertBefore(el('polyline', { points: pkt.map(function (q) { return X(q[0]) + ',' + Y(q[1]); }).join(' '), fill: 'none',
            stroke: CYAN, 'stroke-width': 2.5 }), lage.firstChild);
          if (box.dataset.erkenntnis) notiz(box.dataset.erkenntnis.split('|'), L + 14, O + 18, 'start');
        } else if (offen !== null && box.dataset.frage) {
          lage.appendChild(el('line', { x1: X(offen), y1: Y(0), x2: X(offen), y2: O, stroke: GRAU, 'stroke-dasharray': '3 4' }));
          notiz(box.dataset.frage.split('|'), X(offen) - 8, O + 18, 'end');
        }
      } else if (fest.length >= 2) {                           // Gerade durch den Ursprung
        var sxy = 0, sxx = 0;
        fest.forEach(function (p) { sxy += p[0] * p[1]; sxx += p[0] * p[0]; });
        var m = sxy / sxx, xe = Math.min(xmax, ymax / m);
        lage.insertBefore(el('line', { x1: X(0), y1: Y(0), x2: X(xe), y2: Y(m * xe), stroke: CYAN, 'stroke-width': 2.5 }), lage.firstChild);
        if (box.dataset.erkenntnis) notiz(box.dataset.erkenntnis.split('|'), L + 14, O + 18, 'start');
      } else if (offen !== null && fest.length === 1 && box.dataset.frage) {
        lage.appendChild(el('line', { x1: X(offen), y1: Y(0), x2: X(offen), y2: O, stroke: GRAU, 'stroke-dasharray': '3 4' }));
        notiz(box.dataset.frage.split('|'), X(offen) - 8, O + 18, 'end');
      }
    }

    fragen.forEach(function (q) { q.addEventListener('input', zeichnen); });
    document.addEventListener('answer-checker:changed', function () { setTimeout(zeichnen, 50); });
    zeichnen();
  }

  function alle() { [].forEach.call(document.querySelectorAll('.wertediagramm'), aufbauen); }
  function start() { alle(); setTimeout(alle, 400); setTimeout(alle, 1500); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(start);
})();
