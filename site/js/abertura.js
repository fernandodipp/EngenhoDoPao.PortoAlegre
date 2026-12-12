// Abertura: mostra uma vez por visita e pula com toque, clique, tecla ou rolagem.
// Carrega no <head> para decidir antes de a primeira tela aparecer.
(function () {
  'use strict';
  var raiz = document.documentElement;
  var pular = function () { raiz.classList.add('sem-abertura'); };
  try {
    // link direto para uma seção (#pedido) ou segunda visita: vai direto ao conteúdo
    // "?abertura" no endereço força a animação, para revisar quantas vezes quiser
    var forcar = /[?&]abertura\b/.test(location.search);
    if (!forcar && (location.hash || sessionStorage.getItem('abertura'))) return pular();
    sessionStorage.setItem('abertura', '1');
  } catch (e) { /* sem armazenamento: a abertura toca a cada carga */ }
  var inicio = Date.now();
  var pularSeAtiva = function () { if (Date.now() - inicio < 3300) pular(); };
  ['click', 'keydown', 'wheel', 'touchmove'].forEach(function (tipo) {
    window.addEventListener(tipo, pularSeAtiva, { once: true, passive: true });
  });
})();
