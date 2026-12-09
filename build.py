"""Build dist/cut-to-crew.html: index.html with the stylesheet and scripts inlined."""
from pathlib import Path
import re

root = Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
css = (root / "assets/styles.css").read_text(encoding="utf-8")
html = html.replace('<link rel="stylesheet" href="assets/styles.css">', "<style>\n" + css + "\n</style>")
for name in ("scenarios.js", "app.js"):
    js = (root / "assets" / name).read_text(encoding="utf-8").replace("</script", "<\\/script")
    html = html.replace(f'<script src="assets/{name}"></script>', "<script>\n" + js + "\n</script>")
assert not re.search(r'(src|href)="assets/', html), "an asset was not inlined"
(root / "dist").mkdir(exist_ok=True)
(root / "dist/cut-to-crew.html").write_text(html, encoding="utf-8")
print("built dist/cut-to-crew.html", len(html), "bytes")
