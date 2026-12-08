"""Measure command output, not model tokens or account quota."""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--log', type=Path, required=True)
    parser.add_argument('--kind', choices=('metadata', 'source', 'evidence'), required=True)
    parser.add_argument('--label', required=True)
    parser.add_argument('--budget', type=int, default=3000)
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not command or args.budget < 0:
        parser.error('command required and budget must be nonnegative')
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    sizes = [len(data.decode('utf-8', errors='replace')) for data in (result.stdout, result.stderr)]
    record = {'kind': args.kind, 'label': args.label, 'stdout_chars': sizes[0],
              'stderr_chars': sizes[1], 'bytes': len(result.stdout) + len(result.stderr),
              'exit_code': result.returncode}
    args.log.parent.mkdir(parents=True, exist_ok=True)
    with args.log.open('a', encoding='utf-8') as stream:
        stream.write(json.dumps(record, ensure_ascii=False) + '\n')
    sys.stdout.buffer.write(result.stdout)
    sys.stderr.buffer.write(result.stderr)
    print(f"\n[context-meter] {args.kind}: {sum(sizes)} chars", file=sys.stderr)
    if args.kind == 'metadata':
        total = 0
        with args.log.open(encoding='utf-8') as stream:
            for line in stream:
                row = json.loads(line)
                if row['kind'] == 'metadata':
                    total += row['stdout_chars'] + row['stderr_chars']
        if total > args.budget:
            print(f'[context-meter] metadata budget exceeded: {total}/{args.budget}; review next retrieval', file=sys.stderr)
    return result.returncode if result.returncode >= 0 else 128 - result.returncode


if __name__ == '__main__':
    sys.exit(main())
