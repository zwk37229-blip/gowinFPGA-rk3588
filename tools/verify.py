"""Check the public snapshot and all curated Markdown links."""
from pathlib import Path
import hashlib
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

def main():
    rows = (ROOT / "metadata/public-sha256.txt").read_text(encoding="utf8").splitlines()
    for row in rows:
        digest, name = row.split("  ", 1)
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise SystemExit(f"SHA-256 mismatch: {name}")
    pages = list(ROOT.glob("README.md")) + list((ROOT / "docs").glob("*.md"))
    pages += list((ROOT / "Source").glob("README.md")) + list((ROOT / "Source").glob("*/README.md"))
    pages.append(ROOT / "LICENSES/README.md")
    count = 0
    for page in pages:
        for dest in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf8")):
            url = urlsplit(dest)
            if url.scheme or not url.path:
                continue
            path = (page.parent / unquote(url.path)).resolve()
            if not path.is_relative_to(ROOT) or not path.exists():
                raise SystemExit(f"Broken link: {page.name} -> {dest}")
            count += 1
    print(f"PASS {len(rows)} SHA-256 records, {len(pages)} pages, {count} relative links and image references")

if __name__ == "__main__":
    main()
