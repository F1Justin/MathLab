"""Verify a release in the checkout, with optional anonymous checks of both public archives."""
import argparse
import hashlib
import io
import json
import re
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


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'MathLab-verification/1.0'})
    with urllib.request.urlopen(request, timeout=90) as response:
        return response.read()


def parse_sums(b):
    items = {}
    for line in b.decode().splitlines():
        hexdigest, name = line.split('  ', 1)
        require(re.fullmatch('[0-9a-f]{64}', hexdigest) and name not in items, line)
        items[name] = hexdigest
    return items


def check(folder, live):
    ed = json.loads((folder/'release.json').read_text())
    slug = ed['edition']
    require(re.fullmatch('[a-z0-9-]+', slug) and slug == folder.name, slug)
    root = BASE/'papers'/'editions'/slug
    assets = ed['files']
    wanted = {slug+'.tex', slug+'.pdf', slug+'-source.zip', slug+'-reproduction.zip',
              'citations.bib', 'SHA256SUMS'}
    require(wanted == set(assets), slug)
    data = {name: (root/name).read_bytes() for name in assets}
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
                    and '..' not in Path(name).parts, name)
            b = z.read(name)
            require(sha == digest(b) and b == (root/name).read_bytes(), name)
    lean = root/'lean'
    log = (lean/'logs'/'build.log').read_text()
    targets = (lean/'Axioms.txt').read_text().splitlines()
    modules = (lean/'Modules.txt').read_text().splitlines()
    require(len(modules) == len(set(modules)) == ed['verification']['modules'], 'modules')
    require(len(targets) == len(set(targets)) == ed['verification']['targets'], 'declarations')
    for module in modules:
        name = module+'.lean'
        require(digest((lean/name).read_bytes())+' '+name in log, name)
    for target in targets:
        require("'"+target+"' depends on axioms:" in log or
                "'"+target+"' does not depend on any axioms" in log, target)
    require('Build completed successfully' in (lean/'logs'/'lake.log').read_text(), 'Lake')
    kernels = ed['verification']['kernels']
    require(kernels in (0, 1, 6) and
            log.count('kernel accepts the solution') == kernels, 'kernel replay')
    require(f'Verified {len(modules)} modules and {len(targets)} axiom reports.' in log,
            'clean build')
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
        tag = ed['github']['tag']
        require(tag == slug+'-v'+ed['version'], tag)
        record = ed['zenodo']['record']
        require(record.isdigit(), record)
        zen = 'https://zenodo.org/api/records/'+record
        metadata = json.loads(fetch(zen))
        require(metadata['doi'] == ed['zenodo']['doi'] and
                metadata['metadata']['title'] == ed['title'], 'Zenodo metadata')
        require({f['key'] for f in metadata['files']} == wanted, 'Zenodo filenames')
        doi = json.loads(fetch('https://api.datacite.org/dois/'+ed['zenodo']['doi']))
        require(doi['data']['attributes']['state'] == 'findable', 'DataCite')
        for k, content in data.items():
            require(fetch(REPO+'/releases/download/'+tag+'/'+k) == content, 'GitHub '+k)
            require(fetch(zen+'/files/'+k+'/content') == content, 'Zenodo '+k)
    print(slug, 'verified against', 'both public archives' if live else 'the checkout')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edition', nargs='+')
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    for key in args.edition:
        require(re.fullmatch('[a-z0-9-]+', key), key)
        check(HERE.parent/key, args.live)
