"""Regression checks for the two release tools. Run from a checkout root."""
import base64
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


def run(*argv, cwd=None):
    return subprocess.run(argv, cwd=cwd, text=True, capture_output=True, timeout=45)


class ScriptURL(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'tests').mkdir()
        shutil.copy('breach/tests/engine-harness.cjs', self.root / 'tests')
        (self.root / 'lib').mkdir()
        (self.root / 'lib/unit.js').write_text('const hitCount = 7;')
        (self.root / 'deferred.js').write_text("throw Error('defer executed before boot');")

    def probe(self, attrs, extra=''):
        # Minimal synthetic engine. No game file is rewritten.
        html = f"""<script {attrs}></script>{extra}
<script>const BREACH_BUILD='fixture'; function mapInit(){{}}
if(window!==parent&&new URLSearchParams(location.search){{}}</script>"""
        (self.root / 'index.html').write_text(html)
        return run('node', '-e', """
const {runEngine} = require('./tests/engine-harness.cjs');
runEngine('', "if (hitCount !== 7) throw Error('hit count mismatch')");
""", cwd=self.root)

    def test_local_and_versioned(self):
        for src in ['./lib/unit.js', './lib/unit.js?v=B313', './lib/unit.js?v=B313&defer=1#test']:
            with self.subTest(src=src):
                p = self.probe(f'src="{src}"', '<script defer src="./deferred.js?v=B313"></script>')
                self.assertEqual(p.returncode, 0, p.stderr)

    def test_invalid_paths(self):
        for src in ['', 'https://example.invalid/unit.js', '//example.invalid/a.js',
                    '/lib/unit.js', '../unit.js', './lib/../lib/unit.js?v=B313',
                    './lib//unit.js', './%2e%2e/lib/unit.js', './lib\\unit.js', './lib/unit.css']:
            with self.subTest(src=src):
                p = self.probe(f'src="{src}"')
                self.assertNotEqual(p.returncode, 0)
                self.assertIn('Invalid local script path', p.stderr)
        (self.root / 'alias.js').symlink_to('lib/unit.js')
        p = self.probe('src="./alias.js"')
        self.assertNotEqual(p.returncode, 0)
        self.assertIn('Expected a regular local script', p.stderr)

    def test_missing_and_malformed(self):
        for src in ['src="./missing.js"', 'src="./missing.js?v=B313"',
                    'defer src="./missing.js?v=B313"']:
            with self.subTest(src=src):
                p = self.probe(src)
                self.assertNotEqual(p.returncode, 0)
                self.assertIn('ENOENT', p.stderr)
        for attrs in ['src=', 'src="./lib/unit.js" src="./missing.js"']:
            p = self.probe(attrs)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn('Invalid script src attribute', p.stderr)

    def test_broken_dependency(self):
        for content, message in [('const hitCount = 0;', 'hit count mismatch'),
                                 ('const hitCount = ;', 'SyntaxError')]:
            (self.root / 'lib/unit.js').write_text(content)
            p = self.probe('src="./lib/unit.js?v=B313"')
            self.assertNotEqual(p.returncode, 0)
            self.assertIn(message, p.stderr)


class Navigation(unittest.TestCase):
    tool = [sys.executable, 'breach/tools/symbol_packet.py', '--symbol', 'HERO']
    plan = ['--limit', '2', '--radius', '2', '--plan-only']

    def test_lossless_plan(self):
        plain = run(*self.tool, *self.plan, '--budget', '60000')
        short = run(*self.tool, *self.plan)
        self.assertEqual(plain.returncode, 0, plain.stderr)
        self.assertEqual(short.returncode, 0, short.stderr)
        data = json.loads(short.stdout)
        nav = data['navigation']
        file_map = nav.pop('files_sha256_base64')
        nav['files_sha256'] = {k: base64.b64decode(v, validate=True).hex() for k,v in file_map.items()}
        self.assertEqual(data, json.loads(plain.stdout))
        for path, digest in nav['files_sha256'].items():
            self.assertEqual(digest, hashlib.sha256(Path(path).read_bytes()).hexdigest())
        size = len(short.stdout.rstrip('\n').encode())
        self.assertLessEqual(size, 12000)
        self.assertTrue(0 < len(data['spans']) <= 8)
        reject = run(*self.tool, *self.plan, '--budget', str(size-1))
        self.assertEqual(reject.returncode, 2)
        self.assertFalse(reject.stdout)
        self.assertIn('combined output exceeds budget', reject.stderr)
        print('plan bytes (no newline)', len(plain.stdout.rstrip('\n').encode()), size,
              'files', len(file_map), 'spans', data['spans'])

    def test_source_packet(self):
        p = run(*self.tool, '--limit', '1', '--radius', '1', '--budget', '60000')
        self.assertEqual(p.returncode, 0, p.stderr)
        data = json.loads(p.stdout)
        self.assertIn('files_sha256', data['navigation'])
        seen = 0
        for source in data['packet']['files']:
            raw = (Path('breach') / source['path']).read_bytes()
            self.assertEqual(source['sha256'], hashlib.sha256(raw).hexdigest())
            for block in source['blocks']:
                lines = raw.decode().splitlines()[block['start']-1:block['end']]
                self.assertEqual(block['lines'], lines)
                seen += len(lines)
        self.assertGreater(seen, 0)
        self.assertEqual(seen, data['packet']['unique_lines'])

    def test_invalid_and_oversize(self):
        for args in [['--symbol', 'HERO'], ['--symbol', 'a/b'], ['--limit', '9'],
                     ['--radius', '31'], ['--budget', '500'], ['--budget', '60001']]:
            with self.subTest(args=args):
                p = run(*self.tool, *args)
                self.assertNotEqual(p.returncode, 0)
                self.assertFalse(p.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
