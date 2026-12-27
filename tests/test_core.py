import unittest,tempfile
from pathlib import Path
from core import save,compare,differences
class Tests(unittest.TestCase):
 def setUp(self):
    t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.p=Path(t.name);self.a=self.p/'a';self.a.mkdir();self.s=self.p/'s.json'
 def test_snapshot(self):
    (self.a/'x').write_text('a');save(self.a,self.s);self.assertIn('Changes: 0',compare(self.a,self.s))
 def test_changes(self):
    (self.a/'x').write_text('a');save(self.a,self.s);(self.a/'x').write_text('b');(self.a/'y').touch()
    r=compare(self.a,self.s);self.assertIn('Modified: x',r);self.assertIn('New: y',r)
 def test_move(self):self.assertEqual(differences({'a':'h'},{'b':'h'}),[('Likely relocated','a -> b')])
 def test_ambiguous(self):self.assertNotIn('Likely relocated',str(differences({'a':'h','b':'h'},{'c':'h'})))
 def test_no_overwrite(self):
    save(self.a,self.s)
    with self.assertRaises(FileExistsError):save(self.a,self.s)
 def test_inside(self):
    with self.assertRaises(ValueError):save(self.a,self.a/'s.json')
