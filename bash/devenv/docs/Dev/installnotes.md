# My IP
86.190.206.42
109.148.8.65


# Setting up antidote-sdk
Needed requirements
vault keys confusing. didn't need them
python version outdated
```
sudo snap install helm --classic
```

# First steps
This may do the requiremenst bit. I did ```antidote secrets``` before anything else.
```
antidote images build
```

# From Will

helm version 2.16.11
google groups developers domain

# From seb

kubernetes version - sebs
```
Client Version: version.Info{Major:"1", Minor:"10", GitVersion:"v1.10.2", GitCommit:"81753b10df112992bf51bbc2c2f85208aad78335", GitTreeState:"clean", BuildDate:"2018-04-27T09:22:21Z", GoVersion:"go1.9.3", Compiler:"gc", Platform:"linux/amd64"}
Server Version: version.Info{Major:"1", Minor:"14", GitVersion:"v1.14.1", GitCommit:"b7394102d6ef778017f2ca4046abbaa23b88c290", GitTreeState:"clean", BuildDate:"2019-04-08T17:02:58Z", GoVersion:"go1.12.1", Compiler:"gc", Platform:"linux/amd64"}
```

will need service account to deploy
bash script to swtich kubectl context

gcloud auth

not using vault
no main access to kms

could deploy app to minikube
run match-api locally : readme 
use minikube good for testing.
run local rather.


# Setting Up
## 1 Setup Laptop
Slack
Github ssh key
careful of Ubuntu 20.10 - had to build my own python 7
### python 3.7 is required (found at least one deprecated use time.clock)
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt-get update
sudo apt-get install python3.7

## 2 Install helm
Version: v2.16.12
Bin: helm-v2.16.12-linux-amd64.tar.gz
Doc: https://helm.sh/docs/intro/install/
```
helm init
```
## 3 Install gcloud
google groups developers domain
check gsutil if setting up own sim links / coping
### Then:
```
gcloud init
gcloud kms keys describe --location=global --keyring=vault vault-init

```
### Test encrypt:
Where README.md is a file
Encrypt:
```
gcloud kms encrypt --plaintext-file=README.md --ciphertext-file=README.md.encrypted --location=global --keyring=vault --key=vault-init
```
Decrypt:
```
gcloud kms decrypt --plaintext-file=README.md.plain --ciphertext-file=README.md.encrypted --location=global --keyring=vault --key=vault-init
```
- Use project antidote-infrastructure

## 4 Docker
https://docs.docker.com/engine/install/ubuntu/#install-using-the-repository
used repository method
used apt-key add - got warning and then copied /etc/apt/trusted.gpg ->  /etc/apt/trusted.gpg.d/docker.gpg

## 5 Install Kubernetes
### Kubectl
https://kubernetes.io/docs/tasks/tools/
Latest stable: curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt
curl -LO "https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/linux/amd64/kubectl"

### Minicube
minikube start --kubernetes-version=v1.14.1

### test version
kubectl version

## 6 antidote-sdk
### Vault keys section needs updating.
user requires google groups developers domain
user must have done gcloud init and logged on 
see test encrupt and decrypt above to see if has access
### Python version needs updating.
3.7 mentioned in BE Engineers - Getting Started
3.8 works with antidote-sdk so far
match-api local needs 3.7 - 3.8 fails
### Requirements
~/Documents/gdrive/antidote-sdk/requirements.txt


## 7 match-api
clone
cd match-api
antidote images build
antidote chart package
kubectl config current-context
antidote chart deploy

### dependencies:
atlas
- minikube: minikube ssh "sudo sysctl -w vm.max_map_count=262144"
- https://www.elastic.co/guide/en/elasticsearch/reference/current/vm-max-map-count.html
concept-cache
antidote-concept-graph

### Local
#### Against local minikube env
cp match-api/run.py .
clone git@github.com:trialreach/socrates.git
export SOCRATES_DIR=<socrates dir>
export CONCEPT_CACHE_TEST_MODE=1
export ELASTIC_USERNAME=match-client
export ELASTIC_PASSWORD=$(kubectl get secrets match-ts -o json | jq .data.elastic_password -r | base64 -d)

ES_HOST -> forward 9200 from atlas service in k8s
kubectl port-forward service/atlas 9200:9200

export ES_HOST=localhost
export GOOGLE_PLACES_KEY=$(kubectl get secrets match-ts -o json | jq .data.google_places_key -r | base64 -d)

#### Against staging (see match-api readme)
gcloud container clusters get-credentials staging-cluster
kubectl config current-context
should be gke_antidote-infrastructure_europe-west1-c_staging-cluster
export ELASTIC_ENV=staging
export ELASTIC_PASSWORD=$(kubectl -n staging get secrets match-ts -o json | jq .data.elastic_password -r | base64 -d)
export GOOGLE_PLACES_KEY=$(kubectl -n staging get secrets match-ts -o json | jq .data.google_places_key -r | base64 -d)

## Troubles
### Error: stat /home/peter/.helm/repository/local: no such file or directory
run helm init


### ERROR: (gcloud.kms.encrypt) PERMISSION_DENIED: Permission 'cloudkms.cryptoKeyVersions.useToEncrypt' denied on resource 'projects/antidote-infrastructure/locations/global/keyRings/vault/cryptoKeys/vault-init' (or it may not exist).
google groups developers domain

### google.auth.exceptions.DefaultCredentialsError: Could not automatically determine credentials. Please set GOOGLE_APPLICATION_CREDENTIAL
gcloud auth application-default login

### FileNotFoundError: [Errno 2] No such file or directory: '.build-facts/last-build'
In wrong directory!


### [tiller] 2020/11/11 10:01:51 failed install perform step: validation failed: unable to recognize "": no matches for kind "Deployment" in version "extensions/v1beta1"

#### Kubernetes version
Commands:
```
kubectl version
minikube delete
minikube start --kubernetes-version=v1.14.1
```

### Error: could not find tiller

run helm init


### [tiller] 2020/11/11 10:57:33 failed install perform step: release match-ts-default failed: timed out waiting for the condition
