// Abertura: vídeo dos cinco momentos da padaria e o logo. As cenas são geradas no Blender
// (prototipo/blender). A saída (6,5 s) está em css/estilo.css.
(function () {
  'use strict';
  var raiz = document.documentElement, caixa = document.querySelector('.abertura');
  if (!caixa || !raiz.classList.contains('com-abertura')) return;
  var video = caixa.querySelector('video'), nome = caixa.querySelector('.abertura__nome');
  var NOMES = ['Coffee break', 'Aniversário', 'Casamento', 'Pausa para o café', 'O pão de todo dia'];
  var acabou = function () { return caixa.classList.contains('fim') || raiz.classList.contains('sem-abertura'); };
  var fim = function () { caixa.classList.add('fim'); video.pause(); };
  // tocar em qualquer ponto pula; ouvir no próprio elemento é o que funciona no Safari
  caixa.addEventListener('click', function () { raiz.classList.add('sem-abertura'); });
  var quadro = function () {
    if (acabou()) return video.pause();
    var t = video.currentTime;
    nome.textContent = NOMES[Math.min(NOMES.length - 1, Math.floor(t))];
    nome.style.opacity = t ? Math.min(1, (t % 1) / 0.16) : 0;
    requestAnimationFrame(quadro);
  };
  // cada aparelho baixa só a sua versão
  video.src = 'assets/video/abertura-' + (matchMedia('(orientation: portrait)').matches ? 'v' : 'h') + '.mp4';
  video.addEventListener('ended', fim);
  // conexão lenta ou autoplay bloqueado: vai direto ao logo
  setTimeout(function () { if (!video.currentTime) fim(); }, 1500);
  setTimeout(fim, 5600);
  var tocando = video.play();
  if (tocando) tocando.catch(fim);
  quadro();
})();
