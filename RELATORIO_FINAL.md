# Relatório final — Operação Refactor 2.5D

## 1. Objetivo e escopo

Esta operação auditou o repositório `jon4thas/AtvPaulo`, investigou a possível existência de um God Object e realizou uma refatoração mínima no núcleo da simulação em Go.

O escopo foi limitado ao código da implementação principal e não incluiu uma nova funcionalidade de jogo, pois nenhuma funcionalidade nova foi especificada pelo cliente.

## 2. Estrutura encontrada

O projeto é um motor 2.5D poliglota organizado em:

- `simcore/`: simulação em Go e vínculo CGo.
- `host_renderer/`: host gráfico em Rust, WGPU e Winit.
- `host_renderer/src/*.wgsl`: shaders WGSL.
- `tools/studio/`: ferramenta de produção em Python/PySide6, com HTML/JavaScript e Three.js.
- `CHRONOS_ROBIN/`: interface auxiliar de preview.
- `Makefile`: compilação coordenada de Go e Rust.
- `assets/`: atlas e recursos visuais ativos.

## 3. Auditoria

### Organização

Os módulos principais estão separados por responsabilidades plausíveis:

- combate em `simcore/combat.go`;
- história e NPCs em `simcore/story.go`;
- estado, inicialização e loop em `simcore/sim_core.go`;
- snapshots de 32 bytes em `Snapshot`;
- integração gráfica em `host_renderer/src/convergence.rs`;
- vínculo Rust/Go em `host_renderer/src/ffi.rs`;
- recursos visuais separados em módulos Rust.

### Comunicação entre linguagens

Go expõe `SimInit` e `SimStep` por C ABI. Rust mantém uma estrutura `EntitySnapshot` equivalente por `#[repr(C)]`, com tamanho e offsets validados por testes Go e Rust.

O contrato preservado é:

- 256 entidades máximas;
- snapshot de 32 bytes;
- índices 16 para jogador e 23/24 para NPCs;
- índice 25 reservado à interface;
- `dt` de 1/60 segundo;
- zero alocação no caminho quente da simulação.

### Problemas encontrados

O principal problema era a concentração de responsabilidades em `StepInternal`, em `simcore/sim_core.go`:

- processamento de restart, menu e cutscene;
- gerenciamento de diálogo e presentes;
- cura;
- bloqueio da simulação;
- física do jogador;
- inimigos;
- história;
- geração dos snapshots;
- cálculo das animações.

O estado global `world` é compartilhado por `sim_core.go`, `combat.go` e `story.go`. Esse acoplamento é real, mas não altera a conclusão sobre God Object.

Os arquivos `Jogar.sh` e `Jogar_MVP.sh` também são duplicados, mas não afetam diretamente o núcleo da simulação.

### Ponto positivo preservado

O projeto já separava combate, história e integração gráfica em módulos específicos. A ABI possui testes explícitos e a simulação possui testes dedicados para layout, alocação, combate, progressão e idempotência.

## 4. Investigação de God Object

**Conclusão: NÃO EXISTE GOD OBJECT COMPROVADO.**

`WorldState` e `StepInternal` são candidatos arquiteturais relevantes, mas não formam um God Object por si só:

- `WorldState` concentra dados e é global, mas não executa isoladamente todas as regras.
- `StepInternal` concentra o fluxo de um frame e apresenta baixa coesão local.
- `combat.go` contém regras próprias de combate.
- `story.go` contém regras próprias de jornada e progresso.
- `snapshot.go` passou a conter apenas serialização e animação.
- não foi identificada uma única classe ou estrutura que domine indiscriminadamente todas as camadas.

Consequentemente, foi adotada a conclusão correta de que existe concentração indevida em um coordenador central, mas não um God Object comprovado.

## 5. Refatoração aplicada

Branch: `refactor/split-session-step`

Commit principal: `eb8426a`

Commit de auditoria: `4d8608f`

Pull Request: `#1`, aberto para `main`

URL: https://github.com/jon4thas/AtvPaulo/pull/1

### Mudanças

`simcore/session.go`

Passou a concentrar:

- restart;
- menu;
- cutscene;
- diálogo;
- presentes;
- cura;
- decisão de bloqueio da simulação.

`simcore/snapshot.go`

Passou a concentrar:

- montagem dos snapshots;
- atualização do índice 25;
- cálculo dos frames de animação.

`simcore/sim_core.go`

Foi reduzido para coordenar:

- captura da entrada;
- ações de sessão;
- bloqueio por estado de sessão;
- hitstop;
- jogador;
- inimigos;
- história;
- retorno dos snapshots.

### Preservação de comportamento

Não foram alterados:

- layout do `Snapshot`;
- índices das entidades;
- entradas do jogo;
- regras de combate;
- regras de história;
- ritmo de 60 Hz;
- prioridade e limites do buffer FFI.

## 6. Validação

### Linha de base

Antes da refatoração:

- todos os testes Go passaram;
- todas as três execuções encontraram 0 alocações no hot path;
- benchmark típico próximo de 7,2–7,3 µs/op.
- o Rust não pôde ser executado diretamente até a biblioteca Go ser construída.

### Após a refatoração

- todos os testes Go passaram;
- todos os testes passaram com race detector;
- benchmark típico entre 3,5–3,9 µs/op;
- 0 B/op e 0 allocs/op;
- build Go compartilhada concluída;
- build release Rust concluída;
- teste Rust `native_ffi_contract` passou;
- testes Python: 10 executados, 1 ignorado.
- `git diff --check` passou.

Os resultados de desempenho são uma indicação local da execução atual e não substituem medição em hardware e ambiente idênticos.

## 7. Comparação antes e depois

| Aspecto | Antes | Depois |
|---|---|---|
| Responsabilidade central | `StepInternal` concentrava sessão e snapshot | sessão e snapshot extraídos |
| Arquivos afetados | lógica concentrada em um arquivo | três arquivos com responsabilidades mais explícitas |
| Layout FFI | 32 bytes | 32 bytes, preservado |
| Alocações Go | 0 | 0 |
| Testes Go | passaram | passaram |
| Contrato FFI Rust | validado pela build existente | validado após refatoração |

## 8. Riscos remanescentes

- `world` continua sendo estado global, ainda podendo gerar acoplamento implícito.
- a extração não remove nem substitui a estrutura `WorldState`;
- `main.rs` continua concentrando composição da janela, GPU, eventos e loop;
- a suíte Rust não contém testes unitários além do contrato FFI integrado;
- o teste gráfico interativo/WGPU não substitui a execução em GPU real;
- não há validação visual pós-refatoração para todos os recursos gráficos;
- o Pull Request ainda não foi mergeado.

Esses itens não invalidam a refatoração concluída, mas não devem ser apresentados como novos problemas resolvidos além do escopo.

## 9. Nova funcionalidade

Nenhuma nova funcionalidade foi implementada nesta etapa porque não havia especificação concreta fornecida.

A implementação atual atende a:

- manutenção corretiva da concentração excessiva;
- manutenção preventiva por separação de responsabilidades;
- preservação da API e do comportamento existente.

## 10. Estado final

- trabalho implementado;
- branch publicada;
- commit criado;
- testes disponíveis executados;
- Pull Request #1 aberto;
- merge ainda pendente.

Próximo passo autorizado: revisar o PR #1, aprová-lo e efetuar o merge em `main`.
