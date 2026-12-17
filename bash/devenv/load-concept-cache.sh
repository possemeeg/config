# load-concept-cache.sh
export CONCEPT_CACHE_LOCAL_DIR=/tmp/concept-cache
mkdir /tmp/concept-cache > /dev/null 2>&1 || echo 'dir exists'
gsutil -m cp gs://antidote-concept-cache/* /tmp/concept-cache

