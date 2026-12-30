"""Opens every page at three sizes and reports errors, missing files and text that runs off the screen.
pip install playwright && playwright install chromium; then: python3 tools/check.py"""
import functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=root))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}/'
bad = []
with sync_playwright() as p:
    browser = p.chromium.launch(args=['--disable-gpu', '--disable-3d-apis'])
    for width, height in ((1920, 1000), (1440, 800), (390, 780)):
        page = browser.new_page(viewport={'width': width, 'height': height})
        page.on('pageerror', lambda e: bad.append(f'{width} error: {e}'))
        page.on('response', lambda r: r.status >= 400 and not r.url.endswith('favicon.ico') and bad.append(f'{width} missing: {r.url}'))
        for n, (name, word) in enumerate((('home', 'Roger Whitney'), ('courses', 'By subject'), ('library', 'For his students'), ('schedule', 'My week'))):
            page.goto(f'{base}?{n}#{name}')
            page.wait_for_timeout(3500)
            if not page.get_by_text(word).count():
                bad.append(f'{width} {name}: "{word}" not found')
            if page.evaluate('document.documentElement.scrollWidth > innerWidth + 1'):
                bad.append(f'{width} {name}: wider than the screen')
        page.goto(base + '?9#home')
        page.wait_for_timeout(3000)
        page.click('#now')
        page.wait_for_timeout(1200)
        page.locator('.t9 a').first.click()
        page.wait_for_timeout(5000)
        if not page.locator('#shelf canvas').count():
            bad.append(f'{width}: the reader did not show a lecture')
        page.close()
for name in ('robots.txt', 'llms.txt', 'llms-full.txt', '404.html', 'share.jpg', 'icon-32.png', 'icon-180.png'):
    if not os.path.exists(os.path.join(root, name)):
        bad.append('missing: ' + name)
print('\n'.join(bad) or 'Everything opened with no errors')
sys.exit(bool(bad))
