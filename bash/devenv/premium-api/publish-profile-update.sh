. ~/Development/venv/pubsub/bin/activate
pushd ~/Development/devenv/pubsub
python publish.py -c config/premium-api.yaml -m messages/premium_profile_updated.yaml
popd
