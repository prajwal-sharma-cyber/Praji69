import pathlib,unittest
R=pathlib.Path(__file__).parent.parent
class T(unittest.TestCase):
 def test_manifests(self):
  y=(R/"k8s/deployment.yaml").read_text(); self.assertIn("HorizontalPodAutoscaler",y); self.assertIn("maxReplicas: 10",y); self.assertIn("/health",y)
 def test_docker(self): self.assertIn("python:3.12",(R/"Dockerfile").read_text())
 def test_helm(self): self.assertIn("autoscaling-demo",(R/"helm/Chart.yaml").read_text())
if __name__=="__main__": unittest.main()
