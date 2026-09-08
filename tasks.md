# Proposta Aberta — Tarefas de Implementação

**Documento:** `tasks.md`

**Versão:** 0.1.0

**Status:** Pronto para revisão e execução controlada

**Data:** 2026-08-27

**Constitution aplicável:** `constitution.md` v1.1.0

**Specification aplicável:** `specification.md` v0.3.0

**Plan aplicável:** `plan.md` v0.1.0

---

## 1. Como usar este documento

Cada tarefa representa uma unidade pequena, testável e adequada a um pull request próprio, que pode conter um ou mais commits coerentes. Implementação e revisão devem seguir a ordem de dependências, não apenas a ordem visual.

Convenções:

- `[ ]`: não iniciada;
- `[>]`: em andamento;
- `[x]`: conclusão proposta e verificada quando estiver apenas na branch da tarefa; conclusão canônica quando integrada à branch-base após o gate aplicável;
- `[!]`: bloqueada, com motivo registrado;
- **`[P]`**: pode executar em paralelo com outras tarefas `[P]` da mesma fase depois que suas dependências estiverem concluídas;
- **Dep.**: tarefas que precisam estar concluídas;
- **Reqs.**: requisitos ou critérios de aceitação principalmente atendidos;
- **Evidência de conclusão:** artefato ou teste mínimo que permite considerar a tarefa concluída.

Regras de execução:

1. Não iniciar tarefa cuja dependência esteja aberta.
2. Não agrupar tarefas apenas para reduzir quantidade de commits.
3. Código, testes e documentação necessária à mesma mudança fazem parte da tarefa.
4. Mudança de comportamento não prevista retorna primeiro à Specification.
5. Mudança arquitetural relevante atualiza o Plan ou registra ADR antes do código dependente.
6. Dados reais de candidatos só entram na Fase 7, depois dos controles metodológicos mínimos.
7. `exports/` nunca é editado manualmente.
8. Conteúdo assistido por IA permanece em workspace até revisão aprovada.
9. Uma tarefa só pode propor `[x]` na branch quando sua evidência de conclusão existe, os checks passam e os pareceres internos não possuem bloqueios; a conclusão canônica exige ainda o gate de aprovação aplicável e o merge.
10. Cada tarefa é implementada em branch própria e apresentada em PR, inclusive quando classificada como `R0`.
11. A branch da tarefa usa `[>]` durante a implementação e pode propor `[x]` no commit final submetido a revisão; esse marcador ainda não significa conclusão enquanto estiver fora da branch-base.
12. Pareceres e aprovações são vinculados ao SHA exato; qualquer commit posterior invalida os gates anteriores.
13. O estado `[x]` só se torna canônico, conclui a tarefa e libera dependências depois do merge do PR na branch-base.

---

## 2. Caminho crítico

```text
T0001 → T0002 → T0006
   └──→ T0101 → T0102 → T0103
                    ├──→ T0104–T0109 → T0110
                    └──→ T0201–T0210
                                  └──→ T0301–T0312
                                                └──→ T0401–T0411
                                                              └──→ T0501–T0510
                                                                            └──→ T0601–T0612
                                                                                          └──→ T0701–T0708
```

Trabalho paralelo é permitido apenas onde marcado. O caminho crítico não elimina revisões especializadas ou checkpoints constitucionais.

---

## 3. Fase 0 — Fundação reprodutível

**Objetivo:** criar um projeto Python executável, testável e seguro para receber o domínio.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [x] | `T0001` | Criar `pyproject.toml`, declarar Python 3.14, configurar `uv` e gerar lockfile inicial. | — | `PLAN ADR-001–002` | Ambiente limpo instala dependências bloqueadas e executa Python pela ferramenta do projeto. |
| [x] | `T0002` | Criar pacote `src/proposta_aberta` e os limites de módulos definidos no Plan, sem implementar regras de domínio. | `T0001` | `PLAN §5–6` | Imports básicos funcionam e não existem dependências circulares. |
| [x] | `T0003` `[P]` | Configurar Ruff para lint e formatação de código e testes. | `T0001` | `QA-005`, `PLAN ADR-007` | Comandos de check e format passam em fixture intencionalmente limpa e detectam fixture inválida. |
| [ ] | `T0004` `[P]` | Configurar mypy em modo estrito para o pacote do projeto, com exceções explícitas por dependência. | `T0001`, `T0002` | `QA-004–005`, `PLAN ADR-007` | Mypy passa no pacote e falha em fixture tipada incorretamente. |
| [ ] | `T0005` `[P]` | Configurar pytest, marcadores, diretórios de testes e cobertura mínima informativa. | `T0001`, `T0002` | `QA-004`, `AC-001–051` | Teste smoke passa e coleta suites `unit`, `integration`, `invariants` e `golden`. |
| [ ] | `T0006` | Criar shell da CLI com ajuda, versão, códigos de saída e tratamento uniforme de erros. | `T0002`, `T0005` | `PLAN ADR-006` | CLI exibe ajuda, versão e erro previsível para comando inválido. |
| [ ] | `T0007` | Configurar `.gitignore`, detector de segredos e gate que impeça versionar `data/private`, caches, bancos locais ou credenciais. | `T0001` | `TRACE-010`, `SRC-019`, `PLAN §13` | Teste tenta incluir fixture privada/segredo e o gate falha com mensagem acionável. |
| [ ] | `T0008` | Criar comando único de qualidade local que execute format-check, lint, tipos e testes na ordem documentada. | `T0003–T0007` | `QA-004–005`, `PLAN §16` | Um checkout limpo executa o comando e retorna sucesso; falha de uma etapa propaga código não zero. |
| [ ] | `T0009` | Documentar setup de desenvolvimento, convenções de commit, execução de testes e política de arquivos privados. | `T0008` | `QA-012`, `TRACE-010` | Pessoa revisora segue a documentação em ambiente limpo sem instrução externa. |

### Gate F0

- ambiente reproduzível;
- ferramentas de qualidade executáveis por um comando;
- nenhum dado privado ou fonte real versionado;
- CLI e suites de teste disponíveis.

---

## 4. Fase 1 — Domínio, schemas e registros básicos

**Objetivo:** estabelecer contratos canônicos antes de ingestão ou análise.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [ ] | `T0101` | Implementar tipos comuns, enums de workflow, ausência, incerteza, fonte, afirmação e revisão. | `T0008` | `FR-007–008`, `FR-013`, `UNC-001–010` | Testes cobrem valores permitidos, estados incompatíveis e serialização estável. |
| [ ] | `T0102` | Implementar `BaseRecord`, UUIDv7, timestamps UTC, `schema_version`, autoria e relações de substituição. | `T0101` | `VER-001–002`, `PLAN ADR-008` | IDs sobrevivem a round-trip; slug/edição não muda identidade. |
| [ ] | `T0103` | Implementar serialização JSON canônica e repositório de arquivos por tipo/ID, com escrita atômica e leitura validada. | `T0102` | `QA-002–005`, `VER-001`, `PLAN ADR-004` | Round-trip byte-estável, newline final e falha segura sem arquivo parcial. |
| [ ] | `T0104` `[P]` | Implementar `Context` com eleição/período, cargo, jurisdição, datas e versão do recorte. | `T0102` | `FR-001`, `DATA-001`, `AC-030` | Fixtures válidas e inválidas cobrem contexto de 2026 e contexto não eleitoral. |
| [ ] | `T0105` `[P]` | Implementar `Actor` independente de partido, candidatura e grafia contextual. | `T0102` | `FR-002`, `DATA-002` | Renomear apresentação não altera ID ou referências. |
| [ ] | `T0106` | Implementar `Participation`, separando recorte de pesquisa, recorte oficial e status datado. | `T0104`, `T0105` | `FR-003`, `FR-022`, `DATA-003–004`, `AC-042` | Validador rejeita status oficial sem fonte/data e mistura com avaliação substantiva. |
| [ ] | `T0107` `[P]` | Implementar `Taxonomy`, `TaxonomyTerm` e dicionário com definições, fronteiras, exemplos e versão. | `T0102` | `DATA-021–026`, `DATA-034`, `AC-045` | Taxonomia inicial contém os 17 temas e rejeita extensão sem justificativa/teste declarado. |
| [ ] | `T0108` `[P]` | Implementar `Source` com hierarquia, origem, idioma, titular aparente, licença e relações documentais. | `T0102` | `DATA-005`, `DATA-007–008`, `SRC-001–005`, `SRC-019` | Fixtures distinguem plano oficial, suplemento e declaração posterior. |
| [ ] | `T0109` | Implementar `SourceVersion` com coleta, hash, disponibilidade, transformação, versão declarada e data de verificação. | `T0108` | `DATA-006`, `SRC-007–012`, `SRC-017`, `VER-002` | Nova versão não sobrescreve anterior e coleta idêntica não cria mudança falsa. |
| [ ] | `T0110` | Gerar e versionar JSON Schema Draft 2020-12 para todos os modelos da fase. | `T0103–T0109` | `TRACE-005`, `QA-004`, `PLAN ADR-003` | Schemas gerados validam fixtures fora do runtime Python e diff é determinístico. |
| [ ] | `T0111` | Implementar validação referencial do registry e detecção de ciclos de substituição/relação documental. | `T0103–T0109` | `TRACE-008–009`, `VER-003` | Referência inexistente, tipo incorreto e ciclo falham com caminho do registro. |
| [ ] | `T0112` | Criar fixtures e testes de aceitação da Fase 1, incluindo ator novo, status alterado e taxonomia transversal. | `T0110`, `T0111` | `AC-026`, `AC-030`, `AC-039`, `AC-042`, `AC-045` | Suite F1 cobre todos os ACs listados e passa pelo comando de qualidade. |

### Gate F1

- schemas públicos e determinísticos;
- contexto, ator e participação separados;
- taxonomia comum versionada;
- fonte e versão documental distintas;
- validação referencial bloqueante.

---

## 5. Fase 2 — Proveniência e ingestão

**Objetivo:** coletar ou referenciar fontes sem perder integridade, versão ou restrições.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [ ] | `T0201` | Implementar serviço e comando `source register` para cadastrar origem e qualificação antes do download. | `T0108`, `T0006` | `SRC-001–006`, `AC-003` | Registro exige hierarquia e impede material complementar rotulado como plano oficial. |
| [ ] | `T0202` | Implementar cliente de coleta com timeout, limite de tamanho, tipos permitidos, redirecionamento controlado e nome de arquivo seguro. | `T0201`, `T0007` | `SRC-007`, `QA-011`, `PLAN §13` | Testes simulam arquivo excessivo, tipo inválido, redirect e path traversal. |
| [ ] | `T0203` | Calcular SHA-256, tamanho, tipo detectado e recibo de coleta dos bytes originais. | `T0202` | `DATA-005–006`, `TRACE-001`, `AC-001` | Mesmos bytes geram mesmo hash; metadados divergentes não alteram conteúdo silenciosamente. |
| [ ] | `T0204` | Implementar detecção de versão idêntica, nova, substituída ou incerta e propagação inicial de dependentes. | `T0203`, `T0111` | `SRC-007–008`, `VER-002–003`, `AC-023–024` | Mudança de bytes cria versão e lista registros dependentes; coleta idêntica só atualiza verificação. |
| [ ] | `T0205` | Implementar armazenamento local controlado para cópias permitidas e referência-only para cópias não autorizadas. | `T0203`, `T0007` | `DATA-008`, `SRC-019`, `TRACE-010`, `AC-048` | Fonte restrita não entra no Git/export; metadados e hash permanecem auditáveis. |
| [ ] | `T0206` | Implementar política executável de direitos: estado conhecido/incerto, decisão operacional, revisão jurídica exigida e allowlist de uso. | `T0205` | `SRC-019`, `AC-048` | Publicação integral com estado incerto é bloqueada; trecho/paráfrase exige atribuição e origem. |
| [ ] | `T0207` | Implementar `source check` e cálculo de vencimento conforme coleta, ciclo semanal, freeze, pré-publicação e evento extraordinário. | `T0204` | `SRC-012`, `SRC-017`, `VER-009`, `AC-046` | Relógio controlado testa janelas e identifica fonte vencida sem modificar versão histórica. |
| [ ] | `T0208` | Implementar contrato de extração e recibo com ferramenta, versão, parâmetros, páginas, falhas e hash da fonte. | `T0203` | `SRC-009–010`, `TRACE-007`, `AC-004` | Extração sem versão/hash ou com página perdida é rejeitada ou marcada como limitação. |
| [ ] | `T0209` | Implementar adaptador inicial de extração textual de PDF preservando páginas e localizadores. | `T0208` | `DATA-009–010`, `SRC-009–010` | PDF fixture produz texto por página e localizador reproduzível. |
| [ ] | `T0210` | Definir interface de OCR e implementar estado “OCR necessário/não executado”, sem escolher provedor externo obrigatório. | `T0208` | `SRC-009–010`, `UNC-004`, `EDGE-005` | Documento escaneado não vira ausência; gera limitação e ação pendente explícitas. |
| [ ] | `T0211` | Implementar validação de localizadores para página, seção, parágrafo, tabela e fonte sem localização estável. | `T0209` | `DATA-009–011`, `TRACE-001`, `AC-001`, `AC-004` | Localizadores válidos recuperam passagem; caso instável declara limitação. |
| [ ] | `T0212` | Criar testes de integração da ingestão com versão atualizada, fonte removida, PDF ilegível e restrição de direitos. | `T0201–T0211` | `AC-001`, `AC-003–004`, `AC-023–024`, `AC-041`, `AC-046`, `AC-048` | Suite F2 cobre fluxo completo sem rede real e confirma ausência de vazamento privado. |

### Gate F2

- cada coleta possui origem, versão e hash;
- fonte alterada não sobrescreve histórico;
- material restrito não entra em pacote público;
- falha de extração não se converte em ausência;
- atualização de fonte é verificável.

---

## 6. Fase 3 — Evidência, propostas e revisão

**Objetivo:** transformar trechos em unidades analíticas revisadas sem perder contexto.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [ ] | `T0301` | Implementar `EvidenceFragment` com citação/paráfrase, localizador, idioma, contexto e versão de fonte. | `T0211`, `T0103` | `DATA-009–013`, `TRACE-001`, `AC-001` | Evidência recupera fonte/local e distingue citação de paráfrase. |
| [ ] | `T0302` | Implementar elemento analítico reutilizável com valor, estado de especificação, evidências, observação e incerteza dimensional. | `T0301`, `T0101` | `DATA-016`, `NORM-008`, `UNC-001–010` | Elementos permitem “mecanismo especificado” e “financiamento não localizado” simultaneamente. |
| [ ] | `T0303` | Implementar `ProposalUnit` com diagnóstico, objetivo, ação, mecanismo, recursos, financiamento, dependências, cronograma, indicador e riscos. | `T0302` | `DATA-014–018`, `DATA-027–030`, `NORM-001–008` | Fixture completa e fixture parcial preservam estados por elemento. |
| [ ] | `T0304` | Implementar `ProposalRelation` para pai/filho, detalhe, dependência, repetição, tensão, contradição e substituição. | `T0303` | `DATA-019–020`, `NORM-011–014`, `NORM-016` | Programa composto liga ações-filhas sem duplicar evidências ou contagens. |
| [ ] | `T0305` | Implementar registros de workspace para sugestões não canônicas, com origem humana, heurística ou IA. | `T0301–T0304` | `FR-007–009`, `TRACE-006–007` | Sugestão não aparece no repositório canônico nem em build público. |
| [ ] | `T0306` | Implementar `Review` e política de papéis para extração, classificação material, especialista e correção. | `T0305`, `T0106` | `FR-009–012`, `FR-017`, `FR-021`, `AC-031–032`, `AC-040` | Política rejeita autoaprovação material e revisão especializada ausente. |
| [ ] | `T0307` | Implementar promoção transacional de workspace para canônico após revisão, preservando recibo e alterações. | `T0305`, `T0306` | `FR-011`, `TRACE-002`, `AC-031–032` | Promoção aprovada cria registros válidos; falha não deixa estado parcial. |
| [ ] | `T0308` | Implementar validadores que separem diagnóstico, objetivo, ação e mecanismo e preservem modalidade do texto. | `T0303`, `T0307` | `NORM-001–007`, `AC-005` | Objetivo sem ação é rejeitado como proposta; verbos condicionais não viram compromisso incondicional. |
| [ ] | `T0309` | Implementar regras de unidade acionável, pai/filho e deduplicação por identidade analítica sem eliminar ocorrências. | `T0304`, `T0308` | `DATA-014–015`, `DATA-020`, `NORM-009–010`, `NORM-016`, `AC-006`, `AC-034` | Fixture de parágrafo composto gera unidades corretas e todas as evidências permanecem ligadas. |
| [ ] | `T0310` | Implementar classificação multitemática e validador do dicionário taxonômico, incluindo tema organizacional apenas em projeção. | `T0107`, `T0303` | `DATA-022–026`, `DATA-034`, `AC-007`, `AC-026`, `AC-039`, `AC-045` | Unidade transversal tem ID único, múltiplos temas e contagem não duplicada. |
| [ ] | `T0311` | Implementar artefato de tradução com original, tradução, método, revisão e incerteza. | `T0301`, `T0306` | `DATA-035`, `SRC-009`, `AC-049` | Tradução sempre aponta ao original e ambiguidade material permanece visível. |
| [ ] | `T0312` | Implementar protocolo de cobertura pesquisada e gate para promover “não localizado nas fontes pesquisadas”. | `T0208–T0211`, `T0306` | `SRC-006`, `SRC-010`, `SRC-015`, `CMP-009`, `AC-009–010`, `AC-036` | Ausência é bloqueada até leitura/extração, verificação dirigida, limitações e revisão estarem registradas. |
| [ ] | `T0313` | Adicionar comandos CLI para importar sugestão, revisar, promover e validar proposta. | `T0305–T0312`, `T0006` | `FR-007–012`, `PLAN §9` | Fluxo CLI completo opera em fixtures e retorna erros acionáveis. |
| [ ] | `T0314` | Criar golden fixtures de objetivo sem proposta, unidade composta, multitema, contradição interna, tradução e ausência. | `T0308–T0313` | `AC-005–012`, `AC-034`, `AC-036`, `AC-038–040`, `AC-049` | Golden outputs revisados são determinísticos e cobrem os casos indicados. |

### Gate F3

- toda proposta canônica possui evidência revisada;
- objetivo, ação e mecanismo são separáveis;
- estados ausentes são verificáveis;
- unidade acionável não perde programa-pai;
- multitema não causa duplicidade;
- workspace não publica diretamente.

---

## 7. Fase 4 — Comparações e avaliações técnicas

**Objetivo:** produzir relações comparativas reproduzíveis e avaliações separadas.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [ ] | `T0401` | Implementar `Comparison` com nível, relação, unidades, regra, versões, data de corte, incerteza e revisão. | `T0314` | `CMP-001–006`, `TRACE-004`, `AC-002`, `AC-017` | Comparação válida reconstrói todas as evidências e versões usadas. |
| [ ] | `T0402` | Implementar componentes de equivalência: ação, instrumento, público, alcance, responsável, condição, prazo e resultado. | `T0401` | `CMP-002–003`, `CMP-021`, `AC-013–014`, `AC-037` | Resultado informa componentes comuns e diferentes, não apenas rótulo. |
| [ ] | `T0403` | Implementar armazenamento canônico e teste de propriedade para relações simétricas. | `T0401`, `T0402` | `CMP-007`, `AC-016` | Inverter entradas produz o mesmo registro e resultado. |
| [ ] | `T0404` | Implementar relações direcionais e validar sujeito/objeto para revogação, oposição e dependência. | `T0401` | `CMP-004`, `CMP-007` | Direção é obrigatória e inversão indevida falha. |
| [ ] | `T0405` | Implementar gate de cobertura para silêncio, posição não identificada e comparação inconclusiva. | `T0312`, `T0401` | `CMP-004`, `CMP-009–010`, `UNC-002–003`, `AC-009–015` | Pesquisa pendente nunca produz oposição ou divergência. |
| [ ] | `T0406` | Implementar teste contextual de contradição, tensão, diferença contextual e ambiguidade. | `T0401`, `T0304` | `UNC-006–009`, `NORM-011–012`, `AC-008`, `AC-038` | Fixtures variam tempo/público/território e produzem relações esperadas. |
| [ ] | `T0407` | Implementar qualificação comparativa de fonte oficial, suplementar e declaração posterior. | `T0401`, `T0201`, `T0303` | `CMP-013`, `SRC-016`, `SRC-018`, `AC-003`, `AC-041`, `AC-047` | Fonte inferior nunca aparece como plano oficial e mudança posterior não reescreve histórico. |
| [ ] | `T0408` | Implementar `Assessment` separado de fato/interpretação, com critério, pressupostos, evidências e limitações. | `T0303`, `T0306` | `FR-013–016`, `DATA-031–033`, `CMP-017–019`, `TRACE-003` | Avaliação não pode ser serializada como fato e não produz nota geral. |
| [ ] | `T0409` | Implementar registro de protocolo de evidência externa e equivalência de tratamento entre casos. | `T0408` | `SRC-013–014`, `CMP-014–016`, `CMP-022`, `AC-019–022`, `AC-044` | Protocolo exige pergunta, corte, critérios, contraevidência e encerramento. |
| [ ] | `T0410` | Implementar checklist fiscal simétrico e dependências institucionais sem inferir inviabilidade. | `T0408`, `T0409` | `DATA-027–030`, `CMP-015`, `CMP-017–018`, `AC-019–021` | Redução de receita e aumento de despesa equivalentes recebem os mesmos campos e gates. |
| [ ] | `T0411` | Implementar ordenação neutra: alfabética técnica, ordem escolhida e rotação editorial determinística. | `T0401`, `T0105` | `NEUT-005`, `NEUT-010–011`, `OUT-015`, `AC-051` | Ordem é reproduzível e teste proíbe popularidade, score ou status como chave. |
| [ ] | `T0412` | Criar suite de fixtures comparativas e golden outputs cobrindo equivalência parcial, mecanismo distinto, silêncio e fonte complementar. | `T0402–T0411` | `AC-013–022`, `AC-037–038`, `AC-041`, `AC-044`, `AC-047`, `AC-051` | Suite F4 passa e cada classificação aponta para componentes e evidências. |

### Gate F4

- comparação separa níveis analíticos;
- equivalência parcial é explicável;
- silêncio não vira divergência;
- simetria é testada como invariante;
- avaliação técnica permanece separada;
- escrutínio fiscal e externo é equivalente.

---

## 8. Fase 5 — Auditoria, correção e IA

**Objetivo:** completar a trilha de auditoria e impedir atalhos materiais.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [ ] | `T0501` | Implementar classificador de materialidade conforme impacto em atribuição, sentido, fonte, componente, classificação, comparação ou saída. | `T0408`, `T0101` | `VER-004–005`, `VER-011`, `AC-035` | Casos tipográfico, editorial e material são distinguidos por testes. |
| [ ] | `T0502` | Implementar `Correction` com antes/depois, motivo, evidência, responsável, data e impactos. | `T0501`, `T0306` | `VER-004`, `VER-010–011`, `AC-025`, `AC-035` | Correção material sem estado anterior ou revisão independente falha. |
| [ ] | `T0503` | Implementar grafo reverso de dependências entre fonte, evidência, proposta, comparação, assessment e release. | `T0111`, `T0304`, `T0401` | `TRACE-008–009`, `VER-003`, `AC-024` | Consultar uma versão de fonte lista todos os registros e releases dependentes. |
| [ ] | `T0504` | Implementar propagação de estado `needs_review` após nova fonte, correção ou mudança taxonômica. | `T0502`, `T0503` | `SRC-008`, `DATA-025`, `VER-003`, `VER-006`, `AC-024`, `AC-026` | Mudança sintética marca apenas dependentes corretos e não apaga histórico. |
| [ ] | `T0505` | Implementar serviço de linhagem que reconstrua fonte → evidência → proposta → comparação → saída. | `T0503` | `TRACE-001–009`, `AC-001–002` | Consulta por ID produz cadeia completa e detecta salto sem registro. |
| [ ] | `T0506` | Implementar `AIRun` com pacote mínimo, hashes de entrada, instrução, saída, incerteza e revisão. | `T0305`, `T0306` | `TRACE-006–007`, `TRACE-011`, `AC-031–033`, `AC-044` | Recibo omisso é inválido; nenhum campo exige raciocínio interno privado. |
| [ ] | `T0507` | Definir interface substituível de assistência por IA e adaptador fake determinístico para testes. | `T0506` | `TRACE-006–007`, `PLAN ADR-010` | Pipeline usa fake sem rede e não importa SDK de provedor no domínio. |
| [ ] | `T0508` | Implementar gate que bloqueie publicação de sugestão, IA não revisada, fonte não qualificada ou revisão insuficiente. | `T0307`, `T0506`, `T0507` | `FR-009–011`, `TRACE-011`, `AC-031–032` | Testes tentam publicar cada estado proibido e todos falham. |
| [ ] | `T0509` | Criar harness de avaliação de automação com métricas separadas de fidelidade, localizador, segmentação, classificação e assimetria. | `T0507`, `T0412` | `QA-005`, `QA-013`, `NEUT-006–008` | Relatório não agrega tudo em score geral e apresenta erros por dimensão. |
| [ ] | `T0510` | Implementar decisão de publicação de interpretação alternativa segundo materialidade. | `T0306`, `T0501`, `T0401` | `FR-012`, `FR-023`, `AC-050` | Discordância material aparece no payload público; menor permanece auditável. |
| [ ] | `T0511` | Implementar comando `audit` para linhagem, dependentes, revisões e correções. | `T0502–T0510`, `T0006` | `TRACE-001–011`, `VER-004`, `PLAN §9` | Auditor reconstrói fixture corrigida usando apenas ID e CLI. |

### Gate F5

- fonte atualizada propaga impacto;
- correção material é explícita e revisada;
- auditoria reconstrói a cadeia completa;
- IA possui recibo e não publica sem revisão;
- discordância material permanece visível.

---

## 9. Fase 6 — Projeções e release

**Objetivo:** gerar artefatos públicos reproduzíveis sem transformar projeções em fonte de verdade.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [ ] | `T0601` | Implementar loader somente leitura de todos os registros canônicos com validação antes da projeção. | `T0511` | `OUT-001`, `TRACE-008`, `AC-029` | Registro inválido ou workspace bloqueia o build antes de gerar arquivo. |
| [ ] | `T0602` | Definir mapeamento relacional derivado para contextos, fontes, evidências, propostas, temas, comparações e assessments. | `T0601` | `DATA-001–035`, `PLAN ADR-005` | Mapeamento preserva IDs e relações muitos-para-muitos sem campos canônicos novos. |
| [ ] | `T0603` | Implementar exportação Parquet determinística por tabela derivada. | `T0602` | `OUT-001`, `OUT-008–009`, `PLAN ADR-005` | DuckDB e ferramenta independente leem schemas e contagens esperadas. |
| [ ] | `T0604` | Implementar camada DuckDB descartável e consultas de referência para tema, candidato, dependência e relação. | `T0603` | `OUT-003`, `QA-004`, `PLAN ADR-005` | Banco é recriado do zero e consultas retornam fixtures esperadas. |
| [ ] | `T0605` | Implementar exportação JSON pública por registro, com `schema_version` e links de linhagem. | `T0601` | `OUT-001–007`, `TRACE-005`, `AC-027`, `AC-029` | JSON valida contra schemas públicos e chega da síntese à evidência. |
| [ ] | `T0606` | Implementar CSV apenas para visões planas aprovadas e gerar aviso quando relação aninhada seria perdida. | `T0602` | `OUT-008`, `QA-009` | Export recusado quando achatamento material não possui regra explícita. |
| [ ] | `T0607` | Implementar allowlist de campos/tipos públicos e redaction gate para conteúdo privado, restrito ou juridicamente incerto. | `T0206`, `T0601` | `TRACE-010`, `SRC-019`, `AC-048` | Fixture restrita não aparece em JSON, CSV, Parquet ou logs de build. |
| [ ] | `T0608` | Gerar relatório de cobertura, estados ausentes, limitações e data de corte sem convertê-los em score. | `T0602`, `T0312` | `CMP-010–012`, `OUT-007–011`, `AC-010–012`, `AC-018`, `AC-043` | Relatório distingue não pesquisado/não localizado e não usa zero ou ranking. |
| [ ] | `T0609` | Implementar payload de progressive disclosure: resumo, comparação, tema, proposta e evidência. | `T0605`, `T0608`, `T0505` | `OUT-002–007`, `ACC-001–008`, `AC-027–030` | Cada nível aponta ao próximo e ressalva material aparece desde o resumo. |
| [ ] | `T0610` | Implementar `Release` e manifesto com commit, versões, corte, cobertura, fontes e hashes de artefatos. | `T0603–T0609` | `TRACE-005`, `VER-007–009`, `AC-017`, `AC-023` | Manifesto permite identificar insumos e verificar hashes de todos os artefatos. |
| [ ] | `T0611` | Implementar build determinístico e comparação de hashes em duas execuções limpas. | `T0610` | `QA-004`, `TRACE-005–008` | Duas execuções com mesmos insumos geram artefatos idênticos ou exceção documentada. |
| [ ] | `T0612` | Implementar checklist constitucional versionado e gate humano de release. | `T0610`, `T0611` | `NEUT-001–011`, `QA-001–013`, `AC-019–022`, `AC-051` | Release não finaliza sem checklist assinado e sem pendências bloqueantes. |
| [ ] | `T0613` | Implementar comando `release` que orquestre validação, atualização, build, manifesto e checkpoint sem sobrescrever release anterior. | `T0601–T0612`, `T0006` | `VER-007–009`, `OUT-001`, `PLAN §8.8` | CLI cria release de fixture e recusa fonte vencida, revisão ausente ou hash divergente. |
| [ ] | `T0614` | Executar teste de integração de release em checkout limpo e comparar com golden package. | `T0613`, `T0008` | `AC-001–051`, `QA-002–004` | Pacote completo é reproduzido sem estado local oculto e passa todos os gates. |

### Gate F6

- projeções derivam somente do canônico;
- pacote público não contém material restrito;
- ausência e incerteza permanecem visíveis;
- release tem manifesto e hashes;
- build é reproduzível;
- checkpoint constitucional é obrigatório.

---

## 10. Fase 7 — Piloto metodológico

**Objetivo:** validar o sistema com amostra real pequena antes de análise em escala.

| Status | ID | Trabalho | Dep. | Reqs. | Evidência de conclusão |
|---|---|---|---|---|---|
| [ ] | `T0701` | Definir protocolo do piloto: recorte pequeno, simétrico, critérios de escolha, fontes, temas, limites e data de corte. | `T0614` | `FR-005–006`, `NEUT-001`, `AC-017` | Protocolo aprovado não escolhe amostra por conveniência favorável a ator. |
| [ ] | `T0702` | Qualificar direitos, disponibilidade e hierarquia das fontes reais selecionadas antes de coletá-las. | `T0701`, `T0206` | `SRC-001–019`, `AC-003`, `AC-041`, `AC-046–048` | Cada fonte possui decisão de uso e revisão jurídica quando necessária. |
| [ ] | `T0703` | Ingerir e verificar as versões das fontes do piloto, registrando limitações e transformações. | `T0702`, `T0212` | `DATA-005–013`, `AC-001`, `AC-004`, `AC-023–024` | Fontes e extrações reais passam pelo mesmo pipeline das fixtures. |
| [ ] | `T0704` | Normalizar amostra de propostas com dupla revisão material e registrar tempo/erros do processo. | `T0703`, `T0314` | `DATA-014–035`, `NORM-001–016`, `AC-005–012`, `AC-034–040`, `AC-045`, `AC-049` | Unidades aprovadas têm evidência e discordâncias preservadas. |
| [ ] | `T0705` | Produzir comparações e avaliações limitadas do piloto sob os mesmos critérios para todos os atores da amostra. | `T0704`, `T0412` | `CMP-001–022`, `NEUT-001–011`, `AC-013–022`, `AC-037–044`, `AC-047`, `AC-050–051` | Comparações são reconstruíveis e revisão de simetria não encontra tratamento seletivo não justificado. |
| [ ] | `T0706` | Gerar release piloto e executar matriz completa `AC-001–051`, classificando automatizado, humano, aprovado ou pendente. | `T0705`, `T0614` | `AC-001–051` | Nenhum AC fica sem responsável, evidência ou justificativa de pendência. |
| [ ] | `T0707` | Conduzir análise de erros e contraexemplos sobre extração, granularidade, taxonomia, ausência, IA e linguagem. | `T0706`, `T0509` | `QA-005`, `QA-009–013`, `NEUT-007–008` | Relatório separa erro técnico, metodológico e editorial e propõe mudanças no artefato correto. |
| [ ] | `T0708` | Executar revisão constitucional e decisão documentada de avançar, corrigir ou interromper escala. | `T0707`, `T0612` | `QA-001–013`, `AC-001–051`, `PLAN §21` | Decisão possui sign-off humano, riscos residuais e lista de especificações/planos/tarefas a atualizar. |

### Gate F7

- amostra real tratada simetricamente;
- todos os ACs possuem evidência ou pendência explícita;
- erros não são escondidos por agregação;
- decisão de escala é humana e constitucionalmente revisada.

---

## 11. Matriz de cobertura dos critérios de aceitação

| Critérios | Tarefas responsáveis principais |
|---|---|
| `AC-001–004` | `T0201–T0212`, `T0301`, `T0505` |
| `AC-005–008` | `T0303–T0314`, `T0406` |
| `AC-009–012` | `T0312`, `T0314`, `T0405`, `T0608` |
| `AC-013–018` | `T0401–T0405`, `T0412`, `T0608` |
| `AC-019–022` | `T0408–T0410`, `T0412`, `T0612` |
| `AC-023–026` | `T0204`, `T0502–T0504`, `T0610` |
| `AC-027–030` | `T0605`, `T0609`, `T0614` |
| `AC-031–033` | `T0305–T0307`, `T0506–T0508` |
| `AC-034–040` | `T0306`, `T0309–T0314`, `T0402`, `T0406` |
| `AC-041–044` | `T0207`, `T0407–T0410`, `T0506` |
| `AC-045–051` | `T0107`, `T0206–T0207`, `T0310–T0311`, `T0407`, `T0411`, `T0510`, `T0607` |
| `AC-001–051` integrado | `T0614`, `T0706`, `T0708` |

---

## 12. Paralelização segura

Após a fundação:

- `T0104`, `T0105`, `T0107` e `T0108` podem avançar em paralelo sobre os mesmos tipos comuns;
- documentação e fixtures podem avançar junto ao código somente quando não presumirem contrato ainda não aprovado;
- adapters de OCR ou IA reais não devem começar antes de suas interfaces e fakes determinísticos;
- exports não devem começar antes de domínio, comparação, auditoria e gates estarem estáveis;
- o piloto real não deve começar antes de `T0614`.

Paralelização não pode produzir múltiplas definições concorrentes do mesmo schema, enum ou regra constitucional.

---

## 13. Definition of Done de uma tarefa

Uma tarefa só está concluída quando:

- resultado está dentro do escopo descrito;
- dependências continuam válidas;
- testes novos e existentes passam;
- lint, formatação e tipos passam;
- schemas e fixtures afetados foram atualizados;
- documentação necessária foi atualizada;
- requisito e AC referenciados possuem evidência;
- não há arquivo privado, segredo ou artefato derivado indevido no commit;
- revisão exigida pelo nível de materialidade ocorreu;
- o status desta lista foi atualizado no mesmo ciclo de mudança.

---

## 14. Definition of Done da implementação inicial

A implementação inicial estará concluída somente após `T0708`, quando:

- Fases 0 a 7 passaram por seus gates;
- `AC-001–051` possuem cobertura verificável;
- release piloto pode ser reproduzido de checkout limpo;
- auditor consegue reconstruir uma conclusão até fonte e versão;
- nenhuma sugestão de IA não revisada entra em saída;
- fonte restrita não aparece em pacote público;
- atualização e correção preservam histórico;
- revisão constitucional autoriza escala ou registra correções necessárias.

Conclusão técnica não autoriza automaticamente publicação pública em escala. A decisão permanece humana e sujeita à Constitution.
