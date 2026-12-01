"""Verify the human raw-data snapshot without changing any files."""
from pathlib import Path
import argparse
import hashlib
import json


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def verify(root, manifest_path):
    root = root.resolve()
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    data_root = (root / 'data/human').resolve()
    if not data_root.is_relative_to(root):
        raise ValueError('The raw-data directory must remain within this repository')
    expected = set()
    total = 0
    for row in manifest['files']:
        relative = Path(row['path'])
        candidate = root / relative
        path = candidate.resolve()
        if data_root not in path.parents or path in expected or candidate.is_symlink():
            raise ValueError(f'Invalid or duplicate snapshot path: {relative}')
        expected.add(path)
        if not path.is_file():
            raise ValueError(f'Missing data file: {relative}; ensure Git LFS data is available')
        if path.stat().st_size != row['bytes'] or sha256(path) != row['sha256']:
            raise ValueError(f'Size/SHA-256 mismatch: {relative}; ensure Git LFS data is available')
        total += row['bytes']
    actual = {p.resolve() for p in data_root.rglob('*') if p.is_file()}
    if actual != expected:
        raise ValueError('The raw-data tree contains additional or missing files; update the snapshot manifest explicitly')
    if len(expected) != manifest['file_count'] or total != manifest['total_bytes']:
        raise ValueError('Manifest aggregate counts disagree with its file records')
    return len(expected), total


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path,
                        default=root / 'manifests/human-test-data_2026-12-01.json')
    args = parser.parse_args()
    count, size = verify(root, args.manifest)
    print(f'Verified {count} raw files ({size:,} bytes); every SHA-256 matches.')
