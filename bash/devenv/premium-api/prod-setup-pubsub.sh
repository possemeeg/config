#  call start-bg-processes.sh first
. ~/Development/venv/pubsub/bin/activate
pushd ~/Development/devenv/pubsub
python setup.py -c config/prod-premium-api.yaml
popd



#. ~/Development/venv/pubsub-samples/bin/activate
#$(gcloud beta emulators pubsub env-init) # set as this eg export PUBSUB_EMULATOR_HOST=localhost:8085
#pushd ~/Development/devenv/pubsub/from_sample
#python publisher.py antidote-infrastructure create dev-patient-events
#python publisher.py antidote-infrastructure create dev-unprocessable-messages
#python subscriber.py antidote-infrastructure create dev-patient-events dev-event-to-premium
#popd

