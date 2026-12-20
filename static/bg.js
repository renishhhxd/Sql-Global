(function () {
  var cv = document.getElementById("bg");
  if (!cv) return;
  var ctx = cv.getContext("2d"), W, H, dots = [], mouse = { x: -999, y: -999 };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var color = getComputedStyle(document.documentElement).getPropertyValue("--acc").trim() || "#2f5fd0";

  function resize() {
    W = cv.width = window.innerWidth;
    H = cv.height = window.innerHeight;
    var n = Math.min(60, Math.floor(W * H / 22000));
    dots = [];
    for (var i = 0; i < n; i++) {
      dots.push({ x: Math.random() * W, y: Math.random() * H,
                  vx: (Math.random() - .5) * .5, vy: (Math.random() - .5) * .5 });
    }
  }
  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = color; ctx.strokeStyle = color;
    for (var i = 0; i < dots.length; i++) {
      var a = dots[i];
      if (!reduce) {
        a.x += a.vx; a.y += a.vy;
        if (a.x < 0 || a.x > W) a.vx *= -1;
        if (a.y < 0 || a.y > H) a.vy *= -1;
      }
      ctx.globalAlpha = .4;
      ctx.beginPath(); ctx.arc(a.x, a.y, 2.2, 0, 6.283); ctx.fill();
      for (var j = i + 1; j < dots.length; j++) {
        var b = dots[j], dx = a.x - b.x, dy = a.y - b.y, d = Math.sqrt(dx * dx + dy * dy);
        if (d < 130) {
          ctx.globalAlpha = (1 - d / 130) * .2;
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
        }
      }
      var mx = a.x - mouse.x, my = a.y - mouse.y, md = Math.sqrt(mx * mx + my * my);
      if (md < 150) {
        ctx.globalAlpha = (1 - md / 150) * .55;
        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
      }
    }
    if (!reduce) requestAnimationFrame(draw);
  }
  window.addEventListener("resize", resize);
  window.addEventListener("mousemove", function (e) { mouse.x = e.clientX; mouse.y = e.clientY; });
  resize(); draw();
})();