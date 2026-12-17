"""Exercise the English service catalog on a local build or public Pages site."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import sys

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

if len(sys.argv)>1:
    url = sys.argv[1]
else:
    server = ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory='dist'))
    Thread(target=server.serve_forever,daemon=True).start()
    url = f'http://127.0.0.1:{server.server_port}/en/'

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(permissions=['clipboard-read','clipboard-write'],locale='en-US')
    page.set_default_timeout(6500)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(url+'?service=ai#request')
    page.click('#consent-reject')
    assert page.input_value('#service') == 'ai'
    assert page.locator('[data-title]').count()==17
    for card in page.locator('[data-title]').all():
        assert card.locator('dt').all_text_contents()==['Client Challenge','Our Solution','Technologies','What You Can Order']
        assert card.locator('.code').count()==1
        assert card.locator('.actions a').count()==2
        link=card.locator('[data-service]')
        link.evaluate('el=>el.click()')
        assert page.input_value('#service')==link.get_attribute('data-service')
        assert card.get_attribute('data-title') in page.inner_text('#reference')
    page.fill('#brief','Custom client portal')
    page.click('#copy')
    page.wait_for_function("document.querySelector('#status').textContent.startsWith('Copied')")
    assert 'Custom client portal' in page.evaluate('navigator.clipboard.readText()')
    for key in ['web','ai','architecture','software','digital','all']:
        page.locator(f'[data-filter="{key}"]').evaluate('el=>el.click()')
        assert page.locator('[data-group]:visible').count() >= (16 if key=='all' else 1)
    for query,match in [('property portal','Property search'),('chatbot','Policy search'),('zzz','No match')]:
        page.fill('#query',query)
        assert match in page.inner_text('#matches'),page.inner_text('#matches')
    for q,a in [('invoice','PDF'),('my parcel','tracking'),('return','30 days'),('unknown','No clear match')]:
        page.fill('#question',q)
        page.press('#question','Enter')
        assert a in page.inner_text('#answer')
    page.evaluate("document.querySelectorAll('details').forEach(e=>e.open=true)")
    for width in [320,390,768,1180,1440]:
        page.set_viewport_size(dict(width=width,height=820))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),width
    assert not errors, errors
    print('17 project cards, 5 service filters, order drafts, both search demos and responsive layouts passed')
    browser.close()
