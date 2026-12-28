# Autoscaling Kubernetes App
## How to access this project
Dockerised Python app + Kubernetes Deployment/Service/HPA (2→10 replicas at 60% CPU) + Helm chart + monitoring notes.
### Run locally
```bash
python3 app/app.py
# open http://localhost:8080/health and /work
```
### Docker
```bash
docker build -t autoscaling-demo . && docker run -p 8080:8080 autoscaling-demo
```
### Kubernetes (your cluster)
```bash
kubectl apply -f k8s/deployment.yaml
kubectl get hpa -w
# or Helm: helm install demo ./helm
```
### Test
```bash
python3 -m unittest discover -s tests -v
```
## Demo
Watch `demo/index.html` (32s, real local run + manifests).
