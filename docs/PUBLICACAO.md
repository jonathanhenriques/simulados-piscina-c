# Publicação

O fluxo **Publicar no GitHub Pages** testa e monta o site estático após cada push para `main`. Nas configurações do repositório, a fonte do Pages deve estar em **GitHub Actions**. Acompanhe o resultado pela aba **Actions**. O endereço público é disponibilizado após o primeiro deploy bem-sucedido. [Configuração da publicação pelo GitHub Actions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Prévia local

Com Node.js 24, npm e Python 3.10 ou mais recente, rode na raiz do repositório.

```sh
npm ci
npm test
npm run build
python3 -m http.server 8761 --bind 127.0.0.1 --directory dist
```

Abra `http://127.0.0.1:8761/`. O build gera enunciados, casos de teste e perfis de prova do mesmo catálogo usado pelo Linux. Para testar o terminal, rode `make test`.

## Hospedagem

No plano gratuito, o GitHub Pages hospeda sites de repositórios públicos. O site pode ter até 1 GB e há um limite flexível de 100 GB de banda mensal. A primeira correção baixa cerca de 26 MiB de compilador compactado. A compilação, os testes e o armazenamento da sessão rodam no dispositivo de cada aluno. Assim, sessões simultâneas compartilham a banda da hospedagem, e cada dispositivo executa seu próprio código. [Disponibilidade do Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [Limites do Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

Se a distribuição do compilador atingir os limites do Pages, o mesmo build pode ser hospedado no Cloudflare Pages. O limite de 25 MiB é por arquivo. A maior peça do compilador compactado tem cerca de 22 MiB. [Limites do Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/)
