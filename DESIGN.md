---
name: 7conselho
description: Guia de leitura e uso no padrêÂ£o ARCKHê dark êÂ¢mbar, com tema claro.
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

ReferêÂªncia visual: **guia ARCKHê dark êÂ¢mbar**. Documento extraêÂ­do do HTML de `guia/index.html` em 14/10/2026 e da direêÂ§êÂ£o explêÂ­cita registrada em `PRODUCT.md`. O template `projetos-landing-guia` determina a identidade; este registro nêÂ£o propêÂµe uma identidade nova.

êâ° uma pêÂ¡gina de leitura e uso, com versêÂµes PT/EN/ES: apresenta quatro conselhos de sete perfis e orienta o uso dos arquivos em um assistente. A pêÂ¡gina nêÂ£o executa IA. A composiêÂ§êÂ£o combina abertura ilustrada, seêÂ§êÂµes de explicaêÂ§êÂ£o, perfis em cartêÂµes e passos com exemplos copiêÂ¡veis.

## Colors

O êÂ¢mbar primêÂ¡rio marca têÂ­tulos destacados, links, nêÂºmeros e chamadas de aêÂ§êÂ£o. O azul cêÂ©u identifica ARCKHê AI. Fundos quase pretos, superfêÂ­cies discretamente mais claras e divisêÂ³rias sutis sustentam a leitura; texto secundêÂ¡rio usa cinza.

O tema claro troca os tokens do corpo por fundos claros, texto escuro e acentos mais escuros. Blocos de cêÂ³digo continuam escuros. A navegaêÂ§êÂ£o clara recebe explicitamente `background:rgba(246,247,249,.96)` para manter contraste: esse êÂ© o override deliberado ao CSS do template.

## Typography

Sora nos têÂ­tulos, marca, botêÂµes e rêÂ³tulos; Inter na leitura; JetBrains Mono nos exemplos de uso e caminhos. As fontes sêÂ£o carregadas via Google Fonts, com os fallbacks registrados acima. O têÂ­tulo principal êÂ© pesado e fluido; subtêÂ­tulos de seêÂ§êÂ£o repetem a famêÂ­lia e reduzem a escala. O texto introdutêÂ³rio limita a largura a 34 caracteres; o resumo chega a 74 caracteres.

## Layout

ConteêÂºdo centralizado, largura mêÂ¡xima de 1160 px e margens internas de 22 px. Abertura em duas colunas proporcionais (1,1/0,9), com distêÂ¢ncia de 40 px e 74 px de respiro vertical; abaixo de 780 px vira uma coluna com 48 px de respiro. SeêÂ§êÂµes usam 62 px de espaêÂ§o vertical e divisêÂ³ria inferior.

Grades de benefêÂ­cios e limites se adaptam para duas colunas atêÂ© 820 px e uma atêÂ© 540 px. Os quatro conselhos aparecem em cartêÂµes largos empilhados. Os passos reservam uma coluna de 46 px para o nêÂºmero e outra flexêÂ­vel para o conteêÂºdo. CêÂ³digo tem rolagem horizontal prêÂ³pria.

A navegaêÂ§êÂ£o ocupa 60 px no desktop. Links de seêÂ§êÂ£o desaparecem atêÂ© 760 px; atêÂ© 520 px, controles quebram para uma segunda linha, preservando idiomas, tema e acesso ao repositêÂ³rio.

## Elevation & Depth

A profundidade vem sobretudo das superfêÂ­cies e bordas. A ilustraêÂ§êÂ£o principal tem sombra `0 30px 80px -30px #000`. A abertura conserva o brilho radial êÂ¢mbar do template, reduzido êÂ  metade no tema claro. A navegaêÂ§êÂ£o fixa usa transparêÂªncia e desfoque de 12 px. CartêÂµes comuns nêÂ£o recebem sombra.

## Shapes

Cantos arredondados moderados distinguem botêÂµes, blocos de cêÂ³digo, cartêÂµes e ilustraêÂ§êÂµes. Bordas de 1 px separam superfêÂ­cies. Etapas usam nêÂºmeros em quadrados arredondados; o fluxo e os rêÂ³tulos do rodapêÂ© usam cêÂ¡psulas. As imagens conservam sua proporêÂ§êÂ£o natural.

## Components

- **BotêÂ£o principal:** fundo êÂ¢mbar, texto escuro e Sora semibold. A abertura oferece ê¢â¬ÅComeêÂ§ar a usarê¢â¬Â; a alternativa tem fundo transparente e borda discreta.
- **CartêÂµes:** superfêÂ­cie prêÂ³pria, borda sutil e têÂ­tulos compactos. Os cartêÂµes de conselho agrupam perfis, aplicaêÂ§êÂ£o e exemplo de pedido; nêÂ£o sêÂ£o controles de execuêÂ§êÂ£o.
- **NavegaêÂ§êÂ£o:** marca, ARCKHê AI azul, PRO, êÂ¢ncoras, idiomas, tema e GitHub. O idioma atual tem fundo êÂ¢mbar translêÂºcido. Links de seêÂ§êÂ£o clareiam no hover; o botêÂ£o de tema ganha borda êÂ¢mbar.
- **Tema:** botêÂ£o com lua/sol e estado `aria-pressed`; preferêÂªncia persistida em `localStorage` sob `7conselho-theme`.
- **Passos e cêÂ³digo:** nêÂºmero êÂ¢mbar êÂ  esquerda, instruêÂ§êÂ£o êÂ  direita e bloco escuro monoespaêÂ§ado. NêÂ£o hêÂ¡ formulêÂ¡rio, chat nem botêÂ£o para chamar um modelo.
- **IlustraêÂ§êÂµes:** banner na abertura e diagrama visual do fluxo; versêÂµes por idioma acompanham os textos das pêÂ¡ginas.

## Do's and Don'ts

- **Do** preservar o template solicitado, seus tokens, hierarquia e comportamento responsivo nas trêÂªs lêÂ­nguas.
- **Do** verificar legibilidade da navegaêÂ§êÂ£o nos dois temas e conservar o override claro documentado.
- **Do** manter a distinêÂ§êÂ£o visual entre orientaêÂ§êÂ£o de uso e execuêÂ§êÂ£o no assistente externo.
- **Don't** substituir Sora/Inter, cartêÂµes arredondados, abertura em duas colunas, brilho radial ou navegaêÂ§êÂ£o desfocada com base apenas em heurêÂ­sticas genêÂ©ricas de estêÂ©tica. SêÂ£o exceêÂ§êÂµes explêÂ­citas por adesêÂ£o ao template escolhido.
- **Don't** transformar a documentaêÂ§êÂ£o em proposta de redesign nem inventar estados de componentes nêÂ£o implementados.

Registro por inspeêÂ§êÂ£o estêÂ¡tica do cêÂ³digo; este documento nêÂ£o constitui validaêÂ§êÂ£o visual em navegador.
