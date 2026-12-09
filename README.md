# wekoda.github.io

Portfólio de Paulo Machado, publicado em https://wekoda.github.io/.

Site estático (HTML, CSS e JS puros), multipágina, com tema claro/escuro e textos em português, inglês e espanhol.

## Como editar

1. Textos, certificações, projetos e trajetória ficam em `tools/data.py`. Textos traduzíveis são listas `[pt, en, es]`.
2. Gere as páginas: `python3 tools/build.py`
3. Imagens ficam em `assets/img/` (`tools/images.py` mostra de onde cada uma saiu).

Os gráficos dos projetos de dados foram extraídos dos próprios notebooks de cada repositório.
