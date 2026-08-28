# Proposta Aberta — Especificação do Produto

**Documento:** `specification.md`

**Versão:** 0.3.0

**Status:** Clarificação concluída; pronto para planejamento

**Data:** 2026-08-27

**Constitution aplicável:** `constitution.md` v1.1.0
**Escopo inicial:** comparação de planos de governo para a Presidência da República do Brasil na eleição de 2026

---

## 1. Autoridade e linguagem normativa

Esta especificação define **o que** o Proposta Aberta deve representar, fazer e tornar verificável. Ela não define arquitetura, tecnologias, formatos físicos de dados nem decisões de interface.

O arquivo `constitution.md` é a autoridade metodológica superior. Em caso de conflito, a Constitution prevalece e esta especificação deve ser corrigida antes de orientar planejamento ou implementação.

Como contrato vivo de Spec-Driven Development, este documento deve ser revisado pelas partes interessadas, ter suas ambiguidades materiais tratadas na fase de clarificação e ser atualizado quando o requisito mudar. Somente depois desse ponto de controle as decisões técnicas pertencentes ao `plan.md` devem ser tomadas. Testes, tarefas e saídas futuras devem ser derivados dos requisitos e critérios de aceitação deste documento, não de pressupostos paralelos.

Os termos **DEVE**, **NÃO DEVE**, **DEVERIA**, **PODE** e **NÃO SE APLICA** expressam, respectivamente, obrigação, proibição, recomendação, permissão e inaplicabilidade justificada. Requisitos identificados por código são referências estáveis para futuros `plan.md`, `tasks.md`, testes e revisões.

---

## 2. Background

Planos de governo são documentos extensos, heterogêneos e frequentemente escritos em níveis diferentes de abstração. Um plano pode descrever problemas sem propor ações, anunciar objetivos sem explicar mecanismos, reunir várias políticas em um parágrafo ou repetir a mesma política em temas diferentes. Também pode ser atualizado, complementado, substituído ou permanecer indisponível.

Essa heterogeneidade dificulta comparações honestas. Contar promessas, páginas ou palavras privilegia documentos mais longos; comparar apenas palavras-chave confunde objetivos com soluções; resumir sem preservar evidência impede auditoria; e tratar silêncio como oposição cria conclusões que a fonte não sustenta.

O Proposta Aberta deve transformar documentos políticos em evidência estruturada sem perder o vínculo com seu contexto original. O primeiro recorte inclui Pablo Marçal, Augusto Cury, Renan Santos, Luiz Inácio Lula da Silva e Flávio Bolsonaro, mas o modelo conceitual não pode depender desses nomes, da confirmação de suas candidaturas nem da eleição de 2026.

---

## 3. Problem Statement

O público geral precisa compreender e comparar propostas sem ler centenas de páginas. Ao mesmo tempo, jornalistas, pesquisadores, especialistas e colaboradores precisam conseguir verificar a origem, a interpretação, a classificação e a evolução de cada conclusão.

O produto deve resolver simultaneamente quatro problemas:

1. **Decomposição:** transformar conteúdo documental variável em unidades analíticas coerentes, sem confundir diagnóstico, objetivo, proposta e mecanismo.
2. **Comparabilidade:** aplicar a mesma taxonomia, as mesmas perguntas e o mesmo grau de escrutínio a todos os planos.
3. **Auditabilidade:** permitir que cada afirmação material e cada comparação sejam reconstruídas a partir de fontes identificadas e versionadas.
4. **Síntese acessível:** oferecer uma visão concisa sem ocultar ausência de informação, ambiguidade, contradição, dependências ou incerteza.

Uma simples lista de promessas não atende a esses problemas.

---

## 4. Goals

- **G-001 — Estruturar propostas:** representar, quando a fonte permitir, a cadeia `Problema → Objetivo → Proposta → Mecanismo → Recursos → Financiamento → Dependência legal/institucional → Cronograma → Indicador de sucesso → Riscos/Trade-offs → Evidência`.
- **G-002 — Comparar sem equiparar indevidamente:** distinguir objetivos comuns, propostas semelhantes, mecanismos diferentes, divergências explícitas e ausência de posição.
- **G-003 — Preservar evidência:** tornar toda afirmação material rastreável até fonte, versão e localização.
- **G-004 — Aplicar simetria:** submeter todos os candidatos às mesmas categorias, perguntas, regras de evidência e critérios técnicos.
- **G-005 — Representar limites:** diferenciar informação ausente, não pesquisada, parcial, ambígua, contraditória, não aplicável ou dependente de fonte complementar.
- **G-006 — Suportar públicos distintos:** permitir síntese para o público geral e inspeção detalhada para público técnico/auditor por progressive disclosure.
- **G-007 — Permitir evolução:** comportar novas eleições, cargos, candidatos, documentos, versões, temas e métodos sem redefinir os princípios nucleares.
- **G-008 — Possibilitar correção e reprodução:** manter histórico suficiente para revisar, contestar, corrigir e reconstruir resultados.
- **G-009 — Preparar resultados derivados:** fornecer requisitos de dados e comportamento para comparações, tabelas, relatórios e visualizações futuras, sem definir sua implementação.

### 4.1 Indicadores de sucesso do produto

O produto será bem-sucedido quando:

- uma pessoa não especialista conseguir identificar rapidamente o que foi proposto e onde há informação faltante;
- um auditor conseguir partir de uma conclusão comparativa e chegar às evidências e regras que a produziram;
- uma atualização de fonte puder ser incorporada sem apagar o estado analítico anterior;
- um novo candidato ou novo contexto eleitoral puder ser incluído usando as mesmas regras;
- revisores independentes puderem discordar de uma classificação apontando exatamente a evidência ou regra contestada;
- nenhuma saída material exigir uma conclusão editorial não registrada nos dados estruturados ou na metodologia.

---

## 5. Non-Goals

Esta especificação não tem como objetivo:

- recomendar voto, candidato, partido ou posição ideológica;
- criar ranking, vencedor, nota geral ou índice composto de candidatos;
- prever resultado eleitoral, popularidade, intenção de voto ou desempenho de governo;
- avaliar personalidade, biografia, controvérsia ou mérito moral de candidatos;
- determinar a verdade universal, o sucesso garantido ou o fracasso inevitável de uma política;
- substituir análises especializadas jurídica, fiscal, econômica, científica ou de políticas públicas;
- tratar retórica de campanha como política implementável sem análise de seu conteúdo;
- concluir que a ausência de uma proposta implica oposição, apoio ou valor zero;
- produzir nesta etapa a análise completa dos cinco nomes do recorte inicial;
- escolher arquitetura, stack, formatos físicos, interface, infraestrutura ou processo de desenvolvimento.

---

## 6. Scope

### 6.1 Em escopo

- contexto eleitoral e documental datado;
- cadastro conceitual de atores políticos, candidaturas ou participações relevantes ao contexto;
- descoberta, qualificação, coleta e versionamento lógico de fontes;
- decomposição e normalização de conteúdo em unidades analíticas;
- taxonomia temática comum e evolutiva;
- classificação de fatos, interpretações e avaliações técnicas;
- comparação entre propostas e planos em diferentes níveis;
- dependências institucionais, fiscais, operacionais e temporais;
- incerteza, lacunas, ambiguidades e contradições;
- revisão humana, proveniência, correções e contribuições auditáveis;
- requisitos para saídas textuais, tabulares e visuais derivadas;
- requisitos de acessibilidade, neutralidade, qualidade e reprodução.

### 6.2 Recorte inicial

O primeiro produto analisará planos relacionados à eleição presidencial brasileira de 2026 e considerará inicialmente os cinco nomes listados no Background. A inclusão no recorte representa apenas uma decisão de pesquisa. Não afirma registro, elegibilidade, candidatura confirmada, disponibilidade de plano ou equivalência de situação eleitoral.

### 6.3 Extensibilidade obrigatória

O produto DEVE admitir inclusão, remoção, substituição ou mudança de status de atores sem alterar o modelo analítico de propostas. Ele DEVE separar:

- a pessoa ou organização política;
- sua relação datada com um contexto eleitoral;
- o conjunto de documentos atribuído a essa relação;
- a análise do conteúdo desses documentos.

---

## 7. Target Users

### 7.1 Público geral

Pessoa que deseja entender diferenças e semelhanças entre planos com linguagem direta, contexto suficiente e acesso opcional aos detalhes.

Necessidades principais: síntese, comparações rápidas, explicações de termos, indicação clara de lacunas e caminho simples até a fonte.

### 7.2 Público técnico e auditor

Jornalista, pesquisador, cientista de dados, desenvolvedor, especialista, colaborador ou cidadão que deseja reproduzir, verificar, contestar ou reutilizar a análise.

Necessidades principais: fonte e versão, localização precisa, metodologia, unidade analítica, justificativas de classificação, incerteza, histórico de revisão e correção e registros estruturados.

### 7.3 Equipe editorial e revisores

Pessoas responsáveis por pesquisa, extração, normalização, classificação, revisão temática e publicação.

Necessidades principais: estados de trabalho explícitos, critérios uniformes, possibilidade de revisão, prevenção de conclusões sem evidência e registro de decisões materiais.

### 7.4 Contribuidores externos

Pessoas que propõem novas fontes, correções ou classificações.

Necessidades principais: regras públicas de contribuição, justificativa verificável, tratamento imparcial e visibilidade do resultado da revisão.

---

## 8. User Stories / Scenarios / Use Cases

As histórias abaixo expressam resultados observáveis do ponto de vista do usuário. Elas não prescrevem telas, fluxos de interface ou tecnologia.

- **UC-001 — Entender uma proposta:** como pessoa do público geral, quero encontrar uma síntese, distinguir o problema alegado da ação proposta e acessar a passagem de origem, para compreender o conteúdo sem confiar cegamente no resumo.
- **UC-002 — Comparar por tema:** como pessoa interessada em um tema, quero identificar convergência de objetivos, semelhança de propostas, diferenças de mecanismo, divergências explícitas e posições não identificadas, para não confundir silêncio com oposição nem objetivo com solução.
- **UC-003 — Comparar dois planos:** como eleitor ou pesquisador, quero examinar dois planos sob as mesmas perguntas e ver as limitações de cobertura e evidência, para interpretar a comparação de forma justa.
- **UC-004 — Auditar uma conclusão:** como auditor, quero partir de uma afirmação comparativa e acessar unidades analíticas, fontes, versões, localizadores e regra aplicada, para reproduzir ou contestar a conclusão.
- **UC-005 — Identificar dependências:** como leitor, quero verificar se uma proposta depende do Executivo, Congresso, orçamento, entes subnacionais, Judiciário, agências, acordos ou outros atores, para compreender seu caminho institucional sem confundir dependência com impossibilidade.
- **UC-006 — Ver o que não foi especificado:** como leitor, quero distinguir falta de detalhamento no material pesquisado de pesquisa ainda pendente, para não interpretar lacuna operacional como posição política.
- **UC-007 — Incorporar nova versão:** como analista, quero registrar um documento atualizado, identificar análises dependentes da versão anterior e revisar itens impactados sem apagar o histórico, para manter resultados atuais e auditáveis.
- **UC-008 — Tratar contradição:** como revisor, quero registrar afirmações incompatíveis dentro de um plano ou entre fontes atribuídas ao mesmo ator, preservando escopo, tempo e hierarquia, para não resolver conflitos por seleção arbitrária.
- **UC-009 — Corrigir classificação:** como colaborador, quero contestar o tema ou a interpretação de uma proposta com evidência e ver a decisão registrada, para que correções sejam transparentes.
- **UC-010 — Adicionar novo ator ou eleição:** como mantenedor, quero incluir novo contexto ou ator sem criar metodologia especial para ele, para preservar extensibilidade e simetria.
- **UC-011 — Avaliar dimensão técnica:** como especialista, quero registrar avaliação separada do conteúdo da proposta, com critério, escopo, evidência e incerteza, para evitar que interpretação técnica pareça fato ou preferência política.
- **UC-012 — Gerar saída derivada:** como responsável por uma publicação, quero reconstruir uma saída executiva ou visual a partir do mesmo conjunto estruturado de evidências, para evitar conclusões editoriais ocultas.

---

## 9. Functional Requirements

### 9.1 Contexto, atores e cobertura

- **FR-001:** O produto DEVE representar contextos eleitorais ou analíticos sem fixá-los à eleição de 2026.
- **FR-002:** O produto DEVE permitir que atores sejam incluídos, removidos, substituídos ou associados a múltiplos contextos sem alterar a estrutura das propostas já analisadas.
- **FR-003:** O produto DEVE representar status eleitoral ou jurídico somente como contexto datado, com fonte, e mantê-lo separado da análise substantiva do plano.
- **FR-004:** A ausência, indisponibilidade, substituição ou atualização de plano DEVE ser explícita e NÃO DEVE ser convertida em julgamento sobre o candidato.
- **FR-005:** O escopo de cada rodada de análise DEVE declarar quais atores, documentos, versões, temas e fontes foram considerados e até qual data.
- **FR-006:** Cobertura incompleta DEVE permanecer visível. A presença de um ator em uma comparação NÃO DEVE sugerir que seu material foi integralmente pesquisado.

### 9.2 Fluxo analítico

- **FR-007:** O produto DEVE suportar os estados conceituais de trabalho `identificado`, `coletado`, `extração pendente`, `extraído`, `normalização pendente`, `normalizado`, `revisão pendente`, `revisado`, `publicável`, `superado` e `correção pendente`, ou equivalentes semanticamente documentados.
- **FR-008:** O estado de trabalho editorial DEVE ser separado do estado substantivo da informação. Por exemplo, “não pesquisado” não é um atributo da política; é um estado do trabalho.
- **FR-009:** Conclusões materiais geradas ou assistidas por IA DEVEM requerer revisão humana registrada antes de serem tratadas como revisadas ou publicáveis.
- **FR-010:** O produto DEVE permitir revisão por unidade, por documento, por tema e por saída comparativa.
- **FR-011:** O produto DEVE impedir que uma saída tratada como final dependa silenciosamente de unidade material ainda marcada como não revisada, ambígua sem sinalização ou fonte não qualificada.
- **FR-012:** O produto DEVE permitir registrar discordância fundamentada sem obrigar falsa resolução quando a evidência sustenta mais de uma leitura razoável.

### 9.3 Separação de tipos de afirmação

- **FR-013:** Cada afirmação analítica DEVE ser identificável como `fato de fonte`, `interpretação/classificação`, `avaliação técnica` ou `explicação editorial`.
- **FR-014:** Interpretações NÃO DEVEM ser apresentadas como citações, fatos ou intenções não declaradas.
- **FR-015:** Avaliações técnicas DEVEM declarar critério, evidência externa relevante, pressupostos, limitações e incerteza.
- **FR-016:** Explicações editoriais NÃO DEVEM introduzir conclusões materiais ausentes dos registros estruturados e da metodologia.

### 9.4 Revisão e contribuição

- **FR-017:** O produto DEVE permitir que cada decisão material de extração, classificação, comparação ou correção tenha autoria ou responsabilidade registrada.
- **FR-018:** Contribuições públicas DEVEM ser avaliadas por evidência, aderência metodológica, consistência taxonômica e reprodutibilidade, não pela identidade ou preferência política do contribuidor.
- **FR-019:** O resultado da revisão de uma contribuição material DEVERIA registrar aceite, rejeição ou pendência e sua justificativa.
- **FR-020:** O produto DEVE suportar verificações de simetria antes de uma análise comparativa ser considerada concluída.
- **FR-021:** A revisão humana DEVE ser proporcional ao risco: extrações factuais exigem ao menos uma revisão humana; classificações e comparações materiais exigem segunda revisão independente; avaliações jurídicas, fiscais, científicas ou equivalentes de alta sensibilidade exigem revisão especializada; correções materiais exigem revisão por pessoa diferente da autora da mudança.
- **FR-022:** O produto DEVE distinguir `recorte de pesquisa`, definido por decisão editorial documentada sem alegar candidatura confirmada, de `recorte eleitoral oficial`, composto segundo registros oficiais datados. Os cinco nomes iniciais pertencem ao primeiro até que fontes verificáveis sustentem eventual inclusão no segundo.
- **FR-023:** Uma interpretação alternativa fundamentada DEVE ser apresentada publicamente quando, após revisão, possuir evidência verificável e puder alterar materialmente atribuição, significado, classificação, equivalência, contradição ou avaliação. Discordâncias editoriais sem efeito material PODEM permanecer apenas no histórico auditável.

---

## 10. Data and Evidence Requirements

Esta seção define informação conceitual necessária, não um schema físico.

### 10.1 Contexto e ator

- **DATA-001:** Um contexto DEVE registrar natureza da análise, eleição ou período aplicável, cargo quando houver, jurisdição, datas relevantes e versão do recorte.
- **DATA-002:** Um ator DEVE possuir identidade estável independente de grafia, partido, candidatura ou status em uma eleição específica.
- **DATA-003:** A participação do ator em um contexto DEVE poder registrar nome usado, relação com partido ou coalizão, status datado, fonte do status e intervalo de validade conhecido.
- **DATA-004:** Informações políticas, eleitorais ou jurídicas contextuais NÃO DEVEM compor nem alterar métricas sobre o conteúdo do plano.

### 10.2 Documento e fonte

- **DATA-005:** Cada documento DEVE registrar título, ator ou organização responsável, contexto, tipo de fonte, origem, data declarada quando houver, data de coleta, versão ou edição conhecida, idioma, estado de disponibilidade e identificador de integridade quando aplicável.
- **DATA-006:** O produto DEVE distinguir documento, versão documental e cópia coletada. Uma nova coleta do mesmo conteúdo não é necessariamente uma nova versão; conteúdo alterado não deve ser tratado como idêntico.
- **DATA-007:** Cada documento DEVE registrar sua posição na hierarquia de fontes e sua relação com outros documentos, como `incorpora`, `referencia`, `complementa`, `substitui`, `corrige`, `traduz` ou `reproduz`.
- **DATA-008:** Restrições de acesso, licença, direitos autorais, indisponibilidade ou impossibilidade de preservar cópia DEVEM ser registradas sem ocultar os metadados e a trilha permitida.

### 10.3 Unidade de evidência

- **DATA-009:** Toda afirmação material DEVE apontar para uma unidade de evidência com documento, versão, passagem ou paráfrase fiel, localizador e contexto suficiente para evitar interpretação enganosa.
- **DATA-010:** O localizador DEVE usar a referência mais precisa disponível, como página, seção, título, parágrafo, tabela ou marcador temporal, e declarar quando a fonte não permite localização estável.
- **DATA-011:** Citações DEVEM preservar fidelidade textual e ser distinguíveis de paráfrases. Supressões ou recortes NÃO DEVEM inverter ou ocultar o sentido do contexto relevante.
- **DATA-012:** Uma evidência PODE sustentar múltiplas unidades analíticas, e uma unidade analítica PODE depender de múltiplas evidências; essas relações DEVEM permanecer explícitas.
- **DATA-013:** Evidência externa usada em avaliação técnica DEVE ser distinguida de fonte usada para atribuir proposta ao candidato.

### 10.4 Unidade analítica de proposta

- **DATA-014:** A unidade analítica DEVE ser granular o suficiente para que uma ação e suas propriedades possam ser comparadas, sem perder o vínculo com o trecho e agrupamento originais.
- **DATA-015:** Quando um trecho contém várias ações separáveis, elas DEVEM poder ser representadas como unidades relacionadas. Quando dividir destruir o sentido, a unidade composta e sua justificativa DEVEM ser preservadas.
- **DATA-016:** Cada unidade DEVE poder representar separadamente: problema/diagnóstico, objetivo, proposta/ação, mecanismo, recursos, financiamento, dependências, cronograma, indicador, riscos/trade-offs e evidências.
- **DATA-017:** A unidade DEVE preservar a formulação original ou uma paráfrase fiel e, separadamente, a normalização analítica.
- **DATA-018:** A unidade DEVE registrar ator, contexto, documento, versão, tema, subtema, tipo de afirmação, estado de revisão, incerteza, observações e histórico relevante.
- **DATA-019:** Relações entre unidades DEVEM poder expressar `detalha`, `depende de`, `é parte de`, `substitui`, `repete`, `entra em tensão com`, `contradiz` e `é exemplo de`, sem exigir que toda relação seja usada.
- **DATA-020:** Repetições do mesmo conteúdo dentro de um plano NÃO DEVEM inflar contagens de propostas. A deduplicação analítica DEVE preservar todas as ocorrências de evidência e sua justificativa.

### 10.5 Taxonomia

- **DATA-021:** A taxonomia comum DEVE incluir, no mínimo:
  - economia e produtividade;
  - fiscal e dívida pública;
  - tributação;
  - trabalho e renda;
  - proteção social;
  - segurança pública e justiça;
  - saúde;
  - educação;
  - infraestrutura e logística;
  - energia;
  - meio ambiente e clima;
  - agricultura;
  - administração pública e eficiência do Estado;
  - instituições e sistema político;
  - ciência, tecnologia, inovação e inteligência artificial;
  - política externa e comércio internacional;
  - defesa, fronteiras e soberania.
- **DATA-022:** Uma unidade DEVE poder pertencer a mais de um tema ou subtema quando seu conteúdo for transversal.
- **DATA-023:** Cada classificação temática DEVE possuir justificativa verificável. A classificação canônica DEVE ser multitemática; um tema organizacional PODE ser escolhido para uma saída específica mediante regra e justificativa, sem alterar os temas originais, implicar maior importância substantiva ou duplicar a unidade em contagens.
- **DATA-024:** A taxonomia DEVE possuir definições, critérios de inclusão, exclusão, fronteiras e exemplos limítrofes suficientes para aplicação consistente.
- **DATA-025:** Mudanças taxonômicas DEVEM ser versionadas, justificadas e avaliadas retroativamente em todos os planos dentro do mesmo escopo comparativo.
- **DATA-026:** Categorias novas NÃO DEVEM ser criadas para um único candidato sem verificar se a mesma regra deve ser aplicada aos demais.

### 10.6 Dependências e avaliações técnicas

- **DATA-027:** Dependências institucionais DEVEM poder registrar, conforme relevante: ação do Executivo, lei ordinária, lei complementar, emenda constitucional, aprovação orçamentária, estados, municípios, agências reguladoras, Judiciário, acordo internacional, setor privado e coordenação multi-institucional.
- **DATA-028:** Uma dependência DEVE ser separada de um juízo de inviabilidade. Seu efeito sobre risco, prazo ou implementação exige avaliação própria e evidência.
- **DATA-029:** Para impacto fiscal material, a unidade DEVE poder registrar custo ou impacto declarado, horizonte, fonte de recursos, compensação e pressupostos; a ausência desses elementos DEVE ser explicitada sem estimativa inventada.
- **DATA-030:** Recursos DEVEM incluir não apenas dinheiro, mas também pessoal, capacidade administrativa, infraestrutura, dados, tecnologia, coordenação e outros insumos quando indicados ou tecnicamente avaliados.
- **DATA-031:** Dimensões técnicas futuras — como especificidade, mensurabilidade, clareza fiscal, viabilidade jurídica, viabilidade operacional, detalhamento, cronograma, coerência, dependência e suporte por evidências — DEVEM permanecer separadas, com rubrica e base de evidência próprias.
- **DATA-032:** Nenhuma dimensão técnica DEVE ser agregada a uma nota geral sem nova decisão metodológica explícita que atenda integralmente à Constitution.
- **DATA-033:** No primeiro produto, detalhamento DEVE ser comunicado prioritariamente pela presença, ausência ou estado de elementos estruturados — como mecanismo, financiamento, cronograma, indicador e dependências — sem convertê-los em nota. Métricas graduadas permanecem adiadas até validação específica de suas rubricas.
- **DATA-034:** Os temas constitucionais formam o núcleo estável da taxonomia. Subtemas DEVEM integrar dicionário metodológico com definição, critérios de inclusão e exclusão e exemplos limítrofes; extensões só PODEM ser adotadas após teste simétrico contra todo o recorte aplicável, com versionamento e reavaliação retroativa.
- **DATA-035:** Cada fonte DEVE preservar seu idioma original. Tradução DEVE ser tratada como artefato derivado, identificar se foi humana ou assistida, manter vínculo com o original e expor incerteza material. O primeiro produto editorial será em português, sem impedir suporte conceitual a outros idiomas.

---

## 11. Source Ingestion Requirements

- **SRC-001:** A atribuição de proposta DEVE priorizar o plano oficial registrado perante a autoridade eleitoral competente.
- **SRC-002:** A hierarquia de fontes DEVE ser aplicada na ordem definida pela Constitution, e cada fonte DEVE expor seu nível.
- **SRC-003:** Fonte inferior NÃO DEVE substituir, corrigir ou ampliar silenciosamente fonte superior. Diferenças DEVEM permanecer visíveis e contextualizadas.
- **SRC-004:** Material complementar DEVE ser identificado como tal e sua relação formal ou informal com o plano registrado DEVE ser declarada.
- **SRC-005:** Declaração direta, material de campanha, jornalismo e interpretação de terceiros NÃO DEVEM ser apresentados como conteúdo do plano oficial.
- **SRC-006:** Para afirmar que um plano oficial não foi localizado, a pesquisa DEVE registrar fontes consultadas, data, termos ou caminho de busca suficiente e limitações. “Não localizado” não significa “não existe”.
- **SRC-007:** Cada coleta DEVE preservar metadados suficientes para detectar atualização, substituição ou retirada do documento.
- **SRC-008:** Quando uma versão posterior for identificada, o produto DEVE manter a versão analisada anteriormente, relacionar as versões e sinalizar análises potencialmente afetadas.
- **SRC-009:** Conteúdo obtido por transcrição, OCR, tradução ou outro processo transformador DEVE registrar o tipo de transformação e permitir confronto com o original quando legal e tecnicamente possível.
- **SRC-010:** Falhas de extração, páginas ilegíveis, anexos ausentes e conteúdo inacessível DEVEM ser registrados como limitações de coleta, não como ausência de proposta.
- **SRC-011:** A autenticidade ou oficialidade incerta de uma fonte DEVE ser sinalizada e impedir atribuição definitiva até revisão suficiente.
- **SRC-012:** O recorte de fontes usado para cada análise DEVE ter uma data de corte explícita.
- **SRC-013:** Fontes externas para avaliação técnica DEVEM passar por critérios equivalentes de relevância, qualidade e atualidade em propostas comparáveis.
- **SRC-014:** Evidências externas credíveis e conflitantes DEVERIAM ser representadas quando não houver fundamento robusto para escolher apenas uma.
- **SRC-015:** Um tema ou elemento só PODE ser declarado pesquisado após protocolo de cobertura que registre: disponibilidade e integridade dos documentos; leitura ou extração completa dentro do escopo; classificação temática; verificação dirigida do elemento; anexos, partes ilegíveis e fontes complementares incluídas; e revisão humana da conclusão de ausência.
- **SRC-016:** Quando o plano oficial não estiver disponível, localizado ou com oficialidade resolvida, o produto DEVE registrar esse estado, a busca e a data de corte. Fontes inferiores PODEM sustentar análise provisória separada e claramente rotulada, mas NÃO DEVEM ocupar o lugar do plano oficial; o aparecimento posterior deste exige reavaliação.
- **SRC-017:** Fontes ativas DEVEM passar por verificação híbrida: na coleta; ao menos semanalmente durante pesquisa ativa; antes do congelamento de uma rodada analítica; até 24 horas antes de publicação material; e extraordinariamente diante de notícia verificável de registro, substituição ou atualização. A última data de verificação DEVE permanecer visível.
- **SRC-018:** Declarações posteriores ao plano DEVEM permanecer em camada documental própria e poder relacionar-se ao plano como `confirma`, `detalha`, `amplia`, `altera`, `contradiz`, `revoga declaradamente` ou `relação indeterminada`. Elas NÃO DEVEM reescrever retroativamente o plano oficial e só DEVEM aparecer na síntese quando forem materiais à compreensão da posição corrente.
- **SRC-019:** Cada fonte DEVE registrar origem, titular ou responsável aparente, licença e restrições conhecidas. Metadados, integridade e versão DEVEM ser preservados; cópia ou redistribuição integral só PODE ocorrer quando juridicamente permitida. Na dúvida, o produto DEVE preferir trechos estritamente necessários ou paráfrases rastreáveis e exigir revisão jurídica especializada antes de publicação ou redistribuição de maior alcance.

---

## 12. Proposal Normalization Requirements

- **NORM-001:** A normalização DEVE separar diagnóstico, objetivo, proposta e mecanismo, mesmo quando o texto original os mistura.
- **NORM-002:** O sistema analítico NÃO DEVE transformar diagnóstico, valor, aspiração, slogan, meta ou crítica em proposta de ação sem fundamento textual.
- **NORM-003:** Um objetivo compartilhado NÃO DEVE ser usado como evidência suficiente de proposta compartilhada.
- **NORM-004:** Propostas semelhantes NÃO DEVEM ser usadas como evidência suficiente de mecanismos idênticos.
- **NORM-005:** A paráfrase normalizada DEVE conservar agente, ação, objeto, alcance, condição e modalidade relevantes presentes na fonte, incluindo expressões como “avaliar”, “promover”, “garantir” ou “implementar”.
- **NORM-006:** O grau de compromisso expresso pela fonte NÃO DEVE ser intensificado nem enfraquecido na normalização.
- **NORM-007:** Conteúdo implícito só PODE ser registrado como interpretação, com justificativa e incerteza; NÃO PODE ser apresentado como posição declarada.
- **NORM-008:** Cada elemento do modelo analítico DEVE manter seu próprio estado de especificação. Uma proposta pode, por exemplo, ter mecanismo especificado e financiamento não especificado.
- **NORM-009:** A granularidade adotada DEVE ser consistente entre planos. Exceções DEVEM ser justificadas pelo conteúdo, não pela identidade do candidato.
- **NORM-010:** Uma proposta transversal DEVE poder ser encontrada em todos os temas pertinentes sem ser contada como várias propostas independentes.
- **NORM-011:** Contradições ou tensões internas NÃO DEVEM ser resolvidas por seleção silenciosa de um trecho. Ambas as evidências, seu escopo, temporalidade e possível reconciliação DEVEM ser registradas.
- **NORM-012:** Diferenças entre versões ou níveis de fonte DEVEM ser tratadas como evolução, complementação, tensão ou contradição conforme evidência, sem presumir revogação quando ela não for indicada.
- **NORM-013:** Riscos e trade-offs extraídos do próprio plano DEVEM ser distinguíveis daqueles identificados por avaliação técnica externa.
- **NORM-014:** A normalização DEVE manter vínculo entre unidades separadas que faziam parte de uma mesma passagem, programa, eixo ou cadeia causal.
- **NORM-015:** Termos técnicos, siglas e nomes de programas DEVERIAM possuir explicação curta e neutra quando necessários à compreensão.
- **NORM-016:** A unidade mínima DEVE representar um compromisso de política pública que possa ser adotado, alterado ou removido independentemente. Ações com instrumento, público, responsável ou condição materialmente independentes DEVEM ser separáveis; programas amplos DEVEM poder relacionar uma unidade-pai a ações-filhas, preservando a passagem e o contexto originais.

---

## 13. Comparative Analysis Requirements

### 13.1 Relações comparativas

- **CMP-001:** Comparações DEVEM ocorrer separadamente nos níveis de problema, objetivo, proposta, mecanismo e, quando houver base, implementação e resultado esperado.
- **CMP-002:** O produto DEVE representar pelo menos as relações: `mesmo objetivo`, `objetivo relacionado`, `proposta equivalente`, `proposta parcialmente equivalente`, `proposta relacionada mas distinta`, `mecanismo equivalente`, `mecanismo diferente`, `divergência explícita`, `tensão`, `sem posição identificada` e `comparação inconclusiva`.
- **CMP-003:** “Proposta parcialmente equivalente” DEVE declarar quais componentes coincidem e quais diferem; o rótulo isolado é insuficiente.
- **CMP-004:** Divergência explícita exige evidência de posições incompatíveis ou de reversão/rejeição declarada. Silêncio, falta de detalhe ou ausência de pesquisa NÃO constituem divergência.
- **CMP-005:** Uma relação comparativa DEVE apontar para todas as unidades e evidências que a sustentam, além da regra ou justificativa aplicada.
- **CMP-006:** Relações comparativas DEVEM registrar escopo temático, data de corte, versões comparadas, incerteza e estado de revisão.
- **CMP-007:** Relações simétricas, como equivalência, DEVEM produzir o mesmo resultado independentemente da ordem dos candidatos. Relações direcionais DEVEM explicitar a direção.
- **CMP-008:** Comparações de grupo NÃO DEVEM ocultar diferenças relevantes presentes nas comparações entre unidades individuais.

### 13.2 Ausência, cobertura e denominadores

- **CMP-009:** “Sem posição identificada” só PODE ser usado após pesquisa concluída no escopo declarado; antes disso, o estado deve ser “não pesquisado” ou equivalente.
- **CMP-010:** Saídas comparativas DEVEM indicar cobertura documental e analítica suficiente para interpretar seus resultados.
- **CMP-011:** Planos mais longos ou detalhados NÃO DEVEM ser considerados melhores por contagem bruta de páginas, palavras, menções ou unidades extraídas.
- **CMP-012:** Se contagens forem exibidas, elas DEVEM declarar definição, unidade de contagem, deduplicação, cobertura, denominador e limitações. Contagem de propostas NÃO é métrica de qualidade.
- **CMP-013:** Uma proposta ausente do plano oficial mas presente em material complementar DEVE aparecer com essa qualificação e não como equivalente a uma proposta do plano oficial sem sinalização.

### 13.3 Análise técnica comparada

- **CMP-014:** O mesmo conjunto de perguntas técnicas relevantes DEVE ser aplicado a todas as propostas comparáveis.
- **CMP-015:** Escrutínio fiscal DEVE ser simétrico entre aumento de despesa, redução de receita, subsídio, investimento, transferência e aumento de arrecadação.
- **CMP-016:** Evidência externa NÃO DEVE ser selecionada de forma favorável para uma proposta e adversarial para outra sob condições equivalentes.
- **CMP-017:** Viabilidade jurídica, fiscal ou operacional DEVE ser apresentada como avaliação técnica condicionada, não como fato do plano nem como preferência política.
- **CMP-018:** Dependência de Congresso ou de outra instituição NÃO DEVE ser rotulada automaticamente como inviabilidade.
- **CMP-019:** Métricas, se futuramente adotadas, DEVEM permanecer dimensionais, explicar tratamento de dados ausentes e ser reproduzíveis a partir dos registros avaliados.
- **CMP-020:** Comparações temporais DEVEM controlar versão de documento e contexto; conclusões de versões distintas não podem ser combinadas silenciosamente.
- **CMP-021:** Equivalência DEVE ser avaliada, conforme aplicável, pelos componentes `ação`, `instrumento ou mecanismo`, `público-alvo`, `alcance`, `responsável institucional`, `condições`, `horizonte temporal` e `resultado pretendido`. Equivalência exige compatibilidade dos componentes materiais; equivalência parcial exige núcleo comum e diferenças identificadas; relação temática ou de objetivo sem núcleo de ação comum NÃO constitui equivalência.
- **CMP-022:** Evidência externa para avaliação material DEVE seguir protocolo acionado por pergunta explícita de custo, viabilidade, efeito esperado, restrição ou precedente e registrar critérios de fonte, data de corte, inclusão e exclusão, busca por evidência conflitante, limitações e regra de encerramento. Casos equivalentes DEVEM receber protocolo equivalente.

---

## 14. Neutrality and Symmetry Requirements

- **NEUT-001:** Mesma taxonomia, perguntas, hierarquia de fontes, critérios de evidência e estados de incerteza DEVEM ser aplicados a todos os atores.
- **NEUT-002:** Identidade, ideologia, partido, popularidade, cobertura de imprensa, controvérsia, situação jurídica ou histórico pessoal NÃO DEVEM alterar o padrão analítico.
- **NEUT-003:** Linguagem analítica DEVE ser descritiva, direta e não persuasiva. Rótulos ideológicos só DEVEM ser usados quando analiticamente necessários, definidos e sustentados.
- **NEUT-004:** Slogans e formulações de campanha NÃO DEVEM virar rótulos analíticos, salvo quando citados e claramente identificados.
- **NEUT-005:** Visual prominence, ordem e nível de detalhe em saídas comparáveis NÃO DEVEM favorecer ou diminuir ator sem regra explícita e neutra.
- **NEUT-006:** A quantidade de pesquisa, crítica ou evidência externa dedicada a casos comparáveis DEVE ser equivalente ou ter diferença justificada por relevância documentada.
- **NEUT-007:** Revisões DEVEM procurar pressupostos não sustentados, enquadramento ideológico, assimetria, excesso de confiança, causalidade indevida e alternativas omitidas.
- **NEUT-008:** Conclusão fortemente unilateral DEVERIA registrar busca razoável por contraevidência ou interpretação alternativa.
- **NEUT-009:** O produto NÃO DEVE produzir recomendação eleitoral, ranking implícito ou linguagem que transforme dimensão técnica em mérito político geral.
- **NEUT-010:** A ordem de apresentação dos candidatos DEVE seguir regra pública, estável e não valorativa no contexto de cada saída.
- **NEUT-011:** Listas técnicas, índices e conjuntos de dados DEVEM usar ordem alfabética estável; comparações solicitadas DEVEM respeitar a ordem escolhida pela pessoa usuária; visões editoriais repetidas DEVEM usar rotação determinística e documentada. Nenhuma ordem PODE derivar de pontuação, pesquisa eleitoral, status jurídico ou julgamento editorial.

---

## 15. Traceability and Provenance Requirements

- **TRACE-001:** Toda afirmação material atribuída a um ator DEVE ser rastreável a documento, versão, evidência e localizador.
- **TRACE-002:** Toda interpretação material DEVE ser rastreável à evidência interpretada, regra metodológica, responsável e estado de revisão.
- **TRACE-003:** Toda avaliação técnica DEVE ser rastreável à proposta avaliada, critério, evidências externas, pressupostos e limitações.
- **TRACE-004:** Toda conclusão comparativa DEVE ser reconstruível a partir das unidades analíticas relacionadas e da regra comparativa.
- **TRACE-005:** Toda saída derivada DEVE permitir identificar o recorte e a versão dos dados e da metodologia que a produziram.
- **TRACE-006:** Transformações assistidas por IA DEVEM registrar propósito, entrada ou referência recuperável, resultado material, regras aplicadas, incerteza e revisão humana; o registro não precisa expor raciocínio interno privado do modelo.
- **TRACE-007:** Quando automação alterar segmentação, classificação, resumo ou comparação, a transformação DEVE ser reproduzível ou suficientemente documentada para auditoria equivalente.
- **TRACE-008:** A cadeia entre fonte original, cópia coletada, trecho extraído, normalização, comparação e apresentação NÃO DEVE possuir salto material sem registro.
- **TRACE-009:** Uma pessoa auditora DEVE conseguir identificar quais resultados dependem de determinada versão de fonte.
- **TRACE-010:** Exceções de abertura por licença, privacidade, segurança ou restrição legal DEVEM ser registradas e não podem ocultar a metodologia ou a justificativa de conclusão material.
- **TRACE-011:** O pacote mínimo de auditoria de uso material de IA DEVE registrar finalidade, fontes e versões, ferramenta ou classe de modelo e data, versão das instruções ou regras, resultado estruturado, incertezas, revisão humana e alterações do revisor. Não se exige armazenar raciocínio interno privado nem conteúdo cuja retenção seja ilegal ou indevida.

---

## 16. Uncertainty and Missing Data Requirements

### 16.1 Vocabulário mínimo

- **UNC-001:** O produto DEVE distinguir pelo menos:
  - `não pesquisado`: a etapa de pesquisa necessária ainda não foi concluída;
  - `não localizado nas fontes pesquisadas`: busca concluída no escopo declarado sem encontrar o elemento;
  - `especificado`: a fonte fornece informação suficiente para o elemento sob a regra aplicável;
  - `parcialmente especificado`: parte relevante existe, mas componentes necessários permanecem ausentes;
  - `ambíguo`: há mais de uma interpretação material razoável;
  - `contraditório`: evidências aplicáveis sustentam afirmações incompatíveis não reconciliadas;
  - `dependente de fonte complementar`: o elemento não está no plano oficial ou só se completa em material de nível inferior;
  - `fonte indisponível ou ilegível`: não foi possível examinar o conteúdo necessário;
  - `não aplicável`: o elemento não faz sentido para aquela unidade, com justificativa.
- **UNC-002:** “Não especificado” ou equivalente DEVE sempre informar o universo pesquisado; não é uma afirmação absoluta sobre tudo o que o ator já declarou.
- **UNC-003:** Dados ausentes NÃO DEVEM ser convertidos em zero, oposição, apoio, baixa qualidade ou falha de política.
- **UNC-004:** Incerteza DEVE poder ser atribuída separadamente à autenticidade da fonte, extração, interpretação, classificação temática, relação comparativa e avaliação técnica.
- **UNC-005:** Qualquer escala de confiança DEVE possuir rubrica pública e NÃO DEVE simular precisão maior que a evidência permite.
- **UNC-006:** Contradição DEVE registrar as evidências conflitantes e, quando conhecido, diferenças de data, escopo, público, versão e nível de fonte.
- **UNC-007:** Contradições resolvidas posteriormente DEVEM manter o histórico da resolução e não apagar o conflito observado.
- **UNC-008:** Saídas resumidas DEVEM exibir incerteza material; o detalhe não pode ser usado para esconder ressalva que mudaria a interpretação da síntese.
- **UNC-009:** `Contradição` exige afirmações aplicáveis ao mesmo escopo e período que não possam ser simultaneamente verdadeiras ou implementadas; `tensão` admite coexistência, mas envolve disputa de recursos, incentivos opostos ou prejuízo recíproco de objetivos; diferenças reconciliadas por público, prazo, território ou condição DEVEM ser tratadas como diferença contextual; evidência insuficiente DEVE resultar em ambiguidade.
- **UNC-010:** O primeiro produto NÃO DEVE produzir confiança geral numérica ou ordinal. Incerteza DEVE ser expressa qualitativamente e separadamente para oficialidade da fonte, extração, interpretação, classificação temática, comparação e avaliação técnica.

---

## 17. Correction and Versioning Requirements

- **VER-001:** Documentos, metodologia, taxonomia, unidades analíticas, comparações e saídas publicadas DEVEM possuir identidade e versão ou histórico suficiente para distinguir estados materiais.
- **VER-002:** Uma nova versão de fonte NÃO DEVE sobrescrever a versão anteriormente analisada.
- **VER-003:** Ao detectar mudança de fonte, o produto DEVE identificar registros dependentes e marcar necessidade de reavaliação.
- **VER-004:** Uma correção material DEVE registrar o estado anterior, estado novo, motivo, evidência ou regra, responsável, data e resultados afetados.
- **VER-005:** Correção editorial sem efeito material PODE ter tratamento simplificado, desde que não altere sentido, classificação, comparação ou evidência.
- **VER-006:** Mudança de metodologia ou taxonomia DEVE informar escopo de impacto e exigir reaplicação consistente aos atores comparáveis.
- **VER-007:** Saídas históricas DEVEM permanecer associadas ao conjunto de fontes, dados e metodologia usado em sua geração, mesmo após novas versões.
- **VER-008:** Conteúdo superado DEVE permanecer auditável e claramente sinalizado como não corrente.
- **VER-009:** Alegações de atualidade DEVEM declarar data de corte. “Atual” sem data verificável NÃO é aceitável para status eleitoral, jurídico ou documental.
- **VER-010:** O histórico DEVE permitir distinguir correção de erro, mudança de interpretação, atualização de fonte e mudança metodológica.
- **VER-011:** Uma alteração é material quando modifica atribuição, significado, alcance, fonte ou versão relevante, componente analítico, classificação, relação comparativa, estado de incerteza, avaliação técnica ou saída pública derivada. Alterações exclusivamente tipográficas ou editoriais sem mudança de sentido PODEM usar histórico simplificado.

---

## 18. Output / Presentation Requirements

Esta seção define comportamento e conteúdo, não layout ou tecnologia.

- **OUT-001:** Saídas DEVEM derivar da mesma base estruturada de evidências e análises sempre que tecnicamente possível.
- **OUT-002:** O produto DEVE suportar progressive disclosure em cinco níveis conceituais: visão executiva, comparação de alto valor, análise temática, detalhe de proposta e evidência/fonte.
- **OUT-003:** O produto DEVE suportar visão executiva, comparação candidato a candidato, comparação por tema, tabela geral, convergências, divergências, propostas exclusivas, mecanismos distintos, detalhamento, dependências e rastreabilidade.
- **OUT-004:** “Proposta exclusiva” DEVE significar apenas que não foi encontrada equivalente no recorte pesquisado e na data de corte; NÃO DEVE afirmar originalidade histórica absoluta.
- **OUT-005:** Toda síntese DEVE permitir aprofundamento até evidência e metodologia aplicável.
- **OUT-006:** Comparações DEVEM mostrar a diferença entre mesmo objetivo, proposta semelhante e mecanismo diferente.
- **OUT-007:** Ausência, incerteza, fonte complementar, cobertura incompleta e contradição material DEVEM permanecer visíveis em saídas relevantes.
- **OUT-008:** Tabelas e visualizações DEVEM declarar unidade, universo, data de corte, regras de agregação e tratamento de dados ausentes.
- **OUT-009:** Gráficos, heatmaps e matrizes só DEVEM usar classificações ou métricas definidas e reproduzíveis e NÃO DEVEM sugerir precisão indevida.
- **OUT-010:** Nenhuma apresentação DEVE usar zero para representar informação ausente, salvo quando zero for o valor factual medido e sustentado.
- **OUT-011:** Quantidade de texto, páginas ou propostas NÃO DEVE ser apresentada como indicador de qualidade do plano.
- **OUT-012:** O produto DEVE suportar relatório ou documento final e eventual experiência pública navegável sem exigir duplicação ou divergência da análise subjacente.
- **OUT-013:** Contexto político ou jurídico, quando necessário, DEVE aparecer separado da análise de políticas e acompanhado de data e fonte.
- **OUT-014:** Citações DEVEM ser usadas apenas quando a formulação original for importante; paráfrases concisas são preferíveis quando preservam o sentido.
- **OUT-015:** Ordem, filtros, agregações ou destaques NÃO DEVEM criar ranking oculto ou preferência editorial.

---

## 19. Accessibility Requirements

- **ACC-001:** Conteúdo destinado ao público geral DEVE usar português claro, frases diretas e explicação curta de termos técnicos essenciais.
- **ACC-002:** Simplificação NÃO DEVE remover incerteza, dependência, condição, trade-off ou distinção material.
- **ACC-003:** Informação essencial NÃO DEVE depender exclusivamente de cor, forma, posição ou recurso visual.
- **ACC-004:** Toda visualização futura DEVE possuir alternativa textual que comunique sua conclusão, escopo e limitações relevantes.
- **ACC-005:** Tabelas e comparações DEVEM possuir rótulos compreensíveis fora do contexto visual imediato.
- **ACC-006:** Links ou referências de fonte DEVEM ter descrição identificável e indicar, quando relevante, formato, idioma, indisponibilidade ou restrição de acesso.
- **ACC-007:** A leitura resumida DEVE permanecer útil sem impedir acesso aos níveis técnico e probatório.
- **ACC-008:** A linguagem DEVE evitar sarcasmo, enquadramento emocional, jargão partidário e pressuposição de conhecimento especializado.

---

## 20. Quality Attributes

- **QA-001 — Neutralidade:** regras analíticas independem da identidade e posição política do ator.
- **QA-002 — Auditabilidade:** um revisor consegue reconstruir cada conclusão material.
- **QA-003 — Rastreabilidade:** vínculos entre fonte, evidência, análise, comparação e saída são preservados.
- **QA-004 — Reprodutibilidade:** transformações importantes podem ser repetidas ou auditadas de modo equivalente.
- **QA-005 — Consistência:** taxonomia, estados e critérios produzem tratamento equivalente para casos equivalentes.
- **QA-006 — Extensibilidade:** novos contextos, atores, documentos e temas não exigem ruptura conceitual.
- **QA-007 — Atualizabilidade:** mudanças documentais e metodológicas propagam revisões sem destruir o histórico.
- **QA-008 — Compreensibilidade:** público geral entende a síntese e público técnico acessa detalhes suficientes.
- **QA-009 — Fidelidade:** resumo e normalização preservam modalidade, alcance, condições e limitações da fonte.
- **QA-010 — Concisão:** saídas priorizam informação de alto valor sem apagar distinções materiais.
- **QA-011 — Robustez à heterogeneidade:** diferenças de tamanho, formato e nível de detalhe entre planos não quebram o método nem viram proxy de qualidade.
- **QA-012 — Transparência:** critérios, versões, incertezas, correções e exceções relevantes são públicos por padrão, observadas restrições legítimas.
- **QA-013 — Revisabilidade humana:** toda conclusão material assistida por automação pode ser inspecionada, contestada e corrigida.

---

## 21. Acceptance Criteria

### 21.1 Fonte e rastreabilidade

- **AC-001:** Dada uma proposta publicada, um auditor consegue identificar ator, contexto, documento, tipo de fonte, versão/coleta, trecho ou paráfrase fiel e localizador.
- **AC-002:** Dada uma conclusão comparativa, um auditor consegue reconstruí-la a partir das unidades, evidências e regra aplicável sem depender de explicação privada da equipe.
- **AC-003:** Dado material de campanha complementar, a saída não o apresenta como parte do plano oficial e deixa explícita sua hierarquia.
- **AC-004:** Dada uma fonte transformada por OCR ou tradução, a transformação e suas limitações estão registradas.

### 21.2 Normalização

- **AC-005:** Dado um trecho que contém somente um objetivo, o produto não o classifica automaticamente como proposta.
- **AC-006:** Dado um trecho com duas ações separáveis, as ações podem ser analisadas separadamente e continuam vinculadas ao contexto original.
- **AC-007:** Dada uma unidade ligada a vários temas, todos os temas pertinentes e as justificativas permanecem disponíveis sem duplicar a proposta em contagens.
- **AC-008:** Dadas afirmações incompatíveis no mesmo plano, ambas permanecem visíveis e a contradição não é resolvida por omissão seletiva.

### 21.3 Ausência e incerteza

- **AC-009:** Antes do encerramento da pesquisa definida, elemento ausente aparece como “não pesquisado”, não como “não especificado”.
- **AC-010:** Após busca concluída, “não localizado” informa quais fontes e data de corte sustentam a conclusão.
- **AC-011:** Nenhuma saída converte dado ausente em zero, oposição, apoio ou nota negativa implícita.
- **AC-012:** Ambiguidade ou baixa confiança material aparece na síntese em que sua omissão mudaria a interpretação.

### 21.4 Comparação

- **AC-013:** Dadas duas propostas com o mesmo objetivo e mecanismos diferentes, a comparação exibe ambas as relações sem chamá-las simplesmente de “iguais”.
- **AC-014:** Dadas propostas parcialmente equivalentes, a comparação identifica componentes comuns e distintos.
- **AC-015:** Dado silêncio de um plano sobre um tema, a comparação não o classifica como divergência explícita.
- **AC-016:** Inverter a ordem dos candidatos não altera uma classificação simétrica.
- **AC-017:** Uma comparação informa versões documentais, cobertura, data de corte e incerteza relevantes.
- **AC-018:** Contagens, quando existentes, explicam deduplicação e não são apresentadas como qualidade.

### 21.5 Simetria e avaliação técnica

- **AC-019:** Uma amostra de propostas comparáveis demonstra aplicação das mesmas perguntas sobre mecanismo, custo, financiamento, cronograma, indicador e dependências.
- **AC-020:** Reduções de receita e aumentos de despesa recebem escrutínio fiscal equivalente sob materialidade equivalente.
- **AC-021:** Avaliação de inviabilidade ou risco identifica critério, evidência, pressupostos e dependências; dependência institucional isolada não basta.
- **AC-022:** Revisão de neutralidade não identifica alteração de linguagem ou padrão probatório baseada na identidade do candidato.

### 21.6 Versionamento e correção

- **AC-023:** Dada uma nova versão de plano, a versão anterior, suas análises e suas saídas históricas continuam identificáveis.
- **AC-024:** Registros afetados por atualização de fonte são detectáveis e não permanecem silenciosamente tratados como atuais.
- **AC-025:** Dada uma correção material, é possível ver estado anterior, novo estado, motivo, evidência, responsável e data.
- **AC-026:** Dada uma mudança taxonômica, seu impacto sobre todos os atores no mesmo recorte é revisado ou explicitamente marcado como pendente.

### 21.7 Apresentação e acesso

- **AC-027:** Uma pessoa consegue obter síntese curta e, a partir dela, chegar ao detalhe e à fonte correspondente.
- **AC-028:** Uma visualização pode ser compreendida por alternativa textual e não depende apenas de cor.
- **AC-029:** Uma saída não introduz classificação material ausente dos dados ou metodologia.
- **AC-030:** O contexto eleitoral ou jurídico aparece datado e separado da avaliação do plano.

### 21.8 IA e revisão humana

- **AC-031:** Toda conclusão material assistida por IA identifica seu estado de revisão humana e a evidência preservada.
- **AC-032:** Uma sugestão de IA incerta não é promovida silenciosamente a conclusão revisada.
- **AC-033:** A trilha registra o papel material da automação sem exigir exposição de raciocínio interno privado.

### 21.9 Clarificações metodológicas validadas

- **AC-034:** Dado um programa com ações independentes, cada ação pode ser comparada separadamente e permanece ligada ao programa-pai e à passagem original.
- **AC-035:** Dada uma alteração de classificação ou de sentido, ela recebe histórico material; dada correção exclusivamente tipográfica, ela pode receber tratamento simplificado.
- **AC-036:** Uma conclusão de “não localizado” só é publicável quando todos os componentes do protocolo de cobertura estão registrados ou suas limitações impedem explicitamente essa conclusão.
- **AC-037:** Dadas duas propostas comparadas, a classificação de equivalência pode ser explicada pelos componentes materiais comuns e diferentes.
- **AC-038:** Dadas duas afirmações aparentemente incompatíveis, escopo, período, público, território e condição são examinados antes da classificação como contradição, tensão, diferença contextual ou ambiguidade.
- **AC-039:** Uma proposta multitemática possui identidade única; o uso de tema organizacional em uma saída não altera sua classificação nem a duplica em contagens.
- **AC-040:** Uma classificação ou comparação material evidencia segunda revisão independente, e uma avaliação técnica de alta sensibilidade evidencia revisão especializada.
- **AC-041:** Na ausência de plano oficial, qualquer análise baseada em fonte inferior aparece como provisória e separada; quando o plano surge, os registros dependentes são marcados para reavaliação.
- **AC-042:** O recorte de pesquisa não é apresentado como lista de candidaturas oficiais, e o recorte eleitoral oficial sempre possui fonte e data.
- **AC-043:** O primeiro produto apresenta elementos de detalhamento separadamente, sem confiança geral, nota de completude ou métrica graduada não validada.
- **AC-044:** Uma avaliação material com evidência externa registra pergunta, protocolo, evidências conflitantes e encerramento; uso material de IA registra o pacote mínimo de auditoria.
- **AC-045:** Todo subtema usado possui entrada no dicionário metodológico e foi testado simetricamente no recorte; uma extensão taxonômica identifica versões e registros pendentes de reavaliação.
- **AC-046:** Uma fonte tratada como corrente mostra última verificação e satisfaz os eventos de verificação aplicáveis antes de uma publicação material.
- **AC-047:** Uma declaração posterior pode ser distinguida do plano oficial, tem data e fonte próprias, declara sua relação com o plano e não altera o registro histórico deste.
- **AC-048:** Para uma fonte publicada ou preservada, é possível identificar licença ou estado de incerteza, fundamento operacional adotado e eventual revisão jurídica exigida.
- **AC-049:** Uma tradução publicada permite acessar a evidência no idioma original, identificar a natureza da tradução e visualizar incerteza capaz de mudar seu sentido.
- **AC-050:** Uma interpretação alternativa material e fundamentada aparece na saída relevante; uma discordância não material permanece recuperável no histórico.
- **AC-051:** A ordem de candidatos de uma saída é reproduzível a partir de regra declarada e não depende de popularidade, pontuação, situação jurídica ou preferência editorial.

### 21.10 Definition of Done para um recorte comparativo

Um recorte só pode ser declarado concluído quando:

1. escopo, atores, fontes, versões e data de corte estão declarados;
2. cobertura e pendências estão explícitas;
3. afirmações materiais são rastreáveis;
4. categorias e perguntas foram aplicadas consistentemente;
5. fatos, interpretações e avaliações técnicas estão separados;
6. objetivos, propostas e mecanismos não foram confundidos;
7. ausências, ambiguidades e contradições estão representadas;
8. dependências e trade-offs materiais estão visíveis;
9. comparações e métricas são reproduzíveis;
10. atualização, correção e proveniência são auditáveis;
11. revisão humana material foi concluída;
12. a síntese é compreensível sem esconder ressalvas determinantes.

### 21.11 Matriz de rastreabilidade dos cenários

Esta matriz fornece cobertura mínima para o planejamento futuro. Ela não substitui os requisitos detalhados.

| Cenário | Requisitos principais | Critérios de aceitação principais |
|---|---|---|
| `UC-001` | `NORM-001–008`, `TRACE-001`, `OUT-002`, `OUT-005` | `AC-001`, `AC-005`, `AC-027` |
| `UC-002` | `CMP-001–013`, `NEUT-011`, `OUT-003`, `OUT-006–007` | `AC-013–018`, `AC-051` |
| `UC-003` | `FR-005–006`, `FR-022`, `CMP-010`, `NEUT-001`, `NEUT-006` | `AC-017`, `AC-019`, `AC-022`, `AC-042` |
| `UC-004` | `SRC-019`, `TRACE-001–011` | `AC-001–004`, `AC-002`, `AC-048` |
| `UC-005` | `DATA-027–030`, `CMP-017–018` | `AC-019`, `AC-021` |
| `UC-006` | `SRC-015`, `UNC-001–010`, `CMP-009` | `AC-009–012`, `AC-036` |
| `UC-007` | `SRC-007–008`, `SRC-017`, `VER-001–011` | `AC-023–026`, `AC-046` |
| `UC-008` | `NORM-011–012`, `UNC-006–009` | `AC-008`, `AC-012`, `AC-038` |
| `UC-009` | `FR-017–019`, `FR-023`, `VER-004`, `VER-010` | `AC-025`, `AC-050` |
| `UC-010` | `FR-001–006`, `FR-022`, `DATA-001–004` | `AC-017`, `AC-026`, `AC-042` |
| `UC-011` | `FR-013–016`, `FR-021`, `DATA-031–033`, `CMP-014–022` | `AC-019–022`, `AC-040`, `AC-043–044` |
| `UC-012` | `TRACE-004–008`, `OUT-001–015` | `AC-002`, `AC-027–030` |

---

## 22. Edge Cases

- **EDGE-001 — Nenhum plano oficial localizado:** registrar pesquisa, data de corte e limitações; materiais inferiores permanecem separados e não viram plano oficial.
- **EDGE-002 — Plano publicado depois da análise:** preservar análise anterior, adicionar nova versão e reabrir itens dependentes.
- **EDGE-003 — Plano substituído sem declaração formal:** registrar mudança observada e incerteza sobre relação entre versões; não presumir revogação.
- **EDGE-004 — Documento sem paginação ou conteúdo dinâmico:** usar melhor localizador estável disponível e registrar limitação.
- **EDGE-005 — Documento escaneado ou ilegível:** marcar falha de extração; não concluir ausência de conteúdo nas partes inacessíveis.
- **EDGE-006 — Mesma proposta repetida em vários capítulos:** consolidar analiticamente quando justificável e preservar todas as ocorrências.
- **EDGE-007 — Parágrafo com programa amplo e muitas ações:** permitir unidade composta e subunidades relacionadas sem fragmentação enganosa.
- **EDGE-008 — Proposta em múltiplos temas:** permitir classificação múltipla com justificativa e contagem sem duplicidade.
- **EDGE-009 — Linguagem aspiracional:** registrar objetivo ou princípio, não inventar ação ou mecanismo.
- **EDGE-010 — Compromisso condicional:** preservar a condição e não resumir como promessa incondicional.
- **EDGE-011 — Números conflitantes no mesmo documento:** preservar ambas as ocorrências, examinar escopo/unidade e marcar contradição se não houver reconciliação.
- **EDGE-012 — Plano contradiz material posterior de campanha:** manter hierarquia, temporalidade e diferença de fonte; não substituir silenciosamente o plano.
- **EDGE-013 — Declaração posterior revoga explicitamente proposta:** registrar revogação como evento atribuído à fonte apropriada sem reescrever o conteúdo histórico do plano.
- **EDGE-014 — Candidato retirado, substituído, inelegível ou não registrado:** atualizar contexto datado sem alterar análise substantiva já realizada.
- **EDGE-015 — Novo candidato incluído tardiamente:** aplicar o mesmo método e sinalizar cobertura desigual até conclusão do trabalho.
- **EDGE-016 — Proposta sem custo indicado:** registrar ausência no escopo; não estimar salvo exercício técnico separado e explícito.
- **EDGE-017 — Proposta depende de vários entes:** representar todas as dependências relevantes, sem reduzir a um único rótulo.
- **EDGE-018 — Evidência externa conflitante:** apresentar conflito e limitações quando não houver base robusta para resolução.
- **EDGE-019 — Tradução altera nuance:** preservar original, tradução e incerteza relevante.
- **EDGE-020 — Classificação razoavelmente contestável:** registrar leitura alternativa fundamentada ou incerteza, em vez de forçar consenso.
- **EDGE-021 — Tema sem qualquer menção:** distinguir documento integralmente pesquisado de páginas ou seções ainda pendentes.
- **EDGE-022 — Fonte removida da internet:** preservar proveniência e cópia quando legalmente permitido; registrar indisponibilidade pública atual.
- **EDGE-023 — Proposta semelhante com públicos-alvo diferentes:** classificar como parcial ou distinta conforme diferença material de alcance.
- **EDGE-024 — Mesma ação por razões diferentes:** permitir semelhança de proposta e divergência de diagnóstico/objetivo simultaneamente.
- **EDGE-025 — Mesma política com escala, prazo ou instrumento diferente:** registrar componentes comuns e diferenças, evitando equivalência total.

---

## 23. Clarification Decision Log

### 23.1 Clarificações validadas em 2026-08-27

As decisões abaixo foram validadas pelas partes interessadas e incorporadas aos requisitos normativos e critérios de aceitação a partir da versão 0.2.0.

| Questão original | Decisão incorporada | Requisitos principais |
|---|---|---|
| `OQ-001` | unidade acionável com relações entre programa-pai e ações-filhas | `NORM-016`, `AC-034` |
| `OQ-002` | materialidade baseada em impacto analítico | `VER-011`, `AC-035` |
| `OQ-003` | protocolo documentado de cobertura | `SRC-015`, `AC-036` |
| `OQ-004` | equivalência avaliada por componentes materiais | `CMP-021`, `AC-037` |
| `OQ-005` | teste contextual para contradição, tensão, diferença e ambiguidade | `UNC-009`, `AC-038` |
| `OQ-006` | classificação multitemática canônica e tema organizacional opcional | `DATA-023`, `AC-039` |
| `OQ-008` | revisão humana proporcional ao risco | `FR-021`, `AC-040` |
| `OQ-010` | análise provisória e separada quando não houver plano oficial | `SRC-016`, `AC-041` |
| `OQ-012` | incerteza qualitativa por dimensão, sem confiança geral | `UNC-010`, `AC-043` |
| `OQ-013` | elementos estruturados separados, sem pontuação inicial | `DATA-033`, `AC-043` |
| `OQ-014` | protocolo de evidência externa acionado por materialidade | `CMP-022`, `AC-044` |
| `OQ-019` | separação entre recorte de pesquisa e recorte eleitoral oficial | `FR-022`, `AC-042` |
| `OQ-020` | pacote mínimo de auditoria do uso material de IA | `TRACE-011`, `AC-044` |

### 23.2 Clarificações validadas em 2026-08-27 — segundo checkpoint

| Questão original | Decisão incorporada | Requisitos principais |
|---|---|---|
| `OQ-007` | núcleo taxonômico estável com extensões controladas | `DATA-034`, `AC-045` |
| `OQ-009` | verificação periódica e orientada a eventos | `SRC-017`, `AC-046` |
| `OQ-011` | declarações posteriores em camada documental separada | `SRC-018`, `AC-047` |
| `OQ-015` | preservação conservadora conforme licença e revisão jurídica | `SRC-019`, `AC-048` |
| `OQ-016` | fonte no idioma original e primeiro produto em português | `DATA-035`, `AC-049` |
| `OQ-017` | publicação de discordâncias conforme materialidade | `FR-023`, `AC-050` |
| `OQ-018` | ordem neutra e reproduzível conforme finalidade | `NEUT-011`, `AC-051` |

### 23.3 Resultado da clarificação

Todas as questões levantadas nesta versão foram decididas e incorporadas aos requisitos e critérios de aceitação. Não há questão metodológica aberta conhecida que bloqueie o `plan.md`. Nova ambiguidade material identificada durante planejamento DEVE retornar primeiro a esta especificação, conforme o fluxo de Spec-Driven Development.

---

## 24. Out of Scope for This Specification

Pertencem a etapas posteriores e NÃO são decididos aqui:

- `plan.md` e `tasks.md`;
- arquitetura de software ou de informação física;
- linguagem de programação, frameworks e bibliotecas;
- banco de dados, formato definitivo de arquivos ou schema físico;
- APIs, endpoints e contratos técnicos;
- componentes, telas, navegação ou identidade visual;
- infraestrutura, hospedagem, cloud, autenticação e observabilidade;
- estrutura concreta de diretórios;
- modelos, provedores, prompts ou pipelines específicos de IA;
- cronograma, orçamento e divisão de tarefas de desenvolvimento;
- análise substantiva completa dos candidatos;
- futuras rubricas quantitativas ainda não introduzidas por nova especificação;
- implementação de gráficos, relatórios ou aplicação pública.

---

## 25. Requirement Map

Para planejamento futuro, os prefixos significam:

| Prefixo | Área |
|---|---|
| `FR` | comportamento funcional e fluxo analítico |
| `DATA` | informação conceitual necessária |
| `SRC` | descoberta, qualificação e coleta de fontes |
| `NORM` | decomposição e normalização de propostas |
| `CMP` | análise comparativa |
| `NEUT` | neutralidade e simetria |
| `TRACE` | rastreabilidade e proveniência |
| `UNC` | incerteza e dados ausentes |
| `VER` | correção e versionamento |
| `OUT` | saídas e apresentação |
| `ACC` | acessibilidade e linguagem |
| `QA` | atributos de qualidade |
| `AC` | critérios verificáveis de aceitação |
| `EDGE` | casos-limite obrigatórios |
| `OQ` | identificadores históricos das questões de clarificação |

---

## 26. Constitutional Compliance Checkpoint

Antes de esta especificação orientar o `plan.md`, a revisão DEVE confirmar:

- todos os candidatos recebem as mesmas perguntas e padrões de evidência;
- fonte oficial permanece distinta de material complementar;
- diagnóstico, objetivo, proposta e mecanismo são entidades analíticas separáveis;
- ausência, pesquisa pendente, ambiguidade e contradição não são confundidas;
- múltiplos temas e equivalência parcial são representáveis;
- tamanho do plano não funciona como proxy de qualidade;
- versões novas não apagam análises antigas;
- tabelas e conclusões são reconstruíveis a partir da evidência;
- correções preservam histórico;
- síntese pública mantém caminho até fonte e metodologia;
- contexto eleitoral e jurídico permanece separado do conteúdo;
- nenhuma métrica ou apresentação cria ranking oculto;
- conclusões materiais assistidas por IA permanecem verificáveis e sujeitas a revisão humana.

Se qualquer item falhar, a especificação deve ser revisada antes de avançar.
