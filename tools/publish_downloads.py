"""Stage the existing publication outputs for Hugo; no third-party dependencies."""
from pathlib import Path
import shutil
import sys


def select(explicit, pattern, label):
    candidates = [Path(explicit)] if explicit else sorted(Path('build/out').glob(pattern))
    if len(candidates) != 1 or not candidates[0].is_file() or not candidates[0].stat().st_size:
        raise SystemExit(f'Expected one non-empty {label} in build/out; found {candidates}. '
                         'Run make books first or set EPUB_FILE / PRINT_PDF explicitly.')
    return candidates[0]


def main():
    epub = select(sys.argv[1], '*.epub', 'EPUB')
    pdf = select(sys.argv[2], '*paperback*.pdf', 'paperback PDF')
    # Check both sources before changing the staged editions.
    dest = Path('static/downloads')
    dest.mkdir(parents=True, exist_ok=True)
    for source, name in ((epub, 'how-new-species-form.epub'),
                         (pdf, 'how-new-species-form-paperback.pdf')):
        target = dest / name
        if source.resolve() != target.resolve():
            shutil.copy2(source, target)
        print(f'{source} -> {target}')


if __name__ == '__main__':
    main()
