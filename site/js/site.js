/* Engenho do Pão: comportamento da página (sem dependências).
   - topo opaco ao rolar, menu do celular, barra fixa de encomenda
   - status "Aberto agora" e dia de hoje nos horários (fuso de Porto Alegre)
   - formulário que monta a mensagem e abre o WhatsApp (sem script, abre com mensagem padrão) */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };

  /* --- topo e barra do celular --- */
  var topo = $('[data-topo]');
  var barra = $('[data-barra]');
  var heroi = $('.heroi');
  var semBarra = Array.prototype.slice.call(document.querySelectorAll('[data-sem-barra]'));
  function aoRolar() {
    var y = window.scrollY;
    if (topo) topo.classList.toggle('is-solido', y > 40);
    if (barra && heroi) {
      var passouHeroi = y > heroi.offsetHeight * 0.7;
      // esconde a barra quando já há um botão de encomenda na tela (formulário ou chamada do rodapé)
      var cobre = semBarra.some(function (el) { var r = el.getBoundingClientRect(); return r.top < window.innerHeight && r.bottom > 0; });
      barra.classList.toggle('is-visivel', passouHeroi && !cobre);
    }
  }
  window.addEventListener('scroll', aoRolar, { passive: true });
  aoRolar();
  // foco por teclado perto da base da tela: se cair sob a barra fixa, sobe a página o suficiente (WCAG 2.4.11)
  if (barra) {
    document.addEventListener('focusin', function (e) {
      if (!barra.classList.contains('is-visivel') || barra.contains(e.target)) return;
      var caixaBarra = barra.getBoundingClientRect();
      if (!caixaBarra.height) return; // acima de 760 px a barra não é desenhada (R-01)
      var topoBarra = caixaBarra.top;
      var fundo = e.target.getBoundingClientRect().bottom;
      if (fundo > topoBarra - 8) window.scrollBy(0, fundo - topoBarra + 16);
    });
  }

  /* --- menu do celular --- */
  var botao = $('[data-menu]');
  if (botao && topo) {
    // com o menu aberto, o resto da página fica inerte: o Tab só percorre o topo e o painel
    var foraDoMenu = Array.prototype.slice.call(document.querySelectorAll('body > :not(header):not(script)'));
    var marcarInerte = function (sim) { foraDoMenu.forEach(function (el) { if (sim) el.setAttribute('inert', ''); else el.removeAttribute('inert'); }); };
    var estaAberto = function () { return topo.classList.contains('is-aberto'); };
    var fechar = function (devolverFoco) {
      if (!estaAberto()) return;
      topo.classList.remove('is-aberto'); document.documentElement.classList.remove('menu-aberto');
      botao.setAttribute('aria-expanded', 'false'); botao.setAttribute('aria-label', 'Abrir menu');
      marcarInerte(false);
      if (devolverFoco) botao.focus();
    };
    botao.addEventListener('click', function () {
      if (estaAberto()) { fechar(true); return; }
      topo.classList.add('is-aberto');
      document.documentElement.classList.add('menu-aberto'); // trava a página por trás
      botao.setAttribute('aria-expanded', 'true'); botao.setAttribute('aria-label', 'Fechar menu');
      marcarInerte(true);
      var primeiro = topo.querySelector('nav a');
      if (primeiro) primeiro.focus();
    });
    topo.querySelectorAll('nav a').forEach(function (a) { a.addEventListener('click', function () { fechar(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && estaAberto()) fechar(true); });
    // ao alargar a janela (ou tirar o zoom), o menu do celular some: fecha e libera a página
    var celular = window.matchMedia('(max-width: 860px)');
    var aoMudarLargura = function () { if (!celular.matches) fechar(false); };
    if (celular.addEventListener) celular.addEventListener('change', aoMudarLargura);
  }

  /* --- pausar a faixa rotativa (WCAG 2.2.2) --- */
  var faixa = $('[data-faixa]');
  var pausa = $('[data-faixa-pausa]');
  if (faixa && pausa) {
    pausa.hidden = false; // sem JS o botão não funcionaria, então só aparece aqui
    pausa.addEventListener('click', function () {
      var pausada = faixa.classList.toggle('is-pausada');
      pausa.setAttribute('aria-pressed', String(pausada));
    });
  }

  /* --- dias fechados: domingos e feriados --- */
  // feriados nacionais, o 20/09 (RS) e os de Porto Alegre; datas móveis saem da Páscoa
  var ehFechado = function (d) { // d: Date em UTC, só o dia importa
    var a = d.getUTCFullYear();
    var g = a % 19, c = Math.floor(a / 100), k = a % 100;
    var h = (19 * g + c - Math.floor(c / 4) - Math.floor((c - Math.floor((c + 8) / 25) + 1) / 3) + 15) % 30;
    var l = (32 + 2 * (c % 4) + 2 * Math.floor(k / 4) - h - k % 4) % 7;
    var m = Math.floor((g + 11 * h + 22 * l) / 451);
    var n = h + l - 7 * m + 114;
    var pascoa = Date.UTC(a, Math.floor(n / 31) - 1, n % 31 + 1);
    var aposPascoa = Math.round((d.getTime() - pascoa) / 864e5);
    var diaMes = d.toISOString().slice(5, 10);
    var fixos = ['01-01', '02-02', '04-21', '05-01', '09-07', '09-20', '10-12', '11-02', '11-15', '11-20', '12-25'];
    return d.getUTCDay() === 0 || fixos.indexOf(diaMes) > -1 || aposPascoa === -2 || aposPascoa === 60;
  };

  /* --- aberto agora / hoje --- */
  try {
    var p = {};
    new Intl.DateTimeFormat('en-US', { timeZone: 'America/Sao_Paulo', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' })
      .formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    var hoje = new Date(Date.UTC(Number(p.year), Number(p.month) - 1, Number(p.day)));
    var fechadoHoje = ehFechado(hoje);
    var dia = fechadoHoje ? 0 : hoje.getUTCDay(); // feriado destaca a linha "Domingos e feriados"
    var min = Number(p.hour) * 60 + Number(p.minute);
    var abre = 7 * 60, fecha = 19 * 60 + 30;
    var aberto = !fechadoHoje && min >= abre && min < fecha;
    var status = $('[data-status]');
    if (status) {
      var texto = 'Aberto agora';
      if (!aberto && !fechadoHoje && min < abre) texto = 'Abre hoje às 7h';
      else if (!aberto) {
        var prox = new Date(hoje.getTime() + 864e5), passos = 1;
        while (ehFechado(prox)) { prox = new Date(prox.getTime() + 864e5); passos++; }
        var nomes = ['domingo', 'segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado'];
        texto = 'Abre ' + (passos === 1 ? 'amanhã' : nomes[prox.getUTCDay()]) + ' às 7h';
      }
      status.textContent = texto;
      status.classList.toggle('is-fechado', !aberto);
    }
    document.querySelectorAll('[data-horas] dt').forEach(function (dt) {
      if ((dt.dataset.dias || '').split(',').indexOf(String(dia)) > -1) {
        dt.classList.add('hoje'); if (dt.nextElementSibling) dt.nextElementSibling.classList.add('hoje');
        dt.insertAdjacentHTML('beforeend', ' <span class="visualmente-oculto">(hoje)</span>');
      }
    });
  } catch (e) { /* sem status: o horário continua escrito */ }

  /* --- formulário → WhatsApp --- */
  var form = $('form[data-whatsapp]');
  if (form) {
    var campos = Array.prototype.slice.call(form.querySelectorAll('input:not([type=hidden]):not([type=checkbox]), select, textarea'));
    var statusForm = $('[data-form-status]', form);
    // calendário: não deixa escolher dia que já passou nem o próprio dia depois que a padaria fecha
    // (hora de Porto Alegre, recalculada a cada conferência: a página pode ficar aberta)
    var campoData = document.getElementById('f-data');
    var hojeIso = '', jaFechou = false;
    var atualizarPrazo = function () {
      try {
        var q = {};
        new Intl.DateTimeFormat('en-US', { timeZone: 'America/Sao_Paulo', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
          .formatToParts(new Date()).forEach(function (x) { q[x.type] = x.value; });
        hojeIso = q.year + '-' + q.month + '-' + q.day;
        jaFechou = Number(q.hour) * 60 + Number(q.minute) >= 19 * 60 + 30;
        var primeiro = new Date(Date.UTC(Number(q.year), Number(q.month) - 1, Number(q.day) + (jaFechou ? 1 : 0)));
        campoData.min = primeiro.toISOString().slice(0, 10);
      } catch (e) {}
    };
    atualizarPrazo();
    campoData.addEventListener('focus', atualizarPrazo);
    // domingos e feriados a padaria fecha: o calendário nativo não desativa esses dias, então a validação recusa
    var erroData = document.getElementById('f-data-erro');
    var textoErroData = erroData ? erroData.textContent : '';
    var conferirDiaFechado = function () {
      atualizarPrazo();
      var valor = campoData.value;
      var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(valor);
      var fechado = m && ehFechado(new Date(Date.UTC(Number(m[1]), Number(m[2]) - 1, Number(m[3]))));
      // alguns navegadores não aplicam o "min" do campo: o prazo é conferido aqui também
      var aviso = !m ? '' :
        valor < hojeIso ? 'Essa data já passou. Pode escolher outra, por favor?' :
        fechado ? 'Aos domingos e feriados não abrimos. Pode escolher outra data, por favor?' :
        valor === hojeIso && jaFechou ? 'Hoje a padaria já fechou. Pode escolher a partir de amanhã, por favor?' : '';
      campoData.setCustomValidity(aviso ? 'indisponivel' : '');
      if (erroData) erroData.textContent = aviso || textoErroData;
    };
    campoData.addEventListener('input', conferirDiaFechado);
    campoData.addEventListener('change', conferirDiaFechado);
    // "2026-12-13" -> "sábado, 13/12/2026"
    var dataPorExtenso = function (iso) {
      var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso);
      if (!m) return iso;
      var d = new Date(Number(m[1]), Number(m[2]) - 1, Number(m[3]));
      var semana = ['domingo', 'segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado'][d.getDay()];
      return semana + ', ' + m[3] + '/' + m[2] + '/' + m[1];
    };
    var verificar = function (el) {
      var erro = el.dataset.erro && document.getElementById(el.dataset.erro);
      // nome só com espaços não vale (Q-07): o texto é conferido já sem os espaços das pontas
      if (el.required && el.type === 'text') el.setCustomValidity(el.value.trim() ? '' : 'vazio');
      var ok = el.checkValidity();
      // o erro só é ligado ao campo quando aparece: assim o leitor de tela não o anuncia antes da hora
      if (ok) { el.removeAttribute('aria-invalid'); el.removeAttribute('aria-describedby'); if (erro) erro.hidden = true; }
      else { el.setAttribute('aria-invalid', 'true'); if (erro) { el.setAttribute('aria-describedby', el.dataset.erro); erro.hidden = false; } }
      return ok;
    };
    campos.forEach(function (el) {
      el.addEventListener(el.tagName === 'SELECT' ? 'change' : 'input', function () {
        if (!el.getAttribute('aria-invalid')) return;
        verificar(el);
        // atualiza o aviso só se ele já mostrava erros (sem anunciar a cada tecla)
        if (statusForm && statusForm.textContent && el.getAttribute('aria-invalid') !== 'true') {
          var n = form.querySelectorAll('[aria-invalid="true"]').length;
          statusForm.textContent = n === 0 ? 'Tudo certo com os campos.' : n === 1 ? '1 campo precisa de atenção.' : n + ' campos precisam de atenção.';
        }
      });
    });
    // o que encomendar: pode marcar várias opções, e pelo menos uma é obrigatória
    var grupoTipo = document.getElementById('f-tipo');
    var erroTipo = document.getElementById('f-tipo-erro');
    var caixas = Array.prototype.slice.call(grupoTipo.querySelectorAll('input[type=checkbox]'));
    var marcadas = function () { return caixas.filter(function (c) { return c.checked; }).map(function (c) { return c.value; }); };
    var verificarTipo = function () {
      var ok = marcadas().length > 0;
      if (ok) grupoTipo.removeAttribute('aria-invalid'); else grupoTipo.setAttribute('aria-invalid', 'true');
      erroTipo.hidden = ok;
      if (ok) grupoTipo.removeAttribute('aria-describedby'); else grupoTipo.setAttribute('aria-describedby', 'f-tipo-erro');
      return ok;
    };
    grupoTipo.addEventListener('change', function () { if (grupoTipo.getAttribute('aria-invalid')) verificarTipo(); });
    form.addEventListener('submit', function (e) {
      conferirDiaFechado();
      var ruins = campos.filter(function (el) { return !verificar(el); });
      if (!verificarTipo()) ruins.unshift(caixas[0]);
      if (ruins.length) {
        e.preventDefault();
        if (statusForm) statusForm.textContent = ruins.length === 1 ? '1 campo precisa de atenção.' : ruins.length + ' campos precisam de atenção.';
        ruins[0].focus();
        return;
      }
      var v = function (id) { return document.getElementById(id).value.trim(); };
      // formatação do WhatsApp: *negrito*; um item por linha, porque há nomes com vírgula
      var linhas = ['Olá! Gostaria de fazer uma encomenda.', '_Pedido enviado pelo site_', '', '*Pedido*'];
      marcadas().forEach(function (item) { linhas.push('• ' + item); });
      linhas.push('', '*Data:* ' + dataPorExtenso(v('f-data')));
      if (v('f-pessoas')) linhas.push('*Pessoas:* ' + v('f-pessoas'));
      linhas.push('*Nome:* ' + v('f-nome'));
      if (v('f-obs')) linhas.push('', '*Detalhes:* ' + v('f-obs'));
      linhas.push('', 'Aguardo a confirmação de prazo e valor. Desde já, agradeço!');
      // monta o link com encodeURIComponent (espaço vira %20, não "+") e abre numa aba nova (Q-11).
      // Sem JS, o formulário continua enviando a mensagem padrão pelo campo oculto.
      e.preventDefault();
      var url = form.action + '?text=' + encodeURIComponent(linhas.join('\n'));
      var aba = window.open(url, '_blank');
      if (aba) aba.opener = null; // mesmo efeito do noopener
      else location.href = url;   // pop-up bloqueado (ou navegador de app): abre na própria aba (R-02)
      if (statusForm) statusForm.textContent = 'Abrindo o WhatsApp.';
    });
    document.querySelectorAll('a[data-tipo]').forEach(function (a) {
      a.addEventListener('click', function () {
        // marca a opção do cartão sem desmarcar o que a pessoa já escolheu
        caixas.forEach(function (c) { if (c.value === a.dataset.tipo) c.checked = true; });
        if (grupoTipo.getAttribute('aria-invalid')) verificarTipo();
      });
    });
  }
})();
