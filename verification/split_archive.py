"""Create checksummed, sub-2-GiB release assets; never overwrite existing files."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('archive', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--chunk-bytes', type=int, default=1_600_000_000)
    args = parser.parse_args()
    assert 0 < args.chunk_bytes < 2 * 1024**3
    assert zipfile.is_zipfile(args.archive), 'Only finalized ZIP archives may be split'
    assert all(c.isalnum() or c in '._-' for c in args.archive.name)
    args.output.mkdir(parents=True, exist_ok=True)
    parts, whole = [], hashlib.sha256()
    with args.archive.open('rb') as source:
        number = 1
        while True:
            first = source.read(min(1024**2, args.chunk_bytes))
            if not first:
                break
            name = args.archive.name + '.part' + str(number).zfill(3)
            path = args.output / name
            digest, size = hashlib.sha256(), 0
            with path.open('xb') as target:
                block = first
                while block:
                    target.write(block); digest.update(block); whole.update(block); size += len(block)
                    if size == args.chunk_bytes:
                        break
                    block = source.read(min(1024**2, args.chunk_bytes - size))
            parts.append({'name': name, 'bytes': size, 'sha256': digest.hexdigest()})
            number += 1
    report = {'archive': args.archive.name, 'bytes': args.archive.stat().st_size,
              'sha256': whole.hexdigest(), 'parts': parts}
    (args.output / 'ASSET_MANIFEST.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf8')
    checks = '\n'.join(p['sha256'] + '  ' + p['name'] for p in parts)
    (args.output / 'SHA256SUMS.txt').write_text(checks + '\n' + whole.hexdigest() + '  ' + args.archive.name + '\n', encoding='ascii')
    command = ['@echo off', 'setlocal', 'cd /d "%~dp0"',
               'if exist "' + args.archive.name + '" (echo Output already exists. Preserve it or move it first. & exit /b 1)']
    command += ['if not exist "' + p['name'] + '" (echo Missing ' + p['name'] + ' & exit /b 1)' for p in parts]
    command += ['copy /b ' + '+'.join('"' + p['name'] + '"' for p in parts) + ' "' + args.archive.name + '"',
                'if errorlevel 1 exit /b 1',
                'powershell -NoProfile -Command "$s=[IO.File]::OpenRead(\'' + args.archive.name +
                "'); try {$h=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($s)).Replace('-','').ToLowerInvariant()} finally {$s.Dispose()}; if ($h -ne '" + whole.hexdigest() +
                "') {[Console]::Error.WriteLine('Archive checksum mismatch'); exit 1}; [Console]::WriteLine('Archive checksum verified')\"",
                'exit /b %ERRORLEVEL%']
    (args.output / 'ASSEMBLE.cmd').write_text('\r\n'.join(command) + '\r\n', encoding='ascii')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
