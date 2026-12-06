# Publicação

O fluxo **Publicar no GitHub Pages** testa e monta o site estático após cada push para `main`. Nas configurações do repositório, a fonte do Pages deve estar em **GitHub Actions**. Acompanhe o resultado pela aba **Actions**. O endereço público é disponibilizado após o primeiro deploy bem-sucedido. [Configuração da publicação pelo GitHub Actions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Atualizar a PWA e o pacote Linux

1. Cadastre os desafios no catálogo compartilhado. Gere as listas com `make catalogo` e valide o simulador com `make test` e `npm test`.
2. Faça o push da versão validada para `main`. Acompanhe **Publicar Mergulho C no GitHub Pages** em **Actions** e confira se o site serve o catálogo do commit publicado.
3. Monte o pacote Linux com o mesmo código-fonte usando `python3 -B scripts/empacotar_linux.py`. Use o nome `mergulho-c-linux-AAAA-MM-DD-rNN.tar.gz` com a data de publicação. Comece cada dia em `r01` e incremente a revisão a cada pacote publicado no mesmo dia.
4. Extraia o pacote e confira a abertura do simulador e o catálogo. Envie o novo arquivo para a pasta de distribuição do projeto no Google Drive e confirme que aparece com o nome e o tamanho corretos. Depois mova o pacote Linux anterior para a lixeira da pasta de distribuição.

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
