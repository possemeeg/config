select profile.profile_id, account.contact_first_name, account.contact_last_name
from patient
inner join account on account.account_id = patient.account_id
inner join profile on profile.patient_id = patient.patient_id
where account.contact_first_name != patient.first_name
 or account.contact_last_name != patient.last_name
;

