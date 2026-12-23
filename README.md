# Portfólio — Lino Alfredo Nhabombe

Website estático em português, sem dependências de execução. O conteúdo foi organizado a partir da apresentação e do CV fornecidos. A linguagem visual usa azul-escuro, verde-água, navegação lateral e composição inspirada na referência de Brittany Chiang.

## Abrir localmente

Abra `dist/index.html` directamente no navegador, ou execute `python -m http.server 4173 --directory dist` nesta pasta e visite `http://localhost:4173`.

## Cloudflare Pages

Em **Workers & Pages**, crie um projecto **Pages** com integração Git e seleccione o repositório `BinaryTerror/linoalfredonhabombe`. Use estes valores na configuração:

| Opção | Valor |
| --- | --- |
| Branch de produção | `main` |
| Preset de framework | Nenhum |
| Comando de build | `exit 0` |
| Directório de saída | `dist` |
| Directório raiz | Raiz do repositório (valor predefinido) |

O directório `dist` já contém os ficheiros que o Pages publica. Consulte o [guia de HTML estático do Cloudflare Pages](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/).

## Editar

- `dist/index.html`: conteúdo, contactos e projectos.
- `dist/styles.css`: estilos e adaptações para telemóvel.
- `dist/app.js`: navegação activa e iluminação subtil que acompanha o cursor.
- `dist/assets/CV-Lino-Alfredo-Nhabombe.pdf`: currículo para download.

As miniaturas dos projectos são ilustrações em CSS/SVG, não capturas das aplicações. Só o projecto com URL fornecido no CV tem ligação directa ao repositório. Email e GitHub usam os contactos fornecidos.
