#!/usr/bin/env python3
"""Usage: python3 set-site-url.py https://yourname.github.io/your-repo   (no trailing slash)
Replaces the placeholder address in every page, the sitemap and robots.txt."""
import sys,os
new=sys.argv[1].rstrip('/');old='https://YOUR-USERNAME.github.io/YOUR-REPO'
n=0
for r,_,fs in os.walk('.'):
    for f in fs:
        if f.endswith(('.html','.xml','.txt','.webmanifest')):
            p=os.path.join(r,f);s=open(p,encoding='utf-8').read()
            if old in s:open(p,'w',encoding='utf-8').write(s.replace(old,new));n+=1
print('Updated',n,'files')
