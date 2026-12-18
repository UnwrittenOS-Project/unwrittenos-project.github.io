# Builds ../index.html from template.html, with every image and video inlined.
#   python3 src/build.py
import base64, pathlib, re

src = pathlib.Path(__file__).parent
html = (src / "template.html").read_text()


def b64(name):
    return base64.b64encode((src / name).read_bytes()).decode()


def inline_svg(name, prefix):
    # The same SVG twice on one page needs its own ids each time.
    svg = (src / name).read_text().strip()
    svg = re.sub(r'id="([^"]+)"', rf'id="{prefix}\1"', svg)
    return re.sub(r'url\(#([^)]+)\)', rf'url(#{prefix}\1)', svg)


FILES = {"FAVICON_SVG": "favicon.svg", "FAVICON_PNG": "favicon-32.png",
         "APPLE_TOUCH": "apple-touch-icon.png", "VIDEO_DARK": "boot_dark.mp4",
         "VIDEO_LIGHT": "boot_light.mp4", "POSTER_DARK": "poster_dark.jpg",
         "POSTER_LIGHT": "poster_light.jpg", "CONTRIB": "contributors.webp"}
for key, name in FILES.items():
    html = html.replace("{{%s}}" % key, b64(name))
html = html.replace("{{MARK_SVG}}", inline_svg("mark.svg", "nav-"))
html = html.replace("{{MARK_SVG_HERO}}", inline_svg("mark.svg", "hero-"))
assert "{{" not in html, re.findall(r"\{\{\w+\}\}", html)
(src.parent / "index.html").write_text(html)
