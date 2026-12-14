// Abertura: toca a cada carregamento e pula com toque, clique, tecla ou rolagem.
// Carrega no <head> para decidir antes de a primeira tela aparecer.
(function () {
  'use strict';
  var raiz = document.documentElement;
  var pular = function () { raiz.classList.add('sem-abertura'); };
  // sem JavaScript, menos movimento ou navegador antigo: não há abertura
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !window.CanvasRenderingContext2D || !CanvasRenderingContext2D.prototype.roundRect) return pular();
  raiz.classList.add('com-abertura');
  var inicio = Date.now();
  var pularSeAtiva = function () { if (Date.now() - inicio < 5000) pular(); };
  ['click', 'keydown', 'wheel', 'touchmove'].forEach(function (tipo) {
    window.addEventListener(tipo, pularSeAtiva, { once: true, passive: true });
  });
})();
