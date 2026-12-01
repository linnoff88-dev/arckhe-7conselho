# 7conselho

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

[![7conselho](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-7conselho/guia/index.html)

## O que é

O 7conselho é um kit gratuito de agentes para analisar decisões com quatro conselhos temáticos: estratégia, tecnologia de IA, visão de futuro e gestão de negócios. Serve para criadores, profissionais e gestores que precisam comparar alternativas antes de agir. Cada conselho reúne sete perfis de análise e um presidente que organiza pareceres, críticas e uma recomendação com condições. Para usar, abra os arquivos em um assistente como Claude Code ou Codex, pela sua assinatura, e descreva a decisão.

**[Abrir o guia de uso](https://linnoff88-dev.github.io/arckhe-7conselho/guia/index.html)**

## Os quatro conselhos

### Estratégia empreendedora (`original`)

Jeff Bezos, Paul Graham, Alex Hormozi, Gary Vaynerchuk, Dan Martell, Gino Wickman, Warren Buffett.

Comparar opções de produto, crescimento, execução e caixa.

### Tecnologia de IA (`ia`)

Andrew Ng, Fei-Fei Li, Andrej Karpathy, Yann LeCun, Geoffrey Hinton, Yoshua Bengio, Demis Hassabis.

Escolher arquitetura, avaliar protótipos e planejar adoção de IA.

### Visão de futuro (`futuro`)

Amy Webb, Jane McGonigal, Kevin Kelly, Ray Kurzweil, Peter Diamandis, Yuval Noah Harari, Donella Meadows.

Explorar cenários, sinais de mudança e decisões robustas à incerteza.

### Gestão de negócios (`gestao`)

Peter Drucker, W. Edwards Deming, Michael Porter, Clayton Christensen, Jim Collins, Amy Edmondson, Andy Grove.

Decidir sobre estratégia, qualidade, equipes e execução empresarial.

## Usar agora

Baixe o projeto, abra a pasta no assistente e envie:

```text
Leia skills/arckhe-7conselho/SKILL.md e conduza o conselho ia.
Minha decisão é: [descreva o caso].
```

Troque `ia` por `original`, `futuro` ou `gestao`. Preencha [o briefing](templates/briefing.md) com alternativas, evidências, orçamento, prazo e critérios de sucesso.

A fonte única da skill fica em `skills/arckhe-7conselho/`. As pastas `.agents/skills/` e `.claude/skills/` apontam para ela. Se o ambiente não reconhecer esses atalhos, o pedido explícito para ler o arquivo acima funciona sem instalação global.

## Como funciona

1. O presidente seleciona o conselho e congela o briefing.
2. Cada perfil prepara seu parecer; subagentes, quando disponíveis e autorizados, recebem contextos separados.
3. Os perfis criticam as alternativas e a própria preferência.
4. Votam novamente; o presidente registra divergências, condições e próximo experimento.

Sem subagentes, a sessão deve declarar que as perspectivas foram simuladas por um único agente. Não chamar essa simulação de pareceres independentes.

## Entregas e limites

A sessão gera `briefing.md`, `rodada-1.md`, `rodada-2.md`, `rodada-3.md` e `relatorio.md` em uma pasta própria dentro de `sessoes/`. Essa pasta é ignorada pelo Git para evitar publicar decisões privadas.

Os nomes são inspirações temáticas. As pessoas reais não participam nem endossam os pareceres. Os 21 novos perfis têm referências públicas iniciais; as perguntas e os métodos de análise são autorais, sem promessa de reproduzir a obra completa dos especialistas. Os sete perfis originais partem do briefing do usuário.

Notas não são probabilidades. O conselho pode se abster, pedir dados ou recomendar adiar. Não executa ações de negócio automaticamente.

Versão 0.2.0: quatro conselhos e 28 perfis. Guia e README em PT/EN/ES; agentes e briefing em português. A página não executa IA. Painel de histórico, exportação PDF e acervo aprofundado por especialista são evoluções futuras.

## Verificação

```bash
python3 tools/validar.py
```

O validador confere composição dos conselhos, arquivos, referências locais, idiomas e recursos do guia. Isso não mede a qualidade das decisões: um piloto com dados reais continua necessário.
