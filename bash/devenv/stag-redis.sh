function env-redis-cli {
    ENV=$1
    if [ "$ENV" == "" ]
    then
        echo "Need environment"
        return 1
    fi
    sudo su k8s${ENV} -c "kubectl port-forward svc/redis-redis-redis-ha -n redis 6379:6379" > /dev/null 2> 1 &
    PF_PID=$!
    for i in {0..10} 
    do
        if nc -z 127.0.0.1 6379
        then
            redis-cli
            break
        fi
        sleep 1
    done
    kill $PF_PID
    wait $PF_PID > /dev/null 2>1
}
