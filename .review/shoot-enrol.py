#!/usr/bin/env python3
"""Screenshot the #enrolment section at desktop + mobile widths for review."""
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = "/home/zni/projects/caseychinese-website"
PORT = 8877

server = subprocess.Popen(
    ["python3", "-m", "http.server", str(PORT)],
    cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)
time.sleep(1.0)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/chromium")
        shots = [
            ("desktop", 1280, 900, 1),
            ("mobile", 375, 812, 2),
        ]
        for name, w, h, dsf in shots:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=dsf)
            page.goto(f"http://127.0.0.1:{PORT}/index.html#enrolment", wait_until="networkidle")
            page.wait_for_timeout(600)
            el = page.query_selector("#enrolment")
            el.scroll_into_view_if_needed()
            page.wait_for_timeout(300)
            el.screenshot(path=f"{ROOT}/.review/enrol-yearfix-{name}.png")
            print(f"saved {name}")
            page.close()
        browser.close()
finally:
    server.terminate()
    server.wait()
print("OK", file=sys.stderr)
