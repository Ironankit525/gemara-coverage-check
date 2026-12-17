"""Regenerate the offline demo from local artifacts and fresh verification output."""
import json
import subprocess
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 build.py PATH_TO_GEMARA_CHECKOUT")
    spec = Path(sys.argv[1]).resolve()
    root = Path(__file__).resolve().parent
    revision = subprocess.check_output(
        ["git", "-C", str(spec), "rev-parse", "HEAD"], text=True
    ).strip() if (spec / ".git").exists() else None
    if revision and revision != "69714b08006c89d0ea49022e175f5994d1ca0949":
        raise SystemExit("Use the specification revision in README.md.")
    documents = {}
    for path in sorted(root.glob("[1-7]-*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        documents[doc["metadata"]["id"]] = doc
    if len(documents) != 7:
        raise SystemExit("Expected seven distinct Gemara documents.")
    values = {
        "__JSON__": documents,
        "__LOG__": subprocess.check_output(
            [sys.executable, str(root / "verify.py"), str(spec)], text=True
        ),
        "__FIXTURES__": subprocess.check_output(
            ["ruby", str(root / "fixtures.rb"), str(spec)], text=True
        ),
    }
    page = (root / "src/template.html").read_text(encoding="utf-8")
    for token, value in values.items():
        if page.count(token) != 1:
            raise SystemExit(f"Expected one template placeholder for {token}")
        page = page.replace(token, json.dumps(value).replace("<", r"\u003c"))
    (root / "Gemara-PoC.html").write_text(page, encoding="utf-8")
    print(values["__LOG__"], values["__FIXTURES__"], sep="")


if __name__ == "__main__":
    main()
