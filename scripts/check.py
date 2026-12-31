"""Offline repository checks. Run from the root using python3 -I."""
from pathlib import Path
import re
import sys

required = """README.md LICENSE LICENSING.md CONTRIBUTING.md SECURITY.md
CODE_OF_CONDUCT.md AGENTS.md GEMINI.md docs/PRODUCT.md docs/DECISIONS.md
docs/TEMPLATES.md .github/CODEOWNERS .github/pull_request_template.md
.github/workflows/ci.yml""".split()
required += ["TOOLING-LICENSE"]
community = True
errors = []
for path in Path(".").rglob("*"):
    if ".git" in path.parts:
        continue
    if path.is_symlink():
        errors.append(f"Forbidden symlink {path!r}")
        continue
    if not path.is_file():
        continue
    if community and path.parts[0] == "templates":
        errors.append("Template submissions require the full validator")
    if (path.name.startswith(".env") and path.name != ".env.example") or path.suffix.lower() in (".pem", ".key"):
        errors.append("Private configuration detected")
    if path.suffix == ".md":
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf8")):
            target = link.split("#")[0]
            if target and not target.startswith("https://"):
                dest = (path.parent / target).resolve()
                if not dest.is_relative_to(Path.cwd()) or not dest.is_file():
                    errors.append(f"Invalid link in {path!r}")
for name in required:
    file = Path(name)
    if not file.is_file() or not file.stat().st_size:
        errors.append("Missing or empty " + name)
if errors:
    sys.exit("\n".join(errors))
print("Foundation checks passed")
