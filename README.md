# Git e GitHub no mercado financeiro

Laboratório do canal **Onde o Capital encontra o Código**. Uma carteira com 22% de exposição a um emissor entra em alerta quando o limite cai de 25% para 20%. O exemplo acompanha a regra, os testes e a revisão de uma mudança de código. Todo o cenário usa dados fictícios.

- [Abrir o pull request do vídeo](https://github.com/MolinaGG/git-risco-mercado-financeiro/pull/1)
- [Baixar o guia em PDF](docs/guia-git-risco.pdf)

## Execute o exemplo

Use Git e Python 3.10 ou mais recente. Os comandos funcionam com a biblioteca padrão do Python.

```bash
git clone https://github.com/MolinaGG/git-risco-mercado-financeiro.git
cd git-risco-mercado-financeiro
python teste_risco.py
python simular_impacto.py
```

O primeiro comando Python testa o limite da branch atual. O segundo aplica os dois limites à **mesma base fictícia** e mostra as carteiras que mudam. Na `main`, a regra ainda usa 25%. O [pull request](https://github.com/MolinaGG/git-risco-mercado-financeiro/pull/1) propõe 20% e atualiza os testes de fronteira.

| Carteira | Exposição | Limite de 25% | Limite de 20% |
| --- | ---: | --- | --- |
| A | 19,9% | Dentro | Dentro |
| B | 20% | Dentro | **Alerta** |
| C | 22% | Dentro | **Alerta** |
| D | 26% | Alerta | Alerta |

## Faça a revisão pelo Git

```bash
git diff main...origin/risco/limite-20 -- risco.py teste_risco.py
git switch --track origin/risco/limite-20
python teste_risco.py
```

1. No diff, confira qual parâmetro muda e qual operador faz a comparação.
2. Rode o teste e confirme o que acontece com 19,9%, 20%, 22% e exposição ausente.
3. No PR, procure motivo, efeito esperado e evidência. Grave a sua própria conclusão da revisão em uma nota local.

## Faça o exercício na sua própria branch

```bash
git switch main
git switch -c minha-revisao
```

Troque o limite de 25 para 20 em `risco.py`. Atualize os testes, rode os comandos Python acima e siga o fluxo de registro:

```bash
git status --short
git diff
git add risco.py teste_risco.py
git diff --staged
git commit -m "Reduz limite de 25% para 20%"
```

Se quiser praticar o envio, faça um fork do repositório na sua conta e configure o seu fork como remoto para a branch do exercício.

## Arquivos

- `risco.py` — regra de classificação por emissor.
- `teste_risco.py` — quatro casos, incluindo o limite exato e dado ausente.
- `carteiras.csv` e `simular_impacto.py` — comparação com as mesmas quatro carteiras.
- `.github/pull_request_template.md` — base para registrar o motivo, os testes e o impacto.

Em um projeto de trabalho, use os ambientes e os repositórios autorizados pela empresa. A classificação deste exemplo é só um exercício de revisão de código.

Referências: [Pro Git em português](https://git-scm.com/book/pt-br) · [GitHub Docs para revisão de pull requests](https://docs.github.com/pt/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request).
