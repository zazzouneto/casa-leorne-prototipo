/*
 * Inventário de peças da Casa Leorne.
 *
 * Este ficheiro é a única fonte de dados da secção "Peças". Para importar o
 * inventário completo da loja, preencha data/pecas-modelo.csv (uma linha por
 * peça) e corra:  python3 scripts/pecas_csv_para_js.py data/pecas.csv
 * O script reescreve este ficheiro; o site não precisa de outras alterações.
 *
 * Campos de cada peça:
 *   ref            referência do fabricante ou interna (texto; null se não houver)
 *   nome           designação da peça
 *   estado         "nova" | "usada"
 *   origem         ex.: "Original Ligier", "Usada selecionada"
 *   categoria      id de uma das categorias abaixo
 *   compativel     modelos compatíveis, ex.: ["JS50", "JS60", "Myli"] ou ["Multimarca"]
 *   disponibilidade "sob-encomenda" | "em-stock" | "consultar"
 *   prazo          prazo indicativo de entrega, ex.: "48–72 h"
 *   preco          preço em euros (número) ou null para "Preço sob consulta"
 *   foto           caminho para uma imagem (opcional; null mostra o ícone da categoria)
 */
window.CL_PECAS = {
  atualizado: "2026-12-05",
  exemplo: true,
  categorias: [
    { id: "manutencao", nome: "Filtros e manutenção" },
    { id: "travoes", nome: "Travões" },
    { id: "transmissao", nome: "Motor e transmissão" },
    { id: "eletrica", nome: "Elétrica e baterias" },
    { id: "iluminacao", nome: "Iluminação" },
    { id: "carrocaria", nome: "Carroçaria e vidros" },
    { id: "interior", nome: "Interior" },
    { id: "rodas", nome: "Jantes e pneus" }
  ],
  itens: [
    { ref: null, nome: "Kit de filtros (óleo, ar e combustível)", estado: "nova", origem: "Original Ligier", categoria: "manutencao", compativel: ["JS50", "JS60", "Myli"], disponibilidade: "sob-encomenda", prazo: "48–72 h", preco: null, foto: null },
    { ref: null, nome: "Pastilhas de travão dianteiras", estado: "nova", origem: "Original Ligier", categoria: "travoes", compativel: ["JS50", "JS60", "Myli"], disponibilidade: "sob-encomenda", prazo: "48–72 h", preco: null, foto: null },
    { ref: null, nome: "Correia do variador", estado: "nova", origem: "Original Ligier", categoria: "transmissao", compativel: ["JS50", "JS60"], disponibilidade: "sob-encomenda", prazo: "48–72 h", preco: null, foto: null },
    { ref: null, nome: "Bateria de arranque 12 V", estado: "nova", origem: "Original Ligier", categoria: "eletrica", compativel: ["JS50", "JS60", "Myli"], disponibilidade: "consultar", prazo: "24–48 h", preco: null, foto: null },
    { ref: null, nome: "Farol dianteiro", estado: "nova", origem: "Original Ligier", categoria: "iluminacao", compativel: ["Myli"], disponibilidade: "sob-encomenda", prazo: "3–5 dias úteis", preco: null, foto: null },
    { ref: null, nome: "Espelho retrovisor exterior", estado: "nova", origem: "Original Ligier", categoria: "carrocaria", compativel: ["JS50", "JS60"], disponibilidade: "sob-encomenda", prazo: "3–5 dias úteis", preco: null, foto: null },
    { ref: null, nome: "Escovas limpa para-brisas", estado: "nova", origem: "Original Ligier", categoria: "manutencao", compativel: ["JS50", "JS60", "Myli"], disponibilidade: "em-stock", prazo: "Imediato", preco: null, foto: null },
    { ref: null, nome: "Tapetes de borracha", estado: "nova", origem: "Original Ligier", categoria: "interior", compativel: ["Myli"], disponibilidade: "sob-encomenda", prazo: "3–5 dias úteis", preco: null, foto: null },
    { ref: null, nome: "Porta dianteira esquerda", estado: "usada", origem: "Usada selecionada", categoria: "carrocaria", compativel: ["JS50"], disponibilidade: "consultar", prazo: "Consultar", preco: null, foto: null },
    { ref: null, nome: "Farolim traseiro", estado: "usada", origem: "Usada selecionada", categoria: "iluminacao", compativel: ["JS60"], disponibilidade: "consultar", prazo: "Consultar", preco: null, foto: null },
    { ref: null, nome: "Jante de liga leve", estado: "usada", origem: "Usada selecionada", categoria: "rodas", compativel: ["JS50", "JS60"], disponibilidade: "consultar", prazo: "Consultar", preco: null, foto: null },
    { ref: null, nome: "Motor de arranque", estado: "usada", origem: "Usada selecionada", categoria: "eletrica", compativel: ["Multimarca"], disponibilidade: "consultar", prazo: "Consultar", preco: null, foto: null }
  ]
};
