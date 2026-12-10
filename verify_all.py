"""Replay the collection with the standard library and assertions enabled."""
from pathlib import Path
from subprocess import run
from sys import executable, version_info

ROOT = Path(__file__).resolve().parent
IDS = """A399659 A065560 A403226 A194492 A226870
A208996 A290377 A288527 A190033 A159226
A073348 A075850 A327246 A376181 A397208
A187189 A188783 A189814 A220868 A397850
A285880 A288030 A290337 A290708 A339117
A069430 A209346 A244500 A252508 A263637
A185466 A204651 A224665 A225900 A266547
A202400 A209539 A253112 A267127 A271902""".split()


def main():
    if version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or newer")
    directory = ROOT / 'notes'
    if sorted(p.parent.name for p in directory.glob('*/verify.py')) != sorted(IDS):
        raise SystemExit("Missing or unexpected verification program")
    for i, seq in enumerate(IDS, 1):
        folder = directory / seq
        if f'https://oeis.org/{seq}' not in (folder / 'README.md').read_text(encoding='utf-8'):
            raise SystemExit(f"Missing primary-source link for {seq}")
        print(f"\n[{i:02d}/{len(IDS)}] {seq}", flush=True)
        run([executable, '-I', '-B', 'verify.py'], cwd=folder, check=True)
    print(f"\n{len(IDS)} of {len(IDS)} programs passed.")


if __name__ == '__main__':
    main()
