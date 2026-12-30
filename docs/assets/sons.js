// Les 112 sons de la page d'accueil : une banque à la fois, l'onde en direct et le piano.
// Sans JavaScript, chaque son reste un lien vers son MP3.
(function () {
  var juke = document.getElementById("juke");
  if (!juke || !window.WAVE_NOTES || !window.Audio) return;
  var info = document.getElementById("juke-info"), accueil = info.textContent;
  var audio = new Audio();
  var actuel = -1, tout = false, image = 0;
  var calme = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  // --- le piano : six octaves, de C1 à C7
  var SVG = "http://www.w3.org/2000/svg", touches = {}, piano = document.createElementNS(SVG, "svg");
  piano.setAttribute("viewBox", "0 0 859 100");
  function touche(n, x, l, h, classe) {
    var r = document.createElementNS(SVG, "rect");
    r.setAttribute("x", x); r.setAttribute("y", 0);
    r.setAttribute("width", l); r.setAttribute("height", h);
    r.setAttribute("class", classe);
    touches[n] = r;
    return r;
  }
  var blanches = 0, noires = [];
  for (var n = 24; n <= 96; n++) {
    if ([1, 3, 6, 8, 10].indexOf(n % 12) < 0) {
      piano.appendChild(touche(n, 20 * blanches, 19, 100, "blanche"));
      blanches++;
    } else {
      noires.push(touche(n, 20 * blanches - 7, 13, 60, "noire"));
    }
  }
  noires.forEach(function (r) { piano.appendChild(r); });
  document.getElementById("juke-piano").appendChild(piano);

  // --- les banques : un bouton chacune
  var banques = Array.prototype.slice.call(juke.querySelectorAll(".banque")), visible = -1;
  var barre = document.createElement("div");
  barre.className = "juke-banques";
  barre.setAttribute("role", "group");
  barre.setAttribute("aria-label", juke.dataset.banques);
  var choix = banques.map(function (d, i) {
    var b = document.createElement("button"), f = document.createElement("b");
    b.type = "button";
    f.textContent = "f" + (i + 1);
    b.appendChild(f);
    b.appendChild(document.createTextNode(" " + d.dataset.nom));
    b.addEventListener("click", function () { montrer(i); });
    barre.appendChild(b);
    return b;
  });
  function montrer(i) {
    if (i === visible) return;
    visible = i;
    banques.forEach(function (d, j) { d.hidden = j !== i; });
    choix.forEach(function (b, j) { b.setAttribute("aria-pressed", j === i ? "true" : "false"); });
  }
  juke.firstElementChild.insertBefore(barre, juke.firstElementChild.firstChild);

  // --- chaque lien devient un bouton
  var sons = Array.prototype.map.call(juke.querySelectorAll("a.son"), function (a, i) {
    var b = document.createElement("button");
    b.type = "button";
    b.className = "son";
    b.innerHTML = a.innerHTML;
    b.setAttribute("aria-pressed", "false");
    b.addEventListener("click", function () {
      tout = false;
      jouer(i === actuel ? -1 : i);
    });
    a.parentNode.replaceChild(b, a);
    return { bouton: b, url: a.href, nom: a.lastChild.textContent.trim(), quoi: a.dataset.quoi, air: a.dataset.air };
  });
  var suite = document.createElement("button");
  suite.type = "button";
  suite.className = "btn ghost juke-tout";
  suite.addEventListener("click", function () {
    var lance = actuel < 0;
    tout = lance;
    jouer(lance ? 16 * visible : -1);
  });
  juke.firstElementChild.appendChild(suite);

  // --- l'onde : lue dans le MP3 décodé à part.  Le son, lui, passe toujours par <audio>.
  var toile = document.getElementById("juke-onde"), trait = toile.getContext("2d");
  var FE = 44100, points = null, Hors = window.OfflineAudioContext || window.webkitOfflineAudioContext;
  function decoder(i) {
    points = null;
    if (!Hors || !window.fetch) return;
    fetch(sons[i].url).then(function (r) { return r.arrayBuffer(); }).then(function (o) {
      return new Promise(function (oui, non) { new Hors(1, 1, FE).decodeAudioData(o, oui, non); });
    }).then(function (b) { if (i === actuel) points = b.getChannelData(0); }).catch(function () {});
  }
  function dessiner(t, note) {
    var l = toile.width, h = toile.height, i, x;
    trait.fillStyle = "#00007f";
    trait.fillRect(0, 0, l, h);
    trait.fillStyle = "#ffff00";
    if (!points || t < 0) {
      trait.fillRect(0, h / 2, l, 2);
      return;
    }
    // deux périodes de la note, calées sur son fondamental : l'image tient en place
    var periode = FE / (440 * Math.pow(2, (note - 69) / 12)), n = Math.round(periode), a = Math.floor(t * FE), c = 0, s = 0;
    for (i = 0; i < n; i++) {
      x = points[a + i] || 0;
      c += x * Math.cos(2 * Math.PI * i / periode);
      s += x * Math.sin(2 * Math.PI * i / periode);
    }
    a += periode * (1 - Math.atan2(c, s) / (2 * Math.PI));
    for (i = 0; i < l; i += 4) {
      x = points[Math.floor(a + 2 * periode * i / l)] || 0;
      trait.fillRect(i, 2 * Math.round((h / 2 - 1 - Math.max(-1, Math.min(1, x * 1.15)) * (h / 2 - 3)) / 2), 4, 2);
    }
  }

  // --- jouer
  var derniere = 60;
  function allumer(t) {
    var tenues = {}, change = false;
    if (t >= 0) WAVE_NOTES[actuel].forEach(function (x) { if (x[0] <= t && t < x[1]) tenues[x[2]] = true; });
    var graves = Object.keys(tenues).map(Number);
    if (graves.length) {
      change = derniere !== Math.min.apply(null, graves);
      derniere = Math.min.apply(null, graves);
    }
    for (var n in touches) touches[n].classList.toggle("on", !!tenues[n]);
    return change;
  }
  function suivre() {
    var change = allumer(audio.currentTime * 1000);
    if (!calme || change) dessiner(audio.currentTime, derniere);
    image = requestAnimationFrame(suivre);
  }
  function afficher(s) {
    info.textContent = "";
    [["strong", s.nom], ["span", "♪ " + s.air]].forEach(function (x) {
      var e = document.createElement(x[0]);
      e.textContent = x[1];
      info.appendChild(e);
    });
    info.appendChild(document.createTextNode(s.quoi));
  }
  function jouer(i) {
    cancelAnimationFrame(image);
    audio.pause();
    if (actuel >= 0) sons[actuel].bouton.setAttribute("aria-pressed", "false");
    actuel = i;
    suite.textContent = i < 0 ? juke.dataset.tout : juke.dataset.stop;
    if (i < 0) { tout = false; allumer(-1); dessiner(-1); return; }
    montrer(i >> 4);
    sons[i].bouton.setAttribute("aria-pressed", "true");
    afficher(sons[i]);
    decoder(i);
    audio.src = sons[i].url;
    var p = audio.play();
    if (p) p.catch(function () { if (actuel === i) jouer(-1); });
    suivre();
  }
  audio.addEventListener("ended", function () {
    jouer(tout && actuel + 1 < sons.length ? actuel + 1 : -1);
  });

  // --- les flèches passent d'un son à l'autre
  juke.addEventListener("keydown", function (e) {
    var i = sons.findIndex(function (s) { return s.bouton === document.activeElement; });
    if (i < 0) return;
    var j = i + ({ ArrowUp: -1, ArrowDown: 1, ArrowLeft: -8, ArrowRight: 8 }[e.key] || 0);
    if (j === i) return;
    e.preventDefault();
    if (j >= 0 && j >> 4 === i >> 4) sons[j].bouton.focus();
  });
  montrer(0);
  jouer(-1);
  info.textContent = accueil;
})();
