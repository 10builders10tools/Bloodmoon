#!/usr/bin/env python3
"""Writes ids.blood, packets.blood and skips.blood from spec.txt and the data in assets/."""
import json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
PKG = HERE.parent
ASSETS = PKG.parent.parent / "assets"

def load(name):
    return json.loads((ASSETS / name).read_text())

# prim: (Blood type, put, get, sample)
PRIMS = {
    "bool": ("bool", "put_bool(mut out, {v})", "get_bool(mut r)?", "true"),
    "u8": ("u8", "put_u8(mut out, {v})", "get_u8(mut r)?", "3"),
    "i8": ("i8", "put_i8(mut out, {v})", "get_i8(mut r)?", "-3"),
    "u16": ("u16", "put_u16(mut out, {v})", "get_u16(mut r)?", "25565"),
    "i16": ("i16", "put_i16(mut out, {v})", "get_i16(mut r)?", "-300"),
    "i32": ("i32", "put_i32(mut out, {v})", "get_i32(mut r)?", "-70000"),
    "i64": ("i64", "put_i64(mut out, {v})", "get_i64(mut r)?", "-5000000000"),
    "f32": ("f32", "put_f32(mut out, {v})", "get_f32(mut r)?", "1.5"),
    "f64": ("f64", "put_f64(mut out, {v})", "get_f64(mut r)?", "-2.25"),
    "var": ("i32", "put_var(mut out, {v})", "get_var(mut r)?", "300"),
    "varlong": ("i64", "put_varlong(mut out, {v})", "get_varlong(mut r)?", "-2"),
    "uuid": ("Uuid", "put_uuid(mut out, {v})", "get_uuid(mut r)?", "Uuid { hi: 1, lo: 2 }"),
    "lp": ("Vec3", "put_lp(mut out, {v})", "get_lp(mut r)?", "Vec3 { x: 0.0, y: 0.0, z: 0.0 }"),
    "pos": ("i64", "put_i64(mut out, {v})", "get_i64(mut r)?", "274877906944"),
    "nbt": ("Vec<u8>", "put_raw(mut out, {v})", "get_nbt(mut r)?", "[10, 0]"),
}

def split_args(s):
    out, depth, cur = [], 0, ""
    for c in s:
        depth += c in "<(" 
        depth -= c in ">)"
        if c == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += c
    return out + [cur]

def parse(t):
    """type string -> (kind, args)"""
    m = re.fullmatch(r"(\w+)(?:\((\d+)\)|<(.*)>)?", t)
    if not m:
        raise ValueError(t)
    name, n, inner = m.groups()
    if inner is not None:
        return name, split_args(inner)
    return name, [] if n is None else [int(n)]

def btype(t):
    k, a = parse(t)
    if k == "var" and a:
        return "i32"
    if k in PRIMS:
        return PRIMS[k][0]
    if k == "str":
        return "str"
    if k in ("bytes", "rest", "fixed"):
        return "Vec<u8>"
    if k == "opt":
        return f"Option<{btype(a[0])}>"
    if k == "list":
        return f"Vec<{btype(a[0])}>"
    return k

def put(t, v, pad, d=0):
    k, a = parse(t)
    if k in PRIMS and not (k == "var" and a):
        return [pad + PRIMS[k][1].format(v=v)]
    if k == "var":
        return [f"{pad}put_var(mut out, {v})"]
    if k == "str":
        return [f"{pad}put_str(mut out, {v})"]
    if k in ("bytes",):
        return [f"{pad}put_bytes(mut out, {v})"]
    if k in ("rest", "fixed"):
        return [f"{pad}put_raw(mut out, {v})"]
    if k == "opt":
        x = f"x{d}"
        return [f"{pad}if {v} is .Some({x}) {{", f"{pad}    put_bool(mut out, true)",
                *put(a[0], x, pad + "    ", d + 1),
                f"{pad}}} else {{", f"{pad}    put_bool(mut out, false)", f"{pad}}}"]
    if k == "list":
        x = f"x{d}"
        return [f"{pad}put_count(mut out, {v}.len())", f"{pad}for {x} in {v} {{",
                *put(a[0], x, pad + "    ", d + 1), f"{pad}}}"]
    return [f"{pad}{v}.put(mut out)"]

def get(t, name, pad, d=0):
    """statements that bind `name`"""
    k, a = parse(t)
    one = None
    if k == "var" and a:
        one = f"get_enum(mut r, {a[0]})?"
    elif k in PRIMS:
        one = PRIMS[k][2]
    elif k == "str":
        one = f"get_str(mut r, {a[0] if a else 32767})?"
    elif k in ("bytes", "rest", "fixed"):
        one = f"get_{k}(mut r, {a[0]})?"
    elif k not in ("opt", "list"):
        one = f"{k}.get(mut r)?"
    if one:
        return [f"{pad}let {name}: {btype(t)} = {one}"]
    if k == "opt":
        x = f"o{d}"
        return [f"{pad}let {name}: {btype(t)} = if get_bool(mut r)? {{",
                *get(a[0], x, pad + "    ", d + 1), f"{pad}    .Some({x})",
                f"{pad}}} else {{", f"{pad}    .None", f"{pad}}}"]
    x = f"e{d}"
    return [f"{pad}let {name}: {btype(t)} = []", f"{pad}for _ in 0..get_count(mut r, {a[1]})? {{",
            *get(a[0], x, pad + "    ", d + 1), f"{pad}    {name}.push({x})", f"{pad}}}"]

def sample(t):
    k, a = parse(t)
    if k == "var" and a:
        return str(min(a[0], 1))
    if k in PRIMS:
        return PRIMS[k][3]
    if k == "str":
        return '"a"'
    if k in ("bytes", "rest"):
        return "[1, 2]"
    if k == "fixed":
        return "[" + ", ".join(["7"] * a[0]) + "]"
    if k == "opt":
        return f".Some({sample(a[0])})"
    if k == "list":
        return f"[{sample(a[0])}]"
    return f"{k}.sample()"

def skip(t, pad, d=0):
    """statements that validate and consume one value; `depth` is in scope"""
    k, a = parse(t)
    if k == "opt":
        return [f"{pad}if get_bool(mut r)? {{", *skip(a[0], pad + "    ", d + 1), f"{pad}}}"]
    if k == "list":
        return [f"{pad}for _ in 0..get_count(mut r, {a[1]})? {{", *skip(a[0], pad + "    ", d + 1), f"{pad}}}"]
    if k == "either":
        return [f"{pad}if get_bool(mut r)? {{", *skip(a[0], pad + "    ", d + 1),
                f"{pad}}} else {{", *skip(a[1], pad + "    ", d + 1), f"{pad}}}"]
    if k == "nbt":
        return [f"{pad}skip_nbt(mut r)?"]
    if k == "str":
        return [f"{pad}let _ = get_str(mut r, {a[0] if a else 32767})?"]
    if k in ("bytes", "rest", "fixed"):
        return [f"{pad}let _ = get_{k}(mut r, {a[0]})?"]
    if k == "var" and a:
        return [f"{pad}let _ = get_enum(mut r, {a[0]})?"]
    if k in PRIMS:
        return [f"{pad}let _ = {PRIMS[k][2]}"]
    if k[0].islower():
        # hand-written skip function, nested one level deeper
        return [f"{pad}skip_{k}(mut r, depth + 1)?"]
    return [f"{pad}let _ = {k}.get(mut r)?"]

HEADER = "// Generated by gen/gen.py. Do not edit.\nnamespace vascular\n"

def read_spec():
    types, packets, comps, metas = [], [], [], []
    for line in (HERE / "spec.txt").read_text().splitlines():
        w = line.split("#")[0].split()
        if not w:
            continue
        if w[0] == "type":
            types.append((w[1], [f.split(":", 1) for f in w[2:]]))
        elif w[0] in ("in", "out"):
            side, state, wire, name = w[:4]
            fields = [f.split(":", 1) for f in w[4:]]
            packets.append((side, state, wire, name, fields))
        elif w[0] == "comp":
            comps.append((w[1], w[2:]))
        elif w[0] == "meta":
            metas.append((w[1], w[2:]))
        else:
            raise ValueError(line)
    return types, packets, comps, metas

def struct(name, fields):
    out = [f"pub struct {name} {{"] if fields else [f"pub struct {name} {{}}"]
    out += [f"    {f}: {btype(t)}," for f, t in fields] + (["}"] if fields else [])
    out += ["", f"pub fn {name}.put(p: {name}, mut out: std.bytes.Bytes) {{"]
    for f, t in fields:
        out += put(t, f"p.{f}", "    ")
    out += ["}", "", f"pub fn {name}.get(mut r: std.bytes.Reader) -> {name} fails {{ Bad }} {{"]
    for f, t in fields:
        out += get(t, f"{f}_", "    ")
    inner = ", ".join(f"{f}: {f}_" for f, _ in fields)
    out += [f"    {name} {{ {inner} }}" if fields else f"    {name} {{}}", "}", ""]
    inner = ", ".join(f"{f}: {sample(t)}" for f, t in fields)
    out += [f"pub fn {name}.sample() -> {name} {{",
            f"    {name} {{ {inner} }}" if fields else f"    {name} {{}}", "}", ""]
    return out

def const(side, state, wire):
    return re.sub(r"\W", "_", f"ID_{side}_{state}_{wire}".upper())

def check_reuse(packets):
    """A repeated name takes the first layout, so a later line must not bring a different one."""
    first = {}
    for _, state, wire, name, fields in packets:
        if fields and first.setdefault(name.lstrip("="), fields) != fields:
            raise ValueError(f"{name} has two layouts, at {state} {wire}")
        first.setdefault(name.lstrip("="), fields)

def main():
    ids = load("packets.json")
    out = [HEADER, f"pub const PROTOCOL_VERSION: i32 = {ids['version']}", ""]
    for side, key in (("in", "serverbound"), ("out", "clientbound")):
        for state, table in ids[key].items():
            for wire, num in table.items():
                out.append(f"pub const {const(side, state, wire)}: i32 = {num}")
    for name, info in sorted(load("data_component.json").items(), key=lambda kv: kv[1]["id"]):
        out.append(f"pub const ID_COMPONENT_{name[10:].replace('/', '_').upper()}: i32 = {info['id']}")
    (PKG / "ids.blood").write_text("\n".join(out) + "\n")

    types, packets, comps, metas = read_spec()
    check_reuse(packets)
    states = ["handshake", "status", "login", "config", "play"]
    out = [HEADER]
    for name, fields in types:
        out += struct(name, fields)
    arms = {}
    seen, declared = set(), set()
    for f in PKG.glob("*.blood"):
        if f.name != "packets.blood":
            declared.update(re.findall(r"^pub struct (\w+)", f.read_text(), re.M))
    for side, state, wire, name, fields in packets:
        key = (side, state, wire)
        num = ids["serverbound" if side == "in" else "clientbound"][state][wire]
        if key in seen:
            raise ValueError(f"twice: {key}")
        seen.add(key)
        if name not in declared:
            declared.add(name)
            out += struct(name, fields)
        out += [f"pub fn {name}.encode_{side}_{state}_{wire.replace('/', '_')}(p: {name}, mut out: std.bytes.Bytes) {{",
                f"    put_var(mut out, {const(side, state, wire)})", "    p.put(mut out)", "}", ""]
        arms.setdefault((side, state), []).append((num, name))

    out += ["// Decodes one packet body and writes it again with its id. False for an id with no codec.",
            "pub fn reencode(inbound: bool, state: u8, id: i32, mut r: std.bytes.Reader, mut out: std.bytes.Bytes) -> bool fails { Bad } {"]
    for (side, state), group in arms.items():
        fn = f"reencode_{side}_{state}"
        flag = "inbound" if side == "in" else "!inbound"
        out += [f"    if {flag} && state == {states.index(state)} {{",
                f"        return {fn}(id, mut r, mut out)?", "    }"]
    out += ["    false", "}", ""]
    for (side, state), group in arms.items():
        out += [f"fn reencode_{side}_{state}(id: i32, mut r: std.bytes.Reader, mut out: std.bytes.Bytes) -> bool fails {{ Bad }} {{"]
        for num, name in sorted(group):
            out += [f"    if id == {num} {{", f"        let p = {name}.get(mut r)?",
                    "        put_var(mut out, id)", "        p.put(mut out)", "        return true", "    }"]
        out += ["    false", "}", ""]

    out += ["// One sample packet for every codec: side, state, then the encoded id and body.",
            "pub struct Sample {", "    inbound: bool,", "    state: u8,", "    data: Vec<u8>,", "}", "",
            "pub fn samples() -> Vec<Sample> {", "    let all: Vec<Sample> = []"]
    for i in range(len(packets)):
        out += [f"    add_sample_{i}(mut all)"]
    out += ["    all", "}", ""]
    for i, (side, state, wire, name, fields) in enumerate(packets):
        inbound = "true" if side == "in" else "false"
        out += [f"fn add_sample_{i}(mut all: Vec<Sample>) {{",
                "    let out = std.bytes.Bytes.new()",
                f"    let p = {name}.sample()",
                f"    p.encode_{side}_{state}_{wire.replace('/', '_')}(mut out)",
                f"    all.push(Sample {{ inbound: {inbound}, state: {states.index(state)}, data: out.into_vec() }})",
                "}", ""]
    (PKG / "packets.blood").write_text("\n".join(out))

    skips(comps, metas)
    have = {(p[0], p[1], p[2]) for p in packets}
    missing = [f"{side} {state} {wire}" for side, key in (("in", "serverbound"), ("out", "clientbound"))
               for state, table in ids[key].items() for wire in table if (side, state, wire) not in have]
    print(f"{len(have)} packets, {len(missing)} without a codec: {', '.join(missing)}")

def dispatch(fn, table, doc):
    """A skip function chosen by numeric id, split so no single function grows large."""
    out = [f"// {doc}", f"pub fn {fn}(id: i32, mut r: std.bytes.Reader, depth: u32) fails {{ Bad }} {{",
           "    if depth > MAX_DEPTH { fail bad(r) }"]
    for num, _, types in table:
        call = [f"        {fn}_{num}(mut r, depth)?"] if types else []
        out += [f"    if id == {num} {{", *call, "        return", "    }"]
    out += ["    fail bad(r)", "}", ""]
    for num, name, types in table:
        if not types:
            continue
        body = [l for t in types for l in skip(t, "    ")]
        out += [f"// {name}", f"fn {fn}_{num}(mut r: std.bytes.Reader, depth: u32) fails {{ Bad }} {{", *body, "}", ""]
    return out

def skips(comps, metas):
    if not comps:
        return
    out = [HEADER, "const MAX_DEPTH: u32 = 16", ""]
    comp_ids = load("data_component.json")
    table = [(comp_ids["minecraft:" + n]["id"], n, t) for n, t in comps]
    missing = set(comp_ids) - {"minecraft:" + n for n, _ in comps}
    if comps and missing:
        raise ValueError(f"components without a layout: {sorted(missing)}")
    out += dispatch("skip_component", sorted(table), "Consumes the data of one item component.")
    meta_ids = load("meta_data_type.json")
    table = [(meta_ids[n], n, t) for n, t in metas]
    missing = set(meta_ids) - {n for n, _ in metas}
    if metas and missing:
        raise ValueError(f"metadata types without a layout: {sorted(missing)}")
    out += dispatch("skip_meta", sorted(table), "Consumes one entity metadata value of the given type.")

    names = load("particles.json")
    opts = {p["name"]: p["fields"] for p in load("particle_options.json")}
    kinds = {"var_int": ["var"], "block_state": ["var"], "int": ["i32"], "float": ["f32"],
             "vec3": ["f64", "f64", "f64"], "item_stack": ["template"], "position_source": ["position_source"]}
    table = [(i, n, [t for f in opts.get(n, []) for t in kinds[f["type"]]]) for i, n in enumerate(names)]
    out += dispatch("skip_particle", table, "Consumes the options of one particle.")

    parsers = load("command_registries.json")["argument_type"]
    number = {"float": "f32", "double": "f64", "integer": "i32", "long": "i64", "time": "i32"}
    table = []
    for full, num in sorted(parsers.items(), key=lambda kv: kv[1]):
        name = full.split(":")[1]
        if name in number:
            types = [f"range_{number[name]}"]
        elif name in ("entity",):
            types = ["u8"]
        elif name in ("score_holder", "vec3", "vec2"):
            types = ["bool"]
        elif name in ("resource_or_tag", "resource", "resource_selector"):
            types = ["str"]
        elif name in ("loot_table", "loot_predicate", "loot_modifier", "context_float_provider",
                      "context_int_provider", "slot_source"):
            types = ["var"]
        else:
            types = []
        table.append((num, name, types))
    out += dispatch("skip_parser", table, "Consumes the properties of one command argument parser.")
    (PKG / "skips.blood").write_text("\n".join(out))

if __name__ == "__main__":
    main()
