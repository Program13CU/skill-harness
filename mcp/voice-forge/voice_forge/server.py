#!/usr/bin/env python3
"""voice-forge MCP: servidor MCP por stdio (JSON-RPC 2.0, un mensaje por línea).

Implementado con la biblioteca estándar a propósito: así el servidor arranca
siempre —incluso sin torch, sin ffmpeg y sin claves— y solo carga lo que cada
motor necesita en el momento de usarlo. Un servidor MCP que no arranca porque
falta una dependencia pesada es peor que uno que arranca y explica qué falta.

Herramientas: voice_engines, voice_list, voice_clone, voice_speak, voice_story,
voice_preview, voice_delete, voice_setup.
"""
from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from voice_forge import __version__, audio, config, profiles  # noqa: E402
from voice_forge import engines as reg  # noqa: E402

PROTOCOLO = "2024-11-05"
NOMBRE = "voice-forge"


def log(*a) -> None:
    print("[voice-forge]", *a, file=sys.stderr, flush=True)


# ── resolución de perfiles y motores ────────────────────────────────────────

def _perfil(identificador: str | None) -> dict | None:
    if not identificador:
        return None
    datos = profiles.cargar(identificador)
    if datos:
        return datos
    for p in profiles.listar():
        if (p.get("nombre") or "").lower() == identificador.lower():
            return p
    raise ValueError(f"No existe el perfil de voz {identificador!r}. Mira voice_list.")


def _motor(engine: str | None, *, clonar: bool = False, perfil: dict | None = None,
           preferencia: list[str] | None = None):
    if engine and engine != "auto":
        motor = reg.obtener(engine)
        ok, detalle = motor.disponible()
        if not ok:
            raise RuntimeError(f"El motor {engine} no está listo: {detalle}")
        return motor
    if perfil and perfil.get("motor"):
        try:
            motor = reg.obtener(perfil["motor"])
            if motor.disponible()[0]:
                return motor
        except ValueError:
            pass
    return reg.auto(clonar=clonar or bool(perfil), preferencia=preferencia)


def _salida(ruta: str | None, nombre: str, formato: str) -> Path:
    if ruta:
        destino = Path(ruta).expanduser()
        if destino.is_dir():
            destino = destino / f"{nombre}.{formato}"
    else:
        destino = config.out_dir() / f"{nombre}.{formato}"
    destino.parent.mkdir(parents=True, exist_ok=True)
    return destino


def _resumen_audio(ruta: Path, extra: dict | None = None) -> dict:
    datos = {
        "archivo": str(ruta),
        "segundos": round(audio.duracion(ruta), 2),
        "kb": round(ruta.stat().st_size / 1024, 1),
    }
    if extra:
        datos.update(extra)
    return datos


# ── herramientas ────────────────────────────────────────────────────────────

def t_voice_engines(_: dict) -> dict:
    """Estado de todos los motores, con recomendación para este equipo."""
    estados = reg.estado()
    listos_narrar = [e["id"] for e in estados if e["disponible"] and not e["clona"]]
    listos_clonar = [e["id"] for e in estados if e["disponible"] and e["clona"]]
    recomendacion = {
        "narrar": listos_narrar[0] if listos_narrar else None,
        "clonar": listos_clonar[0] if listos_clonar else None,
    }
    siguiente = None
    if not listos_clonar:
        siguiente = ("Para clonar tu voz en local: python -m pip install torch "
                     "--index-url https://download.pytorch.org/whl/cpu  &&  python -m pip install coqui-tts "
                     "(~2,5 GB). Alternativa sin instalar nada: ELEVENLABS_API_KEY + elevenlabs.")
    return {
        "version": __version__,
        "entorno": config.info(),
        "audio": audio.diagnostico(),
        "motores": estados,
        "listos_para_narrar": listos_narrar,
        "listos_para_clonar": listos_clonar,
        "recomendado": recomendacion,
        "via_ligera": {
            "recomendado": "edge",
            "peso": "~3 MB (paquete edge-tts), sin clave y sin cuenta",
            "alternativa_sin_conexion": "piper (64 MB por voz)",
            "respaldo": "sapi (0 MB, voz plana)",
            "clonar_es_opcional": True,
            "nota": ("Si no necesitas que suene a ti, no instales nada pesado: edge narra "
                     "con voces neuronales en español y va más rápido que el tiempo real."),
        },
        "siguiente_paso": siguiente,
    }


def t_voice_list(args: dict) -> dict:
    """Perfiles de voz guardados y voces integradas del motor."""
    salida: dict = {"perfiles": profiles.listar()}
    engine = args.get("motor")
    if engine and engine != "auto":
        try:
            motor = reg.obtener(engine)
            salida["voces_integradas"] = motor.voces()[:400]
            salida["motor"] = motor.id
        except ValueError as exc:
            salida["error"] = str(exc)
    else:
        salida["voces_integradas_por_motor"] = {
            e["id"]: (reg.obtener(e["id"]).voces()[:200] if e["disponible"] else [])
            for e in reg.estado()
        }
    return salida


def t_voice_clone(args: dict) -> dict:
    """Crea un perfil de voz clonada a partir de muestras reales."""
    nombre = (args.get("nombre") or "").strip()
    muestras = args.get("muestras") or []
    if not nombre:
        raise ValueError("Falta `nombre`: con ese nombre reconocerás el perfil después.")
    if isinstance(muestras, str):
        muestras = [muestras]
    if not muestras:
        raise ValueError(
            "Falta `muestras`: rutas a uno o varios audios con tu voz (6-30 s en total, "
            "limpios, sin música ni ruido)."
        )
    motor_id = args.get("motor") or "auto"
    clonadores = [e["id"] for e in reg.estado() if e["disponible"] and e["clona"]]
    if motor_id == "auto":
        if not clonadores:
            raise RuntimeError(
                "Ningún motor de clonación está listo. Instala el local con "
                "voice_setup(motor='xtts', instalar=true) — requiere ~2,5 GB — o define "
                "ELEVENLABS_API_KEY para clonar en la nube."
            )
        motor_id = clonadores[0]
    motor = reg.obtener(motor_id)
    if not motor.clona:
        raise ValueError(f"El motor {motor_id} no clona la voz. Usa xtts o elevenlabs.")
    ok, detalle = motor.disponible()
    if not ok:
        raise RuntimeError(f"El motor {motor_id} no está listo: {detalle}")

    resultado = motor.clonar(
        nombre, [str(Path(m).expanduser()) for m in muestras],
        idioma=args.get("idioma", "es"),
        descripcion=args.get("descripcion", ""),
        limpiar_ruido=bool(args.get("limpiar_ruido", True)),
    )
    perfil = resultado.get("perfil") if isinstance(resultado, dict) and "perfil" in resultado else resultado
    return {
        "perfil": perfil,
        "motor": motor.id,
        "extra": {k: v for k, v in (resultado or {}).items() if k != "perfil"} if isinstance(resultado, dict) else {},
        "siguiente": f"voice_speak(texto='...', perfil='{perfil.get('id')}') o voice_story(...)",
    }


def t_voice_speak(args: dict) -> dict:
    """Sintetiza un texto con un perfil clonado o una voz integrada."""
    texto = (args.get("texto") or "").strip()
    if not texto:
        raise ValueError("Falta `texto`.")
    perfil = _perfil(args.get("perfil"))
    motor = _motor(args.get("motor"), perfil=perfil)
    formato = (args.get("formato") or "wav").lower()
    destino = _salida(args.get("salida"), args.get("nombre") or f"voz_{motor.id}", formato)
    info = motor.sintetizar(
        texto, destino, voz=args.get("voz"), perfil=perfil,
        velocidad=float(args.get("velocidad", 1.0)), idioma=args.get("idioma", "es"),
        opciones=args.get("opciones") or {},
    )
    ruta = Path(info["ruta"])
    lufs = args.get("normalizar_lufs")
    if lufs is not None and audio.ffmpeg():
        normalizado = audio.normalizar(ruta, ruta.with_name(ruta.stem + ".norm.wav"), float(lufs))
        if normalizado != ruta:
            normalizado.replace(ruta)
    return _resumen_audio(ruta, {
        "motor": info.get("motor"), "voz": info.get("voz"),
        "perfil": (perfil or {}).get("id"), "texto_caracteres": len(texto),
    })


def t_voice_preview(args: dict) -> dict:
    """Muestra corta para juzgar la naturalidad antes de producir todo."""
    perfil = _perfil(args.get("perfil"))
    texto = args.get("texto") or (
        "Esta es una prueba de voz. Si suena natural aquí, sonará natural en tu historia."
    )
    motor = _motor(args.get("motor"), perfil=perfil)
    destino = _salida(args.get("salida"), "muestra", "wav")
    info = motor.sintetizar(
        texto, destino, voz=args.get("voz"), perfil=perfil,
        velocidad=float(args.get("velocidad", 1.0)), idioma=args.get("idioma", "es"),
        opciones=args.get("opciones") or {},
    )
    return _resumen_audio(Path(info["ruta"]), {
        "motor": info.get("motor"), "voz": info.get("voz"),
        "perfil": (perfil or {}).get("id"), "texto": texto,
    })


def t_voice_delete(args: dict) -> dict:
    """Borra un perfil de voz (no toca el audio ya generado)."""
    perfil_id = args.get("perfil")
    if not perfil_id:
        raise ValueError("Falta `perfil`.")
    return {"borrado": profiles.borrar(perfil_id), "perfil": perfil_id}


def t_voice_setup(args: dict) -> dict:
    """Verifica un motor y, si se pide, instala sus dependencias."""
    import subprocess

    motor_id = args.get("motor") or "xtts"
    motor = reg.obtener(motor_id)
    ok, detalle = motor.disponible()
    salida: dict = {"motor": motor_id, "disponible": ok, "detalle": detalle}
    if hasattr(motor, "instalar"):
        salida["instalacion"] = motor.instalar()  # type: ignore[attr-defined]
    if args.get("instalar"):
        pasos = (salida.get("instalacion") or {}).get("pasos", [])
        resultados = []
        for paso in pasos:
            if not paso.lower().startswith("python -m pip"):
                resultados.append({"paso": paso, "estado": "manual"})
                continue
            orden = paso.split()
            proc = subprocess.run(orden, capture_output=True, timeout=3600)
            resultados.append({
                "paso": paso,
                "codigo": proc.returncode,
                "salida": (proc.stderr or proc.stdout or b"").decode("utf-8", "replace")[-500:],
            })
        salida["resultados"] = resultados
        ok2, detalle2 = motor.disponible()
        salida["disponible"] = ok2
        salida["detalle"] = detalle2
    return salida


# ── guion completo (cómic, webtoon, relato) ─────────────────────────────────

def _envolver(texto: str, maximo: int = 42) -> list[str]:
    """Parte el texto en líneas de como mucho `maximo` caracteres, por palabras."""
    lineas: list[str] = []
    actual = ""
    for palabra in texto.split():
        if not actual:
            actual = palabra
        elif len(actual) + 1 + len(palabra) <= maximo:
            actual += " " + palabra
        else:
            lineas.append(actual)
            actual = palabra
    if actual:
        lineas.append(actual)
    return lineas


def _pantallas_de(texto: str, maximo: int = 42, por_pantalla: int = 2) -> list[str]:
    """Reparte un texto en pantallas equilibradas de como mucho 2 líneas de 42.

    No se parte por líneas y se agrupan de dos en dos: eso deja huérfana la última
    palabra («viaje.» sola en pantalla). Se reparte el texto en tantos trozos
    equilibrados como hagan falta y cada trozo se envuelve en sus líneas.
    """
    tope = maximo * por_pantalla
    if len(texto) <= tope:
        return ["\n".join(_envolver(texto, maximo))]
    cuantas = -(-len(texto) // tope)          # techo sin importar math
    objetivo = len(texto) / cuantas
    trozos: list[str] = []
    actual = ""
    for palabra in texto.split():
        if actual and len(actual) + 1 + len(palabra) > objetivo and len(trozos) < cuantas - 1:
            trozos.append(actual)
            actual = palabra
        else:
            actual = f"{actual} {palabra}".strip()
    if actual:
        trozos.append(actual)
    return ["\n".join(_envolver(t, maximo)) for t in trozos]


def _repartir(duracion: float, pesos: list[int], minimo: float = 0.8) -> list[float]:
    """Reparte una duración entre varias pantallas respetando el mínimo legible.

    El reparto es proporcional al texto, pero si una pantalla se queda por debajo
    del mínimo se sube y se le quita el tiempo a las que tienen margen. Reescalar
    al final (que es lo fácil) volvería a bajar del mínimo, que es justo el error
    que hace que un subtítulo parpadee sin poder leerse.
    """
    n = len(pesos)
    if n == 1:
        return [duracion]
    if duracion < minimo * n:          # no cabe el mínimo: a partes iguales
        return [duracion / n] * n
    total = sum(pesos) or n
    tramos = [duracion * p / total for p in pesos]
    for _ in range(20):
        cortos = [i for i, t in enumerate(tramos) if t < minimo - 1e-9]
        if not cortos:
            break
        falta = sum(minimo - tramos[i] for i in cortos)
        for i in cortos:
            tramos[i] = minimo
        holgados = [i for i in range(n) if tramos[i] > minimo + 1e-9]
        margen = sum(tramos[i] - minimo for i in holgados)
        if margen <= 1e-9:
            break
        for i in holgados:
            tramos[i] -= falta * (tramos[i] - minimo) / margen
    return tramos


def _srt(bloques: list[dict], destino: Path, maximo: int = 42, por_pantalla: int = 2) -> Path:
    """Escribe los subtítulos del mismo texto y los mismos tiempos que la voz.

    Un bloque con más texto del que cabe en dos líneas de 42 caracteres se parte
    en varias pantallas consecutivas, repartiendo su duración: así ningún
    subtítulo incumple el límite ni desaparece antes de poder leerse.
    """
    def marcas(seg: float) -> str:
        h, resto = divmod(seg, 3600)
        m, s = divmod(resto, 60)
        return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")

    pantallas: list[tuple[float, float, str]] = []
    reloj = 0.0
    for b in bloques:
        texto = (b.get("texto") or "").strip()
        dur = float(b.get("duracion") or 0)
        if texto and dur > 0:
            pantallas_texto = _pantallas_de(texto, maximo, por_pantalla)
            tramos = _repartir(dur, [len(p) for p in pantallas_texto])
            inicio = reloj
            for pantalla, tramo in zip(pantallas_texto, tramos):
                pantallas.append((inicio, inicio + tramo, pantalla))
                inicio += tramo
        reloj += dur

    partes = [f"{i}\n{marcas(a)} --> {marcas(b)}\n{t}\n" for i, (a, b, t) in enumerate(pantallas, start=1)]
    destino.write_text("\n".join(partes), encoding="utf-8")
    return destino


def t_voice_story(args: dict) -> dict:
    """Genera la voz de un guion por viñetas, con varios personajes si hace falta.

    Salida compatible con el resto del flujo de cómic/webtoon:
      e001.wav... narracion.wav, lista.txt, narracion_con_duraciones.json, narracion.srt
    """
    guion = args.get("guion") or args.get("narracion") or []
    if isinstance(guion, str):
        ruta = Path(guion).expanduser()
        if not ruta.exists():
            raise ValueError(f"No existe el guion: {ruta}")
        guion = json.loads(ruta.read_text(encoding="utf-8-sig"))
    if not guion:
        raise ValueError("Falta `guion`: lista de viñetas [{panel, texto, hablante, pausa}].")

    carpeta = Path(args.get("out") or config.out_dir() / "historia").expanduser()
    carpeta.mkdir(parents=True, exist_ok=True)
    formato = (args.get("formato") or "wav").lower()
    velocidad = float(args.get("velocidad", 1.0))
    idioma = args.get("idioma", "es")
    pausa_defecto = float(args.get("pausa", 0.35))
    silencio_inicial = float(args.get("silencio_inicial", 0.5))
    silencio_final = float(args.get("silencio_final", 1.5))
    mapa = {k: _perfil(v) for k, v in (args.get("perfiles") or {}).items()}
    motor_fijo = args.get("motor") or "auto"
    avisos: list[str] = []
    bloques: list[dict] = []

    if silencio_inicial > 0:
        audio.silencio(silencio_inicial, carpeta / "e000_intro.wav")
        bloques.append({"panel": "_intro", "texto": "", "duracion": round(silencio_inicial, 3),
                        "pausa": 0, "audio": "e000_intro.wav", "audio_hablado": 0.0,
                        "nota": "silencio inicial", "hablante": "", "motor": None})

    for i, escena in enumerate(guion, start=1):
        texto = (escena.get("texto") or "").strip()
        pausa = float(escena.get("pausa", pausa_defecto))
        destino = carpeta / f"e{i:03d}.wav"
        hablado = 0.0
        motor_usado = None
        if texto:
            perfil = mapa.get(escena.get("hablante") or "")
            voz_escena = escena.get("voz") or args.get("voz")
            if escena.get("hablante") and not perfil and not voz_escena:
                avisos.append(
                    f"e{i:03d}: el hablante {escena['hablante']!r} no está en `perfiles` ni hay "
                    "`voz` para él: se usa la voz por defecto del motor."
                )
            motor = _motor(motor_fijo, perfil=perfil)
            motor_usado = motor.id
            try:
                info = motor.sintetizar(
                    texto, destino, voz=escena.get("voz") or args.get("voz"), perfil=perfil,
                    velocidad=float(escena.get("velocidad", velocidad)), idioma=idioma,
                    opciones=escena.get("opciones") or args.get("opciones") or {},
                )
                destino = Path(info["ruta"])
            except Exception as exc:
                avisos.append(f"e{i:03d}: falló {motor.id} ({exc}); se inserta silencio estimado.")
                segundos = max(0.8, len(texto.split()) / 150.0 * 60.0)
                audio.silencio(segundos, destino)
            hablado = audio.duracion(destino)
        else:
            segundos = float(escena.get("duracion", 1.0))
            audio.silencio(segundos, destino)
        total = audio.anadir_silencio(destino, pausa)
        if texto and total > 8.0:
            avisos.append(f"e{i:03d}: {total:.1f} s con voz. Recorta el texto para que no canse.")
        bloques.append({
            "panel": escena.get("panel", f"plano_{i:03d}"),
            "texto": texto,
            "duracion": round(total, 3),
            "pausa": 0,
            "audio": destino.name,
            "audio_hablado": round(hablado, 3),
            "nota": escena.get("nota", ""),
            "hablante": escena.get("hablante", ""),
            "motor": motor_usado,
        })

    if silencio_final > 0:
        final_nombre = f"e{len(guion) + 1:03d}_outro.wav"
        audio.silencio(silencio_final, carpeta / final_nombre)
        bloques.append({"panel": "_outro", "texto": "", "duracion": round(silencio_final, 3),
                        "pausa": 0, "audio": final_nombre, "audio_hablado": 0.0,
                        "nota": "silencio final", "hablante": "", "motor": None})

    rutas = [carpeta / b["audio"] for b in bloques if b.get("audio")]
    rutas = [r for r in rutas if r.exists()]
    total = audio.unir_wavs(rutas, carpeta / "narracion.wav", hz=24000)
    audio.concat_lista(rutas, carpeta / "lista.txt")
    guion_final = bloques
    (carpeta / "narracion_con_duraciones.json").write_text(
        json.dumps(guion_final, ensure_ascii=False, indent=2), encoding="utf-8")
    srt = _srt(guion_final, carpeta / "narracion.srt") if args.get("subtitulos", True) else None

    salida: dict = {
        "carpeta": str(carpeta),
        "bloques": len(guion_final),
        "palabras": sum(len(b.get("texto", "").split()) for b in guion_final),
        "segundos_total": round(total, 2),
        "narracion": str(carpeta / "narracion.wav"),
        "duraciones": str(carpeta / "narracion_con_duraciones.json"),
        "lista_concat": str(carpeta / "lista.txt"),
        "motores": sorted({b["motor"] for b in guion_final if b.get("motor")}),
        "avisos": avisos,
    }
    if srt:
        salida["subtitulos"] = str(srt)
    if formato != "wav" and audio.ffmpeg():
        comprimido = audio.a_formato(carpeta / "narracion.wav", carpeta / f"narracion.{formato}", formato)
        salida["narracion_comprimida"] = str(comprimido)
    lufs = args.get("normalizar_lufs")
    if lufs is not None and audio.ffmpeg():
        audio.normalizar(carpeta / "narracion.wav", carpeta / "narracion.norm.wav", float(lufs))
        salida["narracion_normalizada"] = str(carpeta / "narracion.norm.wav")
    return salida


# ── catálogo de herramientas ────────────────────────────────────────────────

def _esquema(propiedades: dict, requeridos: list[str] | None = None) -> dict:
    return {"type": "object", "properties": propiedades, "required": requeridos or [],
            "additionalProperties": False}


P_SALIDA = {"type": "string", "description": "Ruta del archivo o carpeta de salida (opcional)."}
P_MOTOR = {"type": "string",
           "description": "Motor: auto, xtts, elevenlabs, edge, piper, sherpa, sapi."}

HERRAMIENTAS = [
    {
        "name": "voice_engines",
        "description": ("Estado de los motores de voz de este equipo (xtts, elevenlabs, edge, sherpa, "
                        "sapi), qué falta para cada uno y cuál conviene usar para narrar o para clonar "
                        "la voz. Úsala antes de clonar o de una tanda larga."),
        "inputSchema": _esquema({}),
        "fn": t_voice_engines,
    },
    {
        "name": "voice_list",
        "description": ("Lista los perfiles de voz clonada guardados (con su motor, idioma y segundos "
                        "de referencia) y, si se indica un motor, sus voces integradas."),
        "inputSchema": _esquema({"motor": P_MOTOR}),
        "fn": t_voice_list,
    },
    {
        "name": "voice_clone",
        "description": ("Clona una voz (por ejemplo la tuya) a partir de audios reales y la guarda "
                        "como perfil reutilizable. Necesita 6-30 s de voz limpia, sin música ni ruido, "
                        "de una sola persona. En local usa XTTS; en la nube, ElevenLabs."),
        "inputSchema": _esquema({
            "nombre": {"type": "string", "description": "Nombre del perfil, p. ej. 'mi-voz'."},
            "muestras": {"type": "array", "items": {"type": "string"},
                         "description": "Rutas de 1-4 audios WAV/MP3 con la voz a clonar."},
            "motor": P_MOTOR,
            "idioma": {"type": "string", "description": "Código de idioma del guion: es, en, fr…"},
            "descripcion": {"type": "string"},
            "limpiar_ruido": {"type": "boolean", "description": "Solo ElevenLabs: limpia el fondo."},
        }, ["nombre", "muestras"]),
        "fn": t_voice_clone,
    },
    {
        "name": "voice_speak",
        "description": ("Convierte un texto en audio: con un perfil de voz clonada (perfil='mi-voz') o "
                        "con una voz integrada del motor. Devuelve la ruta y la duración real. "
                        "También sirve para 'leer esto en voz alta' o 'pon voz a este texto'."),
        "inputSchema": _esquema({
            "texto": {"type": "string", "description": "Lo que se va a decir."},
            "perfil": {"type": "string", "description": "Id o nombre del perfil clonado."},
            "motor": P_MOTOR,
            "voz": {"type": "string", "description": "Voz integrada, p. ej. es-MX-DaliaNeural."},
            "salida": P_SALIDA,
            "nombre": {"type": "string", "description": "Nombre del archivo, sin extensión."},
            "velocidad": {"type": "number", "description": "1.0 normal; 0.85-1.15 recomendado."},
            "idioma": {"type": "string"},
            "formato": {"type": "string", "enum": ["wav", "mp3", "ogg", "m4a"]},
            "normalizar_lufs": {"type": "number", "description": "-16 web, -14 redes."},
            "opciones": {"type": "object", "description": "Ajustes finos del motor."},
        }, ["texto"]),
        "fn": t_voice_speak,
    },
    {
        "name": "voice_story",
        "description": ("Narra un guion por viñetas (cómic, manga, webtoon, relato) con uno o varios "
                        "personajes, un audio por bloque, la unión final, las duraciones reales y los "
                        "subtítulos. Salida compatible con el flujo de webtoon-a-video-narrado."),
        "inputSchema": _esquema({
            "guion": {"description": ("Lista de viñetas o ruta a un JSON. Cada viñeta: "
                                      "{panel, texto, hablante, pausa, duracion, nota}.")},
            "out": {"type": "string", "description": "Carpeta de salida de la voz."},
            "perfiles": {"type": "object", "description": "Mapa hablante -> perfil, p. ej. "
                                                         "{\"narrador\": \"mi-voz\"}."},
            "motor": P_MOTOR,
            "voz": {"type": "string", "description": "Voz por defecto si no hay perfiles."},
            "velocidad": {"type": "number"},
            "idioma": {"type": "string"},
            "pausa": {"type": "number", "description": "Silencio entre bloques (0,3-0,5 s)."},
            "silencio_inicial": {"type": "number"},
            "silencio_final": {"type": "number"},
            "formato": {"type": "string", "enum": ["wav", "mp3", "ogg", "m4a"]},
            "subtitulos": {"type": "boolean", "description": "Generar narracion.srt (por defecto sí)."},
            "normalizar_lufs": {"type": "number"},
            "opciones": {"type": "object"},
        }, ["guion"]),
        "fn": t_voice_story,
    },
    {
        "name": "voice_preview",
        "description": ("Genera una muestra corta de una voz o perfil para juzgar la naturalidad "
                        "antes de producir la historia completa."),
        "inputSchema": _esquema({
            "perfil": {"type": "string"},
            "motor": P_MOTOR,
            "voz": {"type": "string"},
            "texto": {"type": "string"},
            "salida": P_SALIDA,
            "velocidad": {"type": "number"},
            "idioma": {"type": "string"},
        }),
        "fn": t_voice_preview,
    },
    {
        "name": "voice_delete",
        "description": "Borra un perfil de voz clonada. No borra los audios ya generados.",
        "inputSchema": _esquema({"perfil": {"type": "string"}}, ["perfil"]),
        "fn": t_voice_delete,
    },
    {
        "name": "voice_setup",
        "description": ("Comprueba un motor de voz y explica qué falta; con instalar=true ejecuta la "
                        "instalación (XTTS descarga ~2,5 GB; sherpa-onnx, unos MB)."),
        "inputSchema": _esquema({
            "motor": {"type": "string", "enum": ["xtts", "elevenlabs", "edge", "piper", "sherpa", "sapi"]},
            "instalar": {"type": "boolean", "description": "Ejecutar la instalación de verdad."},
        }, ["motor"]),
        "fn": t_voice_setup,
    },
]

POR_NOMBRE = {h["name"]: h for h in HERRAMIENTAS}


# ── protocolo MCP ───────────────────────────────────────────────────────────

def responder(msg_id, resultado=None, error=None) -> None:
    mensaje: dict = {"jsonrpc": "2.0", "id": msg_id}
    if error is not None:
        mensaje["error"] = error
    else:
        mensaje["result"] = resultado
    # El protocolo MCP exige UTF-8 en stdio. En Windows, sys.stdout usa la
    # codificación local (cp1252) cuando la salida va por tubería, así que se
    # escribe en bytes: con acentos, escribir por texto corrompe el JSON.
    datos = json.dumps(mensaje, ensure_ascii=False) + "\n"
    sys.stdout.buffer.write(datos.encode("utf-8"))
    sys.stdout.buffer.flush()


def manejar(peticion: dict) -> None:
    metodo = peticion.get("method")
    msg_id = peticion.get("id")
    params = peticion.get("params") or {}
    if msg_id is None:  # notificación: no se responde
        return
    try:
        if metodo == "initialize":
            pedido = params.get("protocolVersion") or PROTOCOLO
            responder(msg_id, {
                "protocolVersion": pedido if pedido in {"2024-11-05", "2025-03-26", "2025-06-18"} else PROTOCOLO,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": NOMBRE, "title": "voice-forge",
                               "version": __version__},
                "instructions": ("Voz y clonación de voz. Empieza por voice_engines para ver qué motor "
                                 "está listo; clona con voice_clone y produce con voice_speak o voice_story."),
            })
        elif metodo == "ping":
            responder(msg_id, {})
        elif metodo == "tools/list":
            responder(msg_id, {"tools": [
                {"name": h["name"], "description": h["description"], "inputSchema": h["inputSchema"]}
                for h in HERRAMIENTAS
            ]})
        elif metodo == "tools/call":
            nombre = params.get("name")
            argumentos = params.get("arguments") or {}
            herramienta = POR_NOMBRE.get(nombre)
            if not herramienta:
                responder(msg_id, {"content": [{"type": "text", "text": f"Herramienta desconocida: {nombre}"}],
                                   "isError": True})
                return
            try:
                datos = herramienta["fn"](argumentos)
                texto = json.dumps(datos, ensure_ascii=False, indent=2, default=str)
                responder(msg_id, {"content": [{"type": "text", "text": texto}], "isError": False})
            except Exception as exc:
                log(f"error en {nombre}: {exc}")
                responder(msg_id, {
                    "content": [{"type": "text", "text": f"{type(exc).__name__}: {exc}"}],
                    "isError": True,
                })
        elif metodo == "resources/list":
            responder(msg_id, {"resources": []})
        elif metodo == "prompts/list":
            responder(msg_id, {"prompts": []})
        elif metodo in ("shutdown", "notifications/cancelled"):
            responder(msg_id, {})
        else:
            responder(msg_id, error={"code": -32601, "message": f"Método no soportado: {metodo}"})
    except Exception as exc:
        log(traceback.format_exc())
        responder(msg_id, error={"code": -32603, "message": f"{type(exc).__name__}: {exc}"})


def main() -> int:
    for flujo, kwargs in (
        (sys.stdin, {"encoding": "utf-8", "errors": "replace"}),
        (sys.stdout, {"encoding": "utf-8", "errors": "replace"}),
        (sys.stderr, {"encoding": "utf-8", "errors": "replace"}),
    ):
        try:
            flujo.reconfigure(**kwargs)  # type: ignore[union-attr]
        except (AttributeError, ValueError):
            pass
    if "--selftest" in sys.argv:
        print(json.dumps(t_voice_engines({}), ensure_ascii=False, indent=2))
        return 0
    log(f"v{__version__} listo | datos en {config.home()}")
    for linea in sys.stdin.buffer:
        texto = linea.decode("utf-8", "replace").strip()
        if not texto:
            continue
        try:
            peticion = json.loads(texto)
        except json.JSONDecodeError as exc:
            log(f"mensaje ilegible: {exc}")
            continue
        manejar(peticion)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
