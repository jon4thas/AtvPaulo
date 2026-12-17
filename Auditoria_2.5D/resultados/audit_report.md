# Relatório de auditoria estática

- **Raiz analisada:** `C:\Users\aluno.fsa\Documents\atvpaulo\robin_remy_toy_factory`
- **Arquivos-fonte:** 49
- **Linhas de fonte:** 4071
- **Funções:** 212
- **Classes/tipos:** 26
- **Imports estáticos:** 168
- **Dependências declaradas:** 259
- **Grupos de duplicação exata:** 2
- **Candidatos para revisão manual:** 17

## Arquivos por linguagem

| Linguagem | Arquivos |
|---|---:|
| Go | 7 |
| HTML | 2 |
| JavaScript | 3 |
| Python | 20 |
| Rust | 8 |
| Shell | 6 |
| WGSL | 3 |

## Possíveis candidatos a God Object

### `CHRONOS_ROBIN/index.html`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 3, "global_state_bindings_observed": 7}`
- **Evidência:** arquivos/assets: downloadBlob, loadGLB, readTargetToCanvas, three/addons/loaders/GLTFLoader.js; rede/serviços: bake, finishBake, swapForBake; imports estáticos: three, three/addons/controls/OrbitControls.js, three/addons/loaders/GLTFLoader.js; estado global: basis, clips, currentAction, gltf, mixer, model, t
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `host_renderer/src/argus_gpu.rs`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 1, "global_state_bindings_observed": 0}`
- **Evidência:** arquivos/assets: std::{fmt::Write, path::PathBuf}; renderização: GpuProbe; imports estáticos: std::{fmt::Write, path::PathBuf}
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `host_renderer/src/convergence.rs`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 2, "global_state_bindings_observed": 0}`
- **Evidência:** interface/eventos: clear_input, key; simulação/física: World, crate::ffi::{self, EntitySnapshot, MAX_ENTITIES}, step; imports estáticos: crate::ffi::{self, EntitySnapshot, MAX_ENTITIES}, std::time::Instant
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `host_renderer/src/main.rs`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 3, "static_imports_observed": 3, "global_state_bindings_observed": 0}`
- **Evidência:** interface/eventos: winit::{
    dpi::LogicalSize,
    event::{ElementState, Event, WindowEvent},
    event_loop::{ControlFlow, EventLoop},
    keyboard::{KeyCode, PhysicalKey},
    window::WindowBuilder,
}; processos/build: winit::{
    dpi::LogicalSize,
    event::{ElementState, Event, WindowEvent},
    event_loop::{ControlFlow, EventLoop},
    keyboard::{KeyCode, PhysicalKey},
    window::WindowBuilder,
}; renderização: wgpu::util::DeviceExt; imports estáticos: std::{sync::Arc, time::Instant}, wgpu::util::DeviceExt, winit::{
    dpi::LogicalSize,
    event::{ElementState, Event, WindowEvent},
    event_loop::{ControlFlow, EventLoop},
    keyboard::{KeyCode, PhysicalKey},
    window::WindowBuilder,
}
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `simcore/combat.go`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 0, "global_state_bindings_observed": 1}`
- **Evidência:** combate: combat, hit, strike; interface/eventos: input; estado global: moves
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `simcore/combat_test.go`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 3, "static_imports_observed": 1, "global_state_bindings_observed": 1}`
- **Evidência:** combate: tickCombat; processos/build: TestPressureAndLaunch; validação/testes: TestComboAirAndCoyote, TestEvadeCancel, TestGuardBufferAndCounter, TestPressureAndLaunch, testing; imports estáticos: testing; estado global: b
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `simcore/sim_test.go`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 4, "static_imports_observed": 2, "global_state_bindings_observed": 6}`
- **Evidência:** arquivos/assets: TestZeroAllocHotPath; combate: TestParryTriggersStunAndHitstop; simulação/física: BenchmarkSimStep60Hz, TestMovementStatesAndAnimationFrames; validação/testes: TestAscendVerticalTraversal, TestMovementStatesAndAnimationFrames, TestParryTriggersStunAndHitstop, TestSnapshotABILayout, TestZeroAllocHotPath, testing; imports estáticos: testing, unsafe; estado global: buf, s
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `simcore/story_test.go`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 1, "global_state_bindings_observed": 4}`
- **Evidência:** combate: TestEnemyKillsAndRestart; validação/testes: TestCompleteJourney, TestElixirOnce, TestEnemyKillsAndRestart, TestPauseAndGifts, testing; imports estáticos: testing; estado global: buf
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/baker/baker.mjs`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 4, "static_imports_observed": 3, "global_state_bindings_observed": 3}`
- **Evidência:** arquivos/assets: renderAtlas, three/addons/loaders/GLTFLoader.js; rede/serviços: bake; renderização: drawROI, renderAtlas, shaderError; validação/testes: invalidateROI; imports estáticos: ./repair.mjs, three, three/addons/loaders/GLTFLoader.js; estado global: busy, dragStart, shaderError
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/core/config.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 6, "global_state_bindings_observed": 1}`
- **Evidência:** arquivos/assets: load, save; processos/build: command; imports estáticos: json, os, pathlib, string, sys, tempfile; estado global: FIELDS
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/core/process_runner.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 6, "global_state_bindings_observed": 0}`
- **Evidência:** arquivos/assets: _read; processos/build: ProcessRunner; imports estáticos: PySide6.QtCore, codecs, os, pathlib, signal, sys
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/tests/test_core.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 3, "static_imports_observed": 18, "global_state_bindings_observed": 1}`
- **Evidência:** arquivos/assets: atlas, test_atlas_pair, test_backup, test_config_paths_and_unknown, test_original_asset, test_path_escape, test_promote_backup; rede/serviços: test_baker_http_staging; validação/testes: test_atlas_pair, test_backup, test_baker_http_staging, test_config_paths_and_unknown, test_empty_frame, test_mismatched_alpha, test_original_asset, test_path_escape; imports estáticos: PIL, core.atlas_inspector, core.backup, core.config, core.promote, core.release, hashlib, json, os, pathlib; estado global: REAL
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/tests/test_qt.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 5, "global_state_bindings_observed": 0}`
- **Evidência:** processos/build: QtProcess; validação/testes: test_async_and_cancel; imports estáticos: PySide6.QtCore, core.process_runner, sys, tempfile, unittest
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/tests/test_windows.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 2, "global_state_bindings_observed": 0}`
- **Evidência:** interface/eventos: WindowDiscovery; validação/testes: test_only_owned; imports estáticos: core.window_discovery, unittest
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/ui/atlas_view.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 4, "static_imports_observed": 6, "global_state_bindings_observed": 0}`
- **Evidência:** arquivos/assets: AtlasView, load; interface/eventos: resizeEvent; renderização: render; validação/testes: validation; imports estáticos: PySide6.QtCore, PySide6.QtGui, PySide6.QtWidgets, json, math, pathlib
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/ui/main_window.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 5, "static_imports_observed": 15, "global_state_bindings_observed": 0}`
- **Evidência:** arquivos/assets: load_atlas, save_log; interface/eventos: MainWindow, closeEvent, make_menus, rebuild_tree; processos/build: export, process_started, rebuild_tree; rede/serviços: bake; validação/testes: validate; imports estáticos: PySide6.QtCore, PySide6.QtGui, PySide6.QtWidgets, core.backup, core.config, core.process_runner, core.release, datetime, json, pathlib
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

### `tools/studio/ui/scene_view.py`

- **Elemento:** módulo
- **Métrica:** `{"responsibility_domains_observed": 2, "static_imports_observed": 6, "global_state_bindings_observed": 0}`
- **Evidência:** arquivos/assets: load; rede/serviços: acceptNavigationRequest; imports estáticos: PySide6.QtCore, PySide6.QtGui, PySide6.QtWebEngineCore, PySide6.QtWebEngineWidgets, PySide6.QtWidgets, urllib.parse
- **Justificativa:** Combina sinais de mais de um domínio de responsabilidade com imports estáticos ou estado global; candidato para investigação humana, não diagnóstico de God Object.
- **Limitação:** Domínios são inferidos por nomes de símbolos/imports. A heurística pode gerar falsos positivos e não avalia coesão semântica.

## Ocorrências

### `CHRONOS_ROBIN/index.html:102` — log

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 102–106; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:163` — clearModel

- **Métrica:** `"physical_lines=19"`
- **Evidência:** Linhas 163–181; span de 19 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:183` — loadGLB

- **Métrica:** `"physical_lines=60"`
- **Evidência:** Linhas 183–242; span de 60 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:244` — computeBasis

- **Métrica:** `"physical_lines=27"`
- **Evidência:** Linhas 244–270; span de 27 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:272` — focusPreview

- **Métrica:** `"physical_lines=10"`
- **Evidência:** Linhas 272–281; span de 10 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:283` — setClipForPreview

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 283–290; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:292` — restoreMaterials

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 292–297; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:300` — swapForBake

- **Métrica:** `"physical_lines=24"`
- **Evidência:** Linhas 300–323; span de 24 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:324` — finishBake

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 324–329; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:330` — makeOrthoCam

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 330–336; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:338` — readTargetToCanvas

- **Métrica:** `"physical_lines=26"`
- **Evidência:** Linhas 338–363; span de 26 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:365` — downloadBlob

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 365–371; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:373` — bake

- **Métrica:** `"physical_lines=90"`
- **Evidência:** Linhas 373–462; span de 90 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:508` — loop

- **Métrica:** `"physical_lines=13"`
- **Evidência:** Linhas 508–520; span de 13 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:305` — convert

- **Métrica:** `"physical_lines=15"`
- **Evidência:** Linhas 305–319; span de 15 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:340` — encode

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 340–340; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `CHRONOS_ROBIN/index.html:90` — import

- **Métrica:** `"dependência estática: three"`
- **Evidência:** import * as THREE from 'three'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `CHRONOS_ROBIN/index.html:91` — import

- **Métrica:** `"dependência estática: three/addons/loaders/GLTFLoader.js"`
- **Evidência:** import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `CHRONOS_ROBIN/index.html:92` — import

- **Métrica:** `"dependência estática: three/addons/controls/OrbitControls.js"`
- **Evidência:** import { OrbitControls } from 'three/addons/controls/OrbitControls.js'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `CHRONOS_ROBIN/index.html:154` — gltf

- **Métrica:** `"possível estado global"`
- **Evidência:** let gltf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `CHRONOS_ROBIN/index.html:157` — model

- **Métrica:** `"possível estado global"`
- **Evidência:** let model
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `CHRONOS_ROBIN/index.html:158` — mixer

- **Métrica:** `"possível estado global"`
- **Evidência:** let mixer
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `CHRONOS_ROBIN/index.html:159` — clips

- **Métrica:** `"possível estado global"`
- **Evidência:** let clips
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `CHRONOS_ROBIN/index.html:160` — currentAction

- **Métrica:** `"possível estado global"`
- **Evidência:** let currentAction
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `CHRONOS_ROBIN/index.html:161` — basis

- **Métrica:** `"possível estado global"`
- **Evidência:** let basis
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `CHRONOS_ROBIN/index.html:507` — t

- **Métrica:** `"possível estado global"`
- **Evidência:** let t
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `host_renderer/Cargo.lock` — ab_glyph

- **Métrica:** `"dependência declarada: 0.2.33"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — ab_glyph_rasterizer

- **Métrica:** `"dependência declarada: 0.1.10"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — adler2

- **Métrica:** `"dependência declarada: 2.0.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — ahash

- **Métrica:** `"dependência declarada: 0.8.17"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — allocator-api2

- **Métrica:** `"dependência declarada: 0.2.22"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — android-activity

- **Métrica:** `"dependência declarada: 0.5.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — android-properties

- **Métrica:** `"dependência declarada: 0.2.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — android_system_properties

- **Métrica:** `"dependência declarada: 0.1.7"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — arrayref

- **Métrica:** `"dependência declarada: 0.3.9"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — arrayvec

- **Métrica:** `"dependência declarada: 0.7.9"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — as-raw-xcb-connection

- **Métrica:** `"dependência declarada: 1.0.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — ash

- **Métrica:** `"dependência declarada: 0.37.3+1.3.251"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — atomic-waker

- **Métrica:** `"dependência declarada: 1.1.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — autocfg

- **Métrica:** `"dependência declarada: 1.5.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bit-set

- **Métrica:** `"dependência declarada: 0.5.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bit-vec

- **Métrica:** `"dependência declarada: 0.6.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bitflags

- **Métrica:** `"dependência declarada: 1.3.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bitflags

- **Métrica:** `"dependência declarada: 2.13.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — block

- **Métrica:** `"dependência declarada: 0.1.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — block-sys

- **Métrica:** `"dependência declarada: 0.2.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — block2

- **Métrica:** `"dependência declarada: 0.3.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bumpalo

- **Métrica:** `"dependência declarada: 3.20.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bytemuck

- **Métrica:** `"dependência declarada: 1.25.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bytemuck_derive

- **Métrica:** `"dependência declarada: 1.12.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — byteorder-lite

- **Métrica:** `"dependência declarada: 0.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — bytes

- **Métrica:** `"dependência declarada: 1.12.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — calloop

- **Métrica:** `"dependência declarada: 0.12.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — calloop-wayland-source

- **Métrica:** `"dependência declarada: 0.2.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — cc

- **Métrica:** `"dependência declarada: 1.14.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — cesu8

- **Métrica:** `"dependência declarada: 1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — cfg-if

- **Métrica:** `"dependência declarada: 1.0.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — cfg_aliases

- **Métrica:** `"dependência declarada: 0.1.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — codespan-reporting

- **Métrica:** `"dependência declarada: 0.11.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — com

- **Métrica:** `"dependência declarada: 0.6.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — com_macros

- **Métrica:** `"dependência declarada: 0.6.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — com_macros_support

- **Métrica:** `"dependência declarada: 0.6.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — combine

- **Métrica:** `"dependência declarada: 4.6.10"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — concurrent-queue

- **Métrica:** `"dependência declarada: 2.5.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — core-foundation

- **Métrica:** `"dependência declarada: 0.9.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — core-foundation-sys

- **Métrica:** `"dependência declarada: 0.8.7"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — core-graphics

- **Métrica:** `"dependência declarada: 0.23.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — core-graphics-types

- **Métrica:** `"dependência declarada: 0.1.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — crc32fast

- **Métrica:** `"dependência declarada: 1.5.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — crossbeam-utils

- **Métrica:** `"dependência declarada: 0.8.23"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — cursor-icon

- **Métrica:** `"dependência declarada: 1.2.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — d3d12

- **Métrica:** `"dependência declarada: 0.19.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — dispatch

- **Métrica:** `"dependência declarada: 0.2.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — dlib

- **Métrica:** `"dependência declarada: 0.5.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — downcast-rs

- **Métrica:** `"dependência declarada: 1.2.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — equivalent

- **Métrica:** `"dependência declarada: 1.0.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — errno

- **Métrica:** `"dependência declarada: 0.3.15"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — fdeflate

- **Métrica:** `"dependência declarada: 0.3.7"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — find-msvc-tools

- **Métrica:** `"dependência declarada: 0.1.18"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — flate2

- **Métrica:** `"dependência declarada: 1.1.11"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — foreign-types

- **Métrica:** `"dependência declarada: 0.5.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — foreign-types-macros

- **Métrica:** `"dependência declarada: 0.2.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — foreign-types-shared

- **Métrica:** `"dependência declarada: 0.3.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — futures-core

- **Métrica:** `"dependência declarada: 0.3.34"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — futures-task

- **Métrica:** `"dependência declarada: 0.3.34"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — futures-util

- **Métrica:** `"dependência declarada: 0.3.34"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — gethostname

- **Métrica:** `"dependência declarada: 1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — getrandom

- **Métrica:** `"dependência declarada: 0.4.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — gl_generator

- **Métrica:** `"dependência declarada: 0.14.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — glow

- **Métrica:** `"dependência declarada: 0.13.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — glutin_wgl_sys

- **Métrica:** `"dependência declarada: 0.5.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — gpu-alloc

- **Métrica:** `"dependência declarada: 0.6.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — gpu-alloc-types

- **Métrica:** `"dependência declarada: 0.3.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — gpu-allocator

- **Métrica:** `"dependência declarada: 0.25.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — gpu-descriptor

- **Métrica:** `"dependência declarada: 0.2.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — gpu-descriptor-types

- **Métrica:** `"dependência declarada: 0.1.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — hashbrown

- **Métrica:** `"dependência declarada: 0.14.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — hashbrown

- **Métrica:** `"dependência declarada: 0.17.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — hassle-rs

- **Métrica:** `"dependência declarada: 0.11.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — hermit-abi

- **Métrica:** `"dependência declarada: 0.5.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — hexf-parse

- **Métrica:** `"dependência declarada: 0.2.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — host_renderer

- **Métrica:** `"dependência declarada: 0.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — icrate

- **Métrica:** `"dependência declarada: 0.0.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — image

- **Métrica:** `"dependência declarada: 0.25.10"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — indexmap

- **Métrica:** `"dependência declarada: 2.15.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — jni

- **Métrica:** `"dependência declarada: 0.21.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — jni-sys

- **Métrica:** `"dependência declarada: 0.3.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — jni-sys

- **Métrica:** `"dependência declarada: 0.4.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — jni-sys-macros

- **Métrica:** `"dependência declarada: 0.4.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — jobserver

- **Métrica:** `"dependência declarada: 0.1.35"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — js-sys

- **Métrica:** `"dependência declarada: 0.3.107"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — khronos-egl

- **Métrica:** `"dependência declarada: 6.0.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — khronos_api

- **Métrica:** `"dependência declarada: 3.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — libc

- **Métrica:** `"dependência declarada: 0.2.191"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — libloading

- **Métrica:** `"dependência declarada: 0.7.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — libloading

- **Métrica:** `"dependência declarada: 0.8.9"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — libredox

- **Métrica:** `"dependência declarada: 0.1.25"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — linux-raw-sys

- **Métrica:** `"dependência declarada: 0.4.15"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — linux-raw-sys

- **Métrica:** `"dependência declarada: 0.12.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — lock_api

- **Métrica:** `"dependência declarada: 0.4.14"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — log

- **Métrica:** `"dependência declarada: 0.4.35"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — malloc_buf

- **Métrica:** `"dependência declarada: 0.0.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — memchr

- **Métrica:** `"dependência declarada: 2.8.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — memmap2

- **Métrica:** `"dependência declarada: 0.9.12"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — metal

- **Métrica:** `"dependência declarada: 0.27.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — miniz_oxide

- **Métrica:** `"dependência declarada: 0.8.9"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — miniz_oxide

- **Métrica:** `"dependência declarada: 0.9.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — moxcms

- **Métrica:** `"dependência declarada: 0.8.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — naga

- **Métrica:** `"dependência declarada: 0.19.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — ndk

- **Métrica:** `"dependência declarada: 0.8.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — ndk-context

- **Métrica:** `"dependência declarada: 0.1.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — ndk-sys

- **Métrica:** `"dependência declarada: 0.5.0+25.2.9519653"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — num-traits

- **Métrica:** `"dependência declarada: 0.2.19"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — num_enum

- **Métrica:** `"dependência declarada: 0.7.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — num_enum_derive

- **Métrica:** `"dependência declarada: 0.7.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — objc

- **Métrica:** `"dependência declarada: 0.2.7"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — objc-sys

- **Métrica:** `"dependência declarada: 0.3.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — objc2

- **Métrica:** `"dependência declarada: 0.4.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — objc2-encode

- **Métrica:** `"dependência declarada: 3.0.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — objc_exception

- **Métrica:** `"dependência declarada: 0.1.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — once_cell

- **Métrica:** `"dependência declarada: 1.21.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — orbclient

- **Métrica:** `"dependência declarada: 0.3.55"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — owned_ttf_parser

- **Métrica:** `"dependência declarada: 0.25.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — parking_lot

- **Métrica:** `"dependência declarada: 0.12.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — parking_lot_core

- **Métrica:** `"dependência declarada: 0.9.12"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — paste

- **Métrica:** `"dependência declarada: 1.0.15"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — percent-encoding

- **Métrica:** `"dependência declarada: 2.3.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — pin-project-lite

- **Métrica:** `"dependência declarada: 0.2.19"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — pkg-config

- **Métrica:** `"dependência declarada: 0.3.34"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — plain

- **Métrica:** `"dependência declarada: 0.2.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — png

- **Métrica:** `"dependência declarada: 0.18.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — polling

- **Métrica:** `"dependência declarada: 3.12.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — pollster

- **Métrica:** `"dependência declarada: 0.3.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — presser

- **Métrica:** `"dependência declarada: 0.3.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — proc-macro-crate

- **Métrica:** `"dependência declarada: 3.5.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — proc-macro2

- **Métrica:** `"dependência declarada: 1.0.107"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — profiling

- **Métrica:** `"dependência declarada: 1.0.18"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — pxfm

- **Métrica:** `"dependência declarada: 0.2.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — quick-xml

- **Métrica:** `"dependência declarada: 0.41.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — quote

- **Métrica:** `"dependência declarada: 1.0.47"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — r-efi

- **Métrica:** `"dependência declarada: 7.2.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — range-alloc

- **Métrica:** `"dependência declarada: 0.1.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — raw-window-handle

- **Métrica:** `"dependência declarada: 0.6.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — redox_syscall

- **Métrica:** `"dependência declarada: 0.3.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — redox_syscall

- **Métrica:** `"dependência declarada: 0.5.18"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — redox_syscall

- **Métrica:** `"dependência declarada: 0.9.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — renderdoc-sys

- **Métrica:** `"dependência declarada: 1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — rustc-hash

- **Métrica:** `"dependência declarada: 1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — rustix

- **Métrica:** `"dependência declarada: 0.38.44"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — rustix

- **Métrica:** `"dependência declarada: 1.1.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — rustversion

- **Métrica:** `"dependência declarada: 1.0.23"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — same-file

- **Métrica:** `"dependência declarada: 1.0.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — scoped-tls

- **Métrica:** `"dependência declarada: 1.0.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — scopeguard

- **Métrica:** `"dependência declarada: 1.2.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — sctk-adwaita

- **Métrica:** `"dependência declarada: 0.8.3"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — serde

- **Métrica:** `"dependência declarada: 1.0.230"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — serde_core

- **Métrica:** `"dependência declarada: 1.0.230"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — serde_derive

- **Métrica:** `"dependência declarada: 1.0.230"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — shlex

- **Métrica:** `"dependência declarada: 2.0.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — simd-adler32

- **Métrica:** `"dependência declarada: 0.3.10"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — slab

- **Métrica:** `"dependência declarada: 0.4.12"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — slotmap

- **Métrica:** `"dependência declarada: 1.1.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — smallvec

- **Métrica:** `"dependência declarada: 1.16.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — smithay-client-toolkit

- **Métrica:** `"dependência declarada: 0.18.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — smol_str

- **Métrica:** `"dependência declarada: 0.2.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — spirv

- **Métrica:** `"dependência declarada: 0.3.0+sdk-1.3.268.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — static_assertions

- **Métrica:** `"dependência declarada: 1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — strict-num

- **Métrica:** `"dependência declarada: 0.1.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — syn

- **Métrica:** `"dependência declarada: 1.0.109"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — syn

- **Métrica:** `"dependência declarada: 2.0.119"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — syn

- **Métrica:** `"dependência declarada: 3.0.10"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — termcolor

- **Métrica:** `"dependência declarada: 1.4.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — thiserror

- **Métrica:** `"dependência declarada: 1.0.69"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — thiserror-impl

- **Métrica:** `"dependência declarada: 1.0.69"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — tiny-skia

- **Métrica:** `"dependência declarada: 0.11.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — tiny-skia-path

- **Métrica:** `"dependência declarada: 0.11.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — tokio

- **Métrica:** `"dependência declarada: 1.54.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — toml_datetime

- **Métrica:** `"dependência declarada: 1.1.3+spec-1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — toml_edit

- **Métrica:** `"dependência declarada: 0.25.21+spec-1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — toml_parser

- **Métrica:** `"dependência declarada: 1.1.7+spec-1.1.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — ttf-parser

- **Métrica:** `"dependência declarada: 0.25.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — unicode-ident

- **Métrica:** `"dependência declarada: 1.0.27"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — unicode-segmentation

- **Métrica:** `"dependência declarada: 1.14.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — unicode-width

- **Métrica:** `"dependência declarada: 0.1.14"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — unicode-xid

- **Métrica:** `"dependência declarada: 0.2.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — version_check

- **Métrica:** `"dependência declarada: 0.9.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — walkdir

- **Métrica:** `"dependência declarada: 2.5.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wasm-bindgen

- **Métrica:** `"dependência declarada: 0.2.130"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wasm-bindgen-futures

- **Métrica:** `"dependência declarada: 0.4.80"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wasm-bindgen-macro

- **Métrica:** `"dependência declarada: 0.2.130"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wasm-bindgen-macro-support

- **Métrica:** `"dependência declarada: 0.2.130"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wasm-bindgen-shared

- **Métrica:** `"dependência declarada: 0.2.130"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-backend

- **Métrica:** `"dependência declarada: 0.3.17"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-client

- **Métrica:** `"dependência declarada: 0.31.15"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-csd-frame

- **Métrica:** `"dependência declarada: 0.3.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-cursor

- **Métrica:** `"dependência declarada: 0.31.14"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-protocols

- **Métrica:** `"dependência declarada: 0.31.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-protocols-plasma

- **Métrica:** `"dependência declarada: 0.2.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-protocols-wlr

- **Métrica:** `"dependência declarada: 0.2.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-scanner

- **Métrica:** `"dependência declarada: 0.31.11"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wayland-sys

- **Métrica:** `"dependência declarada: 0.31.11"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — web-sys

- **Métrica:** `"dependência declarada: 0.3.107"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — web-time

- **Métrica:** `"dependência declarada: 0.2.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wgpu

- **Métrica:** `"dependência declarada: 0.19.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wgpu-core

- **Métrica:** `"dependência declarada: 0.19.4"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wgpu-hal

- **Métrica:** `"dependência declarada: 0.19.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — wgpu-types

- **Métrica:** `"dependência declarada: 0.19.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — widestring

- **Métrica:** `"dependência declarada: 1.2.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — winapi

- **Métrica:** `"dependência declarada: 0.3.9"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — winapi-i686-pc-windows-gnu

- **Métrica:** `"dependência declarada: 0.4.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — winapi-util

- **Métrica:** `"dependência declarada: 0.1.11"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — winapi-x86_64-pc-windows-gnu

- **Métrica:** `"dependência declarada: 0.4.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows

- **Métrica:** `"dependência declarada: 0.52.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-core

- **Métrica:** `"dependência declarada: 0.52.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-link

- **Métrica:** `"dependência declarada: 0.2.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-link

- **Métrica:** `"dependência declarada: 0.101.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-sys

- **Métrica:** `"dependência declarada: 0.45.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-sys

- **Métrica:** `"dependência declarada: 0.48.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-sys

- **Métrica:** `"dependência declarada: 0.59.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-sys

- **Métrica:** `"dependência declarada: 0.61.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-sys

- **Métrica:** `"dependência declarada: 0.101.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-targets

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-targets

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows-targets

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_aarch64_gnullvm

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_aarch64_gnullvm

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_aarch64_gnullvm

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_aarch64_msvc

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_aarch64_msvc

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_aarch64_msvc

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_i686_gnu

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_i686_gnu

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_i686_gnu

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_i686_gnullvm

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_i686_msvc

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_i686_msvc

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_i686_msvc

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_gnu

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_gnu

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_gnu

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_gnullvm

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_gnullvm

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_gnullvm

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_msvc

- **Métrica:** `"dependência declarada: 0.42.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_msvc

- **Métrica:** `"dependência declarada: 0.48.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — windows_x86_64_msvc

- **Métrica:** `"dependência declarada: 0.52.6"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — winit

- **Métrica:** `"dependência declarada: 0.29.15"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — winnow

- **Métrica:** `"dependência declarada: 1.0.5"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — x11-dl

- **Métrica:** `"dependência declarada: 2.21.0"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — x11rb

- **Métrica:** `"dependência declarada: 0.13.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — x11rb-protocol

- **Métrica:** `"dependência declarada: 0.13.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — xcursor

- **Métrica:** `"dependência declarada: 0.3.12"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — xkbcommon-dl

- **Métrica:** `"dependência declarada: 0.4.2"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — xkeysym

- **Métrica:** `"dependência declarada: 0.2.1"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — xml-rs

- **Métrica:** `"dependência declarada: 0.8.29"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — zerocopy

- **Métrica:** `"dependência declarada: 0.8.66"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — zerocopy-derive

- **Métrica:** `"dependência declarada: 0.8.66"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.lock` — zlib-rs

- **Métrica:** `"dependência declarada: 0.6.10"`
- **Evidência:** pacote no lockfile
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.toml` — bytemuck

- **Métrica:** `"dependência declarada: 1.16"`
- **Evidência:** dependencies.bytemuck = {'version': '1.16', 'features': ['derive']}
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.toml` — image

- **Métrica:** `"dependência declarada: 0.25"`
- **Evidência:** dependencies.image = {'version': '0.25', 'default-features': False, 'features': ['png']}
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.toml` — pollster

- **Métrica:** `"dependência declarada: 0.3"`
- **Evidência:** dependencies.pollster = 0.3
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.toml` — wgpu

- **Métrica:** `"dependência declarada: 0.19"`
- **Evidência:** dependencies.wgpu = 0.19
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/Cargo.toml` — winit

- **Métrica:** `"dependência declarada: 0.29"`
- **Evidência:** dependencies.winit = 0.29
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `host_renderer/build.rs:3` — main

- **Métrica:** `"physical_lines=19"`
- **Evidência:** Linhas 3–21; span de 19 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/build.rs:1` — import

- **Métrica:** `"dependência estática: std::path::PathBuf"`
- **Evidência:** use std::path::PathBuf;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/argus.rs:18` — sample_count

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 18–20; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/argus.rs:21` — new

- **Métrica:** `"physical_lines=21"`
- **Evidência:** Linhas 21–41; span de 21 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/argus.rs:43` — record

- **Métrica:** `"physical_lines=72"`
- **Evidência:** Linhas 43–114; span de 72 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/argus.rs:1` — import

- **Métrica:** `"dependência estática: std::fmt::Write"`
- **Evidência:** use std::fmt::Write;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/argus.rs:2` — import

- **Métrica:** `"dependência estática: std::path::PathBuf"`
- **Evidência:** use std::path::PathBuf;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/argus.rs:3` — import

- **Métrica:** `"dependência estática: std::time::Instant"`
- **Evidência:** use std::time::Instant;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/argus_gpu.rs:14` — new

- **Métrica:** `"physical_lines=32"`
- **Evidência:** Linhas 14–45; span de 32 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/argus_gpu.rs:46` — timestamps

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 46–46; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/argus_gpu.rs:1` — import

- **Métrica:** `"dependência estática: std::{fmt::Write, path::PathBuf}"`
- **Evidência:** use std::{fmt::Write, path::PathBuf};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/avis.rs:13` — new

- **Métrica:** `"physical_lines=189"`
- **Evidência:** Linhas 13–201; span de 189 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/avis.rs:202` — update

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 202–208; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/avis.rs:4` — import

- **Métrica:** `"dependência estática: wgpu::util::DeviceExt"`
- **Evidência:** use wgpu::util::DeviceExt;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/avis.wgsl:15` — vs_avis

- **Métrica:** `"physical_lines=21"`
- **Evidência:** Linhas 15–35; span de 21 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/avis.wgsl:37` — fs_avis

- **Métrica:** `"physical_lines=15"`
- **Evidência:** Linhas 37–51; span de 15 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/caelum.wgsl:16` — vs_sky

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 16–23; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/caelum.wgsl:25` — hg

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 25–27; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/caelum.wgsl:30` — cloud_hash

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 30–34; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/caelum.wgsl:35` — cloud_noise

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 35–42; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/caelum.wgsl:43` — cloud_fbm

- **Métrica:** `"physical_lines=12"`
- **Evidência:** Linhas 43–54; span de 12 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/caelum.wgsl:55` — cloud_layer

- **Métrica:** `"physical_lines=14"`
- **Evidência:** Linhas 55–68; span de 14 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/caelum.wgsl:71` — fs_sky

- **Métrica:** `"physical_lines=49"`
- **Evidência:** Linhas 71–119; span de 49 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.rs:36` — new

- **Métrica:** `"physical_lines=66"`
- **Evidência:** Linhas 36–101; span de 66 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.rs:102` — step

- **Métrica:** `"physical_lines=15"`
- **Evidência:** Linhas 102–116; span de 15 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.rs:117` — key

- **Métrica:** `"physical_lines=10"`
- **Evidência:** Linhas 117–126; span de 10 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.rs:127` — clear_input

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 127–130; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.rs:131` — update

- **Métrica:** `"physical_lines=84"`
- **Evidência:** Linhas 131–214; span de 84 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.rs:215` — rect

- **Métrica:** `"physical_lines=10"`
- **Evidência:** Linhas 215–224; span de 10 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.rs:1` — import

- **Métrica:** `"dependência estática: crate::ffi::{self, EntitySnapshot, MAX_ENTITIES}"`
- **Evidência:** use crate::ffi::{self, EntitySnapshot, MAX_ENTITIES};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/convergence.rs:2` — import

- **Métrica:** `"dependência estática: std::time::Instant"`
- **Evidência:** use std::time::Instant;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/convergence.wgsl:5` — vs_main

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 5–10; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/convergence.wgsl:11` — fs_main

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 11–13; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/ffi.rs:33` — desc

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 33–33; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/ffi.rs:1` — import

- **Métrica:** `"dependência estática: bytemuck::{Pod, Zeroable}"`
- **Evidência:** use bytemuck::{Pod, Zeroable};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/ffi.rs:2` — import

- **Métrica:** `"dependência estática: std::mem::{align_of, size_of}"`
- **Evidência:** use std::mem::{align_of, size_of};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/main.rs:22` — main

- **Métrica:** `"physical_lines=366"`
- **Evidência:** Linhas 22–387; span de 366 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/src/main.rs:12` — import

- **Métrica:** `"dependência estática: std::{sync::Arc, time::Instant}"`
- **Evidência:** use std::{sync::Arc, time::Instant};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/main.rs:13` — import

- **Métrica:** `"dependência estática: wgpu::util::DeviceExt"`
- **Evidência:** use wgpu::util::DeviceExt;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/src/main.rs:14` — import

- **Métrica:** `"dependência estática: winit::{\r\n    dpi::LogicalSize,\r\n    event::{ElementState, Event, WindowEvent},\r\n    event_loop::{ControlFlow, EventLoop},\r\n    keyboard::{KeyCode, PhysicalKey},\r\n    window::WindowBuilder,\r\n}"`
- **Evidência:** use winit::{
    dpi::LogicalSize,
    event::{ElementState, Event, WindowEvent},
    event_loop::{ControlFlow, EventLoop},
    keyboard::{KeyCode, PhysicalKey},
    window::WindowBuilder,
};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/tests/ffi_contract.rs:13` — verify_layout

- **Métrica:** `"physical_lines=15"`
- **Evidência:** Linhas 13–27; span de 15 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/tests/ffi_contract.rs:29` — verify_finite

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 29–35; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/tests/ffi_contract.rs:37` — step

- **Métrica:** `"physical_lines=14"`
- **Evidência:** Linhas 37–50; span de 14 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/tests/ffi_contract.rs:53` — native_ffi_contract

- **Métrica:** `"physical_lines=94"`
- **Evidência:** Linhas 53–146; span de 94 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `host_renderer/tests/ffi_contract.rs:4` — import

- **Métrica:** `"dependência estática: ffi::{EntitySnapshot, SimInit, SimStep, MAX_ENTITIES}"`
- **Evidência:** use ffi::{EntitySnapshot, SimInit, SimStep, MAX_ENTITIES};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/tests/ffi_contract.rs:6` — import

- **Métrica:** `"dependência estática: std::hint::black_box"`
- **Evidência:** use std::hint::black_box;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/tests/ffi_contract.rs:7` — import

- **Métrica:** `"dependência estática: std::mem::{align_of, offset_of, size_of}"`
- **Evidência:** use std::mem::{align_of, offset_of, size_of};
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/tests/ffi_contract.rs:8` — import

- **Métrica:** `"dependência estática: std::ptr"`
- **Evidência:** use std::ptr;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `host_renderer/tests/ffi_contract.rs:9` — import

- **Métrica:** `"dependência estática: std::time::Instant"`
- **Evidência:** use std::time::Instant;
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/combat.go:32` — begin

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 32–38; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat.go:39` — input

- **Métrica:** `"physical_lines=98"`
- **Evidência:** Linhas 39–136; span de 98 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat.go:139` — bits

- **Métrica:** `"physical_lines=25"`
- **Evidência:** Linhas 139–163; span de 25 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat.go:164` — hit

- **Métrica:** `"physical_lines=34"`
- **Evidência:** Linhas 164–197; span de 34 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat.go:16` — moves

- **Métrica:** `"possível estado global"`
- **Evidência:** var moves
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/combat_test.go:5` — tickCombat

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 5–9; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat_test.go:10` — TestComboAirAndCoyote

- **Métrica:** `"physical_lines=20"`
- **Evidência:** Linhas 10–29; span de 20 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat_test.go:30` — TestEvadeCancel

- **Métrica:** `"physical_lines=15"`
- **Evidência:** Linhas 30–44; span de 15 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat_test.go:45` — TestGuardBufferAndCounter

- **Métrica:** `"physical_lines=23"`
- **Evidência:** Linhas 45–67; span de 23 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat_test.go:68` — TestPressureAndLaunch

- **Métrica:** `"physical_lines=13"`
- **Evidência:** Linhas 68–80; span de 13 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/combat_test.go:2` — import

- **Métrica:** `"dependência estática: testing"`
- **Evidência:** import "testing"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/combat_test.go:6` — b

- **Métrica:** `"possível estado global"`
- **Evidência:** var b
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_cgo.go:21` — SimInit

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 21–26; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_cgo.go:29` — SimStep

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 29–35; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_cgo.go:37` — main

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 37–37; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_cgo.go:15` — import

- **Métrica:** `"dependência estática: C"`
- **Evidência:** import "C"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/sim_cgo.go:15` — import

- **Métrica:** `"dependência estática: unsafe"`
- **Evidência:** import "unsafe"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/sim_core.go:94` — InitCore

- **Métrica:** `"physical_lines=43"`
- **Evidência:** Linhas 94–136; span de 43 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_core.go:138` — StepInternal

- **Métrica:** `"physical_lines=96"`
- **Evidência:** Linhas 138–233; span de 96 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_core.go:235` — computeAnimFrame

- **Métrica:** `"physical_lines=54"`
- **Evidência:** Linhas 235–288; span de 54 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_core.go:290` — stepPlayer

- **Métrica:** `"physical_lines=99"`
- **Evidência:** Linhas 290–388; span de 99 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_core.go:390` — stepEnemies

- **Métrica:** `"physical_lines=113"`
- **Evidência:** Linhas 390–502; span de 113 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_core.go:504` — findAscendTarget

- **Métrica:** `"physical_lines=24"`
- **Evidência:** Linhas 504–527; span de 24 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_core.go:529` — aabb

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 529–531; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_core.go:3` — import

- **Métrica:** `"dependência estática: math"`
- **Evidência:** "math"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/sim_core.go:4` — import

- **Métrica:** `"dependência estática: runtime/debug"`
- **Evidência:** "runtime/debug"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/sim_core.go:91` — world

- **Métrica:** `"possível estado global"`
- **Evidência:** var world
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_core.go:507` — bestY

- **Métrica:** `"possível estado global"`
- **Evidência:** var bestY
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_test.go:8` — TestSnapshotABILayout

- **Métrica:** `"physical_lines=21"`
- **Evidência:** Linhas 8–28; span de 21 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_test.go:30` — TestZeroAllocHotPath

- **Métrica:** `"physical_lines=12"`
- **Evidência:** Linhas 30–41; span de 12 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_test.go:43` — TestParryTriggersStunAndHitstop

- **Métrica:** `"physical_lines=18"`
- **Evidência:** Linhas 43–60; span de 18 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_test.go:62` — TestAscendVerticalTraversal

- **Métrica:** `"physical_lines=21"`
- **Evidência:** Linhas 62–82; span de 21 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_test.go:84` — TestMovementStatesAndAnimationFrames

- **Métrica:** `"physical_lines=42"`
- **Evidência:** Linhas 84–125; span de 42 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_test.go:127` — BenchmarkSimStep60Hz

- **Métrica:** `"physical_lines=11"`
- **Evidência:** Linhas 127–137; span de 11 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/sim_test.go:3` — import

- **Métrica:** `"dependência estática: testing"`
- **Evidência:** "testing"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/sim_test.go:4` — import

- **Métrica:** `"dependência estática: unsafe"`
- **Evidência:** "unsafe"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/sim_test.go:9` — s

- **Métrica:** `"possível estado global"`
- **Evidência:** var s
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_test.go:32` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_test.go:45` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_test.go:64` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_test.go:86` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/sim_test.go:129` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/story.go:5` — abs

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 5–10; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story.go:11` — life

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 11–11; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story.go:12` — maxHP

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 12–17; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story.go:18` — home

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 18–23; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story.go:24` — story

- **Métrica:** `"physical_lines=35"`
- **Evidência:** Linhas 24–58; span de 35 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story.go:2` — import

- **Métrica:** `"dependência estática: math"`
- **Evidência:** import "math"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/story_test.go:5` — TestCompleteJourney

- **Métrica:** `"physical_lines=18"`
- **Evidência:** Linhas 5–22; span de 18 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story_test.go:23` — TestPauseAndGifts

- **Métrica:** `"physical_lines=37"`
- **Evidência:** Linhas 23–59; span de 37 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story_test.go:60` — TestEnemyKillsAndRestart

- **Métrica:** `"physical_lines=15"`
- **Evidência:** Linhas 60–74; span de 15 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story_test.go:75` — TestElixirOnce

- **Métrica:** `"physical_lines=12"`
- **Evidência:** Linhas 75–86; span de 12 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `simcore/story_test.go:2` — import

- **Métrica:** `"dependência estática: testing"`
- **Evidência:** import "testing"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `simcore/story_test.go:7` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/story_test.go:25` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/story_test.go:62` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `simcore/story_test.go:77` — buf

- **Métrica:** `"possível estado global"`
- **Evidência:** var buf
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/registrar_desktop.py:7` — quote

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 7–7; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/registrar_desktop.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/registrar_desktop.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/registrar_desktop.py:5` — exe

- **Métrica:** `"possível estado global"`
- **Evidência:** binding de módulo com expressão mutável/estado: exe
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/requirements.txt:1` — PySide6

- **Métrica:** `"dependência declarada: >=6.7,<7"`
- **Evidência:** PySide6>=6.7,<7
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `tools/studio/requirements.txt:2` — Pillow

- **Métrica:** `"dependência declarada: >=10,<13"`
- **Evidência:** Pillow>=10,<13
- **Justificativa:** Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.
- **Limitação:** Resolução de versões e dependências transitivas não é executada.

### `tools/studio/studio.py:7` — main

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 7–11; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/studio.py:1` — import

- **Métrica:** `"dependência estática: argparse"`
- **Evidência:** import argparse
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/studio.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/studio.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/studio.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtWidgets"`
- **Evidência:** from PySide6.QtWidgets import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/studio.py:1` — import

- **Métrica:** `"dependência estática: ui.main_window"`
- **Evidência:** from ui.main_window import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/baker.mjs:12` — visit

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 12–12; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:13` — isVisible

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 13–13; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:14` — restore

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 14–14; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:16` — materialFor

- **Métrica:** `"physical_lines=22"`
- **Evidência:** Linhas 16–37; span de 22 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:38` — swap

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 38–38; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:39` — sample

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 39–39; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:40` — computeBasis

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 40–40; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:41` — rotation

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 41–41; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:42` — poseModel

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 42–42; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:43` — poseCamera

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 43–43; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:44` — preview

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 44–44; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:45` — tick

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 45–45; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:46` — encode

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 46–46; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:47` — renderAtlas

- **Métrica:** `"physical_lines=9"`
- **Evidência:** Linhas 47–55; span de 9 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:57` — post

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 57–57; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:58` — bake

- **Métrica:** `"physical_lines=13"`
- **Evidência:** Linhas 58–70; span de 13 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:72` — wrapAngle

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 72–72; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:73` — invalidateROI

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 73–73; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:76` — coord

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 76–76; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:77` — drawROI

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 77–77; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:4` — $

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 4–4; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:5` — status

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 5–5; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:56` — blob

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 56–57; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/baker.mjs:1` — import

- **Métrica:** `"dependência estática: three"`
- **Evidência:** import * as THREE from 'three'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/baker.mjs:2` — import

- **Métrica:** `"dependência estática: ./repair.mjs"`
- **Evidência:** import {repairCell} from './repair.mjs'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/baker.mjs:3` — import

- **Métrica:** `"dependência estática: three/addons/loaders/GLTFLoader.js"`
- **Evidência:** import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/baker.mjs:6` — busy

- **Métrica:** `"possível estado global"`
- **Evidência:** let busy
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/baker/baker.mjs:11` — shaderError

- **Métrica:** `"possível estado global"`
- **Evidência:** let shaderError
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/baker/baker.mjs:71` — dragStart

- **Métrica:** `"possível estado global"`
- **Evidência:** let dragStart
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/baker/index.html:3` — import

- **Métrica:** `"dependência estática: ./baker.mjs"`
- **Evidência:** <script type="module" src="./baker.mjs"
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/repair.mjs:3` — repairCell

- **Métrica:** `"physical_lines=20"`
- **Evidência:** Linhas 3–22; span de 20 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** Extração heurística sem compilação nem execução; macros, imports dinâmicos, sintaxe incomum e código gerado podem não ser reconhecidos.

### `tools/studio/baker/server.py:9` — main

- **Métrica:** `"physical_lines=58"`
- **Evidência:** Linhas 9–66; span de 58 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/baker/server.py:56` — stop

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 56–57; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/baker/server.py:20` — log_message

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 20–20; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/baker/server.py:21` — send

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 21–23; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/baker/server.py:24` — route

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 24–26; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/baker/server.py:27` — do_GET

- **Métrica:** `"physical_lines=11"`
- **Evidência:** Linhas 27–37; span de 11 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/baker/server.py:38` — do_POST

- **Métrica:** `"physical_lines=18"`
- **Evidência:** Linhas 38–55; span de 18 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: argparse"`
- **Evidência:** import argparse
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: secrets"`
- **Evidência:** import secrets
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: shutil"`
- **Evidência:** import shutil
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: tempfile"`
- **Evidência:** import tempfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: threading"`
- **Evidência:** import threading
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: webbrowser"`
- **Evidência:** import webbrowser
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: signal"`
- **Evidência:** import signal
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: http.server"`
- **Evidência:** from http.server import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: urllib.parse"`
- **Evidência:** from urllib.parse import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/baker/server.py:1` — import

- **Métrica:** `"dependência estática: atlas_inspector"`
- **Evidência:** from atlas_inspector import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/atlas_inspector.py:6` — sha

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 6–7; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/atlas_inspector.py:8` — _hash

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 8–11; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/atlas_inspector.py:13` — inspect

- **Métrica:** `"physical_lines=36"`
- **Evidência:** Linhas 13–48; span de 36 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/atlas_inspector.py:50` — main

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 50–54; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/atlas_inspector.py:1` — import

- **Métrica:** `"dependência estática: argparse"`
- **Evidência:** import argparse
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/atlas_inspector.py:1` — import

- **Métrica:** `"dependência estática: hashlib"`
- **Evidência:** import hashlib
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/atlas_inspector.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/atlas_inspector.py:1` — import

- **Métrica:** `"dependência estática: math"`
- **Evidência:** import math
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/atlas_inspector.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/atlas_inspector.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/atlas_inspector.py:1` — import

- **Métrica:** `"dependência estática: PIL"`
- **Evidência:** from PIL import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:7` — snapshot

- **Métrica:** `"physical_lines=35"`
- **Evidência:** Linhas 7–41; span de 35 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/backup.py:43` — main

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 43–47; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/backup.py:50` — _stop

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 50–50; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: argparse"`
- **Evidência:** import argparse
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: hashlib"`
- **Evidência:** import hashlib
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: tempfile"`
- **Evidência:** import tempfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: zipfile"`
- **Evidência:** import zipfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: datetime"`
- **Evidência:** from datetime import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:1` — import

- **Métrica:** `"dependência estática: signal"`
- **Evidência:** import signal
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/backup.py:5` — EXCLUDED

- **Métrica:** `"possível estado global"`
- **Evidência:** binding de módulo com expressão mutável/estado: EXCLUDED
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/core/config.py:9` — load

- **Métrica:** `"physical_lines=11"`
- **Evidência:** Linhas 9–19; span de 11 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/config.py:21` — save

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 21–27; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/config.py:29` — context

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 29–34; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/config.py:36` — command

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 36–40; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/config.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/config.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/config.py:1` — import

- **Métrica:** `"dependência estática: string"`
- **Evidência:** import string
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/config.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/config.py:1` — import

- **Métrica:** `"dependência estática: tempfile"`
- **Evidência:** import tempfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/config.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/config.py:6` — FIELDS

- **Métrica:** `"possível estado global"`
- **Evidência:** binding de módulo com expressão mutável/estado: FIELDS
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/core/exec_group.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/exec_group.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/process_runner.py:7` — __init__

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 7–11; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:13` — busy

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 13–13; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:14` — start

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 14–19; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:20` — _started

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 20–23; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:24` — _read

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 24–30; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:31` — _signal

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 31–37; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:38` — stop

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 38–41; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:42` — _force

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 42–43; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:44` — _finished

- **Métrica:** `"physical_lines=9"`
- **Evidência:** Linhas 44–52; span de 9 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:53` — _error

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 53–55; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:56` — _complete

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 56–57; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/process_runner.py:1` — import

- **Métrica:** `"dependência estática: codecs"`
- **Evidência:** import codecs
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/process_runner.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/process_runner.py:1` — import

- **Métrica:** `"dependência estática: signal"`
- **Evidência:** import signal
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/process_runner.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/process_runner.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/process_runner.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtCore"`
- **Evidência:** from PySide6.QtCore import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:8` — promote

- **Métrica:** `"physical_lines=22"`
- **Evidência:** Linhas 8–29; span de 22 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/promote.py:32` — _stop

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 32–32; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: argparse"`
- **Evidência:** import argparse
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: shutil"`
- **Evidência:** import shutil
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: tempfile"`
- **Evidência:** import tempfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: uuid"`
- **Evidência:** import uuid
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: datetime"`
- **Evidência:** from datetime import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: .atlas_inspector"`
- **Evidência:** from .atlas_inspector import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: signal"`
- **Evidência:** import signal
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/promote.py:1` — import

- **Métrica:** `"dependência estática: atlas_inspector"`
- **Evidência:** from atlas_inspector import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:9` — export

- **Métrica:** `"physical_lines=19"`
- **Evidência:** Linhas 9–27; span de 19 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/release.py:29` — guard_release

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 29–34; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/release.py:37` — _stop

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 37–37; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: argparse"`
- **Evidência:** import argparse
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: shutil"`
- **Evidência:** import shutil
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: tempfile"`
- **Evidência:** import tempfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: .atlas_inspector"`
- **Evidência:** from .atlas_inspector import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: signal"`
- **Evidência:** import signal
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/release.py:1` — import

- **Métrica:** `"dependência estática: atlas_inspector"`
- **Evidência:** from atlas_inspector import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/core/window_discovery.py:4` — owned_windows

- **Métrica:** `"physical_lines=11"`
- **Evidência:** Linhas 4–14; span de 11 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/core/window_discovery.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/repair_test.mjs:1` — import

- **Métrica:** `"dependência estática: node:assert/strict"`
- **Evidência:** import assert from 'node:assert/strict'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/repair_test.mjs:2` — import

- **Métrica:** `"dependência estática: ../baker/repair.mjs"`
- **Evidência:** import {repairCell} from '../baker/repair.mjs'
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:11` — atlas

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 11–17; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:19` — setUp

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 19–19; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:20` — tearDown

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 20–20; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:21` — test_config_paths_and_unknown

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 21–22; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:23` — test_atlas_pair

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 23–24; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:25` — test_mismatched_alpha

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 25–26; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:27` — test_empty_frame

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 27–31; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:32` — test_path_escape

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 32–33; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:34` — test_backup

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 34–37; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:38` — test_promote_backup

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 38–39; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:40` — test_release_allowlist

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 40–41; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:42` — test_baker_http_staging

- **Métrica:** `"physical_lines=12"`
- **Evidência:** Linhas 42–53; span de 12 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:55` — test_original_asset

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 55–55; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:48` — post

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 48–48; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: shutil"`
- **Evidência:** import shutil
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: subprocess"`
- **Evidência:** import subprocess
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: tempfile"`
- **Evidência:** import tempfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: unittest"`
- **Evidência:** import unittest
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: zipfile"`
- **Evidência:** import zipfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: hashlib"`
- **Evidência:** import hashlib
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: urllib.request"`
- **Evidência:** import urllib.request
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: urllib.error"`
- **Evidência:** import urllib.error
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: PIL"`
- **Evidência:** from PIL import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: core.config"`
- **Evidência:** from core.config import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: core.atlas_inspector"`
- **Evidência:** from core.atlas_inspector import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: core.backup"`
- **Evidência:** from core.backup import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: core.promote"`
- **Evidência:** from core.promote import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:1` — import

- **Métrica:** `"dependência estática: core.release"`
- **Evidência:** from core.release import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_core.py:10` — REAL

- **Métrica:** `"possível estado global"`
- **Evidência:** binding de módulo com expressão mutável/estado: REAL
- **Justificativa:** Binding global ou declaração explícita de global identificada; a mutabilidade e o compartilhamento efetivo exigem revisão humana.
- **Limitação:** A análise não faz dataflow completo nem determina se o valor muda.

### `tools/studio/tests/test_qt.py:10` — test_async_and_cancel

- **Métrica:** `"physical_lines=10"`
- **Evidência:** Linhas 10–19; span de 10 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_qt.py:14` — done

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 14–14; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_qt.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_qt.py:1` — import

- **Métrica:** `"dependência estática: tempfile"`
- **Evidência:** import tempfile
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_qt.py:1` — import

- **Métrica:** `"dependência estática: unittest"`
- **Evidência:** import unittest
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_qt.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtCore"`
- **Evidência:** from PySide6.QtCore import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_qt.py:1` — import

- **Métrica:** `"dependência estática: core.process_runner"`
- **Evidência:** from core.process_runner import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_windows.py:4` — test_only_owned

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 4–10; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_windows.py:5` — pg

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 5–7; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/tests/test_windows.py:1` — import

- **Métrica:** `"dependência estática: unittest"`
- **Evidência:** import unittest
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/tests/test_windows.py:1` — import

- **Métrica:** `"dependência estática: core.window_discovery"`
- **Evidência:** from core.window_discovery import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/atlas_view.py:8` — __init__

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 8–9; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:10` — show_image

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 10–10; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:11` — clear_image

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 11–12; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:13` — refresh

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 13–14; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:15` — resizeEvent

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 15–15; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:17` — __init__

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 17–24; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:25` — reset

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 25–26; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:27` — load

- **Métrica:** `"physical_lines=11"`
- **Evidência:** Linhas 27–37; span de 11 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:38` — toggle

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 38–41; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:42` — seek

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 42–42; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:43` — advance

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 43–44; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:45` — render

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 45–47; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:48` — validation

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 48–49; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/atlas_view.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/atlas_view.py:1` — import

- **Métrica:** `"dependência estática: math"`
- **Evidência:** import math
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/atlas_view.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/atlas_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtCore"`
- **Evidência:** from PySide6.QtCore import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/atlas_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtGui"`
- **Evidência:** from PySide6.QtGui import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/atlas_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtWidgets"`
- **Evidência:** from PySide6.QtWidgets import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/game_preview.py:9` — __init__

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 9–10; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/game_preview.py:11` — attach

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 11–15; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/game_preview.py:16` — discover

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 16–18; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/game_preview.py:19` — discovered

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 19–26; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/game_preview.py:27` — toggle

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 27–29; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/game_preview.py:30` — capture

- **Métrica:** `"physical_lines=10"`
- **Evidência:** Linhas 30–39; span de 10 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/game_preview.py:40` — detach

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 40–42; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/game_preview.py:1` — import

- **Métrica:** `"dependência estática: os"`
- **Evidência:** import os
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/game_preview.py:1` — import

- **Métrica:** `"dependência estática: shutil"`
- **Evidência:** import shutil
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/game_preview.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtCore"`
- **Evidência:** from PySide6.QtCore import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/game_preview.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtGui"`
- **Evidência:** from PySide6.QtGui import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/game_preview.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtWidgets"`
- **Evidência:** from PySide6.QtWidgets import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/game_preview.py:1` — import

- **Métrica:** `"dependência estática: ui.atlas_view"`
- **Evidência:** from ui.atlas_view import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/game_preview.py:1` — import

- **Métrica:** `"dependência estática: core.window_discovery"`
- **Evidência:** from core.window_discovery import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:16` — __init__

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 16–23; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:24` — act

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 24–25; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:26` — make_menus

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 26–31; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:32` — set_status

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 32–35; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:36` — log

- **Métrica:** `"physical_lines=12"`
- **Evidência:** Linhas 36–47; span de 12 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:48` — process_started

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 48–49; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:50` — choose_project

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 50–52; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:53` — set_project

- **Métrica:** `"physical_lines=6"`
- **Evidência:** Linhas 53–58; span de 6 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:59` — rebuild_tree

- **Métrica:** `"physical_lines=18"`
- **Evidência:** Linhas 59–76; span de 18 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:77` — open_item

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 77–80; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:81` — choose_manifest

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 81–83; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:84` — load_atlas

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 84–86; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:87` — err

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 87–87; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:88` — edit_config

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 88–92; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:93` — find_log

- **Métrica:** `"physical_lines=4"`
- **Evidência:** Linhas 93–96; span de 4 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:97` — save_log

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 97–101; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:102` — start

- **Métrica:** `"physical_lines=7"`
- **Evidência:** Linhas 102–108; span de 7 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:109` — bake

- **Métrica:** `"physical_lines=12"`
- **Evidência:** Linhas 109–120; span de 12 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:121` — validate

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 121–128; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:129` — promote

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 129–133; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:134` — export

- **Métrica:** `"physical_lines=9"`
- **Evidência:** Linhas 134–142; span de 9 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:143` — finished

- **Métrica:** `"physical_lines=17"`
- **Evidência:** Linhas 143–159; span de 17 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:160` — closeEvent

- **Métrica:** `"physical_lines=5"`
- **Evidência:** Linhas 160–164; span de 5 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:61` — visit

- **Métrica:** `"physical_lines=15"`
- **Evidência:** Linhas 61–75; span de 15 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: json"`
- **Evidência:** import json
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: sys"`
- **Evidência:** import sys
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: datetime"`
- **Evidência:** from datetime import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: pathlib"`
- **Evidência:** from pathlib import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtCore"`
- **Evidência:** from PySide6.QtCore import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtGui"`
- **Evidência:** from PySide6.QtGui import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtWidgets"`
- **Evidência:** from PySide6.QtWidgets import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: core.config"`
- **Evidência:** from core.config import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: core.process_runner"`
- **Evidência:** from core.process_runner import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: core.backup"`
- **Evidência:** from core.backup import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: core.release"`
- **Evidência:** from core.release import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: ui.atlas_view"`
- **Evidência:** from ui.atlas_view import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: ui.scene_view"`
- **Evidência:** from ui.scene_view import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:1` — import

- **Métrica:** `"dependência estática: ui.game_preview"`
- **Evidência:** from ui.game_preview import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/main_window.py:3` — import

- **Métrica:** `"dependência estática: uuid"`
- **Evidência:** import uuid
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/scene_view.py:22` — __init__

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 22–24; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:26` — available

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 26–26; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:27` — load

- **Métrica:** `"physical_lines=8"`
- **Evidência:** Linhas 27–34; span de 8 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:35` — open_external

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 35–37; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:38` — clear

- **Métrica:** `"physical_lines=3"`
- **Evidência:** Linhas 38–40; span de 3 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:14` — __init__

- **Métrica:** `"physical_lines=1"`
- **Evidência:** Linhas 14–14; span de 1 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:15` — acceptNavigationRequest

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 15–16; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:17` — javaScriptConsoleMessage

- **Métrica:** `"physical_lines=2"`
- **Evidência:** Linhas 17–18; span de 2 linha(s).
- **Justificativa:** Métrica descritiva para priorizar revisão; não determina complexidade nem constitui limite de God Object.
- **Limitação:** A contagem é baseada no intervalo AST; não mede complexidade semântica.

### `tools/studio/ui/scene_view.py:1` — import

- **Métrica:** `"dependência estática: urllib.parse"`
- **Evidência:** from urllib.parse import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/scene_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtCore"`
- **Evidência:** from PySide6.QtCore import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/scene_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtWidgets"`
- **Evidência:** from PySide6.QtWidgets import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/scene_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtWebEngineWidgets"`
- **Evidência:** from PySide6.QtWebEngineWidgets import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/scene_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtWebEngineCore"`
- **Evidência:** from PySide6.QtWebEngineCore import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `tools/studio/ui/scene_view.py:1` — import

- **Métrica:** `"dependência estática: PySide6.QtGui"`
- **Evidência:** from PySide6.QtGui import ...
- **Justificativa:** Import declarado; sua presença não prova que o módulo seja usado em tempo de execução.
- **Limitação:** Imports dinâmicos, macros e aliases podem não ser resolvidos.

### `Jogar.sh` — exact duplicate group

- **Métrica:** `"identical files=2"`
- **Evidência:** SHA-256 8b5bdc32dc6cf85efe6f52fa8c68d955f53db6e9a3361dc42e7b234f58179952: Jogar.sh, Jogar_MVP.sh
- **Justificativa:** Arquivos suportados com bytes idênticos podem duplicar manutenção.
- **Limitação:** Hash idêntico detecta apenas duplicação exata; não detecta código equivalente com formatação ou nomes diferentes.

### `tools/studio/core/__init__.py` — exact duplicate group

- **Métrica:** `"identical files=2"`
- **Evidência:** SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855: tools/studio/core/__init__.py, tools/studio/ui/__init__.py
- **Justificativa:** Arquivos suportados com bytes idênticos podem duplicar manutenção.
- **Limitação:** Hash idêntico detecta apenas duplicação exata; não detecta código equivalente com formatação ou nomes diferentes.

## Erros de leitura/análise

Nenhum erro registrado.

## Notas

- Análise estática; nenhum código do projeto foi executado.
- Métricas descrevem evidências e não declaram God Object.
- Imports e escopos de funções em linguagens não Python são aproximados.
- Diretórios ignorados: .cache, .git, .idea, .mypy_cache, .pytest_cache, .ruff_cache, .tox, .venv, .vscode, __pycache__, build, node_modules, target, vendor, venv
