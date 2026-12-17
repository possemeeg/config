# see ~/.kube/config
if [ "$1" == "staging" ]; then
    CLUSTER="gke_antidote-infrastructure_europe-west1-c_staging-cluster"
elif [ "$1" == "prod" ]; then
    CLUSTER="gke_antidote-production_europe-west1-c_production-cluster"
elif [ "$1" == "build" ]; then
    CLUSTER="gke_antidote-infrastructure_europe-west1-d_build"
else 
    CLUSTER="minikube"
fi
kubectl config use-context $CLUSTER
