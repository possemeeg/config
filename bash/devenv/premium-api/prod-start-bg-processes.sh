# ps -ef |ag pubsub |cut -d' ' -f6 |xargs kill
trap ctrl_c INT

sudo sysctl -w vm.max_map_count=262144 && docker start es_raw
KUBECONFIG=/home/k8sproduction/.kube/config kubectl port-forward svc/universe-api 8005:80 &
KUBECONFIG=/home/k8sproduction/.kube/config kubectl port-forward svc/site-api 8006:80 &
#cloud_sql_proxy -dir . -instances=antidote-infrastructure:europe-west1:api-dev-01=tcp:33061 &
cloud_sql_proxy -dir . -instances=antidote-production:europe-west1:api-prod-01=tcp:33062 &
gcloud beta emulators pubsub start --project=antidote-production &

function ctrl_c() {
    echo "** Trapped CTRL-C"
    kill $(jobs -p)
    ps -ef |ag cloud-pubsub-emulator |ag -v ag.*cloud-pubsub-emulator |cut -d' ' -f6 |xargs kill
}

wait
