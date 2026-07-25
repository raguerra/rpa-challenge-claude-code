🌎 **Idioma:** [English](README.md) · **Português**

# RPA Challenge — Python + Playwright (e uma comparação honesta com UiPath)

Solução do [RPA Challenge](https://rpachallenge.com/) em **Python + Playwright**, feita para ser
robusta ao truque do desafio: a **posição** dos campos embaralha a cada rodada, então o robô
localiza cada input pelo **rótulo** (o que é estável), nunca pela posição (o que se move).

> **De onde veio a ideia:** vi o [post do Nandan Mullakara](https://www.linkedin.com/in/nandanmullakara/)
> mostrando o Claude Code resolver o RPA Challenge e migrando o conceito de RPA tradicional para
> *"coded automation"*. Concordo com a tese — mas quis fazer o que faltava: **entregar o código
> aberto, rodável, e somar a visão de quem construiu 50+ automações em RPA de verdade.** Menos
> "olha que incrível", mais "aqui está, rode você mesmo".

---

## O que este repositório faz

1. Baixa o `challenge.xlsx` direto do site (10 registros).
2. Clica em **Start**.
3. Para cada registro, preenche os 7 campos **localizando pelo rótulo** e clica em **Submit**.
4. Ao fim das 10 rodadas, imprime a taxa de sucesso e o tempo.

### A parte que importa (o seletor)

```python
# Robusto ao embaralhamento: ancore no rótulo, não na posição.
field = page.locator(f'xpath=//label[normalize-space(.)="{label}"]/following-sibling::input')
```

Detalhes de praticante (achados ao inspecionar os dados reais, não no chute):

- A planilha traz **10 registros reais**, mas a folha vem com **muitas linhas vazias** no fim
  (a leitura filtra as vazias). Ainda assim, o robô **para quando o formulário some** — sem cravar
  "10" no código.
- O **telefone** vem como **número** na planilha; normalizamos para texto (senão viraria `123.0`).
- Há uma **coluna vazia no fim** (cabeçalho nulo) — filtramos.

É esse tipo de detalhe que separa automação de demo de automação de produção.

---

## Como rodar

```bash
pip install -r requirements.txt
playwright install chromium
python rpa_challenge.py
```

(Para rodar sem abrir janela: `solve(headless=True)`.)

---

## 📄 Documentação (PDD & SDD)

Porque automação de verdade não é só o script — é a disciplina em volta dele. Este repo inclui a
documentação no padrão que eu usava em projetos corporativos de RPA:

- **[PDD — Documento de Definição de Processo](docs/PDD-RPA-Challenge.pdf)** — o processo AS-IS/TO-BE,
  regras de negócio, exceções e critérios de aceite.
- **[SDD — Documento de Desenho de Solução](docs/SDD-RPA-Challenge.pdf)** — arquitetura, componentes,
  a estratégia de seletores, tratamento de erros e riscos.

---

## 🔍 Claude Code × UiPath — a comparação honesta

Quando era Consultor de Soluções Digitais na Capgemini, tínhamos um treinamento de RPA da própria
empresa, a Automation Academy, onde tive o prazer de ser mentor de vários profissionais que queriam
aprender ou migrar para RPA. Apesar de a empresa ter os passos do treinamento (algo que vinha direto
da Capgemini University), eu gostava de passar o [RPA Challenge](https://rpachallenge.com/) como
desafio final.

Eu mesmo já fiz esse desafio tanto com UiPath quanto com a v11 do Automation Anywhere. E lembro muito
bem como o "maior" desafio era ajustar os seletores. Na verdade, até hoje, no RPA tradicional, ajustar
seletor — seja para aplicação web ou desktop — é o maior incômodo. Desde que comecei, o RPA sofreu
grandes mudanças. Dias atrás o n8n lançou uma versão que permite automatizar tarefas no SAP; isso me
fez lembrar dos projetos onde a gente não podia usar script no SAP e tudo era feito por reconhecimento
de imagem e teclas de atalho.

Nesses dias vi um post sobre o RPA Challenge e quis fazer algo parecido. Pedi ao Claude Code uma
automação que terminasse o desafio. Não precisei de prompts elaborados: passei o link, descrevi o
desafio e pedi para ele criar a automação. Resultado: terminou na primeira tentativa, com 100% de acerto.

Não estou dizendo que ferramentas como o UiPath vão morrer, mas a questão é que a IA acelerou (e muito)
o processo de automação. Hoje, pelo Claude Code, você pode ler os arquivos do UiPath e encontrar erros
que antes levavam horas. Hoje, com ferramentas como o Playwright, dá para mapear o processo e
automatizá-lo criando RPAs em Python.

E as próprias ferramentas já estão embarcando IA. O próprio UiPath cria assigns complexos a partir de um
prompt. O RPA não vai deixar de existir — até porque nem toda solução precisa de IA —, mas a IA acelerou
e vai acelerar ainda mais a entrega de RPAs, com mais agilidade e assertividade.

Outro ponto importante é a documentação. Todo ajuste que impacta o robô deveria ser documentado e, na
correria do dia a dia, muitos RPAs ficavam com a documentação desatualizada. Com o Claude Code lendo o
código do RPA, atualizar a documentação virou coisa de minutos — às vezes segundos.

Minha comparação:

| Dimensão | UiPath (RPA tradicional) | Claude Code (coded automation) |
|---|---|---|
| Primeira versão | Rápida para fluxos simples (visual, arrastar-e-soltar) | Muito rápida: descrevo a intenção, ele planeja, testa e itera sozinho |
| Curva de entrada | Baixa (low-code) | Exige saber **ler e revisar** código |
| Robustez a mudança de UI | Seletores frágeis; quebra e pede manutenção constante | Localização semântica/por rótulo tende a adaptar melhor |
| Manutenção & versionamento | Difícil (XAML não gera diff legível) | Git puro: PRs, diffs, testes — engenharia de verdade |
| Custo | Licença por robô (pesa em escala) | Custo de execução/tokens (variável, mas sem licença por bot) |
| Governança & orquestração | **Orchestrator maduro** (filas, SLAs, credenciais, monitoramento) | Ainda incipiente — você monta os *guardrails* |
| Legado (mainframe, SAP, desktop) | **Forte** | Fraco — aqui o RPA continua necessário |
| Web & API | Bom | **Excelente** (Playwright/MCP) |

### Minha leitura, como quem veio do RPA

- **Web/API →** vale mover para *coded automation* com guardrails. Foi exatamente o caso deste desafio.
- **Legado (mainframe/SAP/desktop) →** RPA/low-code ainda ganha. Não force IA onde não cabe.
- **Governança em escala →** o Orchestrator do UiPath ainda é uma vantagem real (filas, SLAs, credenciais).
- **O que decide não é a ferramenta, é quem entende** especificação, arquitetura e guardrails.
  Sem isso, IA vira *slop* — e slop com acesso a sistemas é perigoso.

> **Número real:** aqui o preenchimento das 10 rodadas levou **~1,0 s** (tempo de parede, com a
> janela aberta), com **100% de acerto**.
>
> ⚠️ Honestidade: o timer "em ms" que o site exibe é uma **métrica gamificada do próprio desafio**,
> medida de outro jeito — não é o tempo de execução do robô. Comparar "9ms" com segundos de
> parede é comparar coisas diferentes. O ponto aqui não é bater recorde de ms, é a **robustez**:
> zero dependência de posição, e o mesmo código passa mesmo com os campos embaralhados.

---

## Créditos

- Desafio: [rpachallenge.com](https://rpachallenge.com/)
- Inspiração: post do **Nandan Mullakara** sobre Claude Code e coded automation.
- Autor: **Rafael de Andrade Guerra** — RPA & AI Automation · [linkedin.com/in/guerraraffa](https://www.linkedin.com/in/guerraraffa/)

## Licença

[MIT](LICENSE) © 2026 Rafael de Andrade Guerra
