/* =============================================================================
   Hub de Estudos — lógica de abas e render das cartas.
   Dados das abas Referências e Glossário vêm de assets/biblioteca.js
   (gerado por tools/gerar_biblioteca.py).
   ========================================================================== */
(function () {
  'use strict';

  // ------------------------------------------------------------- guias
  var GUIAS = [
    {
      sigla: 'AP1',
      nome: 'Algoritmos e Programação 1',
      desc: 'Lógica de programação, etapas de resolução de problemas, estruturas de controle, vetores, matrizes e modularização.',
      href: 'algoritmos_e_programacao_1/AP1-index.html',
      cor: '#60A5FA',
      tags: ['Algoritmos', 'Pseudocódigo', 'Matrizes', 'Sub-rotinas']
    },
    {
      sigla: 'LGP1',
      nome: 'Linguagem de Programação 1',
      desc: 'Fundamentos de C++: compilação, tipos e divisão inteira, precedência, decisão, laços, arrays e passagem por referência.',
      href: 'linguagem_de_programacao_1/LGP1-index.html',
      cor: '#38BDF8',
      tags: ['C++', 'Tipos', 'Arrays', 'Funções &']
    },
    {
      sigla: 'ATC 1',
      nome: 'Arquitetura de Computadores — Parte 1',
      desc: 'Sistemas de numeração, complemento de dois, overflow e ponto flutuante com bias 127.',
      href: 'arquitetura_de_computadores/ATC-index-p1.html',
      cor: '#A78BFA',
      tags: ['Bases', 'Conversão', 'Complemento de 2', 'Float']
    },
    {
      sigla: 'ATC 2',
      nome: 'Arquitetura de Computadores — Parte 2',
      desc: 'Hierarquia de memória e cache, código de Hamming e anatomia das instruções de máquina.',
      href: 'arquitetura_de_computadores/ATC-index-p2.html',
      cor: '#A78BFA',
      tags: ['Memória', 'Cache', 'Hamming', 'Instruções']
    },
    {
      sigla: 'SO 1',
      nome: 'Sistemas Operacionais — Bloco 1',
      desc: 'Escalonamento de CPU, comunicação interprocessos, mutex e as condições de Coffman.',
      href: 'Sistemas_operacionais/SO-index-p1.html',
      cor: '#4ADE80',
      tags: ['Escalonamento', 'IPC', 'Deadlocks', 'Gantt']
    },
    {
      sigla: 'SO 2',
      nome: 'Sistemas Operacionais — Bloco 2',
      desc: 'Memória virtual, paginação, sistemas de arquivos, E/S e segurança no Linux.',
      href: 'Sistemas_operacionais/SO-index-p2.html',
      cor: '#4ADE80',
      tags: ['Memória virtual', 'E/S', 'chmod', 'Segurança']
    }
  ];

  var BIB = (window.BIB && window.BIB.referencias) ? window.BIB.referencias : [];
  var GLOSS = (window.BIB && window.BIB.glossario) ? window.BIB.glossario : [];

  function el(tag, cls, txt) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt != null) n.textContent = txt;
    return n;
  }

  function esc(txt) {
    return String(txt == null ? '' : txt)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  // ------------------------------------------------------------- guias
  function renderGuias() {
    var box = document.getElementById('cards-guias');
    if (!box) return;
    GUIAS.forEach(function (g) {
      var a = el('a', 'card');
      a.href = g.href;
      a.style.setProperty('--mat-cor', g.cor);

      var top = el('div', 'card-top');
      top.appendChild(el('span', 'card-sigla', g.sigla));
      var h = el('div');
      h.appendChild(el('h3', null, g.nome));
      top.appendChild(h);
      a.appendChild(top);

      a.appendChild(el('p', null, g.desc));

      var tags = el('div', 'card-tags');
      g.tags.forEach(function (t) { tags.appendChild(el('span', 'tag', t)); });
      a.appendChild(tags);

      a.appendChild(el('span', 'card-cta', 'Abrir guia'));
      box.appendChild(a);
    });
  }

  // -------------------------------------------------------- referências
  function renderRefCards() {
    var box = document.getElementById('cards-referencias');
    if (!box) return;
    BIB.forEach(function (m) {
      var a = el('a', 'card');
      a.href = '#ref-' + m.id;
      a.style.setProperty('--mat-cor', m.cor);

      var top = el('div', 'card-top');
      top.appendChild(el('span', 'card-sigla', m.sigla));
      var h = el('div');
      h.appendChild(el('h3', null, m.nome));
      top.appendChild(h);
      a.appendChild(top);

      var nMod = (m.capitulos || []).length;
      var nComp = (m.complementares || []).length;
      a.appendChild(el('p', null, m.principal.tipo + ': ' + m.principal.citacao));

      var tags = el('div', 'card-tags');
      tags.appendChild(el('span', 'tag', nMod + (nMod === 1 ? ' módulo' : ' módulos')));
      if (nComp) tags.appendChild(el('span', 'tag', nComp + (nComp === 1 ? ' complementar' : ' complementares')));
      if ((m.guias || []).length) tags.appendChild(el('span', 'tag', m.guias.length + ' guia(s)'));
      a.appendChild(tags);

      a.appendChild(el('span', 'card-cta', 'Ver capítulos'));
      box.appendChild(a);
    });
  }

  function renderRefDetalhe() {
    var box = document.getElementById('ref-detalhe');
    if (!box) return;
    box.innerHTML = '';

    BIB.forEach(function (m) {
      var sec = el('section', 'mat');
      sec.id = 'ref-' + m.id;
      sec.style.setProperty('--mat-cor', m.cor);

      var head = el('div', 'mat-head');
      head.appendChild(el('span', 'mat-sigla', m.sigla));
      var hw = el('div');
      hw.appendChild(el('h2', null, m.nome));
      head.appendChild(hw);
      sec.appendChild(head);

      if ((m.guias || []).length) {
        var gs = el('div', 'mat-guias');
        m.guias.forEach(function (g) {
          var a = el('a', 'guia-chip', g.titulo);
          a.href = g.href;
          gs.appendChild(a);
        });
        sec.appendChild(gs);
      }

      var body = el('div', 'mat-body');

      // col 1: obra principal + capítulos
      var c1 = el('div', 'col-cap');
      c1.appendChild(el('h3', null, m.principal.tipo));
      c1.appendChild(el('p', 'ref-citacao', m.principal.citacao));
      if (m.principal.nota) {
        var pn = el('p', 'mod-ex');
        pn.appendChild(el('span', null, 'Nota: '));
        pn.appendChild(document.createTextNode(m.principal.nota));
        c1.appendChild(pn);
      }

      c1.appendChild(el('h3', 'cand-title', 'Capítulos e seções trabalhados'));
      (m.capitulos || []).forEach(function (mod) {
        var md = el('div', 'mod');
        md.appendChild(el('h4', null, mod.modulo));
        var ul = el('ul');
        (mod.itens || []).forEach(function (it) { ul.appendChild(el('li', null, it)); });
        md.appendChild(ul);
        if (mod.pratica) {
          var p = el('p', 'mod-ex');
          p.appendChild(el('span', null, 'Prática: '));
          p.appendChild(document.createTextNode(mod.pratica));
          md.appendChild(p);
        }
        if (mod.ref_livro) {
          var r = el('p', 'mod-ref');
          r.appendChild(el('span', null, 'No livro: '));
          r.appendChild(document.createTextNode(mod.ref_livro));
          md.appendChild(r);
        }
        c1.appendChild(md);
      });

      (m.observacoes || []).forEach(function (o) {
        var ob = el('p', 'obs');
        ob.appendChild(el('span', null, 'Observação: '));
        ob.appendChild(document.createTextNode(o));
        c1.appendChild(ob);
      });
      body.appendChild(c1);

      // col 2: complementares + online
      var c2 = el('div', 'col-arq');
      if ((m.complementares || []).length) {
        c2.appendChild(el('h3', null, 'Leituras complementares'));
        m.complementares.forEach(function (c) {
          var item = el('div', 'ref-item');
          item.appendChild(el('p', 'ref-citacao', c.citacao));
          if (c.nota) item.appendChild(el('p', 'ref-nota', c.nota));
          c2.appendChild(item);
        });
      }
      if ((m.online || []).length) {
        c2.appendChild(el('h3', 'cand-title', 'Materiais online'));
        var ul = el('ul', 'files');
        m.online.forEach(function (o) {
          var li = el('li');
          li.appendChild(el('span', 'ico', '▤'));
          var link = el('a', null, o.titulo);
          link.href = o.url;
          link.target = '_blank';
          link.rel = 'noopener';
          li.appendChild(link);
          li.appendChild(el('span', 'sz', 'link'));
          ul.appendChild(li);
        });
        c2.appendChild(ul);
      }
      body.appendChild(c2);
      sec.appendChild(body);

      box.appendChild(sec);
    });
  }

  // -------------------------------------------------------- glossário
  function renderGlossario() {
    var box = document.getElementById('glossario');
    if (!box) return;
    box.innerHTML = '';
    GLOSS.forEach(function (g) {
      var d = el('div', 'gloss');
      d.appendChild(el('span', 'gloss-sigla', g.sigla));
      var w = el('div');
      w.appendChild(el('h4', null, g.nome));
      w.appendChild(el('p', null, g.desc));
      d.appendChild(w);
      box.appendChild(d);
    });
  }

  // ------------------------------------------------------------- abas
  function setupTabs() {
    var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab'));
    var panels = Array.prototype.slice.call(document.querySelectorAll('.panel'));

    function activate(name) {
      tabs.forEach(function (t) {
        var on = t.getAttribute('data-tab') === name;
        t.classList.toggle('is-active', on);
        t.setAttribute('aria-selected', on ? 'true' : 'false');
      });
      panels.forEach(function (p) {
        p.classList.toggle('is-active', p.id === 'panel-' + name);
      });
      if (name === 'referencias' && location.hash) {
        var t = document.querySelector(location.hash);
        if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }

    tabs.forEach(function (t) {
      t.addEventListener('click', function () { activate(t.getAttribute('data-tab')); });
    });

    window.addEventListener('hashchange', function () {
      if (location.hash.indexOf('#ref-') === 0) activate('referencias');
      if (location.hash.indexOf('#tab-') === 0) activate(location.hash.slice(5));
    });

    if (location.hash.indexOf('#ref-') === 0) activate('referencias');
    if (location.hash.indexOf('#tab-') === 0) activate(location.hash.slice(5));
  }

  renderGuias();
  renderRefCards();
  renderRefDetalhe();
  renderGlossario();
  setupTabs();
})();
