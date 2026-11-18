# 7conselho

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


**[PortuguÃªs](README.md) Â· [English](README.en.md) Â· [EspaÃ±ol](README.es.md)**

[![7conselho](guia/assets/banner.jpg)](https://inematds.github.io/7conselho/guia/)

## O que Ã©

O 7conselho Ã© um kit gratuito de agentes para analisar decisÃµes com quatro conselhos temÃ¡ticos: estratÃ©gia, tecnologia de IA, visÃ£o de futuro e gestÃ£o de negÃ³cios. Serve para criadores, profissionais e gestores que precisam comparar alternativas antes de agir. Cada conselho reÃºne sete perfis de anÃ¡lise e um presidente que organiza pareceres, crÃ­ticas e uma recomendaÃ§Ã£o com condiÃ§Ãµes. Para usar, abra os arquivos em um assistente como Claude Code ou Codex, pela sua assinatura, e descreva a decisÃ£o.

**[Abrir o guia de uso](https://inematds.github.io/7conselho/guia/)**

## Os quatro conselhos

### EstratÃ©gia empreendedora (`original`)

Jeff Bezos, Paul Graham, Alex Hormozi, Gary Vaynerchuk, Dan Martell, Gino Wickman, Warren Buffett.

Comparar opÃ§Ãµes de produto, crescimento, execuÃ§Ã£o e caixa.

### Tecnologia de IA (`ia`)

Andrew Ng, Fei-Fei Li, Andrej Karpathy, Yann LeCun, Geoffrey Hinton, Yoshua Bengio, Demis Hassabis.

Escolher arquitetura, avaliar protÃ³tipos e planejar adoÃ§Ã£o de IA.

### VisÃ£o de futuro (`futuro`)

Amy Webb, Jane McGonigal, Kevin Kelly, Ray Kurzweil, Peter Diamandis, Yuval Noah Harari, Donella Meadows.

Explorar cenÃ¡rios, sinais de mudanÃ§a e decisÃµes robustas Ã  incerteza.

### GestÃ£o de negÃ³cios (`gestao`)

Peter Drucker, W. Edwards Deming, Michael Porter, Clayton Christensen, Jim Collins, Amy Edmondson, Andy Grove.

Decidir sobre estratÃ©gia, qualidade, equipes e execuÃ§Ã£o empresarial.

## Usar agora

Baixe o projeto, abra a pasta no assistente e envie:

```text
Leia skills/7conselho/SKILL.md e conduza o conselho ia.
Minha decisÃ£o Ã©: [descreva o caso].
```

Troque `ia` por `original`, `futuro` ou `gestao`. Preencha [o briefing](templates/briefing.md) com alternativas, evidÃªncias, orÃ§amento, prazo e critÃ©rios de sucesso.

A fonte Ãºnica da skill fica em `skills/7conselho/`. As pastas `.agents/skills/` e `.claude/skills/` apontam para ela. Se o ambiente nÃ£o reconhecer esses atalhos, o pedido explÃ­cito para ler o arquivo acima funciona sem instalaÃ§Ã£o global.

## Como funciona

1. O presidente seleciona o conselho e congela o briefing.
2. Cada perfil prepara seu parecer; subagentes, quando disponÃ­veis e autorizados, recebem contextos separados.
3. Os perfis criticam as alternativas e a prÃ³pria preferÃªncia.
4. Votam novamente; o presidente registra divergÃªncias, condiÃ§Ãµes e prÃ³ximo experimento.

Sem subagentes, a sessÃ£o deve declarar que as perspectivas foram simuladas por um Ãºnico agente. NÃ£o chamar essa simulaÃ§Ã£o de pareceres independentes.

## Entregas e limites

A sessÃ£o gera `briefing.md`, `rodada-1.md`, `rodada-2.md`, `rodada-3.md` e `relatorio.md` em uma pasta prÃ³pria dentro de `sessoes/`. Essa pasta Ã© ignorada pelo Git para evitar publicar decisÃµes privadas.

Os nomes sÃ£o inspiraÃ§Ãµes temÃ¡ticas. As pessoas reais nÃ£o participam nem endossam os pareceres. Os 21 novos perfis tÃªm referÃªncias pÃºblicas iniciais; as perguntas e os mÃ©todos de anÃ¡lise sÃ£o autorais, sem promessa de reproduzir a obra completa dos especialistas. Os sete perfis originais partem do briefing do usuÃ¡rio.

Notas nÃ£o sÃ£o probabilidades. O conselho pode se abster, pedir dados ou recomendar adiar. NÃ£o executa aÃ§Ãµes de negÃ³cio automaticamente.

VersÃ£o 0.2.0: quatro conselhos e 28 perfis. Guia e README em PT/EN/ES; agentes e briefing em portuguÃªs. A pÃ¡gina nÃ£o executa IA. Painel de histÃ³rico, exportaÃ§Ã£o PDF e acervo aprofundado por especialista sÃ£o evoluÃ§Ãµes futuras.

## VerificaÃ§Ã£o

```bash
python3 tools/validar.py
```

O validador confere composiÃ§Ã£o dos conselhos, arquivos, referÃªncias locais, idiomas e recursos do guia. Isso nÃ£o mede a qualidade das decisÃµes: um piloto com dados reais continua necessÃ¡rio.

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>