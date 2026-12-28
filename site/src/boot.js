// the first picture, before anything heavy has started: same face, same letters, same places as in the canvas
import { heroPlace, drawWord } from './hero.js';
(async () => {
  const c = document.getElementById('pre'), D = Math.min(devicePixelRatio || 1, 2), W = document.documentElement.clientWidth, H = innerHeight; c.width = W * D; c.height = H * D; c.style.width = W + 'px'; c.style.height = H + 'px'; const x = c.getContext('2d'), p = heroPlace(W, H, document.getElementById('hd').offsetHeight + 40);
  const s = document.getElementById('x-eyes'), im = new Image(); im.src = s ? 'data:image/webp;base64,' + s.textContent : '../media/eyes.webp'; await Promise.all([im.decode(), document.fonts.load('700 40px "Heros Cn"')]); if (window.ready) return; x.fillStyle = '#f4f6f7'; x.fillRect(0, 0, c.width, c.height); drawWord(x, W, H, D, p, '#0a0b0c'); x.setTransform(D, 0, 0, D, 0, 0); x.imageSmoothingQuality = 'high'; x.drawImage(im, ...p.film);
})().catch(() => { });
