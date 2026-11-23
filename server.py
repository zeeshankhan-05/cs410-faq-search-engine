"""Minimal local web interface; uses Python's standard library only."""

from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import argparse
from urllib.parse import parse_qs, urlsplit

from search import FAQSearch, load_faqs

ENGINE = FAQSearch(load_faqs())


def render_page(query="", method="bm25"):
    query = query.strip()
    hits = ENGINE.search(query, method) if query else []
    cards = "".join(
        f'<article><h3>{escape(hit["question"])}</h3>'
        f'<p>{escape(hit["answer"])}</p>'
        f'<div class="meta">Score: {hit["score"]:.4f} | '
        f'<a href="{escape(hit["source"], quote=True)}" target="_blank" rel="noopener noreferrer">Official Python FAQ</a></div>'
        f'</article>' for hit in hits
    )
    if query and not hits:
        cards = '<p>No matching FAQs found. Try different keywords.</p>'
    elif not query:
        cards = '<p class="hint">Try: "How do I fix an UnboundLocalError?" or "convert text to number"</p>'

    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>FAQ / Q&A Search Engine</title>
<style>
body {{ font-family: system-ui, sans-serif; background:#f4f6fb; color:#1f2a37; margin:0; }}
main {{ max-width:860px; margin:55px auto; padding:0 18px; }}
h1 {{ font-size:2rem; margin-bottom:6px; }}
.subtitle,.hint {{ color:#536273; }}
form {{ background:white; border:1px solid #dce2ea; border-radius:12px; padding:18px; display:flex; flex-wrap:wrap; gap:12px; margin:22px 0; }}
input {{ flex:1 1 260px; min-width:0; width:100%; box-sizing:border-box; padding:12px; font-size:1rem; border:1px solid #abb6c7; border-radius:7px; }}
select,button {{ padding:12px; font-size:1rem; border-radius:7px; }}
button {{ border:0; background:#245ac7; color:white; cursor:pointer; }}
article {{ background:white; border:1px solid #dce2ea; border-radius:12px; margin:13px 0; padding:20px; }}
article h3 {{ margin:0 0 9px; font-size:1.05rem; }}
article p {{ line-height:1.6; margin:0 0 12px; overflow-wrap:anywhere; }}
.meta {{ font-size:.85rem; color:#64748b; }}
a {{ color:#245ac7; }}
</style></head>
<body><main><h1>FAQ / Q&A Search Engine</h1>
<p class="subtitle">CS 410 course project | {len(ENGINE.documents)} Python FAQ entries | TF-IDF vs. BM25</p>
<form method="get" action="/">
<input type="search" name="q" aria-label="Search question" placeholder="Ask a Python question..." value="{escape(query, quote=True)}">
<select name="method" aria-label="Ranking method">
<option value="bm25"{' selected' if method == 'bm25' else ''}>BM25</option>
<option value="tfidf"{' selected' if method == 'tfidf' else ''}>TF-IDF</option>
</select><button type="submit">Search</button></form>
<h2>{'Results' if query else 'Get started'}</h2>{cards}
<p class="hint">Answers are short summaries of public Python documentation FAQs. Follow source links for full guidance.</p>
</main></body></html>'''


class SearchHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path)
        if path.path != "/":
            self.send_error(404)
            return
        params = parse_qs(path.query)
        query = params.get("q", [""])[0][:300]
        method = params.get("method", ["bm25"])[0]
        if method not in ("bm25", "tfidf"):
            method = "bm25"
        body = render_page(query, method).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), SearchHandler)
    print(f"Search interface at http://127.0.0.1:{server.server_port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
