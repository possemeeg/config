function create-svc {
    NS=$1
    NAME=$2
    PORT=$3
    kubectl create deployment $NAME -n $NS --image=k8s.gcr.io/echoserver:1.4
    kubectl expose deployment $NAME -n $NS --type=LoadBalancer --port=$PORT --target-port=8080
}

function del-svc {
    NS=$1
    NAME=$2
    kubectl delete svc $NAME -n $NS 
    kubectl delete deployment $NAME -n $NS 
}

#del-svc default bridge-ui
#del-svc default bridge-api

#create-svc default bridge-ui 8000
#create-svc default bridge-api 5000

#create-svc test-ns test-api 8081

#create-svc staging bridge-ui 8000
#create-svc staging user-api 80
#create-svc demo-test sulaco 80
#create-svc demo-consent patient-api 80
#create-svc demo-test narcissus 80
#create-svc demo-jp universe-api 80
#create-svc demo-test muthur 80
#create-svc staging weyland 80
#create-svc staging patient-api 80
#create-svc staging premium-api 80
#create-svc demo-jp match-ts 80
#create-svc demo-jp muthur 80
#create-svc prometheus prometheus-prometheus 9090
#create-svc demo-jp acheron 80
#create-svc jaeger jaeger-query 16686
#create-svc staging bridge-api 5000
#create-svc demo-gsk muthur 80
#create-svc demo-gsk weyland 80
#create-svc prometheus prometheus-alertmanager 9093
#create-svc demo-ultragenyx sulaco 80
#create-svc demo-jp narcissus 80
#create-svc demo-ultragenyx match-ts 80
#create-svc demo-jp sulaco 80
#create-svc demo-ultragenyx narcissus 80
#create-svc demo-consent miniecho 80
#create-svc demo-jp weyland 80
#create-svc prometheus grafana 3000
#create-svc demo-ultragenyx universe-api 80
#create-svc demo-test acheron 80
#create-svc staging nginx-catchall 80
#create-svc staging muthur 80
#create-svc demo-gsk universe-api 80
#create-svc staging site-api 80
#create-svc staging acceptance-tests 80
#create-svc staging match-ts 80
#create-svc demo-gsk sulaco 80
#create-svc staging tiny-api 80
#create-svc demo-gsk match-ts 80
#create-svc staging sulaco 80
#create-svc staging classic 80
#create-svc demo-ultragenyx muthur 80
#create-svc demo-test match-ts 80
#create-svc demo-test universe-api 80
#create-svc demo-jp site-api 80
#create-svc staging narcissus 80
#create-svc staging universe-api 80
#create-svc staging match-referrer 80
#create-svc demo-gsk narcissus 80
#create-svc staging acheron 80
#create-svc demo-ultragenyx acheron 80
#create-svc demo-gsk acheron 80
#create-svc staging dataprep-api 80
