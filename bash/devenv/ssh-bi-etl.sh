gcloud beta compute scp --zone "europe-west1-c" --project "antidote-infrastructure" ~/.ssh/bi-etl/id_ed25519 bi-etl:~/.ssh/
gcloud beta compute ssh --zone "europe-west1-c" "bi-etl" --project "antidote-infrastructure" -- 'bash; rm  ~/.ssh/id_ed25519'
