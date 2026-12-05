# Casa Leorne · Protótipo do novo site

Protótipo navegável do novo site da [Casa Leorne](https://www.casaleorne.com), concessionário oficial Ligier em Viseu (Rua José Branquinho, 181), preparado pela [Impact Force](https://zazzouneto.github.io/impact-force-site/).

> Protótipo de demonstração. Não é o site oficial da Casa Leorne; preços, fichas técnicas, anúncios e inventário de peças são ilustrativos.

## Conteúdo do site

| Secção | O que mostra |
| --- | --- |
| Início | Gama Ligier em destaque (Myli, JS50, JS60), serviços, campanha de Natal |
| Novos | Só Ligier: Myli, JS50 e JS60, com versões, cores, galeria e test drive |
| Usados | Ligier seminovos e usados (anúncios de exemplo) |
| Peças | Peças novas (catálogo oficial Ligier) e usadas selecionadas, sob encomenda, consulta de stock e prazo reduzido |
| Oficina | Oficina multimarca: manutenção e reparação de quadriciclos de todas as marcas |
| Financiamento, Sobre nós, Contactos | Simulador, história, morada e contactos |

## Ficheiros

| Ficheiro | Para quê |
| --- | --- |
| `index.html` | O protótipo. Usa as imagens de `assets/` e os dados de `data/`. |
| `data/pecas.js` | Inventário de peças (única fonte de dados da secção Peças). |
| `data/pecas-modelo.csv` | Modelo de folha para a loja preencher o inventário completo. |
| `casa-leorne-prototipo-offline.html` | O mesmo protótipo num único ficheiro, com imagens, dados e música embutidos. Funciona sem internet. |
| `assets/casaleorne/` | Fotografias JS50 e JS60, cores, logótipo e selo 100 anos, do site atual da Casa Leorne. |
| `assets/ligier/myli/` | Fotografias do Ligier Myli, do site oficial Ligier. |
| `assets/marcas/` | Logótipo Ligier (site oficial Ligier). |
| `audio/` | Música de Natal (botão “Jingle Bells”). |
| `scripts/` | Lista de imagens, scripts de download, versão offline e importação de peças. |

## Importar o inventário completo de peças

1. Preencha uma cópia de `data/pecas-modelo.csv` (separador `;`, uma linha por peça, modelos compatíveis separados por `|`, preço vazio = “Preço sob consulta”).
2. Corra `python3 scripts/pecas_csv_para_js.py caminho/para/pecas.csv`. O script valida os campos e reescreve `data/pecas.js`.
3. Faça commit. A automação gera de novo a versão offline.

Campos: `ref`, `nome`, `estado` (`nova`/`usada`), `origem`, `categoria`, `compativel`, `disponibilidade` (`sob-encomenda`/`em-stock`/`consultar`), `prazo`, `preco`, `foto`.

## Como as imagens chegam aqui

A automação `.github/workflows/assets.yml` corre no GitHub sempre que o `index.html`, `data/` ou os scripts mudam, em qualquer branch: descarrega as imagens listadas em `scripts/assets.txt`, gera a versão offline e guarda tudo no repositório. Também pode ser corrida à mão em **Actions → Descarregar fotos e gerar versão offline → Run workflow**.

## Ver online

Em **Settings → Pages**, escolha *Deploy from a branch*, ramo `main`, pasta `/ (root)`. O protótipo fica em `https://zazzouneto.github.io/casa-leorne-prototipo/`.
