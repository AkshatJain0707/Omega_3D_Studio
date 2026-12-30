import importlib.util, json, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('validator',ROOT/'scripts'/'validate_project.py');v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
class ManifestTests(unittest.TestCase):
 def setUp(self): self.p=json.loads((ROOT/'examples'/'teaser.project.json').read_text())
 def test_teaser_valid(self): self.assertEqual(v.check(self.p),[])
 def test_gap_detected(self): self.p['shots'][1]['start']=3.6;self.assertTrue(any('gap or overlap' in e for e in v.check(self.p)))
 def test_nonfinite_detected(self): self.p['duration']=float('nan');self.assertTrue(any('duration' in e for e in v.check(self.p)))
 def test_bad_camera_detected(self): self.p['shots'][0]['camera']['from']=[1,2];self.assertTrue(any('camera.from' in e for e in v.check(self.p)))
if __name__=='__main__':unittest.main()
