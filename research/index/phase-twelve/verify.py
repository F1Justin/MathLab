"""Verify the checkout or a pinned earlier edition, optionally including the public archives."""
import argparse
import hashlib
import http.client
import io
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
REPO = 'https://github.com/F1Justin/MathLab'
HASH = hashlib.sha256


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(b):
    return HASH(b).hexdigest()


def fetch(url, fallback=None):
    # Retry transient failures only. Verify the bytes after download, outside this loop.
    for attempt, address in enumerate((url, fallback or url, url)):
        request = urllib.request.Request(address, headers={'User-Agent': 'MathLab-verification/1.0'})
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                return response.read()
        except (urllib.error.URLError, TimeoutError, ConnectionError,
                http.client.IncompleteRead) as exc:
            if attempt == 2 or (isinstance(exc, urllib.error.HTTPError)
                                and exc.code not in (408, 500, 502, 503, 504)):
                raise
            print('Retrying', url, 'after', str(exc))
            time.sleep(2**attempt)


def parse_sums(b):
    items = {}
    for line in b.decode().splitlines():
        hexdigest, name = line.split('  ', 1)
        require(re.fullmatch('[0-9a-f]{64}', hexdigest) and name not in items, line)
        items[name] = hexdigest
    return items


def check(folder, live, version=None):
    ed = json.loads((folder/'release.json').read_text())
    slug = ed['edition']
    require(re.fullmatch('[a-z0-9-]+', slug) and slug == folder.name, slug)
    root = BASE/'papers'/'editions'/slug
    commit = None
    if version and version != ed['version']:
        require(re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', version), 'Version number')
        ed = json.loads((folder/f'release-{version}.json').read_text())
        require(ed['edition'] == slug and ed['version'] == version, 'Older edition')
        commit = ed['github']['commit']
        require(re.fullmatch(r'[0-9a-f]{40}', commit), 'Pinned commit')

    def read(name):
        if commit is None:
            return (root/name).read_bytes()
        # Read the public tree without changing the checkout or using its build products.
        return subprocess.check_output(
            ['git', 'show', f'{commit}:papers/editions/{slug}/{name}'], cwd=BASE)

    def lean_text(name):
        return read('lean/'+name).decode()

    assets = ed['files']
    wanted = {slug+'.tex', slug+'.pdf', slug+'-source.zip', slug+'-reproduction.zip',
              'citations.bib', 'SHA256SUMS'}
    require(wanted == set(assets), slug)
    data = {name: read(name) for name in assets}
    for name, actual in data.items():
        require(assets[name] == {'bytes': len(actual), 'sha256': digest(actual)}, name)
    require(parse_sums(data['SHA256SUMS']) ==
            {k: digest(b) for k, b in data.items() if k != 'SHA256SUMS'}, 'outer manifest')
    with zipfile.ZipFile(io.BytesIO(data[slug+'-source.zip'])) as z:
        require(z.namelist() == [slug+'.tex'] and z.read(slug+'.tex') == data[slug+'.tex'],
                'single-file source')
    with zipfile.ZipFile(io.BytesIO(data[slug+'-reproduction.zip'])) as z:
        names = z.namelist()
        manifest = parse_sums(z.read('SHA256SUMS'))
        require(set(names) == set(manifest) | {'SHA256SUMS'} and len(names) == len(set(names)),
                'reproduction manifest')
        for name, sha in manifest.items():
            require((name in {'README.md', 'citations.bib'} or name.startswith('lean/'))
                    and '..' not in Path(name).parts and ':' not in name, name)
            b = z.read(name)
            require(sha == digest(b) and b == read(name), name)
    log = lean_text('logs/build.log')
    targets = lean_text('Axioms.txt').splitlines()
    modules = lean_text('Modules.txt').splitlines()
    require(len(modules) == len(set(modules)) == ed['verification']['modules'], 'modules')
    require(len(targets) == len(set(targets)) == ed['verification']['targets'], 'declarations')
    for module in modules:
        require(re.fullmatch(r'[A-Za-z0-9_]+(?:/[A-Za-z0-9_]+)*', module), module)
        name = module+'.lean'
        require(digest(read('lean/'+name))+' '+name in log, name)
    for target in targets:
        require("'"+target+"' depends on axioms:" in log or
                "'"+target+"' does not depend on any axioms" in log, target)
    require('Build completed successfully' in lean_text('logs/lake.log'), 'Lake')
    kernels = ed['verification']['kernels']
    require(kernels in (0, 1, 6) and
            log.count('kernel accepts the solution') == kernels, 'kernel replay')
    require(f'Verified {len(modules)} modules and {len(targets)} axiom reports.' in log,
            'clean build')
    extra = ed['verification'].get('additional_replay')
    if extra:
        require(extra['log'] == 'lean/logs/recheck.log' and extra['kernels'] == 6,
                'additional replay record')
        replay = lean_text('logs/recheck.log')
        fingerprint = extra['export_sha256']
        require(re.fullmatch('[0-9a-f]{64}', fingerprint), 'export digest')
        stamp = fingerprint+' proof.ndjson'
        require(stamp in log.splitlines(), 'original proof export')
        require(extra['mode'] == 'one-command' and replay.splitlines().count(stamp) == 1
                and replay.endswith('exit=0\n'), 'complete replay')
        expected = ['Lean default', 'Lean paranoid', 'lean4lean', 'nanoda', 'con-leche', 'con-ron']
        for name in expected:
            require(name+' kernel accepts the solution' in replay.splitlines(), name)
        require('kernel rejected' not in replay, 'checker rejection')
    hx = ed.get('hexagon')
    if hx:
        require(digest(data[slug+'.tex']).startswith(hx['source_sha256_prefix']), 'TeX digest')
    if hx and hx['status'] == 'public':
        version = hx['version']
        require(re.fullmatch(r'[0-9]{4}[.][0-9]{5}v[0-9]+', version), 'Hexagon version')
        require(hx['source_sha256'] == digest(data[slug+'.tex']), 'public TeX digest')
        if live:
            with zipfile.ZipFile(io.BytesIO(fetch('https://hexagonmath.org/src/'+version))) as z:
                require(z.namelist() == [slug+'.tex'] and z.read(slug+'.tex') == data[slug+'.tex'],
                        'Hexagon TeX')
            require(digest(fetch('https://hexagonmath.org/pdf/'+version)) == hx['pdf_sha256'],
                    'Hexagon PDF')
            print('Hexagon', version, 'TeX and PDF verified')
    if live:
        require('github' in ed and 'zenodo' in ed, 'This checkout predates the release receipts')
        tag = ed['github']['tag']
        require(tag == slug+'-v'+ed['version'], tag)
        record = ed['zenodo']['record']
        require(record.isdigit(), record)
        zen = 'https://zenodo.org/api/records/'+record
        metadata = json.loads(fetch(zen))
        require(metadata['doi'] == ed['zenodo']['doi'] and
                metadata['metadata']['title'] == ed['title'] and
                metadata['metadata']['version'] == ed['version'], 'Zenodo metadata')
        if 'conceptrecid' in ed['zenodo']:
            require(str(metadata['conceptrecid']) == str(ed['zenodo']['conceptrecid']),
                    'Zenodo work identifier')
        require({f['key'] for f in metadata['files']} == wanted, 'Zenodo filenames')
        doi = json.loads(fetch('https://api.datacite.org/dois/'+ed['zenodo']['doi']))
        require(doi['data']['attributes']['state'] == 'findable', 'DataCite')
        for k, content in data.items():
            require(fetch(REPO+'/releases/download/'+tag+'/'+k) == content, 'GitHub '+k)
            direct = 'https://zenodo.org/records/'+record+'/files/'+k+'?download=1'
            require(fetch(direct, zen+'/files/'+k+'/content') == content, 'Zenodo '+k)
            print('GitHub and Zenodo', k, digest(content))
    where = 'both public archives' if live else ('commit '+commit if commit else 'the checkout')
    print(slug, ed['version'], 'verified against', where)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edition', nargs='+')
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--version', help='Check a recorded version such as 1.0.0 '
                        '(older versions require local Git history)')
    args = parser.parse_args()
    for key in args.edition:
        require(re.fullmatch('[a-z0-9-]+', key), key)
        check(HERE.parent/key, args.live, args.version)
