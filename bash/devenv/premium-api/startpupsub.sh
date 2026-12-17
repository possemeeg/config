gcloud beta emulators pubsub start --project=antidote-infrastructure &

cd ~/Development/sample/python-pubsub/samples/snippets
ve-pubsub-samples
$(gcloud beta emulators pubsub env-init)
python publisher.py antidote-infrastructure create dev-patient-events
python publisher.py antidote-infrastructure create dev-unprocessable-messages
python subscriber.py antidote-infrastructure create dev-patient-events dev-event-to-premium
python publisher.py antidote-infrastructure publish dev-patient-events
python subscriber.py antidote-infrastructure receive dev-event-to-premium
