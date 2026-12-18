import json
import os


def _reject(token):
    raise ValueError(token)


def main():
    src = os.environ["MAKEFUN_INPUT_DIR"]
    dst = os.environ["MAKEFUN_OUTPUT_DIR"]
    name = next(n for n in os.listdir(src) if n.endswith(".in"))
    with open(os.path.join(src, name), "rb") as fh:
        lines = fh.read().decode("utf-8").split("\n")
    if lines[-1] == "":
        lines.pop()
    decode = json.JSONDecoder(parse_constant=_reject).decode
    encode = json.JSONEncoder(ensure_ascii=True, separators=(",", ":")).encode
    best = {}
    for line in lines:
        try:
            rec = decode(line)
        except Exception:
            continue
        if type(rec) is not dict:
            continue
        key = rec.get("id")
        ts = rec.get("ts")
        if type(key) is not str or not key or type(ts) is not int:
            continue
        prev = best.get(key)
        if prev is None or ts > prev[0]:
            best[key] = (ts, rec)
    rows = sorted((ts, key, rec) for key, (ts, rec) in best.items())
    body = "".join(encode(rec) + "\n" for _, _, rec in rows)
    with open(os.path.join(dst, name[:-3] + ".out"), "wb") as fh:
        fh.write(body.encode("ascii"))


main()
