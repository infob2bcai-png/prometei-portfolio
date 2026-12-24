"""Check the new Russian homepage locally or on the published site."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import sys
import threading

from playwright.sync_api import expect, sync_playwright

root = Path(__file__).resolve().parents[1]
proof = root / "qa"
proof.mkdir(exist_ok=True)
target = sys.argv[1] if len(sys.argv) > 1 else None
label = sys.argv[2] if len(sys.argv) > 2 else "local"
browser_path = os.environ.get("CHROMIUM_PATH")
options = {"executable_path": browser_path} if browser_path else {}


class QuietServer(SimpleHTTPRequestHandler):
    def log_message(self, _format, *_args):
        pass


server = None
if target is None:
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietServer, directory=root / "dist"))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    target = f"http://127.0.0.1:{server.server_port}/ru/"

widths = (320, 390, 768, 1024, 1440)
results = []


def check_hover(control):
    colors = "(e) => [getComputedStyle(e).color, getComputedStyle(e).backgroundColor]"
    before = control.evaluate(colors)
    control.hover()
    assert control.evaluate("e => getComputedStyle(e).textDecorationLine") == "none"
    assert control.evaluate(colors) != before

try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(**options)
        version = browser.version
        for width in widths:
            context = browser.new_context(viewport={"width": width, "height": 950}, locale="ru-RU", color_scheme="light")
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            assert page.goto(target).ok
            expect(page.locator("#overview")).to_be_visible()
            assert not page.locator("#consent").is_visible()
            assert not page.evaluate("document.documentElement.scrollWidth > innerWidth")
            typography = page.locator("body").evaluate("""body => {
                const shown = [...body.querySelectorAll('h1,h2,h3,h4,p,ol li,button,dt,dd,select,a,span')]
                    .filter(e => e.getClientRects().length);
                return shown.filter(e => {
                    const css = getComputedStyle(e);
                    return css.fontWeight !== '400' || parseFloat(css.fontSize) > 16 || !css.fontFamily.includes('Verdana');
                }).map(e => e.textContent.trim().slice(0,40));
            }""")
            assert not typography, typography
            assert page.get_by_role("button", name="Найти проект").evaluate(
                "e => getComputedStyle(e).borderTopWidth === '0px' && getComputedStyle(e).boxShadow === 'none'"
            )
            assert page.locator(".r03-brand img").evaluate("e => e.getBoundingClientRect().width") == 24
            assert page.get_by_role("link", name="Сравнить сценарии").evaluate(
                "e => getComputedStyle(e).color === 'rgb(255, 255, 255)' && getComputedStyle(e).backgroundColor === 'rgb(36, 41, 44)'"
            )
            if width > 880:
                assert page.locator('a[href="#overview"].r03-nav-link').evaluate(
                    "e => getComputedStyle(e).backgroundColor === 'rgb(36, 41, 44)'"
                )
            if width in (390, 1440):
                page.screenshot(path=proof / f"{label}-overview-{width}.png", full_page=True)
            if width > 880:
                nav = page.locator('#r03-sidebar [href="#assistant"]')
                check_hover(nav)
                page.mouse.move(0, 0)
                check_hover(page.get_by_role("link", name="Открыть полный расчёт"))
                page.mouse.move(0, 0)
            page.locator("#r03-volume").select_option("500")
            expect(page.locator('[data-preview="integration"]')).to_have_text(re.compile(r"65\s*₽"))
            page.get_by_role("link", name="Сравнить сценарии").click()
            expect(page.locator("#audit")).to_be_visible()
            expect(page.locator('[data-tco-value="baseline-annual"]')).to_have_text(re.compile(r"1\s240\s000\s*₽"))
            expect(page.locator('[data-tco-value="integration-annual"]')).to_have_text(re.compile(r"1\s040\s000\s*₽"))
            expect(page.locator('[data-tco-value="replacement-payback"]')).to_have_text(re.compile(r"5,64\s*мес."))
            expect(page.locator('[data-tco-value="integration-hours"]')).to_have_text(re.compile(r"83,33\s*ч/мес."))
            if width in (390, 1440):
                page.screenshot(path=proof / f"{label}-audit-{width}.png", full_page=True)
            page.get_by_text("Изменить исходные данные", exact=True).click()
            page.locator('input[name="integration-realized"]').fill("0")
            expect(page.locator('[data-tco-value="integration-payback"]')).to_have_text("Не окупается")
            expect(page.locator('[data-tco-value="integration-hours"]')).to_have_text(re.compile(r"83,33\s*ч/мес."))
            expect(page.locator('[data-tco-value="replacement-payback"]')).to_have_text(re.compile(r"5,64\s*мес."))
            assert not page.evaluate("document.documentElement.scrollWidth > innerWidth")
            page.go_back()
            expect(page.locator("#overview")).to_be_visible()
            if width <= 880:
                page.get_by_role("button", name="Разделы").click()
                expect(page.locator("#r03-sidebar")).to_be_visible()
                expect(page.locator("#r03-menu")).to_have_attribute("aria-expanded", "true")
            page.locator("#r03-sidebar").get_by_role("link", name="Платформа и продукты").click()
            expect(page.locator("#products")).to_be_visible()
            page.get_by_role("link", name="Сотрудник продолжает").click()
            expect(page.locator("#step-3")).to_be_visible()
            expect(page.locator("#step-1")).to_be_hidden()
            if width in (390, 1440):
                page.screenshot(path=proof / f"{label}-products-{width}.png", full_page=True)
            page.keyboard.press("Control+k")
            expect(page.locator("#r03-dialog")).to_be_visible()
            page.locator("#r03-query").fill("ГеоРазум")
            page.locator("#r03-search-results").get_by_role("link", name="Аналитика и исследования").click()
            expect(page.locator("#analytics")).to_be_visible()
            assert not page.locator("#r03-dialog").is_visible()
            expect(page.locator("#analytics").get_by_role("link", name="Открыть матрицу")).to_have_attribute("href", re.compile(r"/market-cycle-matrix$"))
            page.get_by_role("button", name="Тёмная тема").click()
            page.reload()
            expect(page.locator("html")).to_have_attribute("data-r03-theme", "dark")
            expect(page.locator("#analytics")).to_be_visible()
            if width > 880:
                nav = page.locator('#r03-sidebar [href="#assistant"]')
                check_hover(nav)
                hover_fill = nav.evaluate("e => getComputedStyle(e).backgroundColor")
                page.mouse.move(0, 0)
                page.keyboard.press("Tab")
                nav.focus()
                assert nav.evaluate("e => getComputedStyle(e).textDecorationLine") == "none"
                assert nav.evaluate("e => e.matches(':focus-visible')")
                assert nav.evaluate("e => getComputedStyle(e).backgroundColor") != hover_fill
            if width == 1440:
                page.screenshot(path=proof / f"{label}-case-dark.png", full_page=True)
            assert not errors, errors
            page = context.new_page()
            assert page.goto(target + "#demos").ok
            expect(page.locator("#demos")).to_be_visible()
            assert len(page.locator("#work .r03-index-card").all()) == 9
            assert len(page.locator("#products .r03-product").all()) == 6
            context.close()
            results.append({"width": width, "audit": True, "flow": True, "search": True, "theme": True, "anchors": True})
        browser.close()
finally:
    if server:
        server.shutdown()
        server.server_close()

report = {"url": target, "version": version, "checks": results}
(proof / f"{label}-portfolio.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, ensure_ascii=False))
