"""Verify the publication archive and its directly contained evidence manifests."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile


def verify(archive):
    members = archive.namelist()
    expected = json.loads(archive.read('SHA256_MANIFEST.json'))['files']
    if len(members) != len(set(members)) or set(members) != {*expected, 'SHA256_MANIFEST.json'}:
        raise ValueError('Archive member inventory differs from the manifest')
    for name, pin in expected.items():
        parsed = PurePosixPath(name)
        if parsed.is_absolute() or '..' in parsed.parts:
            raise ValueError(f'Unsafe member path: {name}')
        h = sha256()
        with archive.open(name) as handle:
            for block in iter(lambda: handle.read(1024 * 1024), b''):
                h.update(block)
        if h.hexdigest() != pin:
            raise ValueError(f'SHA-256 mismatch: {name}')
    return len(expected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    with ZipFile(args.archive) as archive:
        print(f'Publication members verified: {verify(archive)}')
        for name in archive.namelist():
            if name.startswith('evidence/') and name.endswith('ALL_OUTPUTS.zip'):
                with ZipFile(BytesIO(archive.read(name))) as nested:
                    print(f'{name} verified members: {verify(nested)}')


if __name__ == '__main__':
    main()
