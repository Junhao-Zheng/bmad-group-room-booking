(() => {
  function draw() {
    const canvas = document.getElementById("page-watermark");
    if (!canvas) return;
    const text = (document.body.dataset.watermark || "").trim();
    const width = window.innerWidth || document.documentElement.clientWidth || 0;
    const height = window.innerHeight || document.documentElement.clientHeight || 0;
    if (!text || !width || !height) {
      canvas.width = 0;
      canvas.height = 0;
      return;
    }

    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);

    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, width, height);

    const stepX = 280;
    const stepY = 148;
    ctx.fillStyle = "rgba(90, 28, 34, 0.08)";
    ctx.font = '600 14px -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif';
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";

    for (let row = -1; row * stepY < height + stepY; row++) {
      const offsetX = row % 2 === 0 ? 0 : stepX / 2;
      for (let col = -1; col * stepX < width + stepX; col++) {
        const x = col * stepX + offsetX;
        const y = row * stepY + 56;
        ctx.save();
        ctx.translate(x, y);
        ctx.rotate((-24 * Math.PI) / 180);
        ctx.fillText(text, 0, 0);
        ctx.restore();
      }
    }
  }

  let timer = null;
  window.addEventListener("resize", () => {
    if (timer) clearTimeout(timer);
    timer = setTimeout(draw, 80);
  });

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", draw, { once: true });
  } else {
    draw();
  }
})();
