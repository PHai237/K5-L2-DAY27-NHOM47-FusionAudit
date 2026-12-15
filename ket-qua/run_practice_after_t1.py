"""Run the original practice checks after T1; stop before human QC and lock/holdout."""
import collections
import csv
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'ket-qua'
PRACTICE = ('01', '02', '03', '04')
STATUS = OUT / 'practice_resume_status.json'


def main():
    status = {'recorded_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
              'actor': 'Codex-assisted practice runner', 'steps': [], 'images_opened': 0,
              'human_T1_modified': False, 'holdout_accessed': False,
              'git_operations': False, 'flags_written': []}

    def save(state):
        status['status'] = state
        STATUS.write_text(json.dumps(status, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

    def run(step, args):
        result = subprocess.run([sys.executable, *args], cwd=ROOT,
                                env={**os.environ, 'PYTHONUTF8': '1'}, capture_output=True,
                                text=True, encoding='utf-8')
        print(result.stdout, end='')
        print(result.stderr, end='', file=sys.stderr)
        status['steps'].append({'step': step, 'exit_code': result.returncode,
                                'output': result.stdout+result.stderr})
        if result.returncode:
            status['blocked_at'] = step
            save('blocked_no_further_steps')
            return False
        return True

    # Never fill TEAM or use checker success as a claim of human observation.
    for step, args in [
        ('setup', ['check_setup.py', '--data', 'data', '--cvat-url', 'http://localhost:8080']),
        ('team', ['-m', 'labkit', '--checkpoint', 'team']),
        ('thresholds', ['-m', 'labkit', '--checkpoint', 'thresholds']),
    ]:
        if not run(step, args):
            return 2
    locked = subprocess.run(['git', 'rev-parse', '--verify', '--quiet', 'refs/tags/lock-d27'],
                            cwd=ROOT, capture_output=True).returncode == 0
    existing = [f'flags_{s}.csv' for s in PRACTICE if (OUT/f'flags_{s}.csv').exists()]
    if locked or existing:
        status['blocked_at'] = 'preserve_locked_or_existing_results'
        status['existing_flags'] = existing
        save('blocked_no_overwrite')
        print('STOP: preserve existing/locked results; no flags were overwritten.')
        return 2
    thresholds = OUT/'thresholds.yaml'
    digest = hashlib.sha256(thresholds.read_bytes()).hexdigest()
    status['thresholds_sha256'] = digest
    for seq in PRACTICE:
        if hashlib.sha256(thresholds.read_bytes()).hexdigest() != digest:
            status['blocked_at'] = 'thresholds_changed_during_run'
            save('blocked_preserve_partial_results')
            return 2
        if not run('flags_'+seq, ['scripts/fusion_checks_l2.py', '--seq', 'data/sequence_'+seq,
                                  '--thresholds', 'ket-qua/thresholds.yaml',
                                  '--out', 'ket-qua/flags_'+seq+'.csv']):
            return 2
        status['flags_written'].append('flags_'+seq+'.csv')
        save('practice_flags_in_progress')
    if hashlib.sha256(thresholds.read_bytes()).hexdigest() != digest:
        status['blocked_at'] = 'thresholds_changed_during_run'
        save('blocked_preserve_results')
        return 2
    counts = collections.Counter()
    totals = {}
    for seq in PRACTICE:
        with (OUT/f'flags_{seq}.csv').open(encoding='utf-8-sig', newline='') as handle:
            rows = list(csv.DictReader(handle))
        totals[seq] = len(rows)
        for row in rows:
            counts[(row['seq'], row['rule'], row['kind'])] += 1
            if row['checked'] or row['correct']:
                raise RuntimeError('Fresh flags unexpectedly contain human decisions')
    with (OUT/'t3_flag_counts.csv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.writer(handle, lineterminator='\n')
        writer.writerow(['seq', 'rule', 'kind', 'flag_count'])
        writer.writerows([*key, count] for key, count in sorted(counts.items()))
    status['flag_totals'] = totals
    status['blocked_at'] = 'human_flag_review_and_audit'
    save('practice_flags_generated_human_review_pending')
    print('STOP: human flag review/audit required. No checked/correct, precision, QC decisions, lock or holdout filled.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
