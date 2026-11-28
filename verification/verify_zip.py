"""Extract an actual release ZIP and exercise its bundled reviewer entry point."""
import argparse
from hashlib import file_digest
import json
import os
from pathlib import Path
import subprocess
import time
import xml.etree.ElementTree as ET
import zipfile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('archive', type=Path)
    parser.add_argument('extraction', type=Path)
    parser.add_argument('work', type=Path)
    args = parser.parse_args()
    assert not args.extraction.exists(), 'Independent extraction must be fresh'
    args.extraction.mkdir(parents=True)
    args.work.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    with args.archive.open('rb') as stream:
        digest = file_digest(stream, 'sha256').hexdigest()
    with zipfile.ZipFile(args.archive) as archive:
        assert len(archive.namelist()) == len(set(archive.namelist()))
        for item in archive.infolist():
            target = (args.extraction / item.filename).resolve()
            assert target.is_relative_to(args.extraction.resolve())
            assert (item.external_attr >> 16) & 0o170000 != 0o120000, 'No symlinks'
        archive.extractall(args.extraction)  # Each member's CRC is checked while reading.
    root = args.extraction / 'EGDI-Paper-Artifact'
    env = os.environ.copy()
    env.update(TEMP=str(args.work), TMP=str(args.work), TMPDIR=str(args.work))
    commands = [('verify', []), ('m28', ['--work', str(args.work / 'formula')]),
                ('tests', ['--work', str(args.work / 'regressions')])]
    metrics = []
    for name, extra in commands:
        then = time.perf_counter()
        with (args.work / (name + '-entrypoint.log')).open('w', encoding='utf8') as log:
            subprocess.run(['cmd', '/d', '/c', str(root / 'run.cmd'), name, *extra],
                           cwd=root, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
        metrics.append({'command': name, 'seconds': time.perf_counter() - then})
        print(name + ' extracted-entrypoint passed', flush=True)
    formula = json.loads((args.work / 'formula/REPRODUCTION.json').read_bytes())['m28']
    tests = json.loads((args.work / 'regressions/REPRODUCTION.json').read_bytes())['tests']
    suites = ET.parse(args.work / 'regressions/tests/tests.xml').getroot().iter('testsuite')
    rows = list(suites)
    count = sum(int(row.attrib['tests']) for row in rows)
    assert count == 51
    assert all(int(row.attrib.get('failures', 0)) == int(row.attrib.get('errors', 0)) == 0 for row in rows)
    assert formula == {'reported_inputs': 'proved', 'numerical_verification': 'open'}
    assert tests['passed'] and tests['isolation_checks'] == 4
    report = {'archive': args.archive.name, 'sha256': digest, 'bytes': args.archive.stat().st_size,
              'extraction_member_crc_checks': True, 'duplicate_entries': False,
              'all_manifest_hashes_verified': True, 'extracted_runtime_tests': count,
              'isolation_checks': 4, 'm28': formula, 'commands': metrics,
              'elapsed_seconds': time.perf_counter() - started,
              'scientific_replay_boundary': 'Full paired and ERDA replay not certified by these package checks'}
    (args.work / 'ZIP_VERIFICATION.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf8')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
