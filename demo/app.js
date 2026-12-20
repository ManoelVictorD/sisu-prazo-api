/* sisu-prazo-api: demo local com o mesmo núcleo da API no navegador.
   Sem HTML injetado: tudo via textContent e createElement. */
"use strict";

var PRAZOS = [
  { id: "sisu-edital-2027", programa: "sisu", etapa: "Publicação do edital",
    titulo: "Edital do Sisu 2027 publicado", status: "publicado",
    inicio: "2026-12-18", fim: "2026-12-18", horarioFim: null,
    fonte: "MEC, edital do Sisu 2027 de 18/12/2026", conferencia: "20/12/2026",
    nota: "Marco de abertura do ciclo: as datas seguintes são oficiais." },
  { id: "enem-resultado-2026", programa: "enem", etapa: "Resultado",
    titulo: "Resultado do Enem 2026", status: "publicado",
    inicio: "2027-01-18", fim: "2027-01-18", horarioFim: null,
    fonte: "MEC, edital do Sisu 2027 de 18/12/2026", conferencia: "20/12/2026",
    nota: "Um dia antes da abertura das inscrições do Sisu 2027." },
  { id: "sisu-inscricoes-2027", programa: "sisu", etapa: "Inscrições",
    titulo: "Inscrições do Sisu 2027", status: "publicado",
    inicio: "2027-01-19", fim: "2027-01-23", horarioFim: "23:59",
    fonte: "MEC, edital do Sisu 2027 de 18/12/2026", conferencia: "20/12/2026",
    nota: "Gratuita e só pela internet no Portal Único, com conta gov.br. " +
      "Valem as edições do Enem de 2024, 2025 e 2026." },
  { id: "sisu-chamada-regular-2027", programa: "sisu", etapa: "Chamada regular",
    titulo: "Resultado da chamada regular do Sisu 2027", status: "publicado",
    inicio: "2027-01-29", fim: "2027-01-29", horarioFim: null,
    fonte: "MEC, edital do Sisu 2027 de 18/12/2026", conferencia: "20/12/2026",
    nota: "Divulgação do resultado da chamada regular." },
  { id: "sisu-lista-espera-2027", programa: "sisu", etapa: "Lista de espera",
    titulo: "Manifestação de interesse na lista de espera do Sisu 2027",
    status: "publicado", inicio: "2027-01-29", fim: "2027-02-02",
    horarioFim: "23:59",
    fonte: "MEC, edital do Sisu 2027 de 18/12/2026", conferencia: "20/12/2026",
    nota: "Até as 23h59 do último dia, no horário de Brasília." },
  { id: "prouni-inscricoes-2027", programa: "prouni", etapa: "Inscrições",
    titulo: "Inscrições do Prouni 2027 (primeiro semestre)",
    status: "nao_publicado", inicio: null, fim: null, horarioFim: null,
    fonte: "Portal Único de Acesso ao Ensino Superior (MEC)",
    conferencia: "20/12/2026",
    nota: "Edital de candidatos ainda não publicado. Sem data inventada." },
  { id: "prouni-chamadas-2027", programa: "prouni", etapa: "Chamadas",
    titulo: "Chamadas do Prouni 2027 (primeiro semestre)",
    status: "nao_publicado", inicio: null, fim: null, horarioFim: null,
    fonte: "Portal Único de Acesso ao Ensino Superior (MEC)",
    conferencia: "20/12/2026",
    nota: "Sem edital de candidatos, não há data oficial de chamada." },
  { id: "fies-inscricoes-2027", programa: "fies", etapa: "Inscrições",
    titulo: "Inscrições do Fies 2027 (primeiro semestre)",
    status: "nao_publicado", inicio: null, fim: null, horarioFim: null,
    fonte: "Portal Único de Acesso ao Ensino Superior (MEC)",
    conferencia: "20/12/2026",
    nota: "Edital de estudantes ainda não publicado. Nada inferido de 2026." },
  { id: "fies-resultado-2027", programa: "fies", etapa: "Resultado",
    titulo: "Resultado do Fies 2027 (primeiro semestre)",
    status: "nao_publicado", inicio: null, fim: null, horarioFim: null,
    fonte: "Portal Único de Acesso ao Ensino Superior (MEC)",
    conferencia: "20/12/2026",
    nota: "Sem edital de estudantes, não há data oficial de resultado." }
];

var NOMES = { enem: "Enem", sisu: "Sisu", prouni: "Prouni", fies: "Fies" };

function el(tag, classe, texto) {
  var node = document.createElement(tag);
  if (classe) { node.className = classe; }
  if (texto) { node.textContent = texto; }
  return node;
}

function formatarData(iso) {
  var partes = iso.split("-");
  return partes[2] + "/" + partes[1] + "/" + partes[0];
}

function diasEntre(a, b) {
  return Math.round((Date.parse(b + "T00:00:00Z") -
    Date.parse(a + "T00:00:00Z")) / 86400000);
}

function situacao(prazo, referencia) {
  if (prazo.status === "nao_publicado") { return "não publicado"; }
  if (referencia > prazo.fim) { return "encerrado"; }
  if (referencia >= prazo.inicio && referencia <= prazo.fim) {
    return "em andamento";
  }
  if (diasEntre(referencia, prazo.inicio) <= 30) { return "próximo"; }
  return "futuro";
}

function janela(prazo) {
  if (prazo.status === "nao_publicado") { return "sem data oficial publicada"; }
  var texto = prazo.inicio === prazo.fim
    ? formatarData(prazo.inicio)
    : formatarData(prazo.inicio) + " a " + formatarData(prazo.fim);
  if (prazo.horarioFim) {
    texto += ", até as " + prazo.horarioFim.replace(":", "h") + " de Brasília";
  }
  return texto;
}

function renderizar(mostrarErro) {
  var programa = document.getElementById("programa").value;
  var referencia = document.getElementById("referencia").value || "2026-12-20";
  var busca = document.getElementById("busca").value.trim().toLowerCase();
  var erro = document.getElementById("erro");
  var quadro = document.getElementById("quadro");
  var vazio = document.getElementById("vazio");
  if (programa === "") {
    erro.textContent = mostrarErro
      ? "Escolha um programa para ver os prazos com fonte e conferência." : "";
    quadro.textContent = "";
    quadro.setAttribute("aria-busy", "false");
    quadro.hidden = true;
    vazio.hidden = false;
    document.getElementById("resumo").textContent = "";
    document.getElementById("consulta").textContent = "GET /v1/prazos?programa=sisu";
    return;
  }
  erro.textContent = "";
  var lista = PRAZOS.filter(function (prazo) {
    var doPrograma = programa === "todos" || prazo.programa === programa;
    var daBusca = !busca ||
      (prazo.titulo + " " + prazo.etapa).toLowerCase().indexOf(busca) >= 0;
    return doPrograma && daBusca;
  });
  quadro.textContent = "";
  quadro.setAttribute("aria-busy", "false");
  if (lista.length === 0) {
    quadro.hidden = true;
    vazio.hidden = false;
  } else {
    quadro.hidden = false;
    vazio.hidden = true;
    lista.forEach(function (prazo) {
      var cartao = el("article", "cartao" +
        (prazo.status === "nao_publicado" ? " nao-publicado" : ""));
      cartao.appendChild(el("span", "selo",
        NOMES[prazo.programa] + " · " + situacao(prazo, referencia)));
      cartao.appendChild(el("h3", null, prazo.titulo));
      cartao.appendChild(el("p", "janela", janela(prazo)));
      cartao.appendChild(el("p", null, prazo.nota));
      cartao.appendChild(el("p", "fonte",
        "Fonte: " + prazo.fonte + " · conferido em " + prazo.conferencia));
      quadro.appendChild(cartao);
    });
  }
  var publicados = lista.filter(function (p) {
    return p.status === "publicado";
  }).length;
  document.getElementById("resumo").textContent =
    lista.length + " prazo(s) na referência " + formatarData(referencia) +
    ": " + publicados + " publicado(s) e " + (lista.length - publicados) +
    " não publicado(s), sem data inventada.";
  document.getElementById("consulta").textContent = programa === "todos"
    ? "GET /v1/prazos?referencia=" + referencia
    : "GET /v1/prazos?programa=" + programa + "&referencia=" + referencia;
  document.getElementById("avisos").textContent =
    "Prazos atualizados: " + lista.length + " resultado(s).";
}

function conferirElegibilidade() {
  var edicao = parseInt(document.getElementById("edicao").value, 10);
  var nota = Number(document.getElementById("nota").value);
  var treineiro = document.getElementById("treineiro").checked;
  var erro = document.getElementById("erro-elegibilidade");
  var resultado = document.getElementById("resultado-elegibilidade");
  if (isNaN(nota) || nota < 0 || nota > 1000) {
    erro.textContent = "Informe a nota da redação entre 0 e 1000.";
    resultado.textContent = "";
    return;
  }
  erro.textContent = "";
  var motivos = [];
  if ([2024, 2025, 2026].indexOf(edicao) < 0) {
    motivos.push("a edição " + edicao + " não vale: valem 2024, 2025 e 2026");
  }
  if (nota <= 0) { motivos.push("a nota da redação precisa ser maior que zero"); }
  if (treineiro) { motivos.push("participação como treineiro não vale"); }
  resultado.textContent = motivos.length === 0
    ? "Pela regra do edital de 18/12/2026, a edição " + edicao +
      " vale para o Sisu 2027. Confira as demais regras no Portal Único."
    : "Não vale para o Sisu 2027: " + motivos.join("; ") + ".";
}

var EXEMPLOS = {
  sisu: { programa: "sisu", busca: "" },
  prouni: { programa: "prouni", busca: "" },
  todos: { programa: "todos", busca: "" },
  limpar: { programa: "", busca: "" }
};

document.addEventListener("DOMContentLoaded", function () {
  document.getElementById("formulario").addEventListener("submit", function (ev) {
    ev.preventDefault();
    renderizar(true);
  });
  ["programa", "referencia"].forEach(function (id) {
    document.getElementById(id).addEventListener("change", function () {
      renderizar(false);
    });
  });
  document.getElementById("busca").addEventListener("input", function () {
    renderizar(false);
  });
  document.querySelectorAll("[data-exemplo]").forEach(function (botao) {
    botao.addEventListener("click", function () {
      var ex = EXEMPLOS[botao.getAttribute("data-exemplo")];
      document.getElementById("programa").value = ex.programa;
      document.getElementById("busca").value = ex.busca;
      renderizar(false);
    });
  });
  document.getElementById("form-elegibilidade")
    .addEventListener("submit", function (ev) {
      ev.preventDefault();
      conferirElegibilidade();
    });
  renderizar(false);
  conferirElegibilidade();
});
