# EchoRoots site source (not published: folders starting with _ are skipped by GitHub Pages)

Files:
- build.py        – generates every page (HTML) of echoroots.org
- skills_data.py  – the Skills articles (newest first). Add new articles at the TOP of the SKILLS list.
- bank_raw.json   – the 603 Shona proverbs (Tsumo Bank)

Rebuild after editing (from a clone of this repo):

    cd _src && ECHO_OUT=.. python3 build.py

This rewrites the .html files, proverbs.json, sitemap.xml and robots.txt in the repo root.
style.css, site.js and img/ are edited by hand.

Article rules:
- Original writing only. Never copy other sites, videos or posts.
- Practical, accurate, safe. No medical, legal or financial claims that need a professional; point to one instead.
- Every article ends with a cta to a real product id in PRODUCTS or a services anchor (websites, design, photo-video, training).
- slug: lowercase-with-dashes, unique. date: YYYY-MM-DD. mins: honest read time.
