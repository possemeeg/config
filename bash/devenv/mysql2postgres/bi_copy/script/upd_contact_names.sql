update premium_v2.pii
set 
  contact_first_name = $2,
  contact_last_name = $3
where profile_id = $1
and contact_first_name is null and contact_last_name is null

