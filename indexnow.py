#!/usr/bin/env python3
"""Tell IndexNow engines (Bing, Yandex, Seznam, Naver, Yep) about pages added or changed.
Usage:
  python3 indexnow.py --since-commit SHA   send only URLs that are new in sitemap.xml or whose lastmod changed since that commit
  python3 indexnow.py [days]               send URLs whose sitemap lastmod is within the last N days (default 1)
Sending the same unchanged URLs again and again can make Bing slow down its crawling, so the workflow uses --since-commit.
Google does not use IndexNow. Use Search Console for Google."""
import re, sys, json, datetime, subprocess, urllib.request
KEY = "928c6049ea744db9b5ba1b0107d3710f"
HOST = "b2b.gujaratbio.com"
PAT = r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>"
now = dict(re.findall(PAT, open("sitemap.xml", encoding="utf-8").read()))
if len(sys.argv) > 2 and sys.argv[1] == "--since-commit":
    old_xml = subprocess.run(["git", "show", sys.argv[2] + ":sitemap.xml"], capture_output=True, text=True)
    if old_xml.returncode == 0:
        old = dict(re.findall(PAT, old_xml.stdout))
        urls = [u for u, d in now.items() if old.get(u) != d]
        print(f"{len(urls)} URLs new or changed since {sys.argv[2][:8]}")
    else:
        since = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
        urls = [u for u, d in now.items() if d >= since]
        print(f"Commit {sys.argv[2][:8]} not found; {len(urls)} URLs changed since {since}")
else:
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    since = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
    urls = [u for u, d in now.items() if d >= since]
    print(f"{len(urls)} URLs changed since {since}")
if not urls: sys.exit(0)
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls[:9000]}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
try:
    print("IndexNow answered", urllib.request.urlopen(req, timeout=30).status)
except Exception as e:
    print("IndexNow error:", e); sys.exit(1)
