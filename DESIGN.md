---
name: 7conselho
description: Guia de leitura e uso no padrÃ£o ARCKHÉ dark Ã¢mbar, com tema claro.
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

ReferÃªncia visual: **guia ARCKHÉ dark Ã¢mbar**. Documento extraÃ­do do HTML de `guia/index.html` em 14/10/2026 e da direÃ§Ã£o explÃ­cita registrada em `PRODUCT.md`. O template `projetos-landing-guia` determina a identidade; este registro nÃ£o propÃµe uma identidade nova.

Ã‰ uma pÃ¡gina de leitura e uso, com versÃµes PT/EN/ES: apresenta quatro conselhos de sete perfis e orienta o uso dos arquivos em um assistente. A pÃ¡gina nÃ£o executa IA. A composiÃ§Ã£o combina abertura ilustrada, seÃ§Ãµes de explicaÃ§Ã£o, perfis em cartÃµes e passos com exemplos copiÃ¡veis.

## Colors

O Ã¢mbar primÃ¡rio marca tÃ­tulos destacados, links, nÃºmeros e chamadas de aÃ§Ã£o. O azul cÃ©u identifica ARCKHÉ AI. Fundos quase pretos, superfÃ­cies discretamente mais claras e divisÃ³rias sutis sustentam a leitura; texto secundÃ¡rio usa cinza.

O tema claro troca os tokens do corpo por fundos claros, texto escuro e acentos mais escuros. Blocos de cÃ³digo continuam escuros. A navegaÃ§Ã£o clara recebe explicitamente `background:rgba(246,247,249,.96)` para manter contraste: esse Ã© o override deliberado ao CSS do template.

## Typography

Sora nos tÃ­tulos, marca, botÃµes e rÃ³tulos; Inter na leitura; JetBrains Mono nos exemplos de uso e caminhos. As fontes sÃ£o carregadas via Google Fonts, com os fallbacks registrados acima. O tÃ­tulo principal Ã© pesado e fluido; subtÃ­tulos de seÃ§Ã£o repetem a famÃ­lia e reduzem a escala. O texto introdutÃ³rio limita a largura a 34 caracteres; o resumo chega a 74 caracteres.

## Layout

ConteÃºdo centralizado, largura mÃ¡xima de 1160 px e margens internas de 22 px. Abertura em duas colunas proporcionais (1,1/0,9), com distÃ¢ncia de 40 px e 74 px de respiro vertical; abaixo de 780 px vira uma coluna com 48 px de respiro. SeÃ§Ãµes usam 62 px de espaÃ§o vertical e divisÃ³ria inferior.

Grades de benefÃ­cios e limites se adaptam para duas colunas atÃ© 820 px e uma atÃ© 540 px. Os quatro conselhos aparecem em cartÃµes largos empilhados. Os passos reservam uma coluna de 46 px para o nÃºmero e outra flexÃ­vel para o conteÃºdo. CÃ³digo tem rolagem horizontal prÃ³pria.

A navegaÃ§Ã£o ocupa 60 px no desktop. Links de seÃ§Ã£o desaparecem atÃ© 760 px; atÃ© 520 px, controles quebram para uma segunda linha, preservando idiomas, tema e acesso ao repositÃ³rio.

## Elevation & Depth

A profundidade vem sobretudo das superfÃ­cies e bordas. A ilustraÃ§Ã£o principal tem sombra `0 30px 80px -30px #000`. A abertura conserva o brilho radial Ã¢mbar do template, reduzido Ã  metade no tema claro. A navegaÃ§Ã£o fixa usa transparÃªncia e desfoque de 12 px. CartÃµes comuns nÃ£o recebem sombra.

## Shapes

Cantos arredondados moderados distinguem botÃµes, blocos de cÃ³digo, cartÃµes e ilustraÃ§Ãµes. Bordas de 1 px separam superfÃ­cies. Etapas usam nÃºmeros em quadrados arredondados; o fluxo e os rÃ³tulos do rodapÃ© usam cÃ¡psulas. As imagens conservam sua proporÃ§Ã£o natural.

## Components

- **BotÃ£o principal:** fundo Ã¢mbar, texto escuro e Sora semibold. A abertura oferece â€œComeÃ§ar a usarâ€; a alternativa tem fundo transparente e borda discreta.
- **CartÃµes:** superfÃ­cie prÃ³pria, borda sutil e tÃ­tulos compactos. Os cartÃµes de conselho agrupam perfis, aplicaÃ§Ã£o e exemplo de pedido; nÃ£o sÃ£o controles de execuÃ§Ã£o.
- **NavegaÃ§Ã£o:** marca, ARCKHÉ AI azul, PRO, Ã¢ncoras, idiomas, tema e GitHub. O idioma atual tem fundo Ã¢mbar translÃºcido. Links de seÃ§Ã£o clareiam no hover; o botÃ£o de tema ganha borda Ã¢mbar.
- **Tema:** botÃ£o com lua/sol e estado `aria-pressed`; preferÃªncia persistida em `localStorage` sob `7conselho-theme`.
- **Passos e cÃ³digo:** nÃºmero Ã¢mbar Ã  esquerda, instruÃ§Ã£o Ã  direita e bloco escuro monoespaÃ§ado. NÃ£o hÃ¡ formulÃ¡rio, chat nem botÃ£o para chamar um modelo.
- **IlustraÃ§Ãµes:** banner na abertura e diagrama visual do fluxo; versÃµes por idioma acompanham os textos das pÃ¡ginas.

## Do's and Don'ts

- **Do** preservar o template solicitado, seus tokens, hierarquia e comportamento responsivo nas trÃªs lÃ­nguas.
- **Do** verificar legibilidade da navegaÃ§Ã£o nos dois temas e conservar o override claro documentado.
- **Do** manter a distinÃ§Ã£o visual entre orientaÃ§Ã£o de uso e execuÃ§Ã£o no assistente externo.
- **Don't** substituir Sora/Inter, cartÃµes arredondados, abertura em duas colunas, brilho radial ou navegaÃ§Ã£o desfocada com base apenas em heurÃ­sticas genÃ©ricas de estÃ©tica. SÃ£o exceÃ§Ãµes explÃ­citas por adesÃ£o ao template escolhido.
- **Don't** transformar a documentaÃ§Ã£o em proposta de redesign nem inventar estados de componentes nÃ£o implementados.

Registro por inspeÃ§Ã£o estÃ¡tica do cÃ³digo; este documento nÃ£o constitui validaÃ§Ã£o visual em navegador.
