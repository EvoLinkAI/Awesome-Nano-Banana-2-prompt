#!/usr/bin/env python3
"""Run Nano Banana 3 image jobs through the EvoLink API (no third-party packages).

Usage:
    python3 scripts/nb3.py --env .env jobs.json [job_id ...]
    python3 scripts/nb3.py cost                      # total of the ledger in the current folder

jobs.json is a list of jobs. Jobs with the same `stage` (default 1) run in parallel, 6 at a time;
stages run in order, so a job can use an earlier stage's output as a reference. Paths are relative to the folder that
holds jobs.json. A job whose `out` file already exists is skipped, so re-running is free.

    {"id": "hero", "out": "src/hero.png", "prompt": "...",
     "refs": ["src/product.png"],          # optional reference images (uploaded first)
     "size": "3:4", "quality": "2K",       # size: auto | 1:1 | 3:4 | 4:5 | 9:16 | 16:9 ...
     "background": "opaque"}               # auto | transparent | opaque

Every finished task is appended to evolink-tasks.jsonl next to jobs.json (task id, usage, cost).
"""
import argparse, json, os, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = os.environ.get('EVOLINK_API_BASE', 'https://api.evolink.ai')
FILES = os.environ.get('EVOLINK_FILES_BASE', 'https://files-api.evolink.ai')
MODEL = os.environ.get('EVOLINK_IMAGE_MODEL', 'gemini-nano-banana-3')


def load_env(path):
    if path and os.path.exists(path):
        for line in open(path, encoding='utf-8'):
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, v = line.split('=', 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))
    key = os.environ.get('EVOLINK_API_KEY')
    if not key:
        sys.exit('EVOLINK_API_KEY is not set (pass --env <file> or export it).')
    return key


def req(key, method, url, body=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=method,
                               headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=120) as f:
        return json.loads(f.read())


_uploads = {}


def upload(key, path):
    """files-api sits behind Cloudflare, which rejects some non-curl clients, so uploads use curl."""
    path = os.path.abspath(path)
    if path not in _uploads:
        mime = 'image/png' if path.lower().endswith('.png') else 'image/jpeg'
        out = subprocess.run(['curl', '-sS', '-m', '300', '-H', 'Authorization: Bearer ' + key,
                              '-F', f'file=@{path};type={mime}', FILES + '/api/v1/files/upload/stream'],
                             capture_output=True, text=True).stdout
        d = json.loads(out)
        d = d.get('data', d)
        url = d.get('file_url') or d.get('download_url')
        if not url:
            raise RuntimeError('upload failed: ' + out[:300])
        _uploads[path] = url
    return _uploads[path]


def run(key, root, job):
    out = os.path.join(root, job['out'])
    if os.path.exists(out):
        return job['id'], 'skip (exists)'
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    body = {'model': MODEL, 'prompt': job['prompt'], 'size': job.get('size', '3:4'),
            'quality': job.get('quality', '2K'), 'background': job.get('background', 'auto')}
    refs = [upload(key, os.path.join(root, r)) for r in job.get('refs', [])]
    if refs:
        body['image_urls'] = refs
    t0 = time.time()
    err = ''
    for attempt in range(3):
        try:
            tid = req(key, 'POST', API + '/v1/images/generations', body)['id']
            while True:
                time.sleep(4)
                t = req(key, 'GET', f'{API}/v1/tasks/{tid}')
                if t['status'] in ('completed', 'succeeded', 'success'):
                    break
                if t['status'] in ('failed', 'cancelled', 'canceled'):
                    raise RuntimeError(f"{tid} {t['status']} {json.dumps(t.get('error'))[:300]}")
            res = t.get('results') or []
            if not res:
                raise RuntimeError(f'{tid} returned no image')
            for i, u in enumerate(res):  # result links expire: save them now
                p = out if i == 0 else out.replace('.png', f'-{i}.png')
                subprocess.run(['curl', '-sSL', '-m', '300', '-o', p, u], check=True)
            with open(os.path.join(root, 'evolink-tasks.jsonl'), 'a', encoding='utf-8') as f:
                f.write(json.dumps({'at': time.strftime('%F %T'), 'id': job['id'], 'task': tid, 'out': job['out'],
                                    'results': len(res), 'usage': t.get('usage'), 'sec': round(time.time() - t0),
                                    'refs': job.get('refs', []), 'prompt': job['prompt']}, ensure_ascii=False) + '\n')
            return job['id'], f'ok, {len(res)} image(s), {round(time.time() - t0)} s'
        except Exception as e:  # noqa: BLE001 - retry any transient failure twice
            err = str(e)
            time.sleep(5)
    return job['id'], 'FAILED ' + err[:300]


def cost(root='.'):
    p = os.path.join(root, 'evolink-tasks.jsonl')
    if not os.path.exists(p):
        sys.exit('no evolink-tasks.jsonl here')
    n, usd = 0, 0.0
    for line in open(p, encoding='utf-8'):
        d = json.loads(line)
        n += 1
        usd += ((d.get('usage') or {}).get('cost') or {}).get('usd', 0)
    print(f'{n} calls, ${usd:.2f}')


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'cost':
        return cost(sys.argv[2] if len(sys.argv) > 2 else '.')
    ap = argparse.ArgumentParser()
    ap.add_argument('--env', default='.env')
    ap.add_argument('jobs')
    ap.add_argument('only', nargs='*')
    a = ap.parse_args()
    key = load_env(a.env)
    root = os.path.dirname(os.path.abspath(a.jobs))
    jobs = [j for j in json.load(open(a.jobs, encoding='utf-8')) if not a.only or j['id'] in a.only]
    for stage in sorted({j.get('stage', 1) for j in jobs}):
        batch = [j for j in jobs if j.get('stage', 1) == stage]
        print(f'-- stage {stage}: {len(batch)} job(s)', flush=True)
        with ThreadPoolExecutor(6) as ex:
            for jid, msg in ex.map(lambda j: run(key, root, j), batch):
                print(jid, msg, flush=True)


if __name__ == '__main__':
    main()
