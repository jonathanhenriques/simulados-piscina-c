# Publicação

O projeto está preparado para o endereço `https://github.com/jonathanhenriques/simulado-piscina-c`. Depois de criar o repositório vazio com esse nome na conta, rode `git push -u origin main` na raiz. O GitHub Actions executará `make test` em Linux nos pushes e pull requests.

## Piloto no GitHub Pages

O primeiro piloto deve testar um exercício de programa, um de função e um caso de timeout. O compilador C e a correção rodam no navegador. O site entrega os arquivos estáticos. Cada pessoa usa o processamento e o armazenamento do próprio dispositivo.

Salve temporariamente apenas o estado da prova em armazenamento local do navegador. Ao abrir, compare o prazo salvo com a hora atual. Apague esse estado ao concluir, encerrar ou reconhecer a expiração. Mantenha a opção de baixar o código antes de encerrar a prova.

O GitHub Pages está disponível no GitHub Free para repositórios públicos. O site publicado pode ter até 1 GB e a banda mensal tem um limite flexível de 100 GB. Meça os bytes transferidos na primeira visita e nas visitas com cache. Meça também a duração da compilação em um computador mais lento. [Disponibilidade do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [Limites do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

Se a distribuição do compilador consumir muita banda, teste Cloudflare Pages. O plano gratuito oferece requisições estáticas ilimitadas e limita cada arquivo a 25 MiB. Um compilador maior exige divisão em arquivos menores ou hospedagem separada do binário. [Preço das requisições estáticas](https://developers.cloudflare.com/pages/functions/pricing/#static-asset-requests) · [Limites do Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/)
