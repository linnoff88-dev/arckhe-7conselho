---
name: 7conselho
description: Guia de leitura e uso no padrão ARCKHÉ AI dark âmbar, com tema claro.
colors:
  primary: "#E2A23B"
  primary-soft: "#f0c070"
  club-sky: "#38bdf8"
  background: "#0c0c10"
  background-secondary: "#14141b"
  card: "#16161e"
  line: "#272730"
  text: "#e9e9ee"
  muted: "#9a9aa6"
  light-background: "#f6f7f9"
  light-card: "#ffffff"
  light-text: "#1a1a22"
  light-muted: "#5b5b68"
  light-primary: "#b9791d"
  light-club-sky: "#0369a1"
typography:
  display:
    fontFamily: "Sora, sans-serif"
    fontSize: "clamp(2.2rem,5vw,3.5rem)"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "-.025em"
  headline:
    fontFamily: "Sora, sans-serif"
    fontSize: "clamp(1.5rem,3.4vw,2.1rem)"
    fontWeight: 800
    lineHeight: 1.15
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "16px"
    lineHeight: 1.65
  code:
    fontFamily: "JetBrains Mono, monospace"
    fontSize: ".86rem"
    lineHeight: 1.6
rounded:
  button: "10px"
  code: "12px"
  card: "14px"
  illustration: "16px"
spacing:
  grid: "16px"
  card: "20px"
  gutter: "22px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "#1a1206"
    rounded: "{rounded.button}"
    padding: ".6em 1.05em"
  card:
    backgroundColor: "{colors.card}"
    rounded: "{rounded.card}"
    padding: "{spacing.card}"
---

# Design System: 7conselho

## Overview

Referência visual: **guia ARCKHÉ AI dark âmbar**. Documento extraído do HTML de `guia/index.html` em 14/10/2026 e da direção explícita registrada em `PRODUCT.md`. O template `projetos-landing-guia` determina a identidade; este registro não propõe uma identidade nova.

É uma página de leitura e uso, com versões PT/EN/ES: apresenta quatro conselhos de sete perfis e orienta o uso dos arquivos em um assistente. A página não executa IA. A composição combina abertura ilustrada, seções de explicação, perfis em cartões e passos com exemplos copiáveis.

## Colors

O âmbar primário marca títulos destacados, links, números e chamadas de ação. O azul céu identifica ARCKHÉ AI.CLUB. Fundos quase pretos, superfícies discretamente mais claras e divisórias sutis sustentam a leitura; texto secundário usa cinza.

O tema claro troca os tokens do corpo por fundos claros, texto escuro e acentos mais escuros. Blocos de código continuam escuros. A navegação clara recebe explicitamente `background:rgba(246,247,249,.96)` para manter contraste: esse é o override deliberado ao CSS do template.

## Typography

Sora nos títulos, marca, botões e rótulos; Inter na leitura; JetBrains Mono nos exemplos de uso e caminhos. As fontes são carregadas via Google Fonts, com os fallbacks registrados acima. O título principal é pesado e fluido; subtítulos de seção repetem a família e reduzem a escala. O texto introdutório limita a largura a 34 caracteres; o resumo chega a 74 caracteres.

## Layout

Conteúdo centralizado, largura máxima de 1160 px e margens internas de 22 px. Abertura em duas colunas proporcionais (1,1/0,9), com distância de 40 px e 74 px de respiro vertical; abaixo de 780 px vira uma coluna com 48 px de respiro. Seções usam 62 px de espaço vertical e divisória inferior.

Grades de benefícios e limites se adaptam para duas colunas até 820 px e uma até 540 px. Os quatro conselhos aparecem em cartões largos empilhados. Os passos reservam uma coluna de 46 px para o número e outra flexível para o conteúdo. Código tem rolagem horizontal própria.

A navegação ocupa 60 px no desktop. Links de seção desaparecem até 760 px; até 520 px, controles quebram para uma segunda linha, preservando idiomas, tema e acesso ao repositório.

## Elevation & Depth

A profundidade vem sobretudo das superfícies e bordas. A ilustração principal tem sombra `0 30px 80px -30px #000`. A abertura conserva o brilho radial âmbar do template, reduzido à metade no tema claro. A navegação fixa usa transparência e desfoque de 12 px. Cartões comuns não recebem sombra.

## Shapes

Cantos arredondados moderados distinguem botões, blocos de código, cartões e ilustrações. Bordas de 1 px separam superfícies. Etapas usam números em quadrados arredondados; o fluxo e os rótulos do rodapé usam cápsulas. As imagens conservam sua proporção natural.

## Components

- **Botão principal:** fundo âmbar, texto escuro e Sora semibold. A abertura oferece “Começar a usar”; a alternativa tem fundo transparente e borda discreta.
- **Cartões:** superfície própria, borda sutil e títulos compactos. Os cartões de conselho agrupam perfis, aplicação e exemplo de pedido; não são controles de execução.
- **Navegação:** marca, ARCKHÉ AI.CLUB azul, PRO, âncoras, idiomas, tema e GitHub. O idioma atual tem fundo âmbar translúcido. Links de seção clareiam no hover; o botão de tema ganha borda âmbar.
- **Tema:** botão com lua/sol e estado `aria-pressed`; preferência persistida em `localStorage` sob `7conselho-theme`.
- **Passos e código:** número âmbar à esquerda, instrução à direita e bloco escuro monoespaçado. Não há formulário, chat nem botão para chamar um modelo.
- **Ilustrações:** banner na abertura e diagrama visual do fluxo; versões por idioma acompanham os textos das páginas.

## Do's and Don'ts

- **Do** preservar o template solicitado, seus tokens, hierarquia e comportamento responsivo nas três línguas.
- **Do** verificar legibilidade da navegação nos dois temas e conservar o override claro documentado.
- **Do** manter a distinção visual entre orientação de uso e execução no assistente externo.
- **Don't** substituir Sora/Inter, cartões arredondados, abertura em duas colunas, brilho radial ou navegação desfocada com base apenas em heurísticas genéricas de estética. São exceções explícitas por adesão ao template escolhido.
- **Don't** transformar a documentação em proposta de redesign nem inventar estados de componentes não implementados.

Registro por inspeção estática do código; este documento não constitui validação visual em navegador.
