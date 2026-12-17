#!/usr/bin/env python3
"""Auditoria estática multilíngue. Não executa nem modifica o projeto analisado."""

import argparse
import ast
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

try:
    import tomllib
except ImportError:  # Python anterior ao 3.11
    tomllib = None


SUPPORTED = {
    ".go": "Go",
    ".rs": "Rust",
    ".py": "Python",
    ".js": "JavaScript",
    ".mjs": "JavaScript",
    ".cjs": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".jsx": "JavaScript",
    ".html": "HTML",
    ".htm": "HTML",
    ".sh": "Shell",
    ".bash": "Shell",
    ".wgsl": "WGSL",
}

IGNORED_DIRS = {
    ".git",
    "build",
    "target",
    "vendor",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".cache",
    ".tox",
    ".idea",
    ".vscode",
}

MANIFEST_NAMES = {
    "go.mod",
    "Cargo.toml",
    "Cargo.lock",
    "requirements.txt",
    "package.json",
}

LIMITATION_REGEX = (
    "Extração heurística sem compilação nem execução; macros, imports dinâmicos, "
    "sintaxe incomum e código gerado podem não ser reconhecidos."
)

DOMAIN_TERMS = {
    "simulação/física": (
        "sim", "step", "physics", "gravity", "collision", "movement",
        "world", "entity",
    ),
    "combate": ("combat", "attack", "hit", "fight", "strike", "damage", "enemy"),
    "renderização": ("render", "draw", "shader", "gpu", "pipeline", "texture"),
    "interface/eventos": ("ui", "window", "widget", "menu", "dialog", "button",
                          "event", "input", "key", "click", "handle"),
    "arquivos/assets": ("file", "path", "read", "write", "save", "load",
                        "asset", "atlas", "backup"),
    "processos/build": ("process", "command", "build", "export", "runner",
                        "launch", "exec"),
    "validação/testes": ("valid", "inspect", "test", "audit", "check"),
    "rede/serviços": ("http", "server", "request", "response", "socket", "bake"),
}


def occurrence(file, line, element, metric, evidence, justification, limitation):
    return {
        "file": file,
        "line": line,
        "element": element,
        "metric": metric,
        "evidence": evidence,
        "justification": justification,
        "limitation": limitation,
    }


def line_number(text, offset):
    return text.count("\n", 0, max(0, offset)) + 1


def mask_comments_and_strings(text, hash_comments=False):
    """Mask comments and strings while preserving offsets and newlines."""
    out = list(text)
    i = 0
    state = "code"
    quote = ""
    while i < len(text):
        ch = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""

        if state == "line_comment":
            if ch == "\n":
                state = "code"
            else:
                out[i] = " "
            i += 1
            continue

        if state == "block_comment":
            if ch == "*" and nxt == "/":
                out[i] = out[i + 1] = " "
                i += 2
                state = "code"
            else:
                if ch != "\n":
                    out[i] = " "
                i += 1
            continue

        if state == "string":
            if ch != "\n":
                out[i] = " "
            if ch == "\\":
                if i + 1 < len(text):
                    if text[i + 1] != "\n":
                        out[i + 1] = " "
                    i += 2
                    continue
            elif ch == quote:
                state = "code"
            i += 1
            continue

        if ch == "/" and nxt == "/":
            out[i] = out[i + 1] = " "
            i += 2
            state = "line_comment"
            continue

        if ch == "/" and nxt == "*":
            out[i] = out[i + 1] = " "
            i += 2
            state = "block_comment"
            continue

        if hash_comments and ch == "#":
            out[i] = " "
            i += 1
            state = "line_comment"
            continue

        if ch in ("'", '"', "`"):
            quote = ch
            out[i] = " "
            i += 1
            state = "string"
            continue

        i += 1

    return "".join(out)


def function_end(masked, start, search_from, shell=False):
    """Return approximate exclusive end offset for a function declaration."""
    brace = masked.find("{", search_from)
    newline = masked.find("\n", search_from)
    if newline < 0:
        newline = len(masked)

    if brace < 0 or (shell and newline < brace):
        return newline

    depth = 0
    for pos in range(brace, len(masked)):
        if masked[pos] == "{":
            depth += 1
        elif masked[pos] == "}":
            depth -= 1
            if depth == 0:
                return pos + 1

    return len(masked)


def add_function(functions, name, start, end, source, base_line, kind):
    first_line = base_line + line_number(source, start) - 1
    last_line = base_line + line_number(source, max(start, end - 1)) - 1
    key = (name, first_line, kind)
    if any((f["name"], f["line"], f["kind"]) == key for f in functions):
        return
    functions.append({
        "name": name,
        "line": first_line,
        "end_line": last_line,
        "physical_lines": max(1, last_line - first_line + 1),
        "kind": kind,
        "precision": "aproximada",
    })


def scan_generic_segment(text, base_line, language, file_name):
    """Approximate symbol/import/global scan for non-Python source."""
    hash_comments = language == "Shell"
    masked = mask_comments_and_strings(text, hash_comments=hash_comments)
    functions = []
    classes = []
    imports = []
    globals_found = []
    symbols = []

    patterns = []
    if language == "Go":
        patterns.append((
            re.compile(r"\bfunc\s*(?:\([^)]*\)\s*)?([A-Za-z_]\w*)\s*\("),
            "função",
        ))
    elif language in ("Rust", "WGSL"):
        patterns.append((re.compile(r"\bfn\s+([A-Za-z_]\w*)\s*(?:<[^>{}]*>)?\s*\("),
                         "função"))
    elif language in ("JavaScript", "TypeScript"):
        patterns.extend([
            (re.compile(r"\b(?:async\s+)?function\s*\*?\s*([A-Za-z_$][\w$]*)\s*\("),
             "função"),
            (re.compile(
                r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*"
                r"(?:async\s*)?(?:\([^;{}]*\)|[A-Za-z_$][\w$]*)\s*=>"
            ), "arrow"),
        ])
    elif language == "Shell":
        patterns.append((
            re.compile(
                r"(?m)^\s*(?:function\s+)?([A-Za-z_][\w.-]*)\s*\(\s*\)\s*\{?"
            ),
            "função shell",
        ))

    for pattern, kind in patterns:
        for match in pattern.finditer(masked):
            start = match.start()
            end = function_end(
                masked, start, match.end(), shell=(language == "Shell")
            )
            name = match.group(1)
            add_function(functions, name, start, end, text, base_line, kind)
            symbols.append(name)

    class_patterns = []
    if language in ("JavaScript", "TypeScript"):
        class_patterns.append(re.compile(r"\bclass\s+([A-Za-z_$][\w$]*)"))
    elif language == "Go":
        class_patterns.append(
            re.compile(r"(?m)^\s*type\s+([A-Za-z_]\w*)\s+(?:struct|interface)\b")
        )
    elif language in ("Rust", "WGSL"):
        class_patterns.append(
            re.compile(r"(?m)^\s*(?:pub(?:\([^)]*\))?\s+)?"
                       r"(?:struct|enum|trait)\s+([A-Za-z_]\w*)")
        )

    for pattern in class_patterns:
        for match in pattern.finditer(masked):
            name = match.group(1)
            line = base_line + line_number(text, match.start()) - 1
            classes.append({
                "name": name,
                "line": line,
                "kind": "tipo/classe-like",
                "precision": "aproximada",
            })
            symbols.append(name)

    imports.extend(extract_imports(text, language, base_line))

    if language == "Go":
        global_pattern = re.compile(r"(?m)^\s*var\s+([A-Za-z_]\w*)")
    elif language == "Rust":
        global_pattern = re.compile(r"(?m)^\s*static\s+mut\s+([A-Za-z_]\w*)")
    elif language in ("JavaScript", "TypeScript"):
        global_pattern = re.compile(r"(?m)^\s*(?:let|var)\s+([A-Za-z_$][\w$]*)")
    elif language == "WGSL":
        global_pattern = re.compile(
            r"(?m)^\s*var\s*<\s*(?:private|workgroup)\s*>\s*"
            r"([A-Za-z_]\w*)"
        )
    else:
        global_pattern = None

    if global_pattern:
        for match in global_pattern.finditer(masked):
            line = base_line + line_number(text, match.start()) - 1
            name = match.group(1)
            globals_found.append({
                "name": name,
                "line": line,
                "evidence": match.group(0).strip(),
            })
            symbols.append(name)

    if language in ("JavaScript", "TypeScript"):
        for match in re.finditer(r"\bglobalThis\s*\.\s*([A-Za-z_$][\w$]*)", masked):
            line = base_line + line_number(text, match.start()) - 1
            globals_found.append({
                "name": "globalThis." + match.group(1),
                "line": line,
                "evidence": match.group(0),
            })

    symbols.extend(item["dependency"] for item in imports)
    return functions, classes, imports, globals_found, symbols


def extract_imports(text, language, base_line=1):
    imports = []

    def add(dep, offset, raw):
        if not dep:
            return
        imports.append({
            "dependency": dep.strip(),
            "line": base_line + line_number(text, offset) - 1,
            "evidence": raw.strip()[:240],
            "precision": "aproximada",
        })

    if language == "Python":
        try:
            tree = ast.parse(text)
        except SyntaxError:
            return imports
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    add(alias.name, node.lineno - 1, "import " + alias.name)
            elif isinstance(node, ast.ImportFrom):
                prefix = "." * node.level + (node.module or "")
                add(prefix, node.lineno - 1, "from " + prefix + " import ...")
        return imports

    if language == "Go":
        in_group = False
        for offset, line in enumerate(text.splitlines()):
            stripped = line.strip()
            if re.match(r"^import\s*\(", stripped):
                in_group = True
                continue
            if in_group and stripped.startswith(")"):
                in_group = False
                continue
            match = re.search(r'["`]([^"`]+)["`]', stripped)
            if match and (in_group or re.match(r"^import\b", stripped)):
                add(match.group(1), sum(len(x) + 1 for x in text.splitlines()[:offset]),
                    line)
        return imports

    if language == "Rust":
        for match in re.finditer(r"(?m)^\s*(?:pub\s+)?use\s+([^;]+);", text):
            add(match.group(1), match.start(), match.group(0))
        return imports

    if language in ("JavaScript", "TypeScript"):
        patterns = (
            r"\bimport\s+(?:[^;'\"\n]*?\s+from\s+)?['\"]([^'\"]+)['\"]",
            r"\brequire\s*\(\s*['\"]([^'\"]+)['\"]\s*\)",
            r"\bimport\s*\(\s*['\"]([^'\"]+)['\"]\s*\)",
        )
        for pattern in patterns:
            for match in re.finditer(pattern, text):
                add(match.group(1), match.start(), match.group(0))
        return imports

    if language == "HTML":
        for match in re.finditer(
            r"<script\b[^>]*\bsrc\s*=\s*['\"]([^'\"]+)['\"]",
            text, flags=re.IGNORECASE,
        ):
            add(match.group(1), match.start(), match.group(0))
        for match in re.finditer(
            r"<link\b[^>]*\bhref\s*=\s*['\"]([^'\"]+)['\"]",
            text, flags=re.IGNORECASE,
        ):
            add(match.group(1), match.start(), match.group(0))
    return imports


def scan_python(text):
    functions = []
    classes = []
    imports = extract_imports(text, "Python")
    globals_found = []
    symbols = []
    try:
        tree = ast.parse(text)
    except SyntaxError as exc:
        return functions, classes, imports, globals_found, symbols, (
            "Erro de sintaxe Python na linha {}: {}".format(exc.lineno, exc.msg)
        )

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            end = getattr(node, "end_lineno", node.lineno)
            functions.append({
                "name": node.name,
                "line": node.lineno,
                "end_line": end,
                "physical_lines": max(1, end - node.lineno + 1),
                "kind": "função assíncrona" if isinstance(node, ast.AsyncFunctionDef)
                        else "função",
                "precision": "AST",
            })
            symbols.append(node.name)
        elif isinstance(node, ast.ClassDef):
            classes.append({
                "name": node.name,
                "line": node.lineno,
                "kind": "classe",
                "precision": "AST",
            })
            symbols.append(node.name)
        elif isinstance(node, ast.Global):
            for name in node.names:
                globals_found.append({
                    "name": name,
                    "line": node.lineno,
                    "evidence": "declaração global " + name,
                })
                symbols.append(name)

    for node in tree.body:
        targets = []
        value = None
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            value = node.value
            target_nodes = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in target_nodes:
                if isinstance(target, ast.Name):
                    targets.append(target.id)
        mutable_expression = isinstance(
            value, (ast.List, ast.Dict, ast.Set, ast.Call, ast.ListComp,
                   ast.DictComp, ast.SetComp)
        )
        if mutable_expression:
            for name in targets:
                globals_found.append({
                    "name": name,
                    "line": node.lineno,
                    "evidence": "binding de módulo com expressão mutável/estado: " + name,
                })
                symbols.append(name)

    return functions, classes, imports, globals_found, symbols, None


def scan_source(path, relative_path, text, language):
    functions = []
    classes = []
    imports = []
    globals_found = []
    symbols = []
    parse_error = None

    if language == "Python":
        (functions, classes, imports, globals_found, symbols,
         parse_error) = scan_python(text)
    elif language == "HTML":
        imports = extract_imports(text, "HTML")
        for match in re.finditer(
            r"<script\b[^>]*>(.*?)</script\s*>",
            text, flags=re.IGNORECASE | re.DOTALL,
        ):
            segment = match.group(1)
            base_line = line_number(text, match.start(1))
            (fns, cls, imps, globs, syms) = scan_generic_segment(
                segment, base_line, "JavaScript", relative_path
            )
            functions.extend(fns)
            classes.extend(cls)
            imports.extend(imps)
            globals_found.extend(globs)
            symbols.extend(syms)
    else:
        (functions, classes, imports, globals_found,
         symbols) = scan_generic_segment(text, 1, language, relative_path)

    findings = []
    for function in functions:
        findings.append(occurrence(
            relative_path,
            function["line"],
            function["name"],
            "physical_lines={}".format(function["physical_lines"]),
            "Linhas {}–{}; span de {} linha(s).".format(
                function["line"], function["end_line"],
                function["physical_lines"],
            ),
            "Métrica descritiva para priorizar revisão; não determina complexidade "
            "nem constitui limite de God Object.",
            LIMITATION_REGEX if function["precision"] != "AST"
            else "A contagem é baseada no intervalo AST; não mede complexidade semântica.",
        ))

    for item in imports:
        findings.append(occurrence(
            relative_path, item["line"], "import",
            "dependência estática: " + item["dependency"],
            item["evidence"],
            "Import declarado; sua presença não prova que o módulo seja usado "
            "em tempo de execução.",
            "Imports dinâmicos, macros e aliases podem não ser resolvidos.",
        ))

    for item in globals_found:
        findings.append(occurrence(
            relative_path, item["line"], item["name"],
            "possível estado global",
            item["evidence"],
            "Binding global ou declaração explícita de global identificada; "
            "a mutabilidade e o compartilhamento efetivo exigem revisão humana.",
            "A análise não faz dataflow completo nem determina se o valor muda.",
        ))

    return {
        "path": relative_path,
        "language": language,
        "lines": len(text.splitlines()),
        "functions": functions,
        "classes": classes,
        "imports": imports,
        "global_state": globals_found,
        "symbols": symbols,
        "findings": findings,
        "parse_error": parse_error,
    }


def parse_manifest(path, relative_path, text):
    deps = []
    name = path.name.lower()

    def add(dep_name, version, line, evidence):
        deps.append({
            "manifest": relative_path,
            "name": dep_name,
            "version": version,
            "line": line,
            "evidence": evidence.strip()[:240],
            "precision": "declarada",
        })

    if name == "requirements.txt":
        for line_no, raw in enumerate(text.splitlines(), 1):
            line = raw.split("#", 1)[0].strip()
            if not line or line.startswith(("-", ".")):
                continue
            match = re.match(r"([A-Za-z0-9_.-]+)(?:\[[^\]]+\])?\s*(.*)", line)
            if match:
                add(match.group(1), match.group(2).strip() or None, line_no, raw)

    elif name == "package.json":
        try:
            data = json.loads(text)
        except (ValueError, TypeError):
            return deps, "JSON inválido"
        for section in ("dependencies", "devDependencies", "optionalDependencies",
                        "peerDependencies"):
            values = data.get(section, {})
            if isinstance(values, dict):
                for dep_name, version in sorted(values.items()):
                    add(dep_name, str(version), None,
                        "{}: {}={}".format(section, dep_name, version))

    elif name == "go.mod":
        in_require = False
        for line_no, raw in enumerate(text.splitlines(), 1):
            line = raw.strip()
            if line.startswith("require ("):
                in_require = True
                continue
            if in_require and line.startswith(")"):
                in_require = False
                continue
            if line.startswith("require "):
                parts = line[len("require "):].split()
                if len(parts) >= 2:
                    add(parts[0], parts[1], line_no, raw)
            elif in_require and line and not line.startswith("//"):
                parts = line.split()
                if len(parts) >= 2:
                    add(parts[0], parts[1], line_no, raw)

    elif name == "cargo.toml":
        if tomllib is not None:
            try:
                data = tomllib.loads(text)
                for section in ("dependencies", "dev-dependencies",
                                "build-dependencies"):
                    values = data.get(section, {})
                    if isinstance(values, dict):
                        for dep_name, value in sorted(values.items()):
                            version = value if isinstance(value, str) else (
                                value.get("version") if isinstance(value, dict) else None
                            )
                            add(dep_name, version, None,
                                "{}.{} = {}".format(section, dep_name, value))
                for target, target_data in data.get("target", {}).items():
                    if isinstance(target_data, dict):
                        for section in ("dependencies", "dev-dependencies",
                                        "build-dependencies"):
                            values = target_data.get(section, {})
                            if isinstance(values, dict):
                                for dep_name, value in sorted(values.items()):
                                    version = (value if isinstance(value, str) else
                                               value.get("version")
                                               if isinstance(value, dict) else None)
                                    add(dep_name, version, None,
                                        "target.{}.{}.{} = {}".format(
                                            target, section, dep_name, value
                                        ))
            except (ValueError, TypeError):
                return deps, "TOML inválido"
        else:
            section = None
            for line_no, raw in enumerate(text.splitlines(), 1):
                header = re.match(r"\s*\[([^\]]+)\]", raw)
                if header:
                    section = header.group(1)
                    continue
                if section in ("dependencies", "dev-dependencies",
                               "build-dependencies"):
                    match = re.match(r"\s*([A-Za-z0-9_-]+)\s*=\s*(.+)", raw)
                    if match:
                        version = re.search(r'version\s*=\s*"([^"]+)"', raw)
                        add(match.group(1), version.group(1) if version else None,
                            line_no, raw)

    elif name == "cargo.lock":
        if tomllib is not None:
            try:
                data = tomllib.loads(text)
                for package in data.get("package", []):
                    if isinstance(package, dict) and package.get("name"):
                        add(package["name"], package.get("version"), None,
                            "pacote no lockfile")
            except (ValueError, TypeError):
                return deps, "TOML inválido"
        else:
            current_name = None
            current_version = None
            current_line = None
            for line_no, raw in enumerate(text.splitlines(), 1):
                match = re.match(r'\s*name\s*=\s*"([^"]+)"', raw)
                if match:
                    current_name = match.group(1)
                    current_line = line_no
                match = re.match(r'\s*version\s*=\s*"([^"]+)"', raw)
                if match:
                    current_version = match.group(1)
                if raw.strip() == "" and current_name:
                    add(current_name, current_version, current_line, "pacote no lockfile")
                    current_name = current_version = current_line = None
            if current_name:
                add(current_name, current_version, current_line, "pacote no lockfile")

    findings = [
        occurrence(
            relative_path, dep["line"], dep["name"],
            "dependência declarada: {}".format(dep["version"] or "versão não indicada"),
            dep["evidence"],
            "Entrada encontrada em manifest/lockfile; não confirma instalação ou uso.",
            "Resolução de versões e dependências transitivas não é executada.",
        )
        for dep in deps
    ]
    return deps, None, findings


def responsibility_domains(symbols):
    domains = {}
    normalized = [re.sub(r"[^a-z0-9]", "", str(symbol).lower()) for symbol in symbols]
    for domain, terms in DOMAIN_TERMS.items():
        matches = sorted({
            symbol for symbol, clean in zip(symbols, normalized)
            if any(term in clean for term in terms)
        })
        if matches:
            domains[domain] = matches
    return domains


def make_candidates(files):
    candidates = []
    for file_info in files:
        domains = responsibility_domains(file_info["symbols"])
        imports = file_info["imports"]
        globals_found = file_info["global_state"]

        # Combinação de sinais para revisão manual; não classifica God Objects.
        if len(domains) < 2 or not (imports or globals_found):
            continue

        evidence_parts = []
        for domain, symbols in sorted(domains.items()):
            evidence_parts.append("{}: {}".format(domain, ", ".join(symbols[:8])))
        if imports:
            evidence_parts.append(
                "imports estáticos: {}".format(
                    ", ".join(sorted({i["dependency"] for i in imports})[:10])
                )
            )
        if globals_found:
            evidence_parts.append(
                "estado global: {}".format(
                    ", ".join(sorted({g["name"] for g in globals_found})[:10])
                )
            )

        candidates.append({
            "file": file_info["path"],
            "line": None,
            "element": "módulo",
            "metric": {
                "responsibility_domains_observed": len(domains),
                "static_imports_observed": len(imports),
                "global_state_bindings_observed": len(globals_found),
            },
            "evidence": "; ".join(evidence_parts),
            "justification": (
                "Combina sinais de mais de um domínio de responsabilidade com "
                "imports estáticos ou estado global; candidato para investigação "
                "humana, não diagnóstico de God Object."
            ),
            "limitation": (
                "Domínios são inferidos por nomes de símbolos/imports. A heurística "
                "pode gerar falsos positivos e não avalia coesão semântica."
            ),
            "domains": domains,
        })
    return candidates


def walk_project(root):
    for current, dirs, filenames in os.walk(str(root), topdown=True, followlinks=False):
        current_path = Path(current)
        dirs[:] = sorted(
            name for name in dirs
            if name not in IGNORED_DIRS
            and not (current_path / name).is_symlink()
        )
        for filename in sorted(filenames):
            path = current_path / filename
            if path.is_symlink() or not path.is_file():
                continue
            yield path


def audit_project(root):
    files = []
    dependencies = []
    findings = []
    errors = []
    digest_map = {}

    for path in walk_project(root):
        relative = path.relative_to(root).as_posix()
        suffix = path.suffix.lower()
        language = SUPPORTED.get(suffix)
        is_manifest = path.name in MANIFEST_NAMES

        if language is None and not is_manifest:
            continue

        try:
            raw = path.read_bytes()
        except OSError as exc:
            errors.append({
                "file": relative,
                "operation": "read",
                "error": str(exc),
            })
            continue

        if language is not None:
            digest = hashlib.sha256(raw).hexdigest()
            digest_map.setdefault(digest, []).append(relative)
            text = raw.decode("utf-8", errors="replace")
            info = scan_source(path, relative, text, language)
            files.append(info)
            findings.extend(info["findings"])
            if info["parse_error"]:
                errors.append({
                    "file": relative,
                    "operation": "parse",
                    "error": info["parse_error"],
                })

        if is_manifest:
            text = raw.decode("utf-8", errors="replace")
            parsed = parse_manifest(path, relative, text)
            if len(parsed) == 3:
                deps, parse_error, manifest_findings = parsed
                findings.extend(manifest_findings)
            else:
                deps, parse_error = parsed
            dependencies.extend(deps)
            if parse_error:
                errors.append({
                    "file": relative,
                    "operation": "parse_manifest",
                    "error": parse_error,
                })

    duplicates = []
    for digest, paths in sorted(digest_map.items()):
        if len(paths) > 1:
            group = {
                "sha256": digest,
                "files": sorted(paths),
                "count": len(paths),
            }
            duplicates.append(group)
            findings.append(occurrence(
                paths[0], None, "exact duplicate group",
                "identical files={}".format(len(paths)),
                "SHA-256 {}: {}".format(digest, ", ".join(sorted(paths))),
                "Arquivos suportados com bytes idênticos podem duplicar manutenção.",
                "Hash idêntico detecta apenas duplicação exata; não detecta código "
                "equivalente com formatação ou nomes diferentes.",
            ))

    candidates = make_candidates(files)
    class_count = sum(len(item["classes"]) for item in files)
    function_count = sum(len(item["functions"]) for item in files)
    language_counts = {}
    for item in files:
        language_counts[item["language"]] = language_counts.get(item["language"], 0) + 1

    return {
        "report_version": 1,
        "project_root": str(root),
        "summary": {
            "source_file_count": len(files),
            "total_source_lines": sum(item["lines"] for item in files),
            "function_count": function_count,
            "class_or_type_count": class_count,
            "static_import_count": sum(len(item["imports"]) for item in files),
            "declared_dependency_count": len(dependencies),
            "exact_duplicate_group_count": len(duplicates),
            "candidate_count": len(candidates),
            "language_file_counts": dict(sorted(language_counts.items())),
        },
        "files": files,
        "declared_dependencies": dependencies,
        "exact_duplicates": duplicates,
        "possible_god_object_candidates": candidates,
        "findings": findings,
        "errors": errors,
        "analysis_notes": [
            "Análise estática; nenhum código do projeto foi executado.",
            "Métricas descrevem evidências e não declaram God Object.",
            "Imports e escopos de funções em linguagens não Python são aproximados.",
            "Diretórios ignorados: " + ", ".join(sorted(IGNORED_DIRS)),
        ],
    }


def markdown_escape(value):
    return str(value).replace("|", r"\|").replace("\n", " ")


def render_markdown(report):
    summary = report["summary"]
    lines = [
        "# Relatório de auditoria estática",
        "",
        "- **Raiz analisada:** `{}`".format(report["project_root"]),
        "- **Arquivos-fonte:** {}".format(summary["source_file_count"]),
        "- **Linhas de fonte:** {}".format(summary["total_source_lines"]),
        "- **Funções:** {}".format(summary["function_count"]),
        "- **Classes/tipos:** {}".format(summary["class_or_type_count"]),
        "- **Imports estáticos:** {}".format(summary["static_import_count"]),
        "- **Dependências declaradas:** {}".format(
            summary["declared_dependency_count"]
        ),
        "- **Grupos de duplicação exata:** {}".format(
            summary["exact_duplicate_group_count"]
        ),
        "- **Candidatos para revisão manual:** {}".format(summary["candidate_count"]),
        "",
        "## Arquivos por linguagem",
        "",
        "| Linguagem | Arquivos |",
        "|---|---:|",
    ]
    for language, count in summary["language_file_counts"].items():
        lines.append("| {} | {} |".format(markdown_escape(language), count))

    lines.extend(["", "## Possíveis candidatos a God Object", ""])
    if not report["possible_god_object_candidates"]:
        lines.append("Nenhum candidato foi selecionado pelas heurísticas.")
    for candidate in report["possible_god_object_candidates"]:
        lines.extend([
            "### `{}`".format(candidate["file"]),
            "",
            "- **Elemento:** {}".format(candidate["element"]),
            "- **Métrica:** `{}`".format(
                json.dumps(candidate["metric"], ensure_ascii=False)
            ),
            "- **Evidência:** {}".format(candidate["evidence"]),
            "- **Justificativa:** {}".format(candidate["justification"]),
            "- **Limitação:** {}".format(candidate["limitation"]),
            "",
        ])

    lines.extend(["## Ocorrências", ""])
    if not report["findings"]:
        lines.append("Nenhuma ocorrência registrada.")
    for item in report["findings"]:
        location = item["file"]
        if item["line"] is not None:
            location += ":" + str(item["line"])
        lines.extend([
            "### `{}` — {}".format(location, item["element"]),
            "",
            "- **Métrica:** `{}`".format(
                markdown_escape(json.dumps(item["metric"], ensure_ascii=False))
            ),
            "- **Evidência:** {}".format(item["evidence"]),
            "- **Justificativa:** {}".format(item["justification"]),
            "- **Limitação:** {}".format(item["limitation"]),
            "",
        ])

    lines.extend(["## Erros de leitura/análise", ""])
    if not report["errors"]:
        lines.append("Nenhum erro registrado.")
    else:
        for error in report["errors"]:
            lines.append(
                "- `{}` ({}) — {}".format(
                    error["file"], error["operation"], error["error"]
                )
            )

    lines.extend(["", "## Notas", ""])
    for note in report["analysis_notes"]:
        lines.append("- " + note)
    lines.append("")
    return "\n".join(lines)


def validate_output_directory(root, output_dir):
    output = output_dir.expanduser().resolve()
    project = root.resolve()
    if output == project or project in output.parents:
        raise ValueError("O diretório de saída precisa ficar fora da raiz do projeto.")
    return output


def write_reports(report, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "audit_report.json"
    markdown_path = output_dir / "audit_report.md"

    json_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    markdown_path.write_text(render_markdown(report), encoding="utf-8")
    return json_path, markdown_path


def self_test():
    """Testes autocontidos; só criam fixtures dentro de TemporaryDirectory."""
    with tempfile.TemporaryDirectory(prefix="audit_py_test_") as temporary:
        base = Path(temporary)
        root = base / "fixture_project"
        output = base / "reports"
        (root / "simcore").mkdir(parents=True)
        (root / "tools").mkdir()

        go_source = (
            'package main\n'
            'import "fmt"\n'
            'var world = map[string]int{}\n'
            'func StepWorld() {\n'
            '    if world["x"] == 0 { fmt.Println("step") }\n'
            '}\n'
        )
        (root / "simcore" / "main.go").write_text(go_source, encoding="utf-8")
        (root / "simcore" / "copy.go").write_text(go_source, encoding="utf-8")

        python_source = (
            "from pathlib import Path\n"
            "cache = {}\n"
            "class MainWindow:\n"
            "    def handle_event(self, event):\n"
            "        return event\n"
            "    def save_file(self, path):\n"
            "        return Path(path)\n"
            "    def validate_candidate(self, item):\n"
            "        return bool(item)\n"
            "    def launch_process(self, command):\n"
            "        return command\n"
        )
        (root / "tools" / "main_window.py").write_text(
            python_source, encoding="utf-8"
        )
        (root / "requirements.txt").write_text(
            "Pillow>=10,<13\n", encoding="utf-8"
        )

        report = audit_project(root.resolve())

        assert report["summary"]["source_file_count"] == 3
        assert report["summary"]["function_count"] >= 5
        assert report["summary"]["class_or_type_count"] >= 1
        assert report["summary"]["declared_dependency_count"] == 1
        assert report["exact_duplicates"]
        assert any(
            item["name"] == "cache"
            for file_info in report["files"]
            for item in file_info["global_state"]
        )
        assert any(
            item["file"] == "tools/main_window.py"
            for item in report["possible_god_object_candidates"]
        )

        json_path, md_path = write_reports(report, output)
        assert json_path.is_file()
        assert md_path.is_file()
        assert root.resolve() not in json_path.resolve().parents
        print("SELF-TEST PASS: fixtures temporárias, métricas e relatórios.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Auditoria estática, somente leitura, para projetos poliglotas."
    )
    parser.add_argument(
        "project_root",
        nargs="?",
        help="Caminho absoluto da raiz do projeto a analisar.",
    )
    parser.add_argument(
        "--output-dir",
        help="Diretório dos relatórios; deve ficar fora da raiz analisada.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Executa testes com fixtures em diretório temporário.",
    )
    args = parser.parse_args(argv)

    if args.self_test:
        if args.project_root or args.output_dir:
            parser.error("--self-test não aceita project_root nem --output-dir.")
        try:
            self_test()
            return 0
        except (AssertionError, OSError, ValueError) as exc:
            print("SELF-TEST FAIL:", exc, file=sys.stderr)
            return 1

    if not args.project_root:
        parser.error("project_root é obrigatório, exceto com --self-test.")
    if not args.output_dir:
        parser.error("--output-dir é obrigatório.")

    raw_root = Path(args.project_root).expanduser()
    if not raw_root.is_absolute():
        parser.error("project_root deve ser um caminho absoluto.")

    try:
        root = raw_root.resolve(strict=True)
        if not root.is_dir():
            parser.error("project_root precisa ser um diretório.")
        output_dir = validate_output_directory(
            root, Path(args.output_dir)
        )
        report = audit_project(root)
        json_path, md_path = write_reports(report, output_dir)
    except (OSError, ValueError) as exc:
        print("ERRO:", exc, file=sys.stderr)
        return 1

    print("Relatórios gerados:")
    print("  JSON:", json_path)
    print("  Markdown:", md_path)
    print(
        "Arquivos: {}; funções: {}; candidatos para revisão: {}".format(
            report["summary"]["source_file_count"],
            report["summary"]["function_count"],
            report["summary"]["candidate_count"],
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())