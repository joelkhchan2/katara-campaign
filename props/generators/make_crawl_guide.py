"""Session 3 Crawl Guide (DM only): the five houses, five rooms each, two traps, flavor rooms.
Printed straight from the companion's crawl sections (companion/crawls5.py), so the print copy and the
companion can never disagree. Only the floor plans are kept as pictures; the storybook shows the rest.
Run from the repo root: python3 -I props/generators/make_crawl_guide.py
Outputs props/session-3/crawl-guide.html; render with props/generators/render_html_pdf.js (--bg)."""
import os, re, sys
G = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(G, 'companion'))
import crawls5

CSS = '''@page{size:Letter;margin:.45in}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#111}
body{font:9.4pt/1.35 Georgia,"Times New Roman",serif}
.cover h1{font:800 22pt Georgia,serif;margin:0 0 2px;border-bottom:3px solid #111;padding-bottom:2px}
.sec{break-before:page}.sec:first-of-type{break-before:auto}
.sec>h2{font:800 15pt Georgia,serif;margin:0 0 4px;border-bottom:3px solid #111;padding-bottom:2px}
h3{font:800 10.5pt system-ui,Arial,sans-serif;margin:9px 0 3px;border-bottom:1.5px solid #111;padding-bottom:1px;break-after:avoid}
h4{font:700 9.6pt system-ui,Arial,sans-serif;margin:6px 0 2px;break-after:avoid}
p{margin:2px 0 4px}ul,ol{margin:2px 0 4px 16px;padding:0}li{margin:1px 0}
.tag{font:600 7.5pt system-ui,sans-serif;border:1px solid #777;border-radius:8px;padding:0 5px;color:#444;margin-left:4px}
table{border-collapse:collapse;width:100%;margin:3px 0 5px;font-size:8.6pt;break-inside:auto}tr{break-inside:avoid}
td,th{border:1px solid #888;padding:2px 5px;text-align:left;vertical-align:top}th{background:#eee;font:700 8pt system-ui,sans-serif}
.read{font-style:italic;border-left:3px solid #111;padding:3px 8px;margin:4px 0;background:#f6f6f6;break-inside:avoid}
.read b{font-style:normal;display:block;font:700 8pt system-ui,sans-serif;letter-spacing:.05em}
.dm,.rules,.npc,.dial,.branch,.hints{border:1px solid #999;padding:3px 8px;margin:4px 0;break-inside:avoid}
.dm::before{content:attr(data-l);display:block;font:700 7pt system-ui,sans-serif;letter-spacing:.1em;color:#555}
.npc h4{margin-top:0}.small{font-size:8.4pt}
figure{margin:4px 0;break-inside:avoid}figure img{display:block;max-width:100%;max-height:4.3in;margin:0 auto;border:1px solid #999}
figcaption{font:italic 8pt Georgia,serif;color:#444;text-align:center}
a{color:#111;text-decoration:none}'''


def printable(h):
    h = re.sub(r'<details class="sec" id="[^"]*"[^>]*><summary><span>(.*?)</span>.*?</summary><div class="inner">', r'<div class="sec"><h2>\1</h2>', h, flags=re.S)
    h = h.replace('</div></details>', '</div>')
    # keep only the floor plans as pictures
    h = re.sub(r'<figure class="pic[^"]*">(?:(?!</figure>).)*?alt="(?![^"]*(?:[Ff]loor plan|H\d-))[^"]*".*?</figure>', '', h, flags=re.S)
    h = re.sub(r'<figure class="pic[^"]*"><div class="dm".*?</figure>', '', h, flags=re.S)
    h = re.sub(r'<div class="scroll">(.*?)</div>', r'\1', h, flags=re.S)
    return h


def build():
    cover = ('<div class="cover"><h1>Session 3 Crawl Guide</h1><p><i>DM only. The five houses, printed from the companion. '
             'Run the chosen house from the Storybook; this is the paper backup. Traps are DC 12 saves; Trap 2 is cut first if you run long.</i></p></div>')
    body = cover + printable(crawls5.PARTS)
    return '<!doctype html><html><head><meta charset="utf-8"><title>Session 3 Crawl Guide</title><style>' + CSS + '</style></head><body>' + body + '</body></html>'


if __name__ == '__main__':
    open('props/session-3/crawl-guide.html', 'w').write(build())
    print('ok')
