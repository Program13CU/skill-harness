#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inspecciona y edita proyectos `.aia` de MIT App Inventor / AI2Offline.

Solo biblioteca estándar: funciona en cualquier Windows con Python 3.9+ sin
instalar nada. Es el complemento sin Node del servidor MCP
`appinventor-offline-mcp`; ambos trabajan sobre el mismo formato.

Subcomandos
-----------
  list        Lista los .aia de una carpeta.
  info        Ficha del proyecto: paquete, pantallas, componentes, extensiones.
  screens     Nombres de pantalla.
  screen      Diseño (.scm) y resumen de bloques (.bky) de una pantalla.
  blocks      Volcado del .bky de una pantalla.
  validate    Comprueba la estructura del .aia e informa de problemas.
  extensions  Extensiones importadas (assets/external_comps).
  extract     Descomprime el .aia en una carpeta.
  pack        Vuelve a comprimir una carpeta en .aia.
  set-prop    Cambia claves de project.properties.
  add-comp    Añade un componente al diseño de una pantalla.

Ejemplos
--------
  python aia_tool.py list "C:/Users/yo/AppInventor"
  python aia_tool.py info MiApp.aia
  python aia_tool.py screen MiApp.aia Screen1 --json
  python aia_tool.py validate MiApp.aia
  python aia_tool.py add-comp MiApp.aia Screen1 WebViewer WebViewer1 \\
      --prop HomeUrl=http://localhost/index.html --prop Width=-2 -o MiApp.v2.aia

Los comandos que escriben nunca modifican el .aia de entrada: exigen `-o` y
rechazan que la salida sea el mismo fichero.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

PROJECT_PROPERTIES = "youngandroidproject/project.properties"
SCM_PREFIX = "#|\n$JSON\n"
SCM_SUFFIX = "\n|#"
BKY_NS = "https://developers.google.com/blockly/xml"


# --------------------------------------------------------------------------- #
# Utilidades
# --------------------------------------------------------------------------- #
class AiaError(Exception):
    """Error de formato o de uso con un mensaje pensado para el agente."""


def fail(message: str, hint: str | None = None) -> "None":
    print(f"ERROR: {message}", file=sys.stderr)
    if hint:
        print(f"PISTA: {hint}", file=sys.stderr)
    raise SystemExit(1)


def human_size(num: int) -> str:
    if num < 1024:
        return f"{num} B"
    if num < 1024 * 1024:
        return f"{num / 1024:.1f} KB"
    return f"{num / (1024 * 1024):.2f} MB"


def open_aia(path: str) -> tuple[zipfile.ZipFile, list[str]]:
    if not os.path.isfile(path):
        fail(f"no existe el fichero {path!r}")
    if not zipfile.is_zipfile(path):
        fail(
            f"{path!r} no es un ZIP",
            "un .aia es un ZIP; si viene de una descarga puede estar corrupto o incompleto",
        )
    zf = zipfile.ZipFile(path)
    return zf, [info.filename for info in zf.infolist() if not info.is_dir()]


def read_text(zf: zipfile.ZipFile, name: str, strict: bool = True) -> str:
    """Lee una entrada como texto.

    Algunos `components.json` generados por herramientas de terceros no están en
    UTF-8, así que las lecturas de metadatos de extensiones son tolerantes
    (`strict=False`) y solo las de `.scm`/`.bky` fallan de forma explícita.
    """
    data = zf.read(name)
    if strict:
        try:
            return data.decode("utf-8")
        except UnicodeDecodeError as error:
            raise AiaError(
                f"{name} no está en UTF-8 ({error}); el proyecto puede estar dañado"
            ) from error
    return data.decode("utf-8", errors="replace")


def scm_to_json(source: str) -> dict:
    marker = source.find("$JSON")
    if marker < 0:
        raise AiaError("el .scm no contiene la sección $JSON")
    body_start = source.find("\n", marker)
    if body_start < 0:
        raise AiaError("el .scm termina justo después de $JSON")
    body = source[body_start + 1 :]
    end = body.rfind("|#")
    if end >= 0:
        body = body[:end]
    try:
        return json.loads(body.strip())
    except json.JSONDecodeError as error:
        raise AiaError(f"el JSON del .scm no es válido: {error}") from error


def json_to_scm(data: dict) -> str:
    return SCM_PREFIX + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + SCM_SUFFIX


def parse_properties(source: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in source.splitlines():
        stripped = line.strip()
        if not stripped or stripped[0] in "#!":
            continue
        if "=" not in stripped:
            continue
        key, _, value = stripped.partition("=")
        values[key.strip()] = value.strip()
    return values


def find_screens(entries: list[str]) -> list[dict]:
    screens = []
    for name in entries:
        match = re.match(r"^src/(.+)/([^/]+)\.scm$", name)
        if not match:
            continue
        directory, screen = match.group(1), match.group(2)
        bky = f"src/{directory}/{screen}.bky"
        yail = f"src/{directory}/{screen}.yail"
        screens.append(
            {
                "screen": screen,
                "directory": f"src/{directory}",
                "scm": name,
                "bky": bky if bky in entries else None,
                "yail": yail if yail in entries else None,
            }
        )
    return sorted(screens, key=lambda item: item["screen"])


def walk_components(props: dict) -> list[dict]:
    out: list[dict] = []
    root_name = str(props.get("$Name", "Screen1"))

    def visit(node: dict, path: list[str]) -> None:
        children = node.get("$Components")
        if not isinstance(children, list):
            return
        for child in children:
            if not isinstance(child, dict):
                continue
            name = str(child.get("$Name", ""))
            child_path = path + [name]
            out.append(
                {
                    "name": name,
                    "type": str(child.get("$Type", "")),
                    "version": child.get("$Version"),
                    "parent": path[-1] if path else root_name,
                    "path": child_path,
                    "children": len(child.get("$Components") or []),
                }
            )
            visit(child, child_path)

    visit(props, [])
    return out


def find_component_node(props: dict, name: str) -> dict | None:
    wanted = name.lower()

    def visit(node: dict) -> dict | None:
        for child in node.get("$Components") or []:
            if not isinstance(child, dict):
                continue
            if str(child.get("$Name", "")).lower() == wanted:
                return child
            found = visit(child)
            if found is not None:
                return found
        return None

    return visit(props)


def summarize_blocks(xml_text: str) -> dict:
    types: dict[str, int] = {}
    events: list[dict] = []
    variables: set[str] = set()
    total = 0
    top_level = 0
    depth = 0
    for match in re.finditer(r"<block\b([^>]*?)(/?)>|</block>", xml_text):
        token = match.group(0)
        if token.startswith("</"):
            depth = max(0, depth - 1)
            continue
        if depth == 0:
            top_level += 1
        total += 1
        type_match = re.search(r'\btype="([^"]+)"', match.group(1) or "")
        block_type = type_match.group(1) if type_match else "unknown"
        types[block_type] = types.get(block_type, 0) + 1
        if match.group(2) != "/":
            depth += 1

    for match in re.finditer(r"<mutation\b([^>]*)>", xml_text):
        attrs = match.group(1)
        event = re.search(r'\bevent_name="([^"]*)"', attrs)
        if not event:
            continue
        component = re.search(r'\bcomponent_type="([^"]*)"', attrs)
        instance = re.search(r'\binstance_name="([^"]*)"', attrs)
        events.append(
            {
                "component": component.group(1) if component else "unknown",
                "event": event.group(1),
                "instance": instance.group(1) if instance else None,
            }
        )

    for match in re.finditer(
        r'<block\b[^>]*\btype="global_declaration".*?<field\b[^>]*\bname="NAME"[^>]*>([^<]*)</field>',
        xml_text,
        re.S,
    ):
        name = match.group(1).strip()
        if name:
            variables.add(name)

    return {
        "total": total,
        "topLevel": top_level,
        "byType": sorted(types.items(), key=lambda item: (-item[1], item[0])),
        "events": events,
        "globalVariables": sorted(variables),
    }


def validate(zf: zipfile.ZipFile, entries: list[str]) -> list[dict]:
    issues: list[dict] = []

    def add(severity: str, code: str, message: str, hint: str | None = None) -> None:
        item = {"severity": severity, "code": code, "message": message}
        if hint:
            item["hint"] = hint
        issues.append(item)

    if PROJECT_PROPERTIES not in entries:
        add("error", "MISSING_PROJECT_PROPERTIES", f"falta {PROJECT_PROPERTIES}")
    else:
        props = parse_properties(read_text(zf, PROJECT_PROPERTIES))
        for key in ("main", "name", "source", "assets", "build", "versioncode", "versionname"):
            if key not in props:
                add("error" if key in ("main", "name") else "warning", "PROPERTIES_MISSING_KEY", f'project.properties no define "{key}"')
        main = props.get("main")
        if main and not main.endswith(".Screen1"):
            add("warning", "MAIN_NOT_SCREEN1", f'"main" no apunta a Screen1: {main}')

    screens = find_screens(entries)
    if not screens:
        add("error", "NO_SCREENS", "no hay ninguna pantalla (.scm) bajo src/")
    if not any(item["screen"].lower() == "screen1" for item in screens):
        add("warning", "NO_SCREEN1", "no existe una pantalla llamada Screen1")

    for screen in screens:
        try:
            data = scm_to_json(read_text(zf, screen["scm"]))
        except AiaError as error:
            add("error", "SCM_INVALID", f'{screen["scm"]}: {error}')
            continue
        props = data.get("Properties")
        if not isinstance(props, dict):
            add("error", "SCM_NO_PROPERTIES", f'{screen["scm"]}: falta "Properties"')
            continue
        if "YaVersion" not in data:
            add("warning", "SCM_NO_YAVERSION", f'{screen["scm"]}: falta YaVersion')
        seen: set[str] = set()
        for component in walk_components(props):
            key = component["name"].lower()
            if not component["name"]:
                add("error", "COMPONENT_NO_NAME", f'{screen["scm"]}: hay un componente sin $Name')
            elif key in seen:
                add("error", "COMPONENT_DUPLICATE_NAME", f'{screen["scm"]}: nombre repetido "{component["name"]}"')
            else:
                seen.add(key)
            if not component["type"]:
                add("error", "COMPONENT_NO_TYPE", f'{screen["scm"]}: "{component["name"]}" sin $Type')
            if component["version"] is None:
                add("warning", "COMPONENT_NO_VERSION", f'{screen["scm"]}: "{component["name"]}" sin $Version')

        if screen["bky"]:
            try:
                ET.fromstring(read_text(zf, screen["bky"]))
            except ET.ParseError as error:
                add("error", "BKY_INVALID_XML", f'{screen["bky"]}: XML no válido ({error})')
        else:
            add("info", "BKY_ABSENT", f'la pantalla {screen["screen"]} no tiene .bky')
        if not screen["yail"]:
            add(
                "info",
                "YAIL_ABSENT",
                f'la pantalla {screen["screen"]} no incluye .yail',
                "es lo normal: el .yail se genera al compilar a partir del .bky",
            )
    return issues


def write_zip(source_path: str, target_path: str, replacements: dict[str, bytes]) -> int:
    if os.path.abspath(source_path) == os.path.abspath(target_path):
        fail(
            "la salida no puede ser el mismo fichero que la entrada",
            "usa otro nombre, p. ej. -o MiApp.v2.aia",
        )
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(source_path) as src:
            src.extractall(tmp)
        for name, data in replacements.items():
            full = os.path.join(tmp, name)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "wb") as handle:
                handle.write(data)
        with zipfile.ZipFile(target_path, "w", zipfile.ZIP_DEFLATED) as dst:
            for root, _dirs, files in os.walk(tmp):
                for name in sorted(files):
                    full = os.path.join(root, name)
                    rel = os.path.relpath(full, tmp).replace(os.sep, "/")
                    dst.write(full, rel)
    return os.path.getsize(target_path)


# --------------------------------------------------------------------------- #
# Subcomandos
# --------------------------------------------------------------------------- #
def cmd_list(args: argparse.Namespace) -> None:
    base = os.path.abspath(args.directory)
    if not os.path.isdir(base):
        fail(f"no es una carpeta: {base}")
    found = []
    for root, dirs, files in os.walk(base):
        depth = os.path.relpath(root, base).count(os.sep)
        if not args.recursive and depth > 0:
            dirs[:] = []
            continue
        for name in files:
            if name.lower().endswith(".aia"):
                full = os.path.join(root, name)
                found.append((full, os.path.getsize(full), datetime.fromtimestamp(os.path.getmtime(full))))
    if not found:
        print(f"No hay ningún .aia en {base}")
        return
    found.sort(key=lambda item: item[2], reverse=True)
    print(f"{len(found)} proyecto(s) en {base}\n")
    for full, size, mtime in found:
        print(f"  {os.path.relpath(full, base):<48} {human_size(size):>10}   {mtime:%Y-%m-%d %H:%M}")


def cmd_info(args: argparse.Namespace) -> None:
    zf, entries = open_aia(args.aia)
    props = parse_properties(read_text(zf, PROJECT_PROPERTIES)) if PROJECT_PROPERTIES in entries else {}
    screens = find_screens(entries)
    extensions = sorted({name.split("/")[2] for name in entries if name.startswith("assets/external_comps/") and len(name.split("/")) > 2})
    assets = [name for name in entries if name.startswith("assets/") and not name.startswith("assets/external_comps/")]

    total_components = 0
    per_screen = []
    for screen in screens:
        try:
            props_scm = scm_to_json(read_text(zf, screen["scm"])).get("Properties", {})
            components = walk_components(props_scm)
            total_components += len(components)
            block_count = len(summarize_blocks(read_text(zf, screen["bky"]))["byType"]) if screen["bky"] else 0
            per_screen.append((screen["screen"], len(components), screen["bky"] is not None, block_count))
        except AiaError:
            per_screen.append((screen["screen"], -1, screen["bky"] is not None, 0))

    if args.json:
        print(
            json.dumps(
                {
                    "file": os.path.abspath(args.aia),
                    "name": props.get("name"),
                    "main": props.get("main"),
                    "pkgName": props.get("pkgName"),
                    "versionName": props.get("versionname"),
                    "versionCode": props.get("versioncode"),
                    "screens": [item[0] for item in per_screen],
                    "components": total_components,
                    "extensions": extensions,
                    "assets": len(assets),
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return

    print(f"# {props.get('name', os.path.basename(args.aia))}\n")
    print(f"  Fichero         : {os.path.abspath(args.aia)}")
    print(f"  main            : {props.get('main', '(no definido)')}")
    print(f"  pkgName         : {props.get('pkgName', '(no definido)')}")
    print(f"  aname           : {props.get('aname', '(no definido)')}")
    print(f"  Versión         : {props.get('versionname', '?')} (code {props.get('versioncode', '?')})")
    print(f"  Tema            : {props.get('theme', '?')}")
    print(f"  sizing          : {props.get('sizing', '?')}")
    print(f"  editManifest    : {props.get('editManifest', '?')}")
    print(f"  trecho en claro : {props.get('cleartextTrafficPermitted', '?')}")
    print(f"\n  Pantallas       : {len(screens)}  · componentes: {total_components}  · extensiones: {len(extensions)}  · recursos: {len(assets)}")
    for screen, components, has_bky, blocks in per_screen:
        mark = f"{components} componentes" if components >= 0 else "ilegible"
        print(f"    - {screen:<20} {mark:<16} .bky: {'sí' if has_bky else 'no':<3}  tipos de bloque: {blocks}")
    if extensions:
        print("\n  Extensiones:")
        for extension in extensions:
            print(f"    - {extension}")


def cmd_screens(args: argparse.Namespace) -> None:
    zf, entries = open_aia(args.aia)
    for screen in find_screens(entries):
        print(f"{screen['screen']}\t{screen['scm']}")
    screens = find_screens(entries)
    if not screens:
        print("(sin pantallas)")


def _load_screen(zf: zipfile.ZipFile, entries: list[str], name: str) -> dict:
    screens = find_screens(entries)
    for screen in screens:
        if screen["screen"].lower() == name.lower():
            return screen
    for screen in screens:
        if screen["screen"].lower() == "screen1":
            print(f"AVISO: no existe la pantalla {name!r}; se usa Screen1", file=sys.stderr)
            return screen
    fail(f"la pantalla {name!r} no existe", f"pantallas: {', '.join(item['screen'] for item in screens) or '(ninguna)'}")
    raise AssertionError("inalcanzable")


def cmd_screen(args: argparse.Namespace) -> None:
    zf, entries = open_aia(args.aia)
    screen = _load_screen(zf, entries, args.screen)
    data = scm_to_json(read_text(zf, screen["scm"]))
    props = data.get("Properties", {})
    components = walk_components(props)
    blocks = summarize_blocks(read_text(zf, screen["bky"])) if screen["bky"] else None

    if args.json:
        print(json.dumps({"scm": data, "blocks": blocks}, indent=2, ensure_ascii=False))
        return

    print(f"# Pantalla {screen['screen']}\n")
    print("Propiedades de la pantalla:")
    for key, value in props.items():
        if key == "$Components":
            continue
        print(f"  {key} = {value}")
    print(f"\nComponentes ({len(components)}):")
    for component in components:
        print(f"  {component['name']:<24} {component['type']:<26} v{component['version']}  padre={component['parent']}")
        extras = {
            key: value
            for key, value in (find_component_node(props, component["name"]) or {}).items()
            if not key.startswith("$") and key != "Uuid"
        }
        if extras:
            print(f"      {', '.join(f'{k}={v}' for k, v in extras.items())}")
    if blocks:
        print(f"\nBloques ({blocks['total']}, {blocks['topLevel']} de nivel superior):")
        for component in blocks["events"]:
            print(f"  evento: {component['component']}.{component['event']}")
        if blocks["globalVariables"]:
            print(f"  variables globales: {', '.join(blocks['globalVariables'])}")
        for block_type, count in blocks["byType"][:15]:
            print(f"  {block_type}: {count}")
    else:
        print("\nSin fichero .bky (no hay bloques).")


def cmd_blocks(args: argparse.Namespace) -> None:
    zf, entries = open_aia(args.aia)
    screen = _load_screen(zf, entries, args.screen)
    if not screen["bky"]:
        print("(la pantalla no tiene .bky)")
        return
    print(read_text(zf, screen["bky"]))


def cmd_validate(args: argparse.Namespace) -> None:
    zf, entries = open_aia(args.aia)
    issues = validate(zf, entries)
    errors = [item for item in issues if item["severity"] == "error"]
    warnings = [item for item in issues if item["severity"] == "warning"]
    infos = [item for item in issues if item["severity"] == "info"]

    if args.json:
        print(json.dumps({"issues": issues, "errors": len(errors), "warnings": len(warnings)}, indent=2, ensure_ascii=False))
    else:
        if errors:
            print(f"INVÁLIDO — {len(errors)} error(es), {len(warnings)} aviso(s)")
        else:
            print(f"VÁLIDO — {len(warnings)} aviso(s)")
        for severity, group in (("ERROR", errors), ("AVISO", warnings), ("INFO", infos)):
            if not group:
                continue
            print(f"\n{severity}:")
            for item in group:
                print(f"  [{item['code']}] {item['message']}")
                if item.get("hint"):
                    print(f"      -> {item['hint']}")
    raise SystemExit(0 if not errors else 1)


def cmd_extensions(args: argparse.Namespace) -> None:
    zf, entries = open_aia(args.aia)
    by_id: dict[str, list[str]] = {}
    for name in entries:
        match = re.match(r"^assets/external_comps/([^/]+)/(.+)$", name)
        if match:
            by_id.setdefault(match.group(1), []).append(match.group(2))
    if not by_id:
        print("El proyecto no tiene extensiones importadas.")
        return
    for extension_id in sorted(by_id):
        print(f"\n{extension_id}")
        meta_name = f"assets/external_comps/{extension_id}/components.json"
        if meta_name in entries:
            try:
                meta = json.loads(read_text(zf, meta_name, strict=False))
            except (json.JSONDecodeError, AiaError):
                meta = []
            for item in meta if isinstance(meta, list) else [meta]:
                if not isinstance(item, dict):
                    continue
                print(
                    f"  tipo={item.get('type')}  version={item.get('version')}  "
                    f"noVisible={item.get('nonVisible')}  "
                    f"metodos={len(item.get('methods') or [])}  eventos={len(item.get('events') or [])}  "
                    f"propiedades={len(item.get('properties') or [])}"
                )
                if item.get("helpString") and args.verbose:
                    print(f"    {item['helpString']}")
        else:
            print("  (sin components.json)")


def cmd_extract(args: argparse.Namespace) -> None:
    zf, entries = open_aia(args.aia)
    os.makedirs(args.output, exist_ok=True)
    zf.extractall(args.output)
    print(f"Extraídas {len(entries)} entradas en {os.path.abspath(args.output)}")


def cmd_pack(args: argparse.Namespace) -> None:
    source = os.path.abspath(args.directory)
    if not os.path.isdir(source):
        fail(f"no es una carpeta: {source}")
    if not os.path.isfile(os.path.join(source, PROJECT_PROPERTIES)):
        fail(f"falta {PROJECT_PROPERTIES} en {source}", "no parece la raíz de un proyecto de App Inventor")
    target = os.path.abspath(args.output)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _dirs, files in os.walk(source):
            for name in sorted(files):
                full = os.path.join(root, name)
                rel = os.path.relpath(full, source).replace(os.sep, "/")
                zf.write(full, rel)
    print(f"Creado {target} ({human_size(os.path.getsize(target))})")


def cmd_set_prop(args: argparse.Namespace) -> None:
    if not args.output:
        fail("falta -o/--output", "los comandos que escriben exigen una ruta de salida distinta del original")
    zf, entries = open_aia(args.aia)
    if PROJECT_PROPERTIES not in entries:
        fail(f"el .aia no contiene {PROJECT_PROPERTIES}")
    original = read_text(zf, PROJECT_PROPERTIES)
    lines = original.splitlines()
    current = parse_properties(original)
    changed = []
    for assignment in args.assignment:
        if "=" not in assignment:
            fail(f'asignación no válida: {assignment!r}', "usa CLAVE=VALOR, p. ej. versionname=2.0")
        key, _, value = assignment.partition("=")
        key = key.strip()
        if not re.match(r"^[A-Za-z][A-Za-z0-9._-]*$", key):
            fail(f"clave no válida: {key!r}")
        before = current.get(key)
        changed.append((key, before, value.strip()))
        replaced = False
        for index, line in enumerate(lines):
            stripped = line.strip()
            if stripped and not stripped.startswith("#") and "=" in stripped and stripped.split("=", 1)[0].strip() == key:
                lines[index] = f"{key}={value.strip()}"
                replaced = True
                break
        if not replaced:
            lines.append(f"{key}={value.strip()}")
    payload = ("\n".join(lines).rstrip("\n") + "\n").encode("utf-8")
    size = write_zip(args.aia, args.output, {PROJECT_PROPERTIES: payload})
    print(f"Escrito {args.output} ({human_size(size)})")
    for key, before, after in changed:
        print(f"  {key}: {before if before is not None else '(nuevo)'} -> {after}")


def cmd_add_comp(args: argparse.Namespace) -> None:
    if not args.output:
        fail("falta -o/--output", "los comandos que escriben exigen una ruta de salida distinta del original")
    if not re.match(r"^[A-Za-z][A-Za-z0-9_]{0,62}$", args.name):
        fail(f"nombre de componente no válido: {args.name!r}", "debe empezar por letra y usar solo letras, dígitos o _")

    zf, entries = open_aia(args.aia)
    screen = _load_screen(zf, entries, args.screen)
    data = scm_to_json(read_text(zf, screen["scm"]))
    props = data.get("Properties", {})
    existing = walk_components(props)
    if any(component["name"].lower() == args.name.lower() for component in existing):
        fail(f'ya existe un componente "{args.name}"', f'en uso: {", ".join(item["name"] for item in existing)}')

    node: dict = {"$Name": args.name, "$Type": args.type, "$Version": str(args.version)}
    for pair in args.prop or []:
        if "=" not in pair:
            fail(f"propiedad no válida: {pair!r}", "usa Clave=Valor")
        key, _, value = pair.partition("=")
        if key.strip().startswith("$"):
            fail(f"propiedad reservada: {key!r}")
        lowered = value.strip().lower()
        node[key.strip()] = "True" if lowered == "true" else ("False" if lowered == "false" else value.strip())
    node["Uuid"] = str(int.from_bytes(os.urandom(4), "big", signed=True))

    if args.parent:
        container = find_component_node(props, args.parent)
        if container is None:
            fail(f'no existe el contenedor "{args.parent}"', f'componentes: {", ".join(item["name"] for item in existing)}')
    else:
        container = props
    children = container.setdefault("$Components", [])
    if not isinstance(children, list):
        fail(f'el contenedor "{args.parent}" tiene $Components inválido')
    children.append(node)

    size = write_zip(args.aia, args.output, {screen["scm"]: json_to_scm(data).encode("utf-8")})
    print(f"Añadido {args.name} ({args.type}) a {screen['screen']} · escrito {args.output} ({human_size(size)})")
    print(f"  total en la pantalla: {len(existing) + 1} componentes")


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aia_tool.py",
        description="Inspecciona y edita proyectos .aia de MIT App Inventor / AI2Offline sin dependencias externas.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("list", help="lista los .aia de una carpeta")
    p.add_argument("directory")
    p.add_argument("-r", "--recursive", action="store_true")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("info", help="ficha del proyecto")
    p.add_argument("aia")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_info)

    p = sub.add_parser("screens", help="nombres de pantalla")
    p.add_argument("aia")
    p.set_defaults(func=cmd_screens)

    p = sub.add_parser("screen", help="diseño y bloques de una pantalla")
    p.add_argument("aia")
    p.add_argument("screen", nargs="?", default="Screen1")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_screen)

    p = sub.add_parser("blocks", help="volcado del .bky")
    p.add_argument("aia")
    p.add_argument("screen", nargs="?", default="Screen1")
    p.set_defaults(func=cmd_blocks)

    p = sub.add_parser("validate", help="valida la estructura del .aia")
    p.add_argument("aia")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("extensions", help="extensiones importadas")
    p.add_argument("aia")
    p.add_argument("-v", "--verbose", action="store_true")
    p.set_defaults(func=cmd_extensions)

    p = sub.add_parser("extract", help="descomprime el .aia")
    p.add_argument("aia")
    p.add_argument("output")
    p.set_defaults(func=cmd_extract)

    p = sub.add_parser("pack", help="comprime una carpeta en .aia")
    p.add_argument("directory")
    p.add_argument("-o", "--output", required=True)
    p.set_defaults(func=cmd_pack)

    p = sub.add_parser("set-prop", help="cambia claves de project.properties")
    p.add_argument("aia")
    p.add_argument("assignment", nargs="+", metavar="CLAVE=VALOR")
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_set_prop)

    p = sub.add_parser("add-comp", help="añade un componente a una pantalla")
    p.add_argument("aia")
    p.add_argument("screen")
    p.add_argument("type", help="tipo de componente, p. ej. Button o WebViewer")
    p.add_argument("name", help="nombre único del componente")
    p.add_argument("--parent", help="nombre del contenedor padre (por defecto, la pantalla)")
    p.add_argument("--prop", action="append", metavar="CLAVE=VALOR")
    p.add_argument("--version", type=int, default=1)
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_add_comp)

    return parser


def main(argv: list[str] | None = None) -> int:
    # Salida en UTF-8 para que los acentos se lean bien cuando la salida va por
    # una tubería (agentes, CI) y no por una consola interactiva.
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass

    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        args.func(args)
    except AiaError as error:
        fail(str(error))
    except SystemExit:
        raise
    except OSError as error:
        fail(f"error de sistema de ficheros: {error}")
    return 0


if __name__ == "__main__":
    sys.exit(main())