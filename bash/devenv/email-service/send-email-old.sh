# kubectl port-forward svc/email-service 8888:80
curl localhost:9004/templates/trials-alert \
    -X POST \
    -H 'Content-Type: application/json; charset=utf-8' \
    -d @- << EOF
{
    "recipient": {
        "email": "peter.metcalf@antidote.me",
        "locale": "en",
        "user_role": "patient"
    },
    "context": {
        "is_first_email": false,
        "studies": [
            {
               "id": "test-trial-id",
               "trial": {
                  "id_info": {
                     "nct_id": "test"
                   },
                "intervention": [],
                "brief_title": "an email test"
                },
                "distance": 12.12
             }
         ],
        "patient": {
            "profile_id": "1da2d3e8-4508-54da-bc24-0f74f8e79417"
        },
        "campaign": {
            "name": "test",
            "source": "antidote",
            "medium": "email"
        }
    },
    "categories": ["test-category" ]
}
EOF
