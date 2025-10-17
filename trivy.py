docker pull aquasec/trivy:latest
docker pull fastapi-app

docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --severity HIGH,CRITICAL fastapi-app