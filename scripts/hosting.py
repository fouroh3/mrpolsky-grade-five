"""Apache .htaccess for GoDaddy: force https and the bare host, 301 the old site's URLs
(content/redirects.json, owned by the old-URL inventory), keep private files 404, and serve /404.html.

A redirect is written only when its target page is published in this build (or is an old file
that still lives on the server), so a visitor is never sent to a page that isn't live yet."""
import json
import re
from urllib.parse import unquote

def rx(path):
    """Apache regex for one decoded URL-path (RewriteRule matches the decoded path, no leading slash)."""
    return '"^' + re.sub(r'([.^$*+?()\[\]{}|\\"])', r'\\\1', unquote(path)) + '$"'

def htaccess(root, host, published):
    data = json.loads((root / 'content/redirects.json').read_text())
    published = set(published)
    lines = ['Options -Indexes', 'ErrorDocument 404 /404.html', '<IfModule mod_rewrite.c>', 'RewriteEngine On',
             '# One address for every page: https and the bare host',
             'RewriteCond %{HTTPS} off [OR]', f'RewriteCond %{{HTTP_HOST}} !^{re.escape(host)}$ [NC]',
             f'RewriteRule ^(.*)$ https://{host}/$1 [R=301,L,NE]',
             '# Private files from the old site stay gone']
    lines += [f'RewriteRule {rx(g)} - [R=404,L]' for g in data.get('gone', [])]
    lines.append('# Old site addresses (content/redirects.json)')
    written = skipped = 0
    for r in data['redirects']:
        to = r['to'].lstrip('/')
        page = unquote(to.split('#')[0])
        if page.endswith(('.html', '/')) and page not in published and page != 'index.html':
            skipped += 1
            continue
        target = '/' if page == 'index.html' else '/' + to
        lines.append(f'RewriteRule {rx(r["from"].lstrip("/"))} {target} [R=301,L,NE]')
        written += 1
    lines.append('</IfModule>')
    lines += ['<IfModule mod_headers.c>', 'Header always set X-Content-Type-Options "nosniff"',
              'Header always set Referrer-Policy "strict-origin-when-cross-origin"', '</IfModule>']
    return '\n'.join(lines) + '\n', written, skipped
