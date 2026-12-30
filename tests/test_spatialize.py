import importlib.util, pathlib, unittest, numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('spatialize',ROOT/'scripts'/'spatialize.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class SpatializeTests(unittest.TestCase):
 def test_zero_length(self): self.assertEqual(m.place(np.zeros(0),0).shape,(0,2))
 def test_stereo_shape(self): self.assertEqual(m.place(np.ones(100),45).shape,(100,2))
 def test_deterministic_synth(self): self.assertTrue(np.array_equal(m.synth('whoosh',100,np.random.default_rng(4)),m.synth('whoosh',100,np.random.default_rng(4))))
if __name__=='__main__':unittest.main()
