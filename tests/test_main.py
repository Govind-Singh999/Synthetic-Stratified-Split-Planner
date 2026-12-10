import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import run

class Tests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(run({'seed': 's', 'test_percent': 100, 'records': [{'id': 'case-2', 'label': 'a'}, {'id': 'case-1', 'label': 'b'}]}), {'train': [], 'test': ['case-1', 'case-2'], 'by_label': {'a': {'train': 0, 'test': 1}, 'b': {'train': 0, 'test': 1}}})
    def test_valid_1(self):
        self.assertEqual(run({'seed': 's', 'test_percent': 50, 'records': [{'id': 'case-1', 'label': 'a'}]}), {'train': ['case-1'], 'test': [], 'by_label': {'a': {'train': 1, 'test': 0}}})
    def test_valid_2(self):
        self.assertEqual(run({'seed': 's', 'test_percent': 50, 'records': []}), {'train': [], 'test': [], 'by_label': {}})
    def test_invalid_0(self):
        with self.assertRaises(ValueError): run({'seed': 's', 'test_percent': 101, 'records': []})
    def test_invalid_1(self):
        with self.assertRaises(ValueError): run({'seed': 's', 'test_percent': 20, 'records': [{'id': 'real', 'label': 'a'}]})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): run({'seed': 's', 'test_percent': 20, 'records': [{'id': 'case-1', 'label': 'a'}, {'id': 'case-1', 'label': 'b'}]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): run({})
    def test_cli(self):
        p=subprocess.run([sys.executable,'-B','main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'bad.json'; path.write_text('{bad')
            p=subprocess.run([sys.executable,'-B','main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
    def test_stratification_and_order_invariance(self):
        rows=[{'id':f'case-{i}','label':'a' if i<4 else 'b'} for i in range(8)]
        data={'seed':'s','test_percent':50,'records':rows}
        a=run(data); b=run(dict(data,records=rows[::-1]))
        self.assertEqual(a,b)
        self.assertEqual(a['by_label'],{'a':{'train':2,'test':2},'b':{'train':2,'test':2}})
        self.assertFalse(set(a['train'])&set(a['test']))
        self.assertEqual(len(a['train'])+len(a['test']),8)
