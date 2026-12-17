PROFILE_ID="2f1a3012-6c23-5de4-a4b5-88809cee1df1"

# don't forget:
# sudo su k8sstaging -c 'kubectl port-forward svc/premium-api -n staging 5001:80'
STAGING_URL="http://localhost:5001"
STAGING_KEY="93979a6c889344d18012c00bf75e3cc2"

URL="$STAGING_URL"
KEY="$STAGING_KEY"

curl ${URL}/premium/${PROFILE_ID}/steps -s \
    -XPOST \
    -H "Content-Type: application/json; charset=utf-8" \
    -H "x-api-key: ${KEY}" \
    --data-binary @- << EOF
{
  "data": {
    "step_name": "site_review"
  },
  "meta": {
    "group_ids": [
      "4072df1e-ab43-4b93-b7ef-5c63a9a7a70e"
    ],
    "user_id": "auth0|12345"
  }
}
EOF



