
320:antidote secrets set --value "emeraldcity" ingress/basicAuthPassword
321:antidote secrets set --value "emeraldcity" ingress/basicAuthPassword --env staging
322:antidote secrets set --value "emeraldcity" ingress/basicAuthPassword --env integration
323:antidote secrets set --value "emeraldcity" ingress/basicAuthPassword --env build
324:antidote secrets set --value "emeraldcity" ingress/basicAuthPassword --env production
325:antidote secrets set --value "emeraldcity" ingress/basicAuthPassword --env test
326:antidote secrets set --value "emeraldcity" ingress/basicAuthPassword --env demo



# setting secrets
# use --overwrite where required with caution
# set all secrets to a file 
export ANTIDOTE_SECRET_PATH=trial-alerts/serviceAccountCredentials
export ANTIDOTE_SECRET_FILE=antidote-infrastructure-6d1421383e6c.json
for f in default staging production integration test demo
do
    antidote secrets set --file $ANTIDOTE_SECRET_FILE $ANTIDOTE_SECRET_PATH --env $f
done

# set all secrets to a value
export ANTIDOTE_SECRET_PATH=trial-alerts/gitSshPrivateKey
export ANTIDOTE_SECRET_VALUE="notused"
for f in default staging production integration test demo
do
    antidote secrets set --value $ANTIDOTE_SECRET_VALUE $ANTIDOTE_SECRET_PATH --env $f
done


export ANTIDOTE_SECRET_PATH=buildbot/github/secret
export ANTIDOTE_SECRET_PATH=buildbot/github/token
for f in build default staging production integration test demo
do
    antidote secrets get $ANTIDOTE_SECRET_PATH --env $f
done
