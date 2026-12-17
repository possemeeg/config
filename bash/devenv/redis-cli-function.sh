function env-redis-cli {
    ENV=$1
    INP_CMDS_FILE=$2
    if [ "$ENV" == "" ]
    then
        echo "Need environment"
        return 1
    fi
    sudo echo -n "" # ensure we have entered password for background sudo to work
    sudo su k8s${ENV} -c "kubectl port-forward svc/redis-redis-redis-ha -n redis 6379:6379" > /dev/null 2>&1 &
    PF_PID=$!
    echo -n "Waiting for port to redis $ENV "
    for i in {0..20} 
    do
        if nc -z 127.0.0.1 6379
        then
            echo ""
            if [ "$INP_CMDS_FILE" != "" ]
            then
               redis-cli < $INP_CMDS_FILE
            else
               redis-cli
            fi
            break
        fi
        echo -n . 
        sleep 0.5
    done
    kill $PF_PID
    wait $PF_PID > /dev/null 2>&1
}
