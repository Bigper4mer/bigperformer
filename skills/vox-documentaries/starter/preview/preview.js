/* A deterministic local style study. No original-editor integration is assumed. */
(() => {
  'use strict';
  const canvas = document.getElementById('study');
  const ctx = canvas.getContext('2d');
  const settings = { ...window.VOX_STYLE };
  const names = ['paper_ground', 'black_paper_ground', 'yellow_paper_ground', 'grid_paper_ground', 'newspaper_page_blur'];
  const images = {};
  const clamp = x => Math.max(0, Math.min(1, x));
  const ease = x => 1 - Math.pow(1 - clamp(x), 3);
  let position = 0;
  let playing = false;
  let lastTime = 0;
  let request = 0;

  function text(value, x, y, size, color = settings.inkColor, heading = false) {
    ctx.fillStyle = color;
    ctx.font = `${heading ? '900' : '500'} ${size}px ${heading ? settings.titleFont : settings.supportFont}`;
    ctx.fillText(value, x, y);
  }

  function paper(name) {
    ctx.fillStyle = settings.paperColor;
    ctx.fillRect(0, 0, 1920, 1080);
    ctx.drawImage(images[name], 0, 0, 1920, 1080);
    // Multiply tints the supplied paper without generating or replacing its texture.
    if (name === 'paper_ground' || name === 'grid_paper_ground') {
      ctx.globalCompositeOperation = 'multiply';
      ctx.fillStyle = settings.paperColor;
      ctx.fillRect(0, 0, 1920, 1080);
      ctx.globalCompositeOperation = 'source-over';
    }
  }

  function panel(x, y, w, h, angle, draw) {
    ctx.save();
    ctx.translate(x + w / 2, y + h / 2);
    ctx.rotate(angle * Math.PI / 180);
    ctx.translate(-w / 2, -h / 2);
    ctx.shadowColor = '#00000035'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 13;
    ctx.fillStyle = '#fffcf3'; ctx.fillRect(0, 0, w, h);
    ctx.shadowColor = 'transparent';
    draw();
    ctx.restore();
  }

  function label(number, title, dark = false) {
    const color = dark ? settings.paperColor : settings.inkColor;
    text(`${number}  /  ${title}`, 120, 130, 26, color);
    ctx.strokeStyle = color; ctx.globalAlpha = 0.3;
    ctx.beginPath(); ctx.moveTo(120, 160); ctx.lineTo(1800, 160); ctx.stroke(); ctx.globalAlpha = 1;
  }

  function draw(t) {
    position = Math.max(0, Math.min(19.999, t));
    const scene = Math.floor(position / 5);
    const u = position % 5;
    const entered = ease(u / 0.42);
    const motionU = settings.steppedMotion ? Math.floor(u * 15) / 15 : u;
    ctx.resetTransform(); ctx.clearRect(0, 0, 1920, 1080);
    paper(['paper_ground', 'grid_paper_ground', 'newspaper_page_blur', 'black_paper_ground'][scene]);
    ctx.save();
    const push = 1 + Math.min(0.07, settings.cameraPushPercent / 100) * clamp((u - 0.8) / 4.2);
    ctx.translate(960, 540); ctx.scale(push, push); ctx.translate(-960, -540);
    const exit = ease((u - 4.72) / 0.28);
    ctx.globalAlpha = 1 - exit;
    if (scene === 0) {
      label('01', 'THE QUESTION');
      ctx.save(); ctx.translate(0, (1 - entered) * 55);
      const title = settings.title.toUpperCase();
      const words = title.split(/\s+/);
      const lines = []; let line = '';
      ctx.font = `900 146px ${settings.titleFont}`;
      words.forEach(word => {
        if (ctx.measureText(`${line} ${word}`).width > 1000 && line) { lines.push(line); line = word; }
        else line = line ? `${line} ${word}` : word;
      });
      if (line) lines.push(line);
      ctx.fillStyle = settings.accentColor;
      ctx.fillRect(112, 290, 1000 * ease((u - 0.28) / 0.5), 150);
      lines.slice(0, 3).forEach((value, i) => text(value, 125, 415 + i * 165, 146, settings.inkColor, true));
      text('A narrated story, built from evidence.', 125, 890, 37);
      ctx.restore();
      const tilt = settings.cutoutTiltDegrees;
      panel(1280, 285 + (1 - entered) * 60, 440, 510, tilt, () => {
        ctx.drawImage(images.newspaper_page_blur, 15, 15, 410, 480);
        ctx.fillStyle = settings.accentColor; ctx.fillRect(45, 275, 350, 95);
        text('LOOK CLOSER', 65, 339, 50, settings.inkColor, true);
      });
    } else if (scene === 1) {
      label('02', 'MAKE THE COMPARISON VISIBLE');
      text('ONE CHART.', 120, 340, 130, settings.inkColor, true);
      text('ONE POINT.', 120, 480, 130, settings.inkColor, true);
      text('Synthetic values for the style study', 125, 900, 30);
      const baseline = 820;
      [70, 45].forEach((value, i) => {
        const progress = ease((motionU - 0.35 - i * 0.22) / 0.8);
        const x = 1100 + i * 330;
        ctx.fillStyle = i === 0 ? settings.accentColor : '#8a877f';
        ctx.fillRect(x, baseline - value * 6 * progress, 230, value * 6 * progress);
        text(String(Math.round(value * progress)), x, baseline - value * 6 * progress - 30, 96, settings.inkColor, true);
        text(`OPTION ${i === 0 ? 'A' : 'B'}`, x, baseline + 60, 30);
      });
    } else if (scene === 2) {
      ctx.fillStyle = '#14141475'; ctx.fillRect(0, 0, 1920, 1080);
      panel(330, 210 + (1 - entered) * 80, 1260, 680, -1.3, () => {
        text('ILLUSTRATIVE LAYOUT / NOT A SOURCE', 75, 85, 26);
        ctx.strokeStyle = '#14141440'; ctx.beginPath(); ctx.moveTo(75, 115); ctx.lineTo(1185, 115); ctx.stroke();
        ctx.fillStyle = settings.accentColor;
        ctx.fillRect(68, 190, 1000 * ease((u - 0.9) / 0.5), 114);
        text('THE DETAIL', 80, 282, 108, settings.inkColor, true);
        text('THAT MATTERS.', 80, 406, 108, settings.inkColor, true);
        text('Source context belongs beside the evidence.', 80, 555, 34);
        ctx.strokeStyle = settings.inkColor; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.ellipse(1060, 373, 95, 110, -0.1, -0.3, -0.3 + 6.1 * ease((u - 1.65) / 0.6)); ctx.stroke();
        text('03', 1003, 403, 85, settings.inkColor, true);
      });
    } else {
      label('04', 'EXPLAIN HOW THE PIECES CONNECT', true);
      text('FOLLOW THE STORY.', 120, 345, 135, settings.paperColor, true);
      const points = [[330, 680], [950, 580], [1570, 720]];
      ctx.strokeStyle = settings.paperColor; ctx.lineWidth = 6;
      const progress = ease((motionU - 0.5) / 1.5);
      for (let i = 0; i < 2; i++) {
        const p = clamp(progress * 2 - i);
        ctx.beginPath(); ctx.moveTo(...points[i]);
        ctx.lineTo(points[i][0] + (points[i + 1][0] - points[i][0]) * p, points[i][1] + (points[i + 1][1] - points[i][1]) * p); ctx.stroke();
      }
      ['QUESTION', 'EVIDENCE', 'EXPLANATION'].forEach((word, i) => {
        const arrival = ease((motionU - i * 0.28) / 0.4);
        const [x, y] = points[i];
        ctx.save(); ctx.globalAlpha *= arrival;
        ctx.fillStyle = settings.accentColor; ctx.beginPath(); ctx.arc(x, y, 24, 0, Math.PI * 2); ctx.fill();
        text(word, x - 175, y + 120, 48, settings.paperColor, true); ctx.restore();
      });
      text('Schematic process diagram / not a geographic map', 125, 950, 28, settings.paperColor);
    }
    ctx.restore();
    text('LOCAL STYLE STUDY  /  DEMONSTRATION ONLY', 120, 1030, 20, scene === 3 ? settings.paperColor : settings.inkColor);
    document.getElementById('time').value = String(position);
    document.getElementById('clock').textContent = `${position.toFixed(1)} / 20s`;
  }

  function pause() {
    playing = false; cancelAnimationFrame(request);
    document.getElementById('play').textContent = 'Play study';
  }
  function tick(now) {
    if (!playing) return;
    if (lastTime) position += (now - lastTime) / 1000;
    lastTime = now;
    if (position >= 20) { draw(19.999); pause(); return; }
    draw(position); request = requestAnimationFrame(tick);
  }
  const api = {
    seek(t) { pause(); draw(Number(t)); return api; },
    pause,
    duration: () => 20,
    setStyle(patch) { Object.assign(settings, patch); draw(position); }
  };
  window.voxStudy = api;
  // Preserve workspace timeline registration. Production renderer conformance is a separate check.
  window.__timelines = { voxStudy: api };
  window.voxReady = Promise.all(names.map(name => new Promise((resolve, reject) => {
    const image = new Image();
    image.onload = () => { images[name] = image; resolve(); };
    image.onerror = () => reject(new Error(`Missing texture: ${name}`));
    image.src = settings.assetBase + name + '.svg';
  }))).then(() => {
    const params = new URLSearchParams(location.search);
    if (params.has('render')) document.body.classList.add('render-only');
    draw(Number(params.get('t') || 0));
    document.getElementById('accent').value = settings.accentColor;
    document.getElementById('stepped').checked = settings.steppedMotion;
    return true;
  });
  document.getElementById('play').onclick = () => {
    if (playing) { pause(); return; }
    if (position > 19.9) position = 0;
    playing = true; lastTime = 0;
    document.getElementById('play').textContent = 'Pause study'; request = requestAnimationFrame(tick);
  };
  document.getElementById('time').oninput = e => api.seek(e.target.value);
  document.getElementById('accent').oninput = e => api.setStyle({ accentColor: e.target.value });
  document.getElementById('stepped').onchange = e => api.setStyle({ steppedMotion: e.target.checked });
})();
