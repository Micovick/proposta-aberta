# Proposta Aberta — Plano Técnico

**Documento:** `plan.md`

**Versão:** 0.1.0

**Status:** Pronto para revisão arquitetural

**Data:** 2026-08-27

**Constitution aplicável:** `constitution.md` v1.1.0

**Specification aplicável:** `specification.md` v0.3.0

---

## 1. Propósito e autoridade

Este plano traduz a Constitution e a Specification em uma abordagem técnica implementável. Ele define arquitetura, organização do repositório, modelo físico inicial, fluxos, validações, ferramentas e fases de entrega. Não substitui requisitos do produto nem autoriza implementação que os contradiga.

Em caso de conflito, a ordem de autoridade é:

1. `constitution.md`;
2. `specification.md`;
3. `plan.md`;
4. futuro `tasks.md`;
5. implementação.

Mudança técnica que altere comportamento requerido deve retornar primeiro à Specification. O próximo artefato após aprovação deste plano será `tasks.md`; este documento não decompõe o trabalho em tarefas de implementação.

---

## 2. Resultado técnico esperado

O primeiro sistema implementável será um **pipeline local, reproduzível e orientado a arquivos**, capaz de:

1. registrar contextos, atores, fontes e versões;
2. coletar ou referenciar documentos com controle de integridade e direitos;
3. extrair evidências sem confundi-las com interpretações;
4. produzir unidades normalizadas de proposta;
5. submeter alterações materiais a revisão humana;
6. representar comparações, incertezas e avaliações técnicas;
7. validar regras metodológicas automaticamente quando possível;
8. gerar conjuntos derivados para tabelas, relatórios, análises e futuras aplicações;
9. produzir um manifesto de release que permita reconstruir qualquer saída publicada.

A primeira entrega técnica NÃO incluirá obrigatoriamente aplicação web pública, edição colaborativa em tempo real, API operacional ou infraestrutura cloud. Esses consumidores deverão utilizar os mesmos contratos de exportação definidos aqui quando forem introduzidos.

---

## 3. Princípios arquiteturais

- **PLAN-P01 — Evidência canônica antes de apresentação:** registros estruturados são a fonte de verdade; relatórios e visualizações são projeções descartáveis.
- **PLAN-P02 — Arquivos legíveis e versionáveis:** o estado canônico deve produzir diffs revisáveis e funcionar sem serviço externo obrigatório.
- **PLAN-P03 — Imutabilidade de identidade:** registros mantêm identificadores estáveis; correções alteram estado ou criam relações de substituição sem reutilizar identidades.
- **PLAN-P04 — Fonte e interpretação separadas:** conteúdo coletado, evidência, normalização, comparação e avaliação usam registros distintos.
- **PLAN-P05 — Automação propõe, revisão publica:** resultados de IA ou heurísticas entram em área de trabalho e só se tornam canônicos após aprovação registrada.
- **PLAN-P06 — Validação em camadas:** validade estrutural não substitui validade metodológica, referencial ou editorial.
- **PLAN-P07 — Reprodutibilidade por release:** toda saída publicada identifica commit, versões de schema, metodologia, taxonomia, fontes e data de corte.
- **PLAN-P08 — Abertura controlada:** metadados e derivados são públicos por padrão; cópias de fontes respeitam licença, privacidade e decisão jurídica registrada.
- **PLAN-P09 — Portabilidade:** formatos abertos formam a fronteira pública; banco analítico ou ferramenta de consulta nunca será a única representação dos dados.
- **PLAN-P10 — Extensão sem caso especial político:** contexto, ator e participação são entidades independentes; nenhum nome de candidato aparece em regra de negócio.

---

## 4. Decisões técnicas principais

### ADR-001 — Linguagem e runtime

**Decisão:** Python 3.14 será o runtime inicial do pipeline, com tipagem estática progressiva e dependências bloqueadas por lockfile.

**Razões:**

- ecossistema maduro para documentos, dados, ciência de dados e automação assistida por IA;
- bom suporte a validação, CLIs, testes e transformação tabular;
- reduz a necessidade de múltiplas linguagens antes de existir uma interface pública;
- Python 3.14 é a linha estável atual no momento deste plano.

**Consequência:** eventual aplicação web poderá usar outra linguagem, mas deverá consumir contratos de exportação, não importar diretamente o domínio interno do pipeline.

### ADR-002 — Gerenciamento de projeto

**Decisão:** usar `uv` para ambiente, resolução, execução e lockfile do projeto Python.

**Razões:** ambiente reproduzível, resolução rápida, suporte a projetos Python e redução de ferramentas sobrepostas. Dependências exatas serão fixadas no lockfile durante a implementação; o plano evita piná-las textualmente.

### ADR-003 — Modelos e schemas

**Decisão:** modelos de domínio serão definidos com Pydantic e produzirão JSON Schema Draft 2020-12 versionado.

**Razões:**

- uma definição tipada alimenta validação em runtime e contratos públicos;
- JSON Schema permite validação por consumidores que não usam Python;
- schemas gerados podem ser revisados e testados contra exemplos canônicos.

**Restrição:** regras que dependem de múltiplos registros ou da Constitution não devem ser forçadas artificialmente em JSON Schema; serão validadores semânticos separados.

### ADR-004 — Persistência canônica

**Decisão:** o estado canônico será composto por **um registro JSON por arquivo**, organizado por tipo e validado contra schema. Git preservará a evolução; correções materiais também terão registros explícitos.

**Razões:**

- diffs pequenos e revisáveis;
- merge de contribuições mais seguro que um único arquivo monolítico;
- formatos abertos e independentes de banco;
- fácil associação entre arquivo, revisão e commit.

**Alternativas rejeitadas no primeiro ciclo:**

- banco relacional como única fonte de verdade, por dificultar revisão pública de mudanças e reprodução sem serviço;
- YAML canônico, por coerção de tipos, diversidade de parsers e maior risco de serialização ambígua;
- planilhas como fonte de verdade, por limitações em relações, validação e histórico granular.

### ADR-005 — Camada analítica derivada

**Decisão:** gerar tabelas Parquet e consultar/agregar com DuckDB em memória ou arquivo descartável.

**Razões:**

- consultas relacionais e analíticas sem manter servidor;
- leitura direta de JSON e Parquet;
- Parquet é portátil e adequado a publicação de datasets tabulares;
- banco DuckDB pode ser reconstruído e não será artefato canônico.

**Restrição:** releases devem incluir formatos públicos abertos e manifesto; um arquivo DuckDB nunca será a única forma publicada.

### ADR-006 — Interface inicial

**Decisão:** uma CLI será a interface operacional inicial. Ela orquestrará ingestão, validação, revisão, comparação, build e release.

**Razões:** reduz escopo prematuro de interface, é automatizável e permite que o pipeline amadureça antes de existir aplicação pública.

### ADR-007 — Testes e qualidade

**Decisão:** usar `pytest` para testes automatizados, Ruff para lint e formatação e mypy para verificação estática de tipos. Testes de propriedade deverão cobrir invariantes como simetria comparativa e estabilidade de serialização.

### ADR-008 — Identificadores

**Decisão:** registros canônicos usarão UUIDv7 como identidade técnica estável e poderão possuir `slug` humano não autoritativo.

**Razões:** geração distribuída, ordenação temporal aproximada e independência de nomes que podem mudar. Renomear ator, fonte ou tema não altera referências.

### ADR-009 — Publicação e API

**Decisão:** a primeira fronteira pública será um conjunto versionado de arquivos JSON, JSON Schema, Parquet e CSV selecionado, acompanhado de manifesto. Uma API futura será adaptador sobre esses contratos e não requisito do núcleo inicial.

### ADR-010 — Provedores externos

**Decisão:** OCR, IA, armazenamento remoto e publicação serão acessados por interfaces substituíveis. Nenhum provedor será embutido no modelo de domínio.

---

## 5. Visão da arquitetura

```text
Fontes oficiais e complementares
              |
              v
  Descoberta e qualificação
              |
              v
 Coleta / referência / hashing ------> cofre local controlado de fontes
              |
              v
 Extração de texto e localizadores ---> artefatos de extração e recibos
              |
              v
 Sugestões de segmentação/IA ----------> área de trabalho não canônica
              |
              v
 Revisão humana e normalização
              |
              v
 Registros JSON canônicos + schemas + histórico Git
              |
              +----------> validadores constitucionais e metodológicos
              |
              v
 Projeções Parquet / DuckDB / JSON / CSV
              |
              v
 Relatórios, tabelas, visualizações e futuras aplicações
```

### 5.1 Limites dos componentes

1. **Registry:** contextos, atores, participações, taxonomia e metodologia.
2. **Source intake:** descoberta, qualificação, coleta, hashing, licença e versões.
3. **Extraction:** texto, OCR, páginas, seções, tabelas e limitações.
4. **Analysis workspace:** sugestões ainda não revisadas, inclusive IA.
5. **Canonical records:** evidências, propostas, relações, avaliações, revisões e correções aprovadas.
6. **Validation:** schemas, referências, invariantes metodológicos e gates de release.
7. **Comparison:** criação e validação de relações comparativas reproduzíveis.
8. **Publishing:** projeções, manifesto e pacotes públicos.

Dependências devem apontar nessa direção. Publishing não pode modificar registros canônicos; extraction não pode publicar diretamente; sugestões não podem ignorar review.

---

## 6. Organização planejada do repositório

```text
constitution.md
specification.md
plan.md
tasks.md                         # criado somente na próxima fase
pyproject.toml
uv.lock

src/proposta_aberta/
  domain/                        # modelos e enums sem I/O
  registry/                      # contextos, atores e taxonomia
  sources/                       # ingestão, qualificação e integridade
  extraction/                    # extração textual e localizadores
  workspace/                     # sugestões e importação para revisão
  review/                        # decisões, estados e gates humanos
  comparison/                    # relações e regras comparativas
  validation/                    # validação estrutural e semântica
  publishing/                    # projeções e manifestos
  cli/                           # comandos operacionais

schemas/                         # JSON Schemas gerados e versionados
data/
  registry/
    contexts/
    actors/
    participations/
    taxonomies/
  records/
    sources/
    source_versions/
    evidence/
    proposal_units/
    proposal_relations/
    comparisons/
    assessments/
    reviews/
    corrections/
    ai_runs/
    releases/
  workspace/                     # não publicável; política de versionamento própria
  private/                       # fontes restritas; ignorado pelo Git público

exports/                         # totalmente regenerável
tests/
  unit/
  integration/
  invariants/
  fixtures/
  golden/
docs/
  methodology/
  data-dictionary/
  contribution/
```

O `tasks.md` poderá ajustar nomes sem alterar os limites arquiteturais. Diretórios `private`, caches, segredos, bancos DuckDB locais e artefatos temporários não serão versionados no repositório público.

---

## 7. Modelo físico inicial

### 7.1 Convenções comuns

Todo registro canônico terá, quando aplicável:

- `id`: UUIDv7 estável;
- `record_type`;
- `schema_version`;
- `created_at` e `updated_at` em UTC;
- `created_by` e responsabilidade editorial;
- `status`;
- `supersedes_id` ou relações de substituição quando houver;
- referências a revisões e correções materiais;
- campos específicos do tipo.

Datas factuais da eleição e coleta manterão fuso ou precisão original quando relevante. Timestamps técnicos serão UTC. Valores desconhecidos não serão preenchidos com strings vagas; usarão estados explícitos do domínio.

### 7.2 Registros e responsabilidades

| Registro | Responsabilidade | Referências principais |
|---|---|---|
| `Context` | eleição, cargo, jurisdição, período e recorte | `DATA-001`, `FR-001` |
| `Actor` | identidade política independente de candidatura | `DATA-002`, `FR-002` |
| `Participation` | relação datada do ator com contexto e status | `DATA-003–004`, `FR-003`, `FR-022` |
| `Taxonomy` / `TaxonomyTerm` | temas, subtemas, regras e versões | `DATA-021–026`, `DATA-034` |
| `Source` | identidade, origem, hierarquia, idioma e direitos | `DATA-005`, `SRC-001–005`, `SRC-019` |
| `SourceVersion` | coleta, hash, versão, disponibilidade e transformação | `DATA-006–008`, `SRC-007–012`, `SRC-017` |
| `EvidenceFragment` | trecho/paráfrase, localizador e contexto | `DATA-009–013`, `TRACE-001` |
| `ProposalUnit` | compromisso normalizado e seus elementos | `DATA-014–020`, `NORM-001–016` |
| `ProposalRelation` | pai/filho, detalhe, dependência, tensão ou substituição | `DATA-019`, `NORM-014`, `NORM-016` |
| `Comparison` | relação entre unidades com regra e evidência | `CMP-001–022`, `TRACE-004` |
| `Assessment` | avaliação técnica separada e evidenciada | `FR-013–016`, `DATA-027–033` |
| `Review` | decisão humana, escopo, papel e resultado | `FR-009–012`, `FR-017–023` |
| `Correction` | antes/depois, materialidade, motivo e impacto | `VER-001–011` |
| `AIRun` | pacote mínimo de auditoria da automação | `TRACE-006–007`, `TRACE-011` |
| `Release` | commit, schemas, fontes, recorte, data e artefatos | `TRACE-005`, `VER-007`, `OUT-001` |

### 7.3 Estados ausentes e incerteza

Estados como `not_researched`, `not_found_in_scoped_sources`, `specified`, `partially_specified`, `ambiguous`, `contradictory`, `supplementary_only`, `source_unavailable` e `not_applicable` serão enums documentados.

O valor substantivo e o estado de pesquisa serão campos diferentes. Um elemento não poderá simultaneamente ser `not_researched` e sustentar conclusão de ausência. Incerteza será registrada por dimensão, nunca como confiança geral.

### 7.4 Elementos de uma proposta

`ProposalUnit` terá estrutura própria para:

- diagnóstico/problema;
- objetivo;
- ação proposta;
- mecanismo;
- recursos;
- financiamento;
- dependências legais e institucionais;
- cronograma;
- indicador de sucesso;
- riscos e trade-offs declarados;
- estados de especificação de cada elemento;
- evidências e classificações temáticas.

Cada elemento poderá possuir evidência, estado e observação próprios. O registro não usará um único campo de “completude”.

### 7.5 Comparações

`Comparison` registrará:

- unidades comparadas;
- nível comparado: problema, objetivo, proposta, mecanismo, implementação ou resultado;
- relação;
- componentes comuns e diferentes;
- direção, quando não simétrica;
- regra e versão da rubrica;
- evidências;
- versões das fontes;
- incertezas;
- revisão;
- data de corte.

Relações simétricas serão armazenadas em ordem canônica de IDs e validadas contra inversões. Relações direcionais exigirão `subject_id` e `object_id` explícitos.

---

## 8. Fluxos técnicos

### 8.1 Registro de contexto e recorte

1. Criar ou versionar contexto.
2. Registrar atores independentemente da condição eleitoral.
3. Criar participações no recorte de pesquisa.
4. Adicionar participação oficial somente com fonte e data.
5. Validar que status eleitoral não afeta registros substantivos.

### 8.2 Descoberta e ingestão de fonte

1. Registrar URL ou origem antes do download.
2. Qualificar tipo e nível da fonte.
3. Verificar domínio, redirecionamentos, tamanho, tipo de conteúdo e integridade.
4. Coletar metadados e calcular SHA-256 dos bytes obtidos.
5. Comparar hash e metadados com versões existentes.
6. Criar `SourceVersion` apenas quando houver coleta ou mudança relevante.
7. Avaliar licença e política de preservação.
8. Armazenar cópia somente no escopo permitido; caso contrário, preservar referência, hash quando possível e metadados.
9. Programar ou registrar próxima verificação conforme `SRC-017`.

Downloads devem ser tratados como dados não confiáveis. Limites de tamanho, timeout, tipo permitido, descompressão e caminhos impedirão abuso ou escrita fora da área controlada.

### 8.3 Extração

1. Detectar se o documento possui camada textual utilizável.
2. Extrair texto mantendo página e outros localizadores.
3. Aplicar OCR apenas quando necessário, por adaptador isolado.
4. Registrar ferramenta, versão, parâmetros e falhas.
5. Produzir artefato de extração associado ao hash da fonte.
6. Verificar amostra visual/textual antes de liberar segmentação.

O texto integral extraído obedecerá à mesma política de direitos da fonte. Evidence fragments aprovados poderão ser canônicos; texto integral restrito permanecerá em área controlada.

### 8.4 Segmentação e normalização

1. Heurística ou IA sugere passagens candidatas.
2. Sugestões entram em `workspace`, nunca diretamente em `records`.
3. Analista confirma passagem e localizador.
4. Analista separa unidades acionáveis e relações pai/filho.
5. Cada elemento é classificado separadamente.
6. Temas e subtemas são aplicados pelo dicionário versionado.
7. Revisor humano valida fidelidade, granularidade e estados ausentes.
8. A unidade aprovada é serializada de forma canônica.

### 8.5 Comparação

1. Selecionar unidades elegíveis pelo mesmo tema/objetivo e cobertura.
2. Comparar componentes materiais segundo `CMP-021`.
3. Gerar sugestão de relação e explicação.
4. Verificar ausência versus pesquisa pendente.
5. Aplicar validações de simetria e ordem.
6. Exigir segunda revisão para conclusão material.
7. Publicar somente relações aprovadas.

### 8.6 Avaliação técnica e evidência externa

1. Registrar pergunta técnica explícita.
2. Identificar propostas comparáveis que exigem tratamento simétrico.
3. Registrar protocolo, fontes e critérios de encerramento.
4. Preservar evidência conflitante relevante.
5. Separar conteúdo do plano da avaliação.
6. Exigir especialista quando a avaliação for de alta sensibilidade.

### 8.7 Correção

1. Abrir registro de correção ou alteração.
2. Classificar materialidade conforme `VER-011`.
3. Identificar registros e releases afetados.
4. Aplicar mudança sem reutilizar identidade de conteúdo substantivamente diferente.
5. Obter revisão independente quando material.
6. Regenerar projeções.
7. Publicar nota de correção quando afetar saída pública.

### 8.8 Release

1. Congelar recorte e data de corte.
2. Executar todas as validações.
3. Confirmar verificação recente das fontes aplicáveis.
4. Gerar schemas e comparar mudanças esperadas.
5. Gerar JSON público, Parquet, CSV selecionado e relatórios derivados.
6. Executar build novamente em ambiente limpo e comparar hashes quando o artefato for determinístico.
7. Criar manifesto de release.
8. Executar checkpoint constitucional humano.
9. Assinar ou registrar o commit/release autorizado.

---

## 9. CLI planejada

Os nomes abaixo definem capacidades, não contratos finais de sintaxe:

| Capacidade | Resultado |
|---|---|
| `context` | criar e validar contexto, ator e participação |
| `source register` | registrar e qualificar origem sem coletar conteúdo |
| `source fetch` | coletar, calcular hash e criar versão |
| `source check` | verificar atualização e disponibilidade |
| `extract` | gerar extração rastreável |
| `workspace import` | importar sugestões sem torná-las canônicas |
| `review` | registrar decisão humana e promover estado elegível |
| `validate` | executar schemas, referências e invariantes |
| `compare` | criar ou atualizar relações comparativas |
| `build` | gerar projeções descartáveis |
| `audit` | reconstruir linhagem de registro ou saída |
| `release` | executar gates e criar manifesto |

Comandos mutáveis deverão oferecer modo de pré-visualização quando útil e nunca sobrescrever versão de fonte ou release histórico.

---

## 10. Estratégia de validação

### 10.1 Nível 1 — Schema

- tipos, enums e campos obrigatórios;
- formatos de identificadores, datas, URLs e hashes;
- rejeição de campos desconhecidos onde o contrato exigir rigidez;
- compatibilidade declarada de `schema_version`.

### 10.2 Nível 2 — Referencial

- toda referência aponta para registro existente e do tipo correto;
- evidência aponta para versão de fonte e localizador;
- ator/contexto/documento são coerentes;
- relações de substituição não formam ciclos;
- registros públicos não dependem de workspace não aprovado.

### 10.3 Nível 3 — Semântico

- proposta possui ação ou é explicitamente outro tipo analítico;
- objetivo não é promovido a proposta sem ação;
- elemento ausente não contém valor positivo silencioso;
- fonte complementar não aparece como plano oficial;
- relação comparativa contém componentes e regra compatíveis;
- divergência explícita não deriva de silêncio;
- contradição aplica teste contextual;
- proposta multitemática possui identidade única;
- contagens deduplicam a mesma unidade.

### 10.4 Nível 4 — Workflow e revisão

- conclusão material possui revisões exigidas;
- avaliação especializada possui papel de revisor apropriado;
- correção material não é autoaprovada;
- uso material de IA possui recibo e revisão;
- discordância material está publicada ou justificada.

### 10.5 Nível 5 — Simetria e release

- relações simétricas permanecem invariantes à ordem;
- mesma taxonomia e versão aplicam-se ao recorte comparado;
- verificações fiscais equivalentes usam mesmas perguntas;
- fontes correntes respeitam janela de atualização;
- ordenação pública segue regra declarada;
- manifesto cobre todo artefato publicado;
- nenhuma saída contém registro reprovado, superado sem sinalização ou não rastreável.

Falhas de níveis 1 a 5 bloquearão release conforme severidade configurada e documentada. Warnings não poderão ocultar requisito constitucional; cada exceção precisará de justificativa revisável.

---

## 11. Estratégia de testes

### 11.1 Testes unitários

- modelos e enums;
- normalização de datas e hashes;
- regras de materialidade;
- equivalência e inversão de relações;
- estados de ausência;
- serialização canônica.

### 11.2 Testes de propriedade

- equivalência simétrica não muda com a ordem;
- serializar, carregar e serializar preserva significado;
- IDs estáveis não mudam com slug;
- deduplicação não elimina evidências distintas;
- mudanças de taxonomia identificam registros afetados.

### 11.3 Testes de integração

- registrar → coletar → extrair → revisar → publicar;
- fonte alterada reabre registros dependentes;
- sugestão de IA não chega ao release sem revisão;
- correção material atualiza projeções e preserva release anterior;
- fonte restrita não é copiada para pacote público.

### 11.4 Fixtures e golden tests

Fixtures sintéticas cobrirão:

- mesmo objetivo com mecanismos diferentes;
- equivalência parcial;
- contradição versus tensão;
- ausência versus pesquisa pendente;
- proposta multitemática;
- documento atualizado;
- declaração posterior que revoga proposta;
- fonte complementar;
- texto ilegível e OCR incerto;
- tradução ambígua;
- discordância material.

Golden tests verificarão exports e relatórios pequenos, sem usar dados reais de um candidato como regra especial.

### 11.5 Testes de aceitação

Os `AC-001–051` serão mapeados a testes automatizados, inspeções humanas ou ambos. Um manifesto de cobertura manterá para cada AC:

- teste ou checklist responsável;
- tipo de verificação;
- artefato produzido;
- gate de release aplicável.

Critérios essencialmente humanos, como neutralidade de linguagem, não receberão automação fictícia; ferramentas poderão sinalizar riscos, mas a decisão permanecerá registrada por revisão.

---

## 12. IA e automação

### 12.1 Fronteira de confiança

IA poderá sugerir:

- passagens relevantes;
- segmentação;
- preenchimento preliminar de elementos;
- temas e subtemas;
- relações comparativas;
- resumos;
- questões para revisão técnica.

IA não poderá, sem revisão humana exigida:

- criar registro canônico publicável;
- concluir ausência;
- classificar divergência explícita;
- aprovar avaliação jurídica ou fiscal;
- corrigir registro material;
- publicar saída.

### 12.2 Recibo de execução

Cada uso material registrará:

- finalidade;
- adaptador e identificação do modelo/ferramenta;
- data;
- versão da instrução;
- referências e hashes das entradas;
- saída estruturada;
- incertezas declaradas;
- custo/uso quando disponível e apropriado;
- revisor e alterações até aprovação.

Não será armazenado raciocínio interno privado. Conteúdo integral restrito só poderá ser enviado a provedor cuja política e autorização sejam compatíveis com a fonte.

### 12.3 Avaliação da automação

Antes de usar IA em escala, um conjunto de avaliação revisado por humanos medirá, separadamente:

- fidelidade de extração;
- precisão de localizadores;
- segmentação correta;
- confusão entre objetivo e proposta;
- classificação temática;
- detecção de incerteza;
- assimetria por ator ou tema.

Taxas agregadas nunca substituirão inspeção de erros materiais.

---

## 13. Segurança, privacidade e direitos

- downloads serão limitados e validados como conteúdo não confiável;
- parsers executarão com recursos limitados e sem confiar em nomes internos de arquivos;
- caminhos derivados de fontes externas não controlarão escrita no sistema;
- segredos de provedores permanecerão fora do repositório;
- logs não armazenarão credenciais nem conteúdo restrito desnecessário;
- dados pessoais contextuais serão minimizados ao necessário para a finalidade pública;
- fonte pública não será presumida automaticamente como livre para redistribuição;
- o pacote público será gerado por allowlist de tipos e campos, não pela cópia integral de `data/`;
- materiais privados ou juridicamente incertos terão política de retenção e acesso separada;
- revisão de dependências e atualização do lockfile integrarão manutenção periódica.

O plano não oferece conclusão jurídica sobre redistribuição de planos. `SRC-019` exige decisão registrada e revisão especializada quando necessário.

---

## 14. Versionamento e migrações

### 14.1 Versões independentes

Serão controladas separadamente:

- Constitution;
- Specification;
- Plan;
- schema de registros;
- metodologia e rubricas;
- taxonomia;
- dataset/release;
- ferramentas e lockfile;
- fontes e suas versões.

### 14.2 Evolução de schema

- cada registro declara `schema_version`;
- mudança compatível adiciona campos opcionais ou esclarece validação;
- mudança incompatível requer migrador explícito;
- migração preserva backup ou pode ser reexecutada a partir do commit anterior;
- teste de migração cobre dados representativos;
- releases antigos continuam associados ao schema original.

### 14.3 Serialização determinística

Arquivos canônicos usarão:

- UTF-8;
- chaves em ordem estável;
- indentação uniforme;
- newline final;
- datas em formato ISO 8601;
- ausência de valores calculados voláteis no conteúdo versionado.

Formatação será automatizada para reduzir diffs editoriais.

---

## 15. Publicação e contratos de saída

### 15.1 Manifesto de release

Cada release registrará:

- identificador e data;
- commit do repositório;
- versões de Constitution, Specification, schemas, metodologia e taxonomia;
- contextos e atores incluídos;
- data de corte e cobertura;
- hashes dos artefatos;
- fontes e versões materiais;
- correções ou limitações conhecidas;
- resultado do checkpoint constitucional.

### 15.2 Pacote público mínimo

- JSON validado por tipo de registro público;
- JSON Schemas correspondentes;
- tabelas Parquet para análise;
- CSV apenas para visões tabulares planas em que não haja perda silenciosa de relações;
- dicionário de dados;
- metodologia e taxonomia versionadas;
- manifesto;
- relatório de cobertura e limitações.

### 15.3 Projeções para público geral

Resumos e tabelas de alto nível terão IDs de linhagem que apontam para unidades e comparações. A projeção poderá reduzir campos, mas não alterar classificação ou ocultar incerteza material.

### 15.4 Compatibilidade futura

Uma aplicação ou API futura deverá:

- consumir pacote público ou camada de leitura derivada;
- tratar IDs como opacos;
- respeitar versão do schema;
- não gravar diretamente em registros canônicos;
- manter links de evidência e estados ausentes;
- aplicar regras neutras de ordenação.

---

## 16. Integração contínua e gates

Cada proposta de mudança deverá executar:

1. formatação e lint;
2. análise estática;
3. testes unitários e de propriedade;
4. validação de todos os JSON canônicos;
5. validação referencial e metodológica;
6. geração e diff de schemas;
7. build das projeções de teste;
8. checagem de arquivos privados ou segredos;
9. relatório de cobertura dos critérios de aceitação afetados.

Mudanças em metodologia, taxonomia, schema ou comparações materiais exigirão revisores definidos por responsabilidade de domínio. O mecanismo concreto de CI poderá acompanhar a hospedagem escolhida posteriormente, mas os comandos deverão funcionar localmente e produzir o mesmo resultado.

---

## 17. Fases de implementação

As fases indicam dependências e resultados, não cronograma.

### Fase 0 — Fundação reprodutível

**Entregas:** projeto Python, lockfile, CLI mínima, formatação, testes, validação vazia, convenções e CI localizável.

**Saída verificável:** ambiente novo executa validação e testes por comando documentado.

### Fase 1 — Domínio, schemas e registros básicos

**Entregas:** modelos comuns, contextos, atores, participações, taxonomia, fontes, versões e schemas públicos.

**Dependência:** Fase 0.

**Saída verificável:** fixtures de contexto e fonte passam por round-trip e JSON Schema.

### Fase 2 — Proveniência e ingestão

**Entregas:** registro/coleta, SHA-256, detecção de versão, licença, cache controlado, verificação de atualização e recibos de transformação.

**Dependência:** Fase 1.

**Saída verificável:** documento sintético atualizado cria nova versão e identifica dependentes sem sobrescrever a anterior.

### Fase 3 — Evidência, propostas e revisão

**Entregas:** evidências, unidade acionável, elementos analíticos, estados ausentes, relações pai/filho, workspace e fluxo de revisão.

**Dependência:** Fase 2.

**Saída verificável:** fixture com programa composto produz unidades relacionadas, evidência rastreável e gate humano.

### Fase 4 — Comparação e avaliações

**Entregas:** componentes de equivalência, relações simétricas/direcionais, contradição/tensão, protocolos técnicos e revisões de risco.

**Dependência:** Fase 3.

**Saída verificável:** fixtures cobrem mesmo objetivo/mecanismo diferente, equivalência parcial e ausência não tratada como oposição.

### Fase 5 — Auditoria, correção e IA

**Entregas:** trilha de linhagem, correções materiais, propagação de impacto, recibos de IA e avaliação de sugestões.

**Dependência:** Fases 3 e 4.

**Saída verificável:** auditor parte de uma comparação, chega às fontes e reconstrói mudança após correção.

### Fase 6 — Projeções e release

**Entregas:** Parquet/DuckDB derivado, JSON/CSV público, manifesto, build determinístico, checklist constitucional e pacote de release.

**Dependência:** Fases 1 a 5.

**Saída verificável:** release pequeno é reproduzido a partir de checkout limpo e não inclui conteúdo restrito.

### Fase 7 — Piloto metodológico

**Entregas:** aplicação do pipeline a amostra pequena e simétrica de documentos reais, análise de erros, ajuste de rubricas e decisão de prontidão para escala.

**Dependência:** Fase 6.

**Saída verificável:** amostra passa pelos `AC-001–051`, com limitações e discordâncias registradas.

Aplicação visual pública, API, busca avançada e automação contínua de coleta serão especificadas e planejadas após o piloto, salvo mudança explícita de prioridade.

---

## 18. Rastreabilidade entre Specification e plano

| Área da Specification | Resposta técnica principal | Fases |
|---|---|---|
| `FR-001–006`, `DATA-001–004` | entidades separadas de contexto, ator e participação | 1 |
| `FR-007–012`, `FR-017–023` | workflow, workspace, review e gates por risco | 3–5 |
| `FR-013–016` | tipos distintos de afirmação e assessment | 3–4 |
| `DATA-005–013`, `SRC-001–019` | registry de fontes, versões, hashes, extração e direitos | 2–3 |
| `DATA-014–020`, `NORM-001–016` | ProposalUnit, EvidenceFragment e relações | 3 |
| `DATA-021–026`, `DATA-034` | taxonomia versionada e dicionário controlado | 1, 3 |
| `DATA-027–033` | elementos técnicos e assessments separados | 3–4 |
| `DATA-035`, `ACC-001–008` | idioma original, tradução derivada e exports acessíveis | 2, 6 |
| `CMP-001–022` | motor de comparação orientado a componentes | 4 |
| `NEUT-001–011` | validadores de simetria, revisão e ordenação | 4, 6 |
| `TRACE-001–011` | linhagem, recibos de IA e manifesto | 2–6 |
| `UNC-001–010` | enums separados de cobertura e incerteza | 1, 3–4 |
| `VER-001–011` | Git, versões, correções e migrações | 1–6 |
| `OUT-001–015` | projeções regeneráveis e pacote público | 6 |
| `QA-001–013` | arquitetura local, validação e CI | 0–7 |
| `AC-001–051` | manifesto de cobertura de aceitação | 0–7 |
| `EDGE-001–025` | fixtures e testes de integração/golden | 2–7 |

Antes de criar `tasks.md`, cada fase deverá apontar para requisitos e ACs concretos, evitando tarefas genéricas sem resultado verificável.

---

## 19. Riscos técnicos e mitigação

| Risco | Impacto | Mitigação planejada |
|---|---|---|
| fragmentação excessiva de propostas | contagens e comparações distorcidas | unidade acionável, pai/filho, fixtures e revisão |
| volume de arquivos JSON | navegação e consultas lentas | um arquivo por registro no canônico; Parquet/DuckDB derivado |
| merge conflicts em análises | perda ou sobrescrita editorial | IDs estáveis, arquivos pequenos, revisão e serialização canônica |
| fonte muda silenciosamente | análise desatualizada | hashes, verificação híbrida e propagação de dependentes |
| OCR impreciso | evidência errada | localizadores, recibo, amostra visual e incerteza |
| IA produz classificação plausível e errada | conclusão material falsa | workspace isolado, gates humanos e conjunto de avaliação |
| taxonomia moldada pelo primeiro plano | assimetria | dicionário, teste no recorte e reclassificação retroativa |
| reprodução indevida de fonte | exposição jurídica | allowlist pública, registro de licença e revisão especializada |
| Git usado como único histórico compreensível | correções opacas ao público | registros explícitos de Correction e manifestos |
| schema muda sem migração | dados antigos inválidos | `schema_version`, migradores e testes |
| outputs divergem do dataset | perda de confiança | build unidirecional e proibição de edição manual em exports |
| plano tenta atender futura UI cedo demais | escopo e retrabalho | contratos de exportação primeiro; aplicação após piloto |

---

## 20. Decisões deliberadamente adiadas

Não bloqueiam o primeiro pipeline:

- framework e arquitetura da futura aplicação pública;
- hospedagem e provedor de CI;
- protocolo de API pública;
- mecanismo de autenticação para uma futura interface editorial;
- provedor de IA;
- provedor ou motor de OCR além do contrato de adaptador;
- mecanismo de busca textual em escala;
- armazenamento remoto de cópias autorizadas;
- ferramentas específicas de visualização;
- métricas graduadas ainda não introduzidas na Specification.

Cada decisão adiada deverá ser tomada por ADR antes de sua implementação e não poderá alterar silenciosamente contratos canônicos.

---

## 21. Definition of Done do planejamento

O plano está pronto para orientar `tasks.md` quando a revisão confirmar:

- toda entidade necessária possui responsabilidade e fronteira claras;
- fonte, evidência, interpretação, comparação e avaliação permanecem separadas;
- o estado canônico é aberto, versionável e validável;
- dados restritos não vazam por padrão para exports;
- IA não possui caminho direto para publicação;
- revisão humana e materialidade possuem gates implementáveis;
- comparações simétricas e ausências possuem invariantes testáveis;
- correções e novas versões propagam impacto sem apagar histórico;
- outputs são regeneráveis a partir do canônico;
- as fases respeitam dependências e produzem resultados verificáveis;
- `AC-001–051` podem ser mapeados a testes ou checklists;
- decisões adiadas não impedem o primeiro pipeline nem redefinem a Specification.

Se qualquer item falhar, este plano deve ser corrigido antes da decomposição em tarefas.
