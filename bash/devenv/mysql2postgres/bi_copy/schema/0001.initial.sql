CREATE TABLE bi_test.universe (
  id varchar(36) NOT NULL PRIMARY KEY,
  curated_only int DEFAULT NULL,
  created_at timestamp NULL DEFAULT NULL,
  updated_at timestamp NULL DEFAULT NULL,
  agency varchar(300) DEFAULT NULL,
  description varchar(1024) DEFAULT NULL,
  allow_premium_trials int NOT NULL,
  status varchar(32) NOT NULL,
  patient_data_reusable int NOT NULL,
  universe_type varchar(32) DEFAULT NULL,
  contract varchar(300) DEFAULT NULL,
  zendesk_ticket_subject varchar(300) DEFAULT NULL
);
