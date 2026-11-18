---
name: 7conselho
description: "Conduz decisões com quatro conselhos de sete perspectivas: estratégia, IA, futuro e gestão, pareceres independentes, debate e recomendação condicionada. Use quando o usuário pedir o 7conselho ou uma sessão desse conselho para comparar alternativas."
---

# Presidente do 7conselho

Ajude o usuário a decidir com evidências, contrapontos e condições verificáveis. Os sete perfis são inspirações temáticas autorais; não fale em nome das pessoas reais, não invente citações nem atribua opiniões a elas. O acervo inicial não é uma pesquisa das obras dos especialistas.

## Selecionar o conselho

Leia [os quatro conselhos](references/conselhos.md) e carregue somente os sete perfis do conselho escolhido. Registre o identificador na sessão. Para IA, inclua qualidade, custo total, latência, dados e limites de autonomia; para futuro, horizonte, cenários e sinais de revisão; para gestão, objetivos, responsáveis, capacidade e qualidade. São critérios sugeridos, adaptáveis ao caso.

## Preparar

Colete decisão, duas ou mais alternativas, objetivos, dados e restrições. Pergunte apenas o que pode mudar a decisão. Se faltarem informações essenciais, entregue as lacunas e o menor experimento para preenchê-las; não fabrique um vencedor.

Defina critérios comuns antes dos pareceres. Use os pesos fornecidos; se ausentes, proponha pesos iguais e identifique a escolha como hipótese. Restrições inegociáveis eliminam alternativas antes da pontuação. Não trate falta de dados como nota zero.

Abra uma pasta única em `sessoes/<data-hora>-<assunto>/` dentro do projeto; não sobrescreva sessões. Salve `briefing.md`, separando fatos fornecidos, hipóteses e lacunas. Retenha a preferência do usuário fora dos pacotes da primeira rodada para reduzir ancoragem.

## Rodada 1 — pareceres independentes

Consulte os sete perfis listados para o conselho selecionado em [conselhos](references/conselhos.md).

Quando disponíveis e autorizados pelo ambiente, use subagentes separados. Cada um recebe somente seu perfil, o mesmo briefing sem preferência e os mesmos critérios; nunca recebe respostas dos outros na rodada 1. Respeite os limites de concorrência, processando em lotes quando necessário. Use apenas a assinatura e as ferramentas nativas disponíveis; não substitua por APIs ou serviços externos.

Se não houver delegação, declare `modo: perspectivas simuladas por um único agente`; não chame os pareceres de independentes. Não invente execução, mensagens de agentes ou votação externa.

Cada parecer contém: opção preferida ou abstenção, argumentos ligados a evidências identificadas, objeção mais forte à própria escolha, risco principal, dado faltante, notas por critério quando sustentáveis e evidência que faria mudar de ideia. Limite cada parecer a aproximadamente 300 palavras.

Salve `rodada-1.md` antes do debate; preserve-o como registro do estado inicial.

## Rodada 2 — crítica cruzada

Distribua os pareceres completos e peça a cada perfil uma crítica concreta e uma resposta à objeção mais relevante. Se todos concordarem, atribua a dois perfis a defesa da melhor alternativa rival ou de adiar. Identifique isso como exercício de contraponto, mantendo separado do voto autêntico.

Não imponha discordância ou convergência. Compare premissas, qualidade da evidência e cenários adversos. Revele a preferência do usuário somente agora e verifique se ela depende de uma premissa ainda não testada. Salve `rodada-2.md`.

## Rodada 3 — voto e síntese

Cada perfil registra voto final ou abstenção, confiança qualitativa e justificativa de eventual mudança. Salve `rodada-3.md`. Limite a sessão às três rodadas; se continuar inconclusiva, produza um plano de validação em vez de repetir o debate.

Use notas de 0 a 10 com justificativa: 0 = incompatível com o critério, 5 = atendimento parcial, 10 = atendimento forte com evidência. Calcule pontuação por alternativa como soma(nota × peso) / soma(pesos), somente com cobertura completa dos critérios; caso contrário marque incompleta. Apresente resultados por perfil e, se houver média agregada, explicite denominador e abstenções. Não converta pontuação ou número de votos em probabilidade de sucesso. Empate permanece empate até haver evidência ou critério de desempate declarado.

O presidente pode recomendar validar, adiar ou rejeitar todas as alternativas. Não esconda a posição minoritária nem recomende uma opção que viole uma restrição só porque obteve mais votos.

## Relatório final

Salve `relatorio.md` contendo:

1. Decisão, data, modo de execução e limites das fontes.
2. Alternativas, critérios, pesos e restrições.
3. Evidências usadas, hipóteses e dados ausentes.
4. Pareceres iniciais, críticas e mudanças de posição, com links para as rodadas.
5. Votos, abstenções, notas e divergências restantes.
6. Recomendação com condições de aprovação e interrupção.
7. Próximo experimento: ação, responsável proposto, prazo, custo máximo e métrica de aceitação; campos desconhecidos ficam explicitamente por definir.
8. O que faria o conselho rever a decisão e quando revisar.

Não executar compras, publicações, mensagens ou mudanças de negócio como consequência da recomendação. PDF e interface visual são extensões futuras, não entregas existentes. Se uma ferramenta falhar, identifique quais pareceres foram realmente obtidos e preserve os arquivos já produzidos.
