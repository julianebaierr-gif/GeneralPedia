// Small calculators used on a few articles. Each one renders into <div class="tool" data-tool="...">.
(function () {
  function num(v) { var n = parseFloat(String(v).replace(/,/g, "")); return isFinite(n) ? n : NaN; }
  function fmt(n, d) { return isFinite(n) ? n.toLocaleString("en-US", { maximumFractionDigits: d === undefined ? 4 : d }) : "–"; }
  function field(id, label, value, extra) {
    return '<div><label for="' + id + '">' + label + '</label><input id="' + id + '" inputmode="decimal" value="' + (value || "") + '"' + (extra || "") + "></div>";
  }
  var tools = {
    "mm-inches": function (el) {
      el.innerHTML = "<h2>Millimeters to inches</h2><div class='row'>" + field("mm", "Millimeters", "12") + field("in", "Inches") +
        "</div><div class='hint'>1 inch = 25.4 mm exactly. Type in either box.</div>";
      var mm = el.querySelector("#mm"), inch = el.querySelector("#in");
      function a() { inch.value = fmt(num(mm.value) / 25.4); }
      function b() { mm.value = fmt(num(inch.value) * 25.4); }
      mm.oninput = a; inch.oninput = b; a();
    },
    "oz-gallon": function (el) {
      el.innerHTML = "<h2>Fluid ounces and gallons (US)</h2><div class='row'>" + field("oz", "US fluid ounces", "128") + field("gal", "US gallons") +
        "</div><div class='hint'>1 US gallon = 128 US fluid ounces. UK (imperial) gallons are larger: 1 imperial gallon = 160 imperial fl oz.</div>";
      var oz = el.querySelector("#oz"), gal = el.querySelector("#gal");
      function a() { gal.value = fmt(num(oz.value) / 128); }
      function b() { oz.value = fmt(num(gal.value) * 128); }
      oz.oninput = a; gal.oninput = b; a();
    },
    "right-triangle": function (el) {
      el.innerHTML = "<h2>Right triangle calculator</h2><p class='hint'>Enter any two sides. Leave the one you want to find empty.</p><div class='row'>" +
        field("ta", "Side a", "3") + field("tb", "Side b", "4") + field("tc", "Hypotenuse c") + "</div><div class='out' id='tout'></div>";
      var A = el.querySelector("#ta"), B = el.querySelector("#tb"), C = el.querySelector("#tc"), out = el.querySelector("#tout");
      function calc() {
        var a = num(A.value), b = num(B.value), c = num(C.value), r = "";
        if (a > 0 && b > 0 && !(c > 0)) { c = Math.sqrt(a * a + b * b); r = "c = " + fmt(c); }
        else if (a > 0 && c > 0 && !(b > 0)) { if (c <= a) { out.textContent = "The hypotenuse must be the longest side."; return; } b = Math.sqrt(c * c - a * a); r = "b = " + fmt(b); }
        else if (b > 0 && c > 0 && !(a > 0)) { if (c <= b) { out.textContent = "The hypotenuse must be the longest side."; return; } a = Math.sqrt(c * c - b * b); r = "a = " + fmt(a); }
        else { out.textContent = "Fill in exactly two sides."; return; }
        var angA = Math.atan2(a, b) * 180 / Math.PI;
        out.innerHTML = r + "<br><span class='hint'>Angle A = " + fmt(angA, 2) + "°, angle B = " + fmt(90 - angA, 2) + "°, area = " + fmt(a * b / 2) + ", perimeter = " + fmt(a + b + c) + "</span>";
      }
      [A, B, C].forEach(function (x) { x.oninput = calc; }); calc();
    },
    "roth-ira": function (el) {
      el.innerHTML = "<h2>Roth IRA growth estimate</h2><div class='row'>" + field("ra", "Yearly contribution ($)", "7000") + field("ry", "Years", "30") +
        field("rr", "Assumed yearly return (%)", "6") + field("rs", "Current balance ($)", "0") + "</div><div class='out' id='rout'></div>" +
        "<div class='hint'>Assumes the same contribution at the start of each year and a steady return. Real returns vary year to year and are not guaranteed. This does not check whether you are eligible to contribute.</div>";
      var ids = ["ra", "ry", "rr", "rs"].map(function (i) { return el.querySelector("#" + i); }), out = el.querySelector("#rout");
      function calc() {
        var c = num(ids[0].value), y = Math.round(num(ids[1].value)), r = num(ids[2].value) / 100, s = num(ids[3].value) || 0;
        if (!(c >= 0) || !(y > 0) || !(r > -1)) { out.textContent = "Enter a contribution, years and return."; return; }
        var bal = s;
        for (var i = 0; i < y; i++) { bal = (bal + c) * (1 + r); }
        var paid = s + c * y;
        out.innerHTML = "Estimated balance: $" + fmt(bal, 0) + "<br><span class='hint'>You put in $" + fmt(paid, 0) + "; estimated growth $" + fmt(bal - paid, 0) + ".</span>";
      }
      ids.forEach(function (x) { x.oninput = calc; }); calc();
    },
    "dog-years": function (el) {
      el.innerHTML = "<h2>Dog age in human years</h2><div class='row'>" + field("da", "Dog's age (years)", "5") +
        "<div><label for='ds'>Size</label><select id='ds'><option value='s'>Small (under 9 kg / 20 lb)</option><option value='m' selected>Medium (9 to 23 kg / 20 to 50 lb)</option><option value='l'>Large (over 23 kg / 50 lb)</option></select></div></div><div class='out' id='dout'></div>" +
        "<div class='hint'>Uses the common vet rule of thumb: about 15 human years for the first year, 9 for the second, then 4 to 7 per year depending on size. It is an estimate, not a medical age.</div>";
      var a = el.querySelector("#da"), s = el.querySelector("#ds"), out = el.querySelector("#dout");
      function calc() {
        var y = num(a.value), per = { s: 4, m: 5, l: 6 }[s.value], h;
        if (!(y >= 0)) { out.textContent = "Enter an age."; return; }
        if (y <= 1) h = 15 * y; else if (y <= 2) h = 15 + 9 * (y - 1); else h = 24 + per * (y - 2);
        out.textContent = "About " + fmt(h, 0) + " in human years";
      }
      a.oninput = calc; s.onchange = calc; calc();
    }
  };
  document.querySelectorAll(".tool[data-tool]").forEach(function (el) {
    var t = tools[el.getAttribute("data-tool")];
    if (t) t(el);
  });
})();
