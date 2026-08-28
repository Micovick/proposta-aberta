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
3. definir um escopo de arquivos que evite sobreposição com outros trabalhos ativos;
4. registrar as premissas relevantes e o resultado esperado no pedido ao agente;
5. preservar alterações preexistentes e não relacionadas.

Durante e depois da execução, o orquestrador DEVE:

1. acompanhar os agentes e resolver bloqueios sem ampliar silenciosamente o escopo;
2. consolidar resultados, sem aceitar resumos como substitutos da verificação necessária;
3. executar ou conferir os checks integrados aplicáveis;
4. solicitar revisão de código e revisão metodológica;
5. devolver achados ao implementador e solicitar nova verificação quando houver correções;
6. atualizar o status de `tasks.md` somente depois de satisfeitos os critérios de aceite;
7. classificar o risco da mudança conforme a seção 6;
8. apresentar o resultado como **aprovado automaticamente** somente quando todos os requisitos de baixo risco forem satisfeitos; nos demais casos, apresentar como **pronto para revisão humana**.

## 4. Seleção e paralelismo de tarefas

- Execute somente tarefas sem dependências pendentes.
- Use `[P]` como autorização de paralelismo apenas quando os escopos de escrita forem independentes.
- Prefira paralelizar investigação, testes e revisão, que são trabalhos de leitura.
- Não permita que dois agentes editem o mesmo arquivo ou o mesmo limite funcional ao mesmo tempo.
- Para trabalhos de escrita paralelos em tarefas Codex separadas, use branches ou worktrees isoladas. O orquestrador permanece responsável pela integração.
- O limite configurado é de três agentes secundários simultâneos. O orquestrador decide a composição de cada rodada; um mesmo perfil pode ser instanciado mais de uma vez quando os trabalhos forem independentes.
- Se o custo de coordenação ou o risco de conflito superar o ganho de tempo, execute sequencialmente.

## 5. Fluxo obrigatório de implementação e revisão

Para cada tarefa implementável:

1. o orquestrador delega um escopo pequeno e verificável ao `implementer`;
2. o implementador altera somente o escopo atribuído e executa os checks pertinentes;
3. o `code_reviewer` revisa o diff e as evidências de teste;
4. o `methodology_reviewer` verifica aderência aos artefatos de autoridade e aos requisitos referenciados;
5. achados bloqueantes retornam ao implementador;
6. os mesmos revisores verificam as correções relevantes;
7. o orquestrador executa a validação integrada e aplica o gate de risco da seção 6;
8. somente mudanças elegíveis de nível `R0` podem receber aprovação automatizada;
9. mudanças `R1`, `R2` ou `R3` seguem para aprovação final de uma pessoa autorizada.

Pareceres isolados dos agentes são recomendações técnicas. A combinação dos pareceres só pode resultar em aprovação automatizada no fluxo estrito de nível `R0`. Nos demais níveis, parecer sem bloqueios NÃO constitui aprovação final do PR, autorização de merge, publicação ou release.

Nenhum agente PODE:

- aprovar formalmente o próprio PR;
- substituir a pessoa revisora exigida pelo projeto;
- fazer merge ou publicar com base apenas em parecer automatizado, mesmo em `R0`;
- declarar o fluxo concluído quando a aprovação humana obrigatória estiver pendente.

O estado correto antes do aceite humano é: **pronto para revisão humana**. Em `R0`, o estado **aprovado automaticamente** encerra apenas o gate de review; merge, publicação e release continuam sujeitos às autorizações próprias.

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

Um revisor isolado nunca usa `approved`. Somente o orquestrador pode registrar `automatically_approved`, depois de receber dois pareceres independentes `ready_for_automated_approval` e verificar todos os gates de `R0`.

## 8. Regras de alteração e Git

- Preserve mudanças do usuário e alterações não relacionadas.
- Não edite o status de `tasks.md` como efeito colateral de uma tarefa delegada; essa responsabilidade é do orquestrador.
- Não faça commit, push, criação de PR, aprovação, merge, publicação ou release sem solicitação explícita da pessoa responsável ou do orquestrador dentro da autoridade recebida.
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
6. confirmação de que não fez commit nem alterou o status da tarefa, salvo instrução explícita em contrário.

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
