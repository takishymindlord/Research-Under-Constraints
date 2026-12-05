"""Generate or check a SHA-256 manifest for an explicitly selected directory."""
import argparse
import hashlib
from pathlib import Path

MANIFEST = 'SHA256SUMS.txt'


def inventory(root: Path) -> str:
    rows = []
    for path in sorted(root.rglob('*')):
        rel = path.relative_to(root)
        if path.is_symlink() or not path.is_file() or rel.name == MANIFEST or any(p in {'.git', '__pycache__', '.pytest_cache'} for p in rel.parts):
            continue
        if '\n' in rel.as_posix() or '\r' in rel.as_posix():
            raise ValueError('Newlines in file names are unsupported')
        digest = hashlib.sha256()
        with path.open('rb') as f:
            for block in iter(lambda: f.read(1024 * 1024), b''):
                digest.update(block)
        rows.append(f'{digest.hexdigest()}  {rel.as_posix()}\n')
    return ''.join(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=['generate', 'check'])
    p.add_argument('directory', type=Path)
    args = p.parse_args()
    root = args.directory.resolve(strict=True)
    if not root.is_dir():
        p.error('directory must be a directory')
    manifest = root / MANIFEST
    current = inventory(root)
    if args.mode == 'generate':
        manifest.write_text(current, encoding='utf-8')
        print(f'Wrote {manifest}')
    elif not manifest.exists() or manifest.read_text(encoding='utf-8') != current:
        raise SystemExit('Manifest mismatch: missing, changed or additional files.')
    else:
        print('Manifest matches current files.')


if __name__ == '__main__':
    main()
