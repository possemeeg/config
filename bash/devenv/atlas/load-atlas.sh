venv-atlas
mkdir -p /tmp/data/{condition-suggest,patient-store,trial-store}
export ES_HOST=localhost
export INPUT_BUCKET=antidote-demo-data
export CONDITION_SUGGEST_FIXTURES_PREFIX=atlas/match/condition-suggest
export PATIENT_STORE_FIXTURES_PREFIX=atlas/patient-store
export TRIAL_STORE_FIXTURES_PREFIX=atlas/trial-store
pushd ~/Development/antidote/atlas/data_loader
/bin/bash -c ". populate_data.sh"
popd
