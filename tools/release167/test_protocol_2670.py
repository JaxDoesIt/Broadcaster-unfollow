#!/usr/bin/env python3
import hashlib,json,shutil,sys,tempfile,unittest
from pathlib import Path
from apply_protocol_2670 import apply

SOURCE=Path(sys.argv.pop(1)).resolve()
SPEC=json.loads(Path(__file__).with_name('protocol-2670.json').read_text())
class ProtocolTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        for row in SPEC['files']:
            p=self.root/row['path'];p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(SOURCE/row['path'],p)
    def tearDown(self):self.temp.cleanup()
    def hashes(self):return {r['path']:hashlib.sha256((self.root/r['path']).read_bytes()).hexdigest() for r in SPEC['files']}
    def test_exact_and_idempotent(self):
        self.assertEqual(apply(self.root),3);self.assertEqual(apply(self.root),0)
        self.assertEqual(self.hashes(),{r['path']:r['after'] for r in SPEC['files']})
    def test_last_file_drift_writes_nothing(self):
        p=self.root/SPEC['files'][-1]['path'];p.write_text(p.read_text()+'\n# drift\n');before=self.hashes()
        with self.assertRaises(ValueError):apply(self.root)
        self.assertEqual(before,self.hashes())
    def test_missing_file_writes_nothing(self):
        p=self.root/SPEC['files'][-1]['path'];p.unlink()
        with self.assertRaises(ValueError):apply(self.root)
        for row in SPEC['files'][:-1]:self.assertEqual(self.hashes_existing(row),row['before'])
    def hashes_existing(self,row):return hashlib.sha256((self.root/row['path']).read_bytes()).hexdigest()
    def test_symlink_rejected(self):
        p=self.root/SPEC['files'][-1]['path'];p.unlink();p.symlink_to(SOURCE/SPEC['files'][-1]['path'])
        with self.assertRaises(ValueError):apply(self.root)
unittest.main()
