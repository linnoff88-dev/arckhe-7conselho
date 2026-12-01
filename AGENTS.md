# 7conselho

Leia README.md antes de alterar o projeto. A fonte do agente é skills/arckhe-7conselho/SKILL.md; os perfis ficam em references dentro dessa skill. A composiçêo dos quatro conselhos está em conselhos.json e references/conselhos.md.

Use a assinatura do assistente. Nêo chamar APIs de modelos nem carregar credenciais. Nêo apresentar os perfis como especialistas reais ou como uma base documental já pesquisada.

Quando o usuário solicitar uma sessêo do conselho, siga a skill. Em ambientes que permitam delegaçêo, essa sessêo usa subagentes por perfil, com isolamento na primeira rodada. A criaçêo ou ediçêo do projeto por si só nêo exige executar uma sessêo.

Preserve as divergências e identifique lacunas. Nêo executar as recomendações de negócio automaticamente. Sessões ficam em sessoes/ e nêo entram no versionamento por padrêo.
