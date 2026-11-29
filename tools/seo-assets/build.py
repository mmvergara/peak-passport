# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright>=1.45", "pillow>=10"]
# ///
"""Regenerate the SEO and social assets in public/.

Outputs:
  public/og-image.jpg   1200x630 social preview (Open Graph, X, Discord, JSON-LD screenshot)
  public/icon-192.png   web app manifest icon
  public/icon-512.png   web app manifest icon
  public/apple-touch-icon.png  180x180 iOS home screen icon (cream mark on a blue tile)
  public/favicon.ico    16/32/48 fallback favicon

The passport in the preview is drawn by the real app (public/main.js), so a change to the
passport design, the logo or the brand colors shows up here after a rebuild.

Run from the repo root:
  uv run tools/seo-assets/build.py
First run only: uvx playwright install chromium
"""
import base64
import functools
import io
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PUBLIC = HERE.parent.parent / "public"

# Sample passport shown in the preview: a maxed-out scout with every stamp.
SAMPLE = {
    "name": "Scout", "digits": "936846058", "nationality": "CRABLAND", "issued": "2026-11-01",
    "ascent": "8",
    "biomes": ["shore", "tropics", "roots", "alpine", "mesa", "caldera", "gloom", "kiln",
               "citadel", "peak", "tomb", "nadir"],
}


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(root: Path) -> ThreadingHTTPServer:
    handler = functools.partial(QuietHandler, directory=str(root))
    srv = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def settle(page):
    page.wait_for_load_state("networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(300)


def main():
    pub = serve(PUBLIC)
    tool = serve(HERE)
    pub_url = f"http://127.0.0.1:{pub.server_port}/"
    tool_url = f"http://127.0.0.1:{tool.server_port}/"
    passport_png = HERE / ".passport.png"

    with sync_playwright() as p:
        browser = p.chromium.launch()

        # 1. Draw the sample passport with the app itself.
        page = browser.new_page(viewport={"width": 1600, "height": 1000})
        page.goto(pub_url)
        page.evaluate("s => localStorage.setItem('peak-passport', s)", json.dumps(SAMPLE))
        page.reload()
        settle(page)
        page.set_input_files("#file", str(HERE / "sample-scout.png"))
        page.wait_for_timeout(800)
        data = page.evaluate("document.getElementById('passport').toDataURL('image/png')")
        passport_png.write_bytes(base64.b64decode(data.split(",", 1)[1]))
        page.close()

        # 2. Compose the social preview around it.
        page = browser.new_page(viewport={"width": 1200, "height": 630})
        page.goto(f"{tool_url}og.html?logo={pub_url}logo.svg")
        settle(page)
        page.screenshot(path=str(PUBLIC / "og-image.jpg"), type="jpeg", quality=88)
        page.close()

        # 3. Icons from the favicon artwork (public/favicon.svg is the source of truth).
        svg = (PUBLIC / "favicon.svg").read_text()

        def render_svg(markup, size, bg="transparent", inset=0):
            page = browser.new_page(viewport={"width": size, "height": size})
            inner = size - 2 * inset
            page.set_content(
                f'<style>html,body{{margin:0;background:{bg}}}'
                f'svg{{display:block;width:{inner}px;height:{inner}px;margin:{inset}px}}</style>{markup}')
            png = page.screenshot(omit_background=bg == "transparent")
            page.close()
            return png

        for size in (192, 512):
            (PUBLIC / f"icon-{size}.png").write_bytes(render_svg(svg, size))

        # Touch icon: iOS fills transparency with black, so swap to a cream mark on a blue tile.
        cream, blue = "#fff6df", "#5b93dc"
        touch_svg = svg.replace(cream, "__CREAM__").replace(blue, cream).replace("__CREAM__", blue)
        touch = Image.open(io.BytesIO(render_svg(touch_svg, 180, bg=blue, inset=20))).convert("RGB")
        touch.save(PUBLIC / "apple-touch-icon.png", optimize=True)

        ico = Image.open(io.BytesIO(render_svg(svg, 256))).convert("RGBA")
        ico.save(PUBLIC / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

        browser.close()

    passport_png.unlink(missing_ok=True)
    pub.shutdown()
    tool.shutdown()
    print("Wrote og-image.jpg, icon-192.png, icon-512.png, apple-touch-icon.png and favicon.ico in public/")


if __name__ == "__main__":
    main()
