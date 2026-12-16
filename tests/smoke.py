#!/usr/bin/env python3
"""Offline browser acceptance against the generated static output."""
import os, json, threading, functools, subprocess, sys
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dist"
SCREEN=ROOT/"qa/screenshots"
SCREEN.mkdir(parents=True,exist_ok=True)
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        if self.path.startswith("/api/locale"):
            self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Cache-Control","no-store");self.end_headers();self.wfile.write(b'{"country":"US"}');return
        super().do_GET()
srv=ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Handler,directory=str(OUT)))
threading.Thread(target=srv.serve_forever,daemon=True).start()
BASE=f"http://127.0.0.1:{srv.server_port}"
results=[];errs=[]
def check(name, cond):
    results.append({"test":name,"status":"PASS" if cond else "FAIL"})
    if not cond: raise AssertionError(name)
slugs=["b2b","design","healthcare","beauty","real-estate"]
with sync_playwright() as p:
    chromium_path=os.getenv("CHROMIUM_PATH","/usr/bin/chromium")
    options={"executable_path":chromium_path} if Path(chromium_path).is_file() else {}
    browser=p.chromium.launch(headless=True,args=["--no-sandbox"],**options)
    for language in ["en","ru"]:
        for width,height,key in [(1440,1000,"desktop"),(390,844,"mobile"),(320,740,"small")]:
            ctx=browser.new_context(viewport={"width":width,"height":height},locale="en-US" if language=="en" else "ru-RU")
            ctx.route("https://**/*",lambda route: route.abort())
            page=ctx.new_page()
            page.on("pageerror",lambda e: errs.append(str(e)))
            for slug in slugs:
                page.goto(f"{BASE}/{language}/{slug}/",wait_until="networkidle")
                check(f"{language}/{slug}/{key}: title",page.locator("h1").count()==1)
                check(f"{language}/{slug}/{key}: no horizontal overflow",page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"))
                check(f"{language}/{slug}/{key}: local images",page.evaluate("Array.from(document.images).filter(i=>i.loading!=='lazy').every(i=>i.complete&&i.naturalWidth>0)"))
                if page.locator("#consent").is_visible():
                    check(f"{language}/{key}: analytics not loaded",page.locator("#prometei-analytics").count()==0)
                    page.locator("#consent-reject").click()
                if key=="desktop" or key=="mobile":
                    page.screenshot(path=str(SCREEN/f"{slug}-{language}-{key}.png"),full_page=True)
                if slug=="b2b":
                    page.locator("#b2b-form button[type=submit]").click()
                    check(f"{language}/{slug}/{key}: brief",page.locator("#b2b-result").is_visible())
                elif slug=="design":
                    for v in ["b","c","a"]:
                        page.locator(f"[data-variant={v}]").click()
                        check(f"{language}/{slug}/{key}: concept {v}",page.locator("#concept").evaluate(f"e=>e.classList.contains('concept-{v}')"))
                    page.locator("#save-concept").click()
                    check(f"{language}/{slug}/{key}: save concept",page.locator("#design-result").is_visible())
                elif slug in ["healthcare","beauty"]:
                    page.locator("select[name=provider]").select_option("TEST 2")
                    check(f"{language}/{slug}/{key}: unavailable slot",page.locator(".slot:disabled").count()==1)
                    page.locator(".slot:not(:disabled)").first.click()
                    if slug=="beauty":
                        page.locator("select[name=currency]").select_option("RUB")
                        check(f"{language}/{slug}/{key}: currency",page.locator("#booking-price").inner_text()!="")
                    page.locator("#booking-form button[type=submit]").click()
                    check(f"{language}/{slug}/{key}: confirmation",page.locator("#booking-result").is_visible())
                elif slug=="real-estate":
                    page.locator("select[name=kind]").select_option("villa")
                    check(f"{language}/{slug}/{key}: filter",page.locator(".listing").count()==1)
                    page.locator(".listing button").click()
                    check(f"{language}/{slug}/{key}: viewing",page.locator("#property-result").is_visible())
                    page.locator("select[name=kind]").select_option("all")
                    check(f"{language}/{slug}/{key}: reset filter",page.locator(".listing").count()==2)
            ctx.close()
    ctx=browser.new_context(viewport={"width":390,"height":844},locale="ru-RU")
    page=ctx.new_page()
    page.goto(f"{BASE}/en/b2b/",wait_until="networkidle")
    check("locale suggestion on English page for Russian browser",page.locator("#locale-suggestion").is_visible())
    page.locator("#locale-go").click()
    check("explicit locale switch",page.url.endswith("/ru/b2b/"))
    page.locator("#consent-reject").click()
    page.goto(f"{BASE}/ru/beauty/",wait_until="networkidle")
    check("consent persists",not page.locator("#consent").is_visible())
    page.locator("[data-consent-open]").first.click()
    check("settings can be reopened",page.locator("#consent-detail").is_visible())
    page.locator("#allow-analytics").check()
    page.locator("#consent-save").click()
    check("analytics disabled without deployment token",page.locator("#prometei-analytics").count()==0)
    page.locator("[data-consent-open]").first.click()
    page.locator("#consent-reject").click()
    check("consent can be revoked",page.evaluate("localStorage.getItem('prometei_portfolio_consent_v1')")=="reject")
    page.goto(f"{BASE}/ru/privacy/",wait_until="networkidle")
    check("privacy page accessible after refusal",page.locator("main h1").count()==1)
    page.goto(f"{BASE}/en/",wait_until="networkidle")
    check("portfolio index lists all five demos",page.locator(".hub-card").count()==5)
    check("featured design studio",page.locator(".studio-shot").get_attribute("href")=="https://prometeidesign.pages.dev/?lang=en")
    check("published work links",page.locator(".published").count()==9)
    page.screenshot(path=str(SCREEN/"hub-desktop-mobile.png"),full_page=True)
    ctx.close();browser.close()
check("no JavaScript page errors",not errs)
path=ROOT/"qa/results.json";path.write_text(json.dumps({"base":"local test server; country endpoint simulated","tests":results,"js_errors":errs},indent=2),encoding="utf-8")
print(f"{len(results)} checks passed; screenshots {len(list(SCREEN.glob('*.png')))}")
srv.shutdown()
