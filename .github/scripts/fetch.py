import glob, os, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'

def get(u):
    req = urllib.request.Request(u, headers={'User-Agent': UA, 'Referer': 'https://automoto.ua/'})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()

def one(job):
    dest, url = job
    path = os.path.join('incoming', dest)
    if os.path.exists(path):
        return f'SKIP {dest}'
    cands = [url]
    if 'cdn.automoto.ua' in url and url.endswith('-xxl.avif'):
        b = url[:-len('-xxl.avif')]
        cands = [url, b + '-xxl.jpg', b + '-xl.avif', b + '-xl.jpg']
    for attempt in range(2):
        for u in cands:
            try:
                data = get(u)
                if data:
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    open(path, 'wb').write(data)
                    return f'OK {dest} <- {u.rsplit("-", 1)[-1]}'
            except Exception as e:
                last = f'{u.rsplit("-", 1)[-1]}: {e}'
    with open('incoming/FAILED.txt', 'a') as f:
        f.write(f'{dest} {url}\n')
    return f'FAIL {dest} ({last})'

jobs = []
for f in sorted(glob.glob('fetch/*.txt')):
    for line in open(f):
        p = line.split()
        if len(p) == 2:
            jobs.append(tuple(p))
os.makedirs('incoming', exist_ok=True)
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(one, jobs):
        print(r, flush=True)
for f in glob.glob('fetch/*.txt'):
    subprocess.run(['git', 'mv', f, f + '.done'], check=True)
