# 7conselho

Leia README.md antes de alterar o projeto. A fonte do agente é skills/arckhe-7conselho/SKILL.md; os perfis ficam em references dentro dessa skill. A composição dos quatro conselhos está em conselhos.json e references/conselhos.md.

Use a assinatura do assistente. Não chamar APIs de modelos nem carregar credenciais. Não apresentar os perfis como especialistas reais ou como uma base documental já pesquisada.

Quando o usuário solicitar uma sessão do conselho, siga a skill. Em ambientes que permitam delegação, essa sessão usa subagentes por perfil, com isolamento na primeira rodada. A criação ou edição do projeto por si só não exige executar uma sessão.

Preserve as divergências e identifique lacunas. Não executar as recomendações de negócio automaticamente. Sessões ficam em sessoes/ e não entram no versionamento por padrão.
