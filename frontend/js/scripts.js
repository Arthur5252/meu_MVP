const API = "http://127.0.0.1:5000";

// ----------------- Categorias -----------------
async function loadCategorias() {
  try {
    const res = await fetch(API + "/categorias/");
    const categorias = await res.json();

    // Preencher select
    const select = document.getElementById("categoriaSelect");
    select.innerHTML = '<option value="">Sem categoria</option>';
    categorias.forEach(c => {
      const opt = document.createElement("option");
      opt.value = c.id;
      opt.textContent = c.nome;
      select.appendChild(opt);
    });

    // Preencher lista visual com botão de excluir
    const lista = document.getElementById("listaCategorias");
    lista.innerHTML = "";
    categorias.forEach(c => {
      const li = document.createElement("li");
      li.innerHTML = `
        ${c.nome}
        <button class="btn btn-sm btn-outline-danger ms-2" onclick="deleteCategoria(${c.id})">
          Excluir
        </button>
      `;
      lista.appendChild(li);
    });
  } catch (err) {
    console.error("Erro ao carregar categorias:", err);
  }
}

async function addCategoria(e) {
  e.preventDefault();
  const nome = document.getElementById("nomeCategoria").value;

  try {
    const res = await fetch(API + "/categorias/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ nome }),
    });

    if (res.status === 201) {
      document.getElementById("formCategoria").reset();
      await loadCategorias();
    } else {
      const err = await res.json();
      alert("Erro: " + (err.error || JSON.stringify(err)));
    }
  } catch (err) {
    alert("Erro de conexão com API");
    console.error(err);
  }
}

async function deleteCategoria(id) {
  if (!confirm("Excluir esta categoria?")) return;

  try {
    const res = await fetch(API + "/categorias/" + id, { method: "DELETE" });
    if (res.status === 204) {
      await loadCategorias();
      await loadDespesas(); // Atualiza lista de despesas (caso alguma usava a categoria)
    } else {
      const err = await res.json();
      alert("Erro: " + (err.error || JSON.stringify(err)));
    }
  } catch (err) {
    console.error("Erro ao excluir categoria:", err);
  }
}

// ----------------- Despesas -----------------
function formatarDataBR(dataISO) {
  if (!dataISO) return "";
  const [ano, mes, dia] = dataISO.split("-");
  return `${dia}/${mes}/${ano}`;
}

async function loadDespesas() {
  try {
    const res = await fetch(API + "/despesas/");
    const despesas = await res.json();

    const tbody = document.getElementById("lista");
    tbody.innerHTML = "";

    despesas.forEach(d => {
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>${d.descricao}</td>
        <td class="valor">R$ ${Number(d.valor).toFixed(2)}</td>
        <td>${formatarDataBR(d.data)}</td>
        <td>${d.categoria ? d.categoria.nome : "-"}</td>
        <td>
          <button class="btn btn-sm btn-danger" onclick="deleteDespesa(${d.id})">
            Excluir
          </button>
        </td>
      `;
      tbody.appendChild(tr);
    });

    loadTotal();
  } catch (err) {
    console.error("Erro ao carregar despesas:", err);
  }
}
async function loadTotal() {
  try {
    const res = await fetch(API + "/despesas/total");
    const j = await res.json();
    document.getElementById("total").textContent = Number(j.total).toFixed(2);
  } catch (err) {
    console.error("Erro ao carregar total:", err);
  }
}

async function addDespesa(e) {
  e.preventDefault();
  const descricao = document.getElementById("descricao").value;
  const valor = document.getElementById("valor").value;
  const data = document.getElementById("data").value || new Date().toISOString().slice(0, 10);
  const categoria_id = document.getElementById("categoriaSelect").value || null;

  const body = { descricao, valor: Number(valor), data, categoria_id };

  try {
    const res = await fetch(API + "/despesas/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });

    if (res.status === 201) {
      document.getElementById("formDespesa").reset();
      await loadDespesas();
    } else {
      const err = await res.json();
      alert("Erro: " + (err.error || JSON.stringify(err)));
    }
  } catch (err) {
    alert("Erro de conexão com API");
    console.error(err);
  }
}

async function deleteDespesa(id) {
  if (!confirm("Excluir essa despesa?")) return;
  try {
    await fetch(API + "/despesas/" + id, { method: "DELETE" });
    await loadDespesas();
  } catch (err) {
    console.error("Erro ao excluir despesa:", err);
  }
}

// ----------------- Inicialização -----------------
document.getElementById("formCategoria").addEventListener("submit", addCategoria);
document.getElementById("formDespesa").addEventListener("submit", addDespesa);

loadCategorias();
loadDespesas();
