// Site search: runs in the browser against a small JSON index. Nothing typed is sent anywhere.
(function () {
  var box = document.getElementById("results");
  if (!box) return;
  var params = new URLSearchParams(location.search);
  var q = (params.get("q") || "").trim();
  var input = document.getElementById("q");
  if (input) input.value = q;
  if (!q) { box.innerHTML = "<p>Type a word or question above.</p>"; return; }
  fetch("/assets/search-index.json").then(function (r) { return r.json(); }).then(function (items) {
    var terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    var scored = items.map(function (it) {
      var t = it.t.toLowerCase(), d = it.d.toLowerCase(), s = 0;
      terms.forEach(function (w) { if (t.indexOf(w) >= 0) s += 3; if (d.indexOf(w) >= 0) s += 1; });
      return { it: it, s: s };
    }).filter(function (x) { return x.s > 0; }).sort(function (a, b) { return b.s - a.s; });
    var esc = function (s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    if (!scored.length) { box.innerHTML = "<p>No articles matched <strong>" + esc(q) + "</strong>. Try a shorter or different word.</p>"; return; }
    box.innerHTML = "<p>" + scored.length + " result" + (scored.length > 1 ? "s" : "") + " for <strong>" + esc(q) + "</strong></p>" +
      scored.slice(0, 30).map(function (x) {
        return '<article class="card"><span class="card-cat">' + esc(x.it.c) + '</span><h3><a href="' + x.it.u + '">' + esc(x.it.t) + "</a></h3><p>" + esc(x.it.d) + "</p></article>";
      }).join("");
  });
})();
