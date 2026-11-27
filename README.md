# Casa Leorne · Protótipo do novo site

Protótipo navegável do novo site da [Casa Leorne](https://www.casaleorne.com) (veículos sem carta, Viseu), preparado pela [Impact Force](https://zazzouneto.github.io/impact-force-site/).

> Protótipo de demonstração. Não é o site oficial da Casa Leorne; preços, fichas técnicas e anúncios são ilustrativos.

## Ficheiros

| Ficheiro | Para quê |
| --- | --- |
| `index.html` | O protótipo. Usa as imagens da pasta `assets/`. |
| `casa-leorne-prototipo-offline.html` | O mesmo protótipo num único ficheiro, com todas as imagens embutidas. Funciona sem internet e pode ser enviado por e-mail. |
| `assets/casaleorne/` | Fotografias dos modelos, cores e logótipo, do site atual da Casa Leorne. |
| `assets/marcas/` | Logótipos Ligier (site oficial Ligier) e Microcar (Wikimedia Commons, CC BY-SA 4.0). |
| `scripts/` | Lista de imagens e scripts que as descarregam e geram a versão offline. |

## Como as imagens chegam aqui

A automação `.github/workflows/assets.yml` corre no GitHub sempre que o `index.html` ou os scripts mudam: descarrega as imagens listadas em `scripts/assets.txt`, gera a versão offline e guarda tudo no repositório. Também pode ser corrida à mão em **Actions → Descarregar fotos e gerar versão offline → Run workflow**.

## Ver online

Em **Settings → Pages**, escolha *Deploy from a branch*, ramo `main`, pasta `/ (root)`. O protótipo fica em `https://zazzouneto.github.io/casa-leorne-prototipo/`.
