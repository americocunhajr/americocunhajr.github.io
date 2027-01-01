from html.parser import HTMLParser
from pathlib import Path
import sys
import base64
import hashlib

root = Path(sys.argv[1])
routes = ("index.html", "pt/index.html", "research/index.html", "pt/research/index.html",
          "publications/index.html", "pt/publications/index.html", "software/index.html",
          "pt/software/index.html", "media/index.html", "pt/media/index.html",
          "leadership/index.html", "pt/leadership/index.html", "links/index.html",
          "pt/links/index.html", "research/dynamics/index.html", "pt/research/dynamics/index.html",
          "talkmap/map.html", "DRNO/index.html")
for route in routes:
    assert (root / route).is_file(), f"Missing published route: {route}"
for path in ("package.json", "package-lock.json", "Dockerfile", "Gemfile.lock",
             "markdown_generator", "talkmap.py", "talkmap.ipynb"):
    assert not (root / path).exists(), f"Development artifact published: {path}"

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.policy = None
        self.script = None
        self.inline_hashes = []
        self.inline = []
        self.external = []
        self.events = []
        self.bad = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "content-security-policy":
            self.policy = attrs.get("content")
        if tag == "script":
            src = attrs.get("src")
            if src:
                if src.startswith(("https:", "http:", "//")) and not src.startswith("https://americocunha.org/"):
                    self.external.append((src, attrs.get("integrity")))
            elif attrs.get("type", "").lower() not in ("application/ld+json", "application/json"):
                self.inline.append(self.get_starttag_text())
                self.script = []
        for key in attrs:
            if key.startswith("on") and len(key) > 2:
                self.events.append((tag, key))
        if tag in ("script", "img", "iframe", "link", "source", "video", "audio"):
            for key in ("src", "href", "poster"):
                if (attrs.get(key) or "").startswith("http://"):
                    self.bad.append((tag, key))
    def handle_data(self, data):
        if self.script is not None:
            self.script.append(data)
    def handle_endtag(self, tag):
        if tag == "script" and self.script is not None:
            content = "".join(self.script).replace("\r\n", "\n").replace("\r", "\n")
            self.inline_hashes.append("'sha256-" + base64.b64encode(hashlib.sha256(content.encode("utf-8")).digest()).decode("ascii") + "'")
            self.script = None
for file in root.rglob("*.html"):
    audit = Audit()
    audit.feed(file.read_text(encoding="utf-8", errors="replace"))
    if audit.policy:
        if file.relative_to(root).as_posix() == "DRNO/index.html":
            # This standalone demonstration deliberately embeds its model and scripts.
            directives = {d.strip().split()[0]: d.strip().split()[1:] for d in audit.policy.split(";") if d.strip()}
            assert len(audit.inline_hashes) == 3
            assert set(directives.get("script-src", [])) == set(audit.inline_hashes), f"DRNO script hashes do not match policy: {file}"
            assert not audit.events and not audit.external
            assert directives.get("object-src") == ["'none'"] and directives.get("base-uri") == ["'self'"] and directives.get("form-action") == ["'none'"]
        else:
            assert not audit.inline and not audit.events, f"Inline executable code violates CSP: {file} scripts={audit.inline} handlers={audit.events}"
        assert all(hashval for _, hashval in audit.external), f"Unpinned external script: {file}"
        assert not audit.bad, f"Insecure loaded resource: {file}"
for route in routes:
    audit = Audit()
    audit.feed((root / route).read_text(encoding="utf-8"))
    assert audit.policy, f"Missing CSP: {route}"
print(f"Validated {len(routes)} expected routes; checked CSP-protected HTML and publishing exclusions.")
