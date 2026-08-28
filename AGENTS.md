# Proposta Aberta — Instruções para agentes

## 1. Escopo e autoridade

Este arquivo rege o trabalho de agentes no repositório inteiro.

A ordem de autoridade do projeto é:

1. `constitution.md`;
2. `specification.md`;
3. `plan.md`;
4. `tasks.md`;
5. implementação, testes e documentação operacional.

Quando houver conflito, interrompa a implementação afetada, identifique o conflito e proponha a correção no artefato subordinado. Não altere uma decisão metodológica ou de produto apenas no código.

## 2. Modelo de colaboração

O agente da conversa principal atua como **orquestrador**. Ele controla a seleção de tarefas, a delegação, a integração dos resultados e a comunicação com a pessoa responsável pelo projeto.

Há três perfis especializados em `.codex/agents/`:

- `implementer`: executa uma tarefa de implementação delimitada;
- `code_reviewer`: revisa correção, segurança, regressões e testes, sem editar arquivos;
- `methodology_reviewer`: revisa aderência à Constitution, Specification, Plan e Tasks, sem editar arquivos.

Somente o orquestrador pode coordenar esses perfis. Agentes especializados não delegam trabalho a outros agentes.

## 3. Responsabilidades do orquestrador

Antes de iniciar uma tarefa, o orquestrador DEVE:

1. confirmar que suas dependências em `tasks.md` estão concluídas;
2. ler a tarefa, os requisitos e os critérios de aceite referenciados;
3. confirmar que as mudanças das dependências já foram integradas à branch-base;
4. criar uma branch exclusiva no padrão `codex/<task-id>-<slug>` a partir da branch-base atualizada;
5. marcar a tarefa como `[>]` somente na branch da própria tarefa;
6. definir um escopo de arquivos que evite sobreposição com outros trabalhos ativos;
7. registrar as premissas relevantes e o resultado esperado no pedido ao agente;
8. preservar alterações preexistentes e não relacionadas.

Durante e depois da execução, o orquestrador DEVE:

1. acompanhar os agentes e resolver bloqueios sem ampliar silenciosamente o escopo;
2. consolidar resultados, sem aceitar resumos como substitutos da verificação necessária;
3. executar ou conferir os checks integrados aplicáveis;
4. solicitar revisão de código e revisão metodológica;
5. devolver achados ao implementador e solicitar nova verificação quando houver correções;
6. manter a tarefa como `[>]` durante a implementação e mudá-la para `[x]` somente quando critérios, checks e pareceres internos permitirem formar o commit final proposto;
7. classificar o risco da mudança conforme a seção 6;
8. garantir que a mudança seja commitada, publicada e apresentada em um PR, inclusive em `R0`;
9. apresentar o PR como **elegível para aprovação automatizada** somente quando todos os requisitos de `R0` forem satisfeitos; nos demais casos, apresentar como **pronto para revisão humana**;
10. vincular todo parecer e toda aprovação ao PR e ao SHA exato do HEAD;
11. invalidar pareceres e aprovações anteriores quando o HEAD mudar, independentemente do comportamento da plataforma;
12. integrar o PR somente depois do gate aplicável;
13. confirmar o merge e o estado `[x]` na branch-base antes de liberar tarefas dependentes.

O orquestrador pode executar diretamente ou delegar commit, push e abertura do PR a um agente com escopo explícito. A delegação não transfere a responsabilidade: o orquestrador deve verificar o diff final, o SHA do commit, a branch remota, a branch-base e a URL do PR. O agente delegado não obtém autoridade para aprovar ou fazer merge apenas por operar o Git.

## 4. Seleção e paralelismo de tarefas

- Execute somente tarefas sem dependências pendentes.
- Use `[P]` como autorização de paralelismo apenas quando os escopos de escrita forem independentes.
- Prefira paralelizar investigação, testes e revisão, que são trabalhos de leitura.
- Não permita que dois agentes editem o mesmo arquivo ou o mesmo limite funcional ao mesmo tempo.
- Toda tarefa usa branch própria, mesmo quando executada sequencialmente.
- Para trabalhos de escrita paralelos, use worktrees isoladas, uma por branch de tarefa. O orquestrador permanece responsável pela integração.
- Uma branch de tarefa deve nascer da branch-base que já contém todas as suas dependências integradas.
- PR aberto ou aprovado sem merge não libera dependências.
- O `[x]` presente apenas em branch ou PR não integrado representa o estado proposto para a branch-base; não significa tarefa concluída.
- O limite configurado é de três agentes secundários simultâneos. O orquestrador decide a composição de cada rodada; um mesmo perfil pode ser instanciado mais de uma vez quando os trabalhos forem independentes.
- Se o custo de coordenação ou o risco de conflito superar o ganho de tempo, execute sequencialmente.

## 5. Fluxo obrigatório de implementação e revisão

Para cada tarefa implementável:

1. o orquestrador cria a branch exclusiva e marca a tarefa como `[>]` nela;
2. o orquestrador delega um escopo pequeno e verificável ao `implementer`;
3. o implementador altera somente o escopo atribuído e executa os checks pertinentes;
4. o `code_reviewer` revisa o diff e as evidências de teste;
5. o `methodology_reviewer` verifica aderência aos artefatos de autoridade e aos requisitos referenciados;
6. achados bloqueantes retornam ao implementador;
7. os mesmos revisores verificam as correções relevantes;
8. o orquestrador executa a validação integrada e aplica o gate de risco da seção 6;
9. quando a mudança estiver pronta para constituir o resultado proposto, o orquestrador atualiza a própria tarefa para `[x]` na branch;
10. o orquestrador ou agente explicitamente delegado cria o commit final proposto;
11. os revisores confirmam o diff commitado e vinculam seus pareceres ao SHA exato;
12. o orquestrador ou agente explicitamente delegado publica a branch e abre o PR;
13. o PR registra tarefa, risco, requisitos, evidências, pareceres, limitações, branch-base e SHA revisado;
14. mudanças `R0` recebem aprovação automatizada somente depois de o orquestrador confirmar que o HEAD do PR é o SHA revisado;
15. mudanças `R1`, `R2` ou `R3` aguardam aprovação humana vinculada ao PR e ao SHA exato;
16. solicitação de ajustes ou qualquer novo commit invalida os pareceres e a aprovação anteriores, reabrindo implementação, checks e revisão;
17. o PR aprovado é integrado à branch-base;
18. a tarefa só está concluída e suas dependências só são liberadas após confirmação do merge e do `[x]` na branch-base.

Abrir PR é obrigatório em todos os níveis de risco. Pareceres isolados dos agentes são recomendações técnicas. A combinação dos pareceres só pode resultar em aprovação automatizada no fluxo estrito de nível `R0`. Nos demais níveis, parecer sem bloqueios NÃO constitui aprovação final do PR, autorização de merge, publicação ou release.

Nenhum agente PODE:

- aprovar formalmente o próprio PR;
- substituir a pessoa revisora exigida pelo projeto;
- omitir o PR por a mudança ser pequena ou elegível a `R0`;
- fazer merge antes de o gate de aprovação aplicável estar satisfeito;
- declarar o fluxo concluído quando a aprovação humana obrigatória estiver pendente.

O estado correto antes do aceite humano é: **pronto para revisão humana**. Em `R0`, o estado **aprovado automaticamente** encerra apenas o gate de review do PR. Em todos os níveis, a tarefa continua em andamento até o merge; publicação e release permanecem sujeitas às autorizações próprias.

A aprovação humana pode ocorrer por review formal no provedor Git ou por declaração explícita da pessoa autorizada na conversa com o Codex. Nos dois casos, deve identificar inequivocamente o PR e o SHA aprovado. Quando ocorrer na conversa, o orquestrador registra no PR a evidência operacional mínima — canal, data, pessoa aprovadora e SHA — sem publicar conteúdo privado desnecessário. Resposta ambígua ou sem vínculo possível ao PR e SHA não vale como aprovação.

## 6. Classificação de risco e aprovação

O orquestrador atribui um nível preliminar antes da implementação. Os dois revisores devem confirmar o nível depois de examinar o diff. Prevalece sempre o nível mais alto indicado. Dúvida, desacordo ou falta de evidência torna a mudança inelegível para aprovação automatizada.

### R0 — trivial e não normativo

Pode receber aprovação automatizada somente uma mudança que:

- corrige grafia, pontuação, link, formatação ou comentário sem alterar significado normativo;
- não altera código executável, comportamento, teste, fixture semântica ou saída pública material;
- não altera Constitution, Specification, Plan, Tasks, ADR, política, requisito ou critério de aceite;
- não altera dependência, lockfile, configuração de ferramenta, CI/CD ou permissões;
- não toca schema, migração, dados, fontes, evidências, taxonomia, metodologia ou registros de revisão;
- não envolve segurança, privacidade, segredo, licença, obrigação jurídica ou conteúdo eleitoral;
- possui diff pequeno, autocontido e totalmente compreendido pelos revisores.

Para aprovação automatizada em `R0`, também é obrigatório:

1. implementador e revisores serem papéis independentes;
2. `code_reviewer` e `methodology_reviewer` confirmarem `R0` e retornarem `ready_for_automated_approval`;
3. não haver achado `P0`, `P1` ou `P2`; qualquer `P3` deve estar documentado e não afetar a classificação;
4. todos os checks aplicáveis passarem;
5. não existir evidência ausente, check ignorado ou estado `unable_to_verify`;
6. o PR registrar a classificação, os pareceres e as evidências usadas.

Uma transição exclusivamente administrativa do marcador da própria tarefa entre `[ ]`, `[>]` e `[x]` não eleva por si só o risco e não conta como alteração normativa de `tasks.md`, desde que ID, texto, dependências, requisitos e critério de aceite permaneçam idênticos. Qualquer outra mudança na linha ou no documento é avaliada normalmente e torna o PR inelegível para essa exceção.

Mesmo em `R0`, a aprovação automatizada exige PR aberto. Ela é um registro auditável de gate automatizado vinculado ao PR e ao SHA exato, não uma aprovação humana nem um parecer isolado. O registro pode ser materializado posteriormente por check ou comentário do PR, mas deve identificar revisores, evidências, data e SHA. O orquestrador deve verificar que o HEAD remoto corresponde exatamente ao commit revisado. Qualquer alteração posterior invalida a aprovação automatizada e exige nova rodada.

### R1 — baixo risco, mas verificável por humano

Inclui testes, fixtures semânticas, documentação normativa ou operacional, configuração local de desenvolvimento e pequenas alterações internas sem efeito público pretendido. Exige aprovação humana final.

### R2 — risco material

Inclui código executável, comportamento de produto, dependências e lockfiles, schemas, migrações, pipelines de CI/CD, integrações, dados ou saídas públicas. Exige aprovação humana final.

### R3 — risco crítico ou metodológico

Inclui Constitution, Specification, Plan, políticas de aprovação, segurança ou privacidade sensível, fontes e evidências eleitorais, metodologia comparativa, neutralidade, publicação, release e operações destrutivas ou irreversíveis. Exige aprovação humana final e, quando aplicável, revisão especializada.

As categorias são pisos, não tetos. Contexto, alcance ou combinação de mudanças pode elevar o nível. O orquestrador não pode rebaixar uma mudança para evitar revisão humana.

`T0001`, por alterar toolchain, dependências e lockfile, não é elegível para `R0` e continuará exigindo aprovação humana.

## 7. Critérios dos pareceres automatizados

Os revisores classificam achados como:

- `P0`: risco crítico; bloqueia imediatamente;
- `P1`: defeito material, violação de requisito ou risco alto; bloqueia;
- `P2`: problema relevante que deve ser corrigido ou explicitamente aceito antes da revisão humana;
- `P3`: melhoria não bloqueante.

Cada achado deve conter arquivo e linha quando aplicável, evidência, impacto e ação esperada. Evite comentários puramente estilísticos sem impacto verificável.

O parecer termina com um dos estados:

- `blocking_findings`: existem achados que impedem encaminhar o PR;
- `ready_for_automated_approval`: não há bloqueios conhecidos e o revisor confirma todos os requisitos de `R0`;
- `ready_for_human_review`: a revisão automatizada não encontrou bloqueios conhecidos;
- `unable_to_verify`: faltam contexto, acesso ou evidências.

Um revisor isolado nunca usa `approved`. Somente o orquestrador pode registrar `automatically_approved`, depois de receber dois pareceres independentes `ready_for_automated_approval`, verificar todos os gates de `R0` e vinculá-los ao mesmo PR e SHA.

## 8. Regras de alteração e Git

- Preserve mudanças do usuário e alterações não relacionadas.
- Não edite o status de `tasks.md` como efeito colateral de uma tarefa delegada; essa responsabilidade é do orquestrador.
- Cada tarefa deve ter branch e PR próprios; não implemente tarefas diretamente na branch-base.
- O estado `[>]` identifica implementação em curso na branch. O estado `[x]` pode integrar o commit final proposto, mas só se torna canônico e conclui a tarefa com o merge na branch-base.
- Commit, push e abertura de PR podem ser delegados explicitamente pelo orquestrador. O agente delegado deve confirmar branch, remoto, branch-base, SHA e URL resultantes.
- Não faça commit, push, criação de PR, aprovação, merge, publicação ou release fora da autorização explícita recebida.
- Quem implementa ou opera o Git não pode aprovar o próprio PR. Em `R1–R3`, a aprovação é humana; em `R0`, ela decorre exclusivamente do gate automatizado independente.
- Todo parecer e toda aprovação são vinculados ao SHA exato do PR. Qualquer commit posterior os invalida por regra do projeto, mesmo que o provedor Git os preserve visualmente.
- Não faça merge de PR sem aprovação aplicável ao HEAD atual.
- Commits devem ser pequenos, coerentes e rastreáveis à tarefa correspondente.
- Nunca inclua segredos, credenciais, dados privados, caches ou artefatos proibidos pelo projeto.
- Antes de integrar, execute os checks definidos pela tarefa e os gates gerais já disponíveis.

## 9. Relatório do implementador

O implementador deve retornar:

1. tarefa e escopo executados;
2. arquivos alterados;
3. decisões e premissas relevantes;
4. checks executados e seus resultados;
5. riscos, limitações ou pendências;
6. confirmação de que não alterou o status da tarefa por conta própria;
7. quando commit/push/PR tiverem sido delegados: branch, remoto, base, SHA, URL do PR e confirmação de que não aprovou nem integrou o próprio trabalho.

## 10. Relatório dos revisores

Cada revisor deve retornar:

1. achados ordenados por prioridade;
2. requisitos, critérios de aceite ou caminhos de execução verificados;
3. testes ou evidências conferidos;
4. lacunas que não conseguiu verificar;
5. nível de risco confirmado e justificativa;
6. um estado entre `blocking_findings`, `ready_for_automated_approval`, `ready_for_human_review` e `unable_to_verify`;
7. indicação explícita de que o parecer isolado não constitui aprovação final.

## 11. Princípios permanentes do projeto

Todo trabalho deve preservar, entre outros princípios da Constitution:

- neutralidade e simetria metodológica;
- fontes primárias primeiro;
- rastreabilidade e proveniência completas;
- separação entre fato, interpretação e avaliação técnica;
- ausência de informação diferente de oposição ou valor zero;
- revisão humana de conclusões materiais;
- versionamento, correções transparentes e reprodutibilidade;
- linguagem acessível sem perda do caminho até a evidência;
- nenhum ranking, vencedor, recomendação política ou score geral oculto.
