# 10 Nov
- Installed things
- Need access to Contentfull
- Got antidote running - some notes.
   - Rquirements not right. May be because I tried antidote secrets first.
   - Vault keys section outdated?
   - encounter-api linting failed 
      - Tried install requirements
- 'Vault' - https://github.com/trialreach/antidote-sdk/blob/master/docs/intro-to-secrets.md
- Tried to:
    gcloud kms encrypt --plaintext-file=README.md --ciphertext-file=RMC --location=global --keyring=vault --key=vault-init
  got:
    ERROR: (gcloud.kms.encrypt) PERMISSION_DENIED: Permission 'cloudkms.cryptoKeyVersions.useToEncrypt' denied on resource 'projects/antidote-infrastructure/locations/global/keyRings/vault/cryptoKeys/vault-init' (or it may not exist).

google.api_core.exceptions.PermissionDenied: 403 Permission 'cloudkms.cryptoKeyVersions.useToDecrypt' denied on resource 'projects/antidote-infrastructure/locations/global/keyRings/vault/cryptoKeys/vault-init' (or it may not exist).

# 11 Nov
- got new laptop and started to set up
- been making notes
- At: deploy match-api to minikube
   - Had to set server version with minikube to
- Next: runnining it locally

# 12 Nov
- got match-api running in minikube - tested
- Q: update doc including convert MD to Doc?

# 13 Nov
- Updated BE Engineers - Getting started
- Q: requirements in antidote-sdk

# 16 Dec
- PLAT-1864 - parked - one easy win - will create pr
- PLAY-1672 - Lab reporting

# 7 Jan
- PLAT-1789 (Phone validation report)
    - in prog
    - may not be exactly like spreadsheet but something will be done
    - in data studio
    - old datasource discarded
- PLAT-1807
    - PLAT-1876, PLAT-1877, PLAT-1878
    - Need to know lab test data for GSK?
    - PLAT-1876 -funnel (for Astrazeneca) just needs testing and okaying
    - PLAT-1877 - done or easy - Astrazeneca only
    - PLAT-1807 - done for Astrazeneca - needed for GSK see question above?
- PLAT-1764
    - Need lab info for GSK.
    - Then should be reasonably straight forward adding stuff
- PLAT-1674
    - Essentially done - needs data and varifying

# 18 Jan
- Data studio connections
- Looker sponsor reports (3 different kinds)
- Data studio phone validation report
- Data studio finance report 
- Data studio marketing report
- PLAT-1889 - patient_controller_status dag off - e 


# 1 Feb
- investigate GCP pub sub queues etc.....
