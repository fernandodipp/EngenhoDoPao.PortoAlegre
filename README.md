# Engenho do Pão — site

Protótipo do site da padaria **Engenho do Pão** (Praça Lima Duarte, Chácara das Pedras, Porto Alegre).

- `site/`: o site publicado (HTML, CSS e JS estáticos, sem build).
- `docs/projeto-site/`: diagnóstico, identidade, conteúdo, arquitetura e testes (fases A–F).
- `.github/workflows/pages.yml`: publica `site/` no GitHub Pages a cada push na `main` (prévia; desligar quando o domínio oficial estiver no ar).

## Publicação oficial (Cloudflare Pages)

- Endereço: https://www.engenhodopao.com.br/
- Projeto Pages ligado a este repositório, ramo `main`, sem comando de build, pasta de saída `site`.
- Primeiro adicionar o domínio no painel do Pages; depois criar na Locaweb o CNAME `www` para `<projeto>.pages.dev`.
- **Não alterar os registros MX e SPF** (e-mail da padaria na Locaweb).
- Não ligar Web Analytics nem Rocket Loader: a política de privacidade diz que não há análise, e a CSP bloqueia scripts de fora.

Medição (preparada, ainda sem ferramenta): os links do iFood têm `data-evento="clique-ifood"` e os do WhatsApp (`wa.me`) têm `data-evento="clique-whatsapp"`.

Para ver localmente: `cd site && python3 -m http.server 8000` e abra http://localhost:8000.

Desenvolvido por [Fernando Dipp](https://fernandodipp.pages.dev/).
