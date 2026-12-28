import sys,json,unittest,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"api"))
from handler import lambda_handler
class T(unittest.TestCase):
 def test_visits(self):
  r=lambda_handler({"rawPath":"/api/visits"}); self.assertEqual(r["statusCode"],200); self.assertIn("visits",json.loads(r["body"]))
 def test_404(self): self.assertEqual(lambda_handler({"rawPath":"/nope"})["statusCode"],404)
 def test_site(self): self.assertIn("Prajwal Sharma",(pathlib.Path(__file__).parent.parent/"site/index.html").read_text())
if __name__=="__main__": unittest.main()
