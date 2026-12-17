if [ "don" == "nt" ]
then
    # to get latest ip
    curl ifconfig.me
    curl ifcfg.me 
    
    # create new firewall rules
    gcloud compute firewall-rules create airflowinterface-pete --allow=tcp:8000 \
        --direction=ingress --description="Pete home" --source-ranges="$(curl ipinfo.io | jq -r '.ip')/32" \
        --network="https://www.googleapis.com/compute/v1/projects/antidote-infrastructure/global/networks/default"
        --target-tags="dataengineering" --project antidote-infrastructure
fi

# update firewall rules
gcloud auth application-default set-quota-project antidote-infrastructure
gcloud config set project antidote-infrastructure

gcloud compute firewall-rules update airflowinterface-pete --allow=tcp:8000 \
  --description="Pete home accessing bi airflow web interface" --source-ranges="$(curl ipinfo.io | jq -r '.ip')/32" \
  --target-tags="dataengineering" --project antidote-infrastructure


echo "start here: http://35.205.36.44:8000"
