import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':600,'height':900},device_scale_factor=1.6); g.goto('file://back.svg'); g.screenshot(path='back.png'); b.close()
