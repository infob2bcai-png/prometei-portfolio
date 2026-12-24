"""Apply a bounded typography and contact change to public HTML."""
from html.parser import HTMLParser
import re

EMAIL = "petrovalex0182@gmail.com"
ASSET = "/prometei-compact.css"


class PublicPage(HTMLParser):
    def __init__(self, content):
        super().__init__(convert_charrefs=False)
        self.starts = [0] + [match.end() for match in re.finditer(r"\n", content)]
        self.lang = ""
        self.body = None
        self.end_head = None
        self.end_body = None
        self.end_footer = None
        self.template_depth = 0
        self.feed(content)

    def position(self):
        line, column = self.getpos()
        return self.starts[line - 1] + column

    def handle_starttag(self, tag, attrs):
        if tag == "template":
            self.template_depth += 1
        if self.template_depth:
            return
        if tag == "html":
            self.lang = dict(attrs).get("lang") or ""
        if tag == "body" and self.body is None:
            self.body = self.position() + len(self.get_starttag_text()) - 1

    def handle_endtag(self, tag):
        if tag == "template":
            self.template_depth = max(0, self.template_depth - 1)
        if self.template_depth:
            return
        if tag == "head":
            self.end_head = self.position()
        if tag == "body":
            self.end_body = self.position()
        if tag == "footer":
            self.end_footer = self.position()


def compact_page(content):
    if 'data-prometei-compact' in content:
        return content
    page = PublicPage(content)
    if page.body is None:
        return content
    head = page.end_head if page.end_head is not None else page.body + 1
    footer = page.end_footer if page.end_footer is not None else page.end_body
    if footer is None:
        footer = len(content)
    label = "Почта" if page.lang.lower().startswith("ru") else "Email"
    contact = f'\n<p class="prometei-public-contact"><span>{label}</span> <a href="mailto:{EMAIL}">{EMAIL}</a></p>\n'
    contact_start = footer - (len(content[:footer]) - len(content[:footer].rstrip(" \t")))
    if content[contact_start - 1:contact_start] == "\n":
        footer = contact_start
        contact = contact.lstrip("\n")
    edits = [(head, f'\n<link rel="stylesheet" href="{ASSET}">\n'), (page.body, ' data-prometei-compact'),
             (footer, contact)]
    for offset, insertion in sorted(edits, reverse=True):
        content = content[:offset] + insertion + content[offset:]
    return content
