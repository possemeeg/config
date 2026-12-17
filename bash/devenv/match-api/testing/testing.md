# Running locally with fe
use /match-api-staging.env
match fe: change chart/match-fe/values.yaml (localmatch.diff)
match fe: KUBECONFIG=/home/k8sstaging/.kube/config yarn dev
port forward: staging-match-ports.yaml
