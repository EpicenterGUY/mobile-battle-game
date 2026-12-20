"""Combine literal symbol discovery with bounded, deduplicated source windows.

Windows are previews, NOT complete function bodies or resolved dependencies.
If the hex file map would exceed the byte budget, files_sha256_base64
holds the same paths and full 32-byte digests in standard Base64.
"""
import argparse
import base64
import json

from dev import ROOT, BREACH
from hero_index import source_files
from symbol_nav import locate
from source_packet import packet


def windows(result, root, radius):
    spans = set()
    for symbol in result["symbols"]:
        for group in ("definition_or_assignment", "call_like"):
            for row in symbol["groups"][group]["locations"]:
                path = (root / row["path"]).resolve()
                if not path.is_relative_to(BREACH.resolve()):
                    continue
                count = len(path.read_text(encoding="utf-8").splitlines())
                line = row["line"]
                spans.add(f"{path.relative_to(BREACH.resolve()).as_posix()}:{max(1,line-radius)}:{min(count,line+radius)}")
    return sorted(spans)


def self_test():
    """Exercise the actual navigation and packet functions on isolated source."""
    import tempfile
    from pathlib import Path
    from unittest.mock import patch

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        breach = root / "breach"
        breach.mkdir()
        source = breach / "sample.js"
        source.write_text("function shot() { return 1; }\nshot();\nshotLong();\nfunction hit() {}\nhit();\n", encoding="utf-8")
        outside = root / "outside.js"
        outside.write_text("shot();\n", encoding="utf-8")
        result = locate([source, outside], ["shot", "hit"], root, 3)
        with patch(__name__ + ".BREACH", breach):
            spans = windows(result, root, 1)
        assert spans == ["sample.js:1:2", "sample.js:1:3", "sample.js:3:5", "sample.js:4:5"], spans
        bundle = packet(breach, spans, 12000)
        assert bundle["unique_lines"] == 5
        assert bundle["duplicates_removed"] == 5
        assert bundle["files"][0]["blocks"][0]["end"] == 5
        try:
            packet(breach, spans, 10)
        except ValueError:
            pass
        else:
            raise AssertionError("over-budget packet accepted")
        unknown = locate([source], ["missing"], root, 3)
        with patch(__name__ + ".BREACH", breach):
            assert windows(unknown, root, 1) == []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        breach = root / "breach"
        breach.mkdir()
        typed = breach / "typed.ts"
        typed.write_text("export function typedRule(): number { return 1; }\n", encoding="utf-8")
        with patch("hero_index.ROOT", root), patch("hero_index.BREACH", breach), patch(
            "hero_index.subprocess.check_output", return_value=b"breach/typed.ts\x00"
        ):
            assert typed in source_files(), "TypeScript excluded from discovery"
            result = locate(source_files(), ["typedRule"], root, 3)
        with patch(__name__ + ".BREACH", breach):
            spans = windows(result, root, 1)
        bundle = packet(breach, spans, 12000)
        assert bundle["files"][0]["path"] == "typed.ts"
        assert "typedRule" in bundle["files"][0]["blocks"][0]["lines"][0]
    print("PASS TypeScript discovery and source retrieval")
    print("PASS symbol packet: literal matches, boundary clipping, outside exclusion, overlap, budget, missing symbol")


def encode_output(output, budget):
    def encode(data):
        return json.dumps(data, ensure_ascii=False, separators=(",", ":"))

    encoded = encode(output)
    if len(encoded.encode("utf-8")) <= budget:
        return encoded

    # Preserve every file and every bit of each SHA-256. Leave the original
    # navigation object intact and still enforce the combined limit in main.
    navigation = output["navigation"].copy()
    hashes = navigation.pop("files_sha256")
    navigation["files_sha256_base64"] = {
        path: base64.b64encode(bytes.fromhex(digest)).decode("ascii")
        for path, digest in hashes.items()
    }
    return encode({**output, "navigation": navigation})


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--symbol", action="append", default=[])
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--limit", type=int, default=3)
    p.add_argument("--radius", type=int, default=5)
    p.add_argument("--budget", type=int, default=12000)
    p.add_argument("--plan-only", action="store_true")
    a = p.parse_args()
    if a.self_test:
        self_test()
        return
    if not 1 <= len(a.symbol) <= 6 or not 1 <= a.limit <= 8 or not 0 <= a.radius <= 30 or not 500 <= a.budget <= 60000:
        p.error("invalid symbol count, limit, radius or byte budget")
    result = locate(source_files(), a.symbol, ROOT, a.limit)
    spans = windows(result, ROOT, a.radius)
    output = {"navigation": result, "spans": spans,
              "warning": "Preview only; explicitly inspect complete definitions, callers and overrides before editing."}
    if not a.plan_only and spans:
        if len(spans) > 24:
            p.error("too many spans; narrow query or use --plan-only")
        output["packet"] = packet(BREACH, spans, a.budget)
    encoded = encode_output(output, a.budget)
    if len(encoded.encode("utf-8")) > a.budget:
        p.error("combined output exceeds budget; narrow query or raise budget explicitly")
    print(encoded)


if __name__ == "__main__":
    main()
