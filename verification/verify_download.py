"""Download actual draft-release assets, authenticate hashes, reconstruct ZIP."""
import argparse
from hashlib import file_digest, sha256
import json
from pathlib import Path
import subprocess
import time


def gh(*args):
    return subprocess.run(['gh', *args], text=True, capture_output=True, check=True).stdout


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream, 'sha256').hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('assets', type=Path)
    parser.add_argument('downloads', type=Path)
    parser.add_argument('--repo', default='amarnathgupta2013/EGDI-Paper-Artifact')
    parser.add_argument('--tag', default='paper-20261128')
    parser.add_argument('--release-id', default='461482999')
    args = parser.parse_args()
    assert not args.downloads.exists(), 'Use a fresh download directory'
    args.downloads.mkdir(parents=True)
    expected = json.loads((args.assets / 'ASSET_MANIFEST.json').read_bytes())
    targets = {p['name']: p['sha256'] for p in expected['parts']}
    for name in ('ASSEMBLE.cmd', 'ASSET_MANIFEST.json', 'SHA256SUMS.txt'):
        targets[name] = digest(args.assets / name)
    deadline = time.monotonic() + 20 * 60
    downloaded = {}
    while len(downloaded) < len(targets):
        release = json.loads(gh('api', 'repos/' + args.repo + '/releases/' + args.release_id))
        available = {item['name']: item for item in release['assets'] if item['state'] == 'uploaded'}
        for name, expected_hash in targets.items():
            if name in downloaded or name not in available:
                continue
            item = available[name]
            assert item['digest'] == 'sha256:' + expected_hash, ('Server digest mismatch', name)
            gh('release', 'download', args.tag, '--repo', args.repo,
               '--pattern', name, '--dir', str(args.downloads))
            path = args.downloads / name
            assert digest(path) == expected_hash, ('Downloaded bytes mismatch', name)
            downloaded[name] = {'bytes': path.stat().st_size, 'sha256': expected_hash,
                                'server_digest_verified': True}
            print('Hosted download verified: ' + name, flush=True)
        if len(downloaded) < len(targets):
            assert time.monotonic() < deadline, 'Download verification deadline exceeded'
            time.sleep(10)
    with (args.downloads / 'assembly.log').open('w', encoding='utf8') as log:
        subprocess.run(['cmd', '/d', '/c', str(args.downloads / 'ASSEMBLE.cmd')],
                       cwd=args.downloads, stdout=log, stderr=subprocess.STDOUT, check=True)
    archive = args.downloads / expected['archive']
    assert digest(archive) == expected['sha256']
    assert archive.stat().st_size == expected['bytes']
    report = {'repo': args.repo, 'tag': args.tag, 'assets': downloaded,
              'full_hosted_download_verified': True,
              'archive_sha256': expected['sha256'], 'archive_bytes': expected['bytes'],
              'assembly_script_downloaded_and_verified': True,
              'authentication_scope': 'Authenticated draft-release download; public availability checked separately'}
    (args.downloads / 'DOWNLOAD_VERIFICATION.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf8')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
