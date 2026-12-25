"""Assemble the flat offline distribution without touching the source files."""
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'build'
PAPER = Path('papers/01-concentration')


def layout():
    for tree in ('app', 'data', 'downloads'):
        for file in Path(tree).rglob('*'):
            if file.is_file() and not file.name.startswith('.'):
                yield file, Path('public') / file.relative_to(tree)
    for tree in ('scripts', 'tests', PAPER / 'scripts'):
        for file in Path(tree).rglob('*'):
            if file.suffix in ('.py', '.cpp'):
                yield file, Path('public/research/screen.py' if file.name == 'screen.py' else file.name)
    for file in PAPER.rglob('*'):
        if not file.is_file() or 'scripts' in file.parts or file.name == 'README.md':
            continue
        folder = Path('public/research')
        if file.name not in ('paper-template.txt', 'paper.html', 'paper-municipalities.csv'):
            folder /= 'paper1'
        yield file, folder / file.name
    for study, number in [('02-selection', 2), ('03-inference', 3)]:
        source = Path('papers') / study
        target = Path(f'public/research/paper{number}')
        for item in ['README.md', 'index.html', 'manuscript.pdf', 'manuscript.docx', 'replication.zip']:
            yield source / item, target / item
        for sub, pattern in [('figures', '*.png'), ('results', '*.csv')]:
            for item in (source / sub).glob(pattern):
                yield item, target / sub / item.name
    yield Path('tools/publishing.py'), Path('publishing.py')
    yield Path('tools/package.py'), Path('package.py')
    yield Path('docs/workflows.md'), Path('README.md')
    yield Path('requirements.txt'), Path('requirements.txt')


def main():
    os.chdir(ROOT)
    destinations = {}
    for source, target in layout():
        if target in destinations:
            sys.exit(f'Conflicting inputs for {target}: {destinations[target]} and {source}')
        destinations[target] = source
    (ROOT / 'work').mkdir(exist_ok=True)
    for target, source in destinations.items():
        dest = BUILD / target
        dest.parent.mkdir(parents=True, exist_ok=True)
        if source.name == 'README.md' and source.parts[0] == 'papers':
            # Study links point to the sibling methods directories on the site.
            dest.write_text(source.read_text().replace('../../app/research/', '../'))
        else:
            shutil.copyfile(source, dest)
    print(f'Assembled {len(destinations)} files in {BUILD}')


if __name__ == '__main__':
    main()
