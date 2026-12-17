
WITH first_step AS (
   WITH next_step AS (
      SELECT DISTINCT universe_id, next_step as step
      FROM `antidote-infrastructure.bi_load_tables.universe_premiumstep`
   ),
   step AS (
      SELECT DISTINCT universe_id, step
      FROM `antidote-infrastructure.bi_load_tables.universe_premiumstep`
   )
   SELECT step.universe_id, step
   FROM step
   LEFT JOIN next_step
     ON next_step.universe_id = step.universe_id
     AND next_step.step = step.step
)
SELECT * from first_step
WHERE universe_id = '61e4019b-6621-40f0-a87f-b8f0ee234e3f'

SELECT universe_id, step, next_step, reject_step
FROM `antidote-infrastructure.bi_load_tables.universe_premiumstep` 
WHERE universe_id = '61e4019b-6621-40f0-a87f-b8f0ee234e3f'




WITH next_step AS (
   SELECT DISTINCT universe_id, next_step AS step
   FROM `antidote-infrastructure.bi_load_tables.universe_premiumstep`
),
step AS (
   SELECT DISTINCT universe_id, step
   FROM `antidote-infrastructure.bi_load_tables.universe_premiumstep`
),
reject_step AS (
   SELECT DISTINCT universe_id, reject_step AS step
   FROM `antidote-infrastructure.bi_load_tables.universe_premiumstep`
)
SELECT step.universe_id, step.step, *
FROM step
LEFT JOIN next_step ON next_step.universe_id = step.universe_id AND next_step.step = step.step
LEFT JOIN reject_step ON reject_step.universe_id = step.universe_id AND reject_step.step = step.step
WHERE next_step.universe_id IS NULL and reject_step.universe_id IS NULL
AND step.universe_id = '61e4019b-6621-40f0-a87f-b8f0ee234e3f'






WITH RECURSIVE included_parts(universe_id, ordinal, step, next_step, reject_step) AS (
    SELECT universe_id, row_number() over (PARTITION BY universe_id), step, next_step, reject_step
    FROM universe_steps us1
    WHERE step NOT IN
      (
        SELECT DISTINCT step FROM (
          SELECT next_step step FROM universe_steps us2 WHERE us2.universe_id = us1.universe_id
          UNION ALL
          SELECT reject_step step FROM universe_steps us2 WHERE us2.universe_id = us1.universe_id
        ) AS s
        WHERE step IS NOT NULL
      )
  UNION ALL
    SELECT p.universe_id, pr.ordinal + 1, p.step, p.next_step, p.reject_step
    FROM included_parts pr, universe_steps p
    WHERE p.step = pr.next_step AND p.universe_id = pr.universe_id
  )
SELECT *
FROM included_parts
WHERE universe_id = '61e4019b-6621-40f0-a87f-b8f0ee234e3f'




WITH RECURSIVE included_steps(universe_id, ordinal, step, next_step, reject_step) AS (
    SELECT universe_id, 0, step, next_step, reject_step
    FROM universe_steps us1
    WHERE step NOT IN
      (
        SELECT DISTINCT step FROM (
          SELECT next_step step FROM universe_steps us2 WHERE us2.universe_id = us1.universe_id
          UNION ALL
          SELECT reject_step step FROM universe_steps us2 WHERE us2.universe_id = us1.universe_id
        ) AS s
        WHERE step IS NOT NULL
      )
  UNION
    SELECT p.universe_id, pr.ordinal + 1, p.step, p.next_step, p.reject_step
    FROM included_steps pr, universe_steps p
    WHERE p.step = pr.next_step AND p.universe_id = pr.universe_id
  )
SELECT *
FROM included_steps
WHERE universe_id = '61e4019b-6621-40f0-a87f-b8f0ee234e3f'
ORDER BY universe_id, ordinal



          

select *
    FROM universe_steps us1
    WHERE step NOT IN
      (
        SELECT DISTINCT step FROM (
          SELECT next_step step FROM universe_steps us2 WHERE us2.universe_id = us1.universe_id
          UNION ALL
          SELECT reject_step step FROM universe_steps us2 WHERE us2.universe_id = us1.universe_id
        ) AS s
        WHERE step IS NOT NULL
      )
    AND universe_id = '61e4019b-6621-40f0-a87f-b8f0ee234e3f'



WITH RECURSIVE included_parts(universe_id, step, next_step) AS (
    SELECT universe_id, step, next_step FROM universe_steps
    WHERE step = 'medical_records_review'
  UNION ALL
    SELECT p.universe_id, p.next_step, p.step
    FROM included_parts pr, universe_steps p
    WHERE p.step = pr.next_step
      AND p.universe_id = pr.universe_id
  )
SELECT *
FROM included_parts




 SELECT step, count(*)
   FROM universe_steps
   group by step
   

GROUP BY sub_part

-------------------------------------------------------------------------------
-- bi etl
-------------------------------------------------------------------------------
-- stuff to be put in schemas/postgres/premium_v2/u
-- /home/peter/Development/antidote/bi_etl/schemas/postgres/premium_v2/universe_steps.sql

-- stuff for bi_load_bigquery_db/bq_queries/
-- /home/peter/Development/antidote/bi_etl/bi_load_bigquery_db/bq_queries/premium_v2_universe_steps






WHERE cmr.contract in (
  SELECT DISTINCT contract
  FROM premium_v2.universes u
  INNER JOIN premium_v2.universe_steps us ON us.universe_id = u.id
  WHERE us.step = 'medical_records_review'
  )



WHERE mu.universe_id in (
  SELECT DISTINCT universe_id
  FROM premium_v2.universe_steps
  WHERE step = 'medical_records_review'
  )
