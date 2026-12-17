# kubectl port-forward svc/email-service 8888:80
#curl localhost:9004/templates/trials-alert \
curl localhost:8888/templates/trials-alert \
    -X POST \
    -H 'Content-Type: application/json; charset=utf-8' \
    -d @payload-1.json
