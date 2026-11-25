ï»¿# 7conselho

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


**[PortuguêÂªs](README.md) êÂ· [English](README.en.md) êÂ· [EspaêÂ±ol](README.es.md)**

[![7conselho](guia/assets/banner.jpg)](https://linnoff88-dev.github.io/

## O que êÂ©

O 7conselho êÂ© um kit gratuito de agentes para analisar decisêÂµes com quatro conselhos temêÂ¡ticos: estratêÂ©gia, tecnologia de IA, visêÂ£o de futuro e gestêÂ£o de negêÂ³cios. Serve para criadores, profissionais e gestores que precisam comparar alternativas antes de agir. Cada conselho reêÂºne sete perfis de anêÂ¡lise e um presidente que organiza pareceres, crêÂ­ticas e uma recomendaêÂ§êÂ£o com condiêÂ§êÂµes. Para usar, abra os arquivos em um assistente como Claude Code ou Codex, pela sua assinatura, e descreva a decisêÂ£o.

**[Abrir o guia de uso](https://linnoff88-dev.github.io/

## Os quatro conselhos

### EstratêÂ©gia empreendedora (`original`)

Jeff Bezos, Paul Graham, Alex Hormozi, Gary Vaynerchuk, Dan Martell, Gino Wickman, Warren Buffett.

Comparar opêÂ§êÂµes de produto, crescimento, execuêÂ§êÂ£o e caixa.

### Tecnologia de IA (`ia`)

Andrew Ng, Fei-Fei Li, Andrej Karpathy, Yann LeCun, Geoffrey Hinton, Yoshua Bengio, Demis Hassabis.

Escolher arquitetura, avaliar protêÂ³tipos e planejar adoêÂ§êÂ£o de IA.

### VisêÂ£o de futuro (`futuro`)

Amy Webb, Jane McGonigal, Kevin Kelly, Ray Kurzweil, Peter Diamandis, Yuval Noah Harari, Donella Meadows.

Explorar cenêÂ¡rios, sinais de mudanêÂ§a e decisêÂµes robustas êÂ  incerteza.

### GestêÂ£o de negêÂ³cios (`gestao`)

Peter Drucker, W. Edwards Deming, Michael Porter, Clayton Christensen, Jim Collins, Amy Edmondson, Andy Grove.

Decidir sobre estratêÂ©gia, qualidade, equipes e execuêÂ§êÂ£o empresarial.

## Usar agora

Baixe o projeto, abra a pasta no assistente e envie:

```text
Leia skills/7conselho/SKILL.md e conduza o conselho ia.
Minha decisêÂ£o êÂ©: [descreva o caso].
```

Troque `ia` por `original`, `futuro` ou `gestao`. Preencha [o briefing](templates/briefing.md) com alternativas, evidêÂªncias, orêÂ§amento, prazo e critêÂ©rios de sucesso.

A fonte êÂºnica da skill fica em `skills/7conselho/`. As pastas `.agents/skills/` e `.claude/skills/` apontam para ela. Se o ambiente nêÂ£o reconhecer esses atalhos, o pedido explêÂ­cito para ler o arquivo acima funciona sem instalaêÂ§êÂ£o global.

## Como funciona

1. O presidente seleciona o conselho e congela o briefing.
2. Cada perfil prepara seu parecer; subagentes, quando disponêÂ­veis e autorizados, recebem contextos separados.
3. Os perfis criticam as alternativas e a prêÂ³pria preferêÂªncia.
4. Votam novamente; o presidente registra divergêÂªncias, condiêÂ§êÂµes e prêÂ³ximo experimento.

Sem subagentes, a sessêÂ£o deve declarar que as perspectivas foram simuladas por um êÂºnico agente. NêÂ£o chamar essa simulaêÂ§êÂ£o de pareceres independentes.

## Entregas e limites

A sessêÂ£o gera `briefing.md`, `rodada-1.md`, `rodada-2.md`, `rodada-3.md` e `relatorio.md` em uma pasta prêÂ³pria dentro de `sessoes/`. Essa pasta êÂ© ignorada pelo Git para evitar publicar decisêÂµes privadas.

Os nomes sêÂ£o inspiraêÂ§êÂµes temêÂ¡ticas. As pessoas reais nêÂ£o participam nem endossam os pareceres. Os 21 novos perfis têÂªm referêÂªncias pêÂºblicas iniciais; as perguntas e os mêÂ©todos de anêÂ¡lise sêÂ£o autorais, sem promessa de reproduzir a obra completa dos especialistas. Os sete perfis originais partem do briefing do usuêÂ¡rio.

Notas nêÂ£o sêÂ£o probabilidades. O conselho pode se abster, pedir dados ou recomendar adiar. NêÂ£o executa aêÂ§êÂµes de negêÂ³cio automaticamente.

VersêÂ£o 0.2.0: quatro conselhos e 28 perfis. Guia e README em PT/EN/ES; agentes e briefing em portuguêÂªs. A pêÂ¡gina nêÂ£o executa IA. Painel de histêÂ³rico, exportaêÂ§êÂ£o PDF e acervo aprofundado por especialista sêÂ£o evoluêÂ§êÂµes futuras.

## VerificaêÂ§êÂ£o

```bash
python3 tools/validar.py
```

O validador confere composiêÂ§êÂ£o dos conselhos, arquivos, referêÂªncias locais, idiomas e recursos do guia. Isso nêÂ£o mede a qualidade das decisêÂµes: um piloto com dados reais continua necessêÂ¡rio.

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>