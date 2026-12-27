"""Post-render: link styles.css with a content hash (styles.css?v=1a2b3c4d).

GitHub Pages lets browsers cache the stylesheet for ten minutes, so after a
deploy a returning visitor could get new HTML with the old CSS. The hash
changes only when the CSS does, which makes the browser fetch the new file.
"""
import glob
import hashlib
import os
import re

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_site")

with open(os.path.join(SITE, "assets", "styles.css"), "rb") as fh:
    ver = hashlib.sha256(fh.read()).hexdigest()[:8]

done = 0
for path in glob.glob(os.path.join(SITE, "**", "*.html"), recursive=True):
    with open(path, encoding="utf-8") as fh:
        old = fh.read()
    new = re.sub(r'(href="[^"]*assets/styles\.css)(?:\?v=\w+)?"', r'\1?v=%s"' % ver, old)
    if new != old:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)
        done += 1
print("version_css: v=%s on %d pages" % (ver, done))
