#!/usr/bin/env python3
"""Compare versioned component catalogs; optionally sync the catalog, never app code."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time
from urllib.request import urlopen

LIMIT = 5 * 1024 * 1024


def read_json(source):
    if source.startswith(('https://', 'http://')):
        with urlopen(source, timeout=20) as response:
            raw = response.read(LIMIT + 1)
    else:
        with open(source, 'rb') as stream:
            raw = stream.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError('JSON source exceeds 5 MiB')
    return json.loads(raw)


def normalize(catalog):
    if not isinstance(catalog, dict):
        raise ValueError('Catalog must be an object')
    if not isinstance(catalog.get('revision'), str) or not catalog['revision']:
        raise ValueError('Catalog requires a non-empty revision')
    if not isinstance(catalog.get('components'), list):
        raise ValueError('Catalog requires a components array')
    seen = set()
    for item in catalog['components']:
        if not isinstance(item, dict):
            raise ValueError('Each component must be an object')
        for field in ('id', 'version'):
            if not isinstance(item.get(field), str) or not item[field]:
                raise ValueError('Each component requires non-empty id and version')
        if item['id'] in seen:
            raise ValueError('Duplicate component id: ' + item['id'])
        seen.add(item['id'])
    return {**catalog, 'components': sorted(catalog['components'], key=lambda x: x['id'])}


def digest(value):
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(raw.encode()).hexdigest()


def write_atomic(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def changed_fields(before, after):
    return sorted(k for k in before.keys() | after.keys() if k not in before or k not in after or before[k] != after[k])


def compare(before, after, usage=None):
    old = {x['id']: x for x in before['components']}
    new = {x['id']: x for x in after['components']}
    changed = [dict(id=k, fields=changed_fields(old[k], new[k]),
                    fromVersion=old[k]['version'], toVersion=new[k]['version'])
               for k in sorted(old.keys() & new.keys()) if old[k] != new[k]]
    affected = sorted(set(old.keys() - new.keys()) | {x['id'] for x in changed})
    library = changed_fields({k: v for k, v in before.items() if k != 'components'},
                             {k: v for k, v in after.items() if k != 'components'})
    if any(k != 'revision' for k in library):
        affected = sorted(set(affected) | old.keys() | new.keys() | (usage.keys() if usage else set()))
    return dict(fromRevision=before['revision'], toRevision=after['revision'],
                added=sorted(new.keys() - old.keys()), removed=sorted(old.keys() - new.keys()),
                changed=changed, libraryFields=library,
                impactScope='configured-usage-index-only' if usage is not None else 'unknown',
                affectedConsumers={k: usage.get(k, []) for k in affected} if usage is not None else None)


def check(source, state_path, *, initialize=False, index_path=None, usage=None):
    if index_path and Path(index_path).resolve() == Path(state_path).resolve():
        raise ValueError('Index and state must be different paths')
    for target in (state_path, index_path):
        if target and not source.startswith(('http://', 'https://')) and Path(target).resolve() == Path(source).resolve():
            raise ValueError('Output must not overwrite the source catalog')
    # Validate before mutating the baseline or a working index.
    current = normalize(read_json(source))
    state = read_json(str(state_path)) if Path(state_path).exists() else {'schemaVersion': 1, 'source': source, 'baseline': None}
    if state.get('schemaVersion') != 1 or state.get('source') != source:
        raise ValueError('State schema/source mismatch; use a separate state file')
    baseline = normalize(state['baseline']) if state.get('baseline') is not None else None
    if initialize and baseline is not None:
        raise ValueError('Baseline already initialized; initialization must not reset it')
    if usage is not None and (not isinstance(usage, dict) or any(
            not isinstance(k, str) or not isinstance(v, list) or any(not isinstance(p, str) for p in v)
            for k, v in usage.items())):
        raise ValueError('Usage index must map component ids to arrays of consumer paths')
    revision_digest = digest(current)
    report = {'status': 'initial' if baseline is None else ('unchanged' if baseline == current else 'updates'),
              'noticeId': revision_digest, 'newNotice': state.get('lastNotice') != revision_digest,
              'catalogSynced': False, 'consumerCodeApplied': False}
    if baseline is not None:
        report.update(compare(baseline, current, usage))
    if initialize:
        state['baseline'] = current
        report['status'] = 'baseline-initialized'
    if index_path:
        # Index first, state last. A failed index write never advances the baseline.
        write_atomic(index_path, current)
        state.update(baseline=current, indexedRevision=current['revision'], indexedDigest=revision_digest)
        report['catalogSynced'] = True
    state.update(lastObservedRevision=current['revision'], lastNotice=revision_digest)
    write_atomic(state_path, state)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, help='Local JSON catalog or HTTP(S) URL')
    parser.add_argument('--state', required=True, help='Project-local comparison/observation state')
    parser.add_argument('--init', action='store_true', help='Initialize from the known current library snapshot')
    parser.add_argument('--sync-index', metavar='PATH', help='Write the latest catalog; does not upgrade app code')
    parser.add_argument('--usage-index', help='JSON mapping component ids to known consumer paths')
    parser.add_argument('--watch', action='store_true', help='Poll while this process is running')
    parser.add_argument('--interval-seconds', type=int, default=900, help='Polling interval; default example is 900s')
    args = parser.parse_args()
    if args.interval_seconds < 1 or (args.watch and args.init):
        parser.error('Interval must be positive; initialize once before watch')
    last_error = None
    try:
        while True:
            try:
                usage = read_json(args.usage_index) if args.usage_index else None
                report = check(args.source, args.state, initialize=args.init, index_path=args.sync_index, usage=usage)
                if not args.watch or (report['newNotice'] and report['status'] in ('initial', 'updates')):
                    print(json.dumps(report, ensure_ascii=False), flush=True)
                last_error = None
            except Exception as error:
                message = str(error)
                if not args.watch or message != last_error:
                    print(json.dumps({'status': 'error', 'error': message}, ensure_ascii=False), file=sys.stderr, flush=True)
                if not args.watch:
                    return 1
                last_error = message
            if not args.watch:
                break
            time.sleep(args.interval_seconds)
    except KeyboardInterrupt:
        return 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
