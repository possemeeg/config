RESP=$(curl https://reify-proxy-v2-7ve3cdd5oq-uc.a.run.app/oauth/token \
    -X POST \
    -H 'Accept: application/json' \
    -H 'Content-Type: application/json' \
    --data-binary @- << EOF
{
  "client_id": "ok3CNQIf1KBViPlACSsaQzjFlvrsMJgZ",
  "client_secret": "_oFNmehLSvRiuDEU55ENTgji_L5_3o-3ioNpewRHKUVjIY9EdXhNWEMnh_jLZVyh", 
  "grant_type": "client_credentials",
  "audience": "https://staging.api.studyteamapp.com/rpi"
}
EOF
)

TOKEN_TYPE=$(echo $RESP | jq -r '.token_type')
ACCESS_TOKEN=$(echo $RESP | jq -r '.access_token')

curl "https://reify-proxy-v2-7ve3cdd5oq-uc.a.run.app/rpi/events?eventTypes=v1.contactAttempt.changed&eventTypes=v1.contactAttempt.deleted&eventTypes=v1.contactAttempt.created&eventTypes=v1.patient.referralAcknowledged&eventTypes=v1.patient.statusChanged&eventTypes=v1.patient.created&limit=50" \
    -H 'Accept: application/json' \
    -H 'Content-Type: application/json' \
    -H "Authorization: $TOKEN_TYPE $ACCESS_TOKEN" \
    | jq
