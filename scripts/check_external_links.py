#!/usr/bin/env python3
"""Check every outside link in content/ and report the dead, redirected and suspicious ones.

Run where the internet is open:  python3 scripts/check_external_links.py [report.json]
Each link lists the unit and item that uses it, so a fix can be made at the source.
"""
import json, re, sys, glob, urllib.request, urllib.parse, urllib.error, concurrent.futures as cf, ssl
from collections import Counter

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
SKIP = re.compile(r'w3\.org|schema\.org|gradefive\.mrpolsky\.com|ytimg\.com')
SOFT = re.compile(r'decommission|page (was )?not found|no longer (available|exists)|\b404\b|has moved|has been removed|retired', re.I)

def walk(o, where, out):
    if isinstance(o, dict):
        t = o.get('title') or o.get('name') or where
        for v in o.values():
            if isinstance(v, str):
                for u in re.findall(r'https?://[^\s"\'<>\\)]+', v):
                    out.append((u.rstrip('.,;'), where, str(t)[:70]))
            else:
                walk(v, where, out)
    elif isinstance(o, list):
        for v in o:
            walk(v, where, out)

def collect():
    found = {}
    for f in sorted(glob.glob('content/units/*.json') + glob.glob('content/*.json')):
        out = []
        walk(json.load(open(f)), f.split('/')[-1][:-5], out)
        for u, w, t in out:
            if not SKIP.search(u):
                found.setdefault(u, []).append(f'{w}: {t}')
    return found

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,*/*;q=0.8', 'Accept-Language': 'en-CA,en;q=0.9'})
    return urllib.request.urlopen(req, timeout=20, context=ssl.create_default_context())

def check(url):
    res = {'url': url}
    try:
        if 'youtube.com/watch' in url or 'youtu.be/' in url:
            r = fetch('https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(url, safe=''))
            res.update(status=r.status, final=url, kind='ok')
            return res
        r = fetch(url)
        final = r.geturl()
        body = r.read(60000).decode('utf-8', 'ignore') if 'html' in (r.headers.get('content-type') or '') else ''
        title = (re.search(r'<title[^>]*>(.*?)</title>', body, re.S | re.I) or [None, ''])[1].strip()[:90]
        res.update(status=r.status, final=final, title=title)
        u0, u1 = urllib.parse.urlparse(url), urllib.parse.urlparse(final)
        if SOFT.search(title) or SOFT.search(final):
            res['kind'] = 'soft404'
        elif u0.netloc.replace('www.', '') != u1.netloc.replace('www.', ''):
            res['kind'] = 'moved-host'
        elif len(u0.path.strip('/')) > 8 and u1.path.strip('/') in ('', 'en', 'index.html', 'home'):
            res['kind'] = 'redirect-to-home'
        elif u0.path.rstrip('/') != u1.path.rstrip('/'):
            res['kind'] = 'moved'
        else:
            res['kind'] = 'ok'
    except urllib.error.HTTPError as e:
        res.update(status=e.code, kind='blocked' if e.code in (401, 403, 429, 999) else 'bad')
    except Exception as e:
        res.update(status=0, kind='error', error=str(e)[:100])
    return res

if __name__ == '__main__':
    found = collect()
    print(f'{len(found)} outside links', flush=True)
    with cf.ThreadPoolExecutor(12) as ex:
        results = list(ex.map(check, sorted(found)))
    for r in results:
        r['used_in'] = found[r['url']][:4]
    json.dump(results, open(sys.argv[1] if len(sys.argv) > 1 else 'link-report.json', 'w'), indent=1, ensure_ascii=False)
    print(Counter(r['kind'] for r in results))
    for k in ('bad', 'error', 'soft404', 'redirect-to-home', 'moved-host', 'moved', 'blocked'):
        for r in results:
            if r['kind'] == k:
                print(f"LINK {k.upper()} {r['status']} {r['url']} -> {r.get('final', r.get('error', ''))} | {r.get('title', '')} | {r['used_in'][0]}", flush=True)
