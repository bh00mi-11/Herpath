-- HERPATH INDIA: SQLite Analysis Queries
-- Database: data/processed/herpath_india.db (Tables: states, districts)

-- 1. National Summary Metrics (Calculated from raw counts)
SELECT
    SUM(population) AS total_population,
    ROUND(SUM(female_literate) * 100.0 / SUM(female_pop), 2) AS national_female_literacy_pct,
    ROUND(SUM(male_literate) * 100.0 / SUM(male_pop), 2) AS national_male_literacy_pct,
    ROUND(SUM(female_workers) * 100.0 / SUM(female_pop), 2) AS national_female_wpr_pct,
    ROUND(SUM(male_workers) * 100.0 / SUM(male_pop), 2) AS national_male_wpr_pct
FROM states;

-- 2. Top 10 States by Female Literacy Rate vs. Female WPR
SELECT
    state_name,
    female_literacy_rate,
    female_wpr,
    wpr_gender_gap,
    edu_emp_gap_index
FROM states
ORDER BY female_literacy_rate DESC
LIMIT 10;

-- 3. Quadrant Classification using CASE Statements
SELECT
    state_name,
    female_literacy_rate,
    female_wpr,
    CASE
        WHEN female_literacy_rate >= (SELECT AVG(female_literacy_rate) FROM states)
         AND female_wpr >= (SELECT AVG(female_wpr) FROM states) THEN 'High Edu - High WPR'
        WHEN female_literacy_rate >= (SELECT AVG(female_literacy_rate) FROM states)
         AND female_wpr < (SELECT AVG(female_wpr) FROM states) THEN 'High Edu - Low WPR (Gap)'
        WHEN female_literacy_rate < (SELECT AVG(female_literacy_rate) FROM states)
         AND female_wpr >= (SELECT AVG(female_wpr) FROM states) THEN 'Low Edu - High WPR'
        ELSE 'Low Edu - Low WPR'
    END AS quadrant_category
FROM states
ORDER BY edu_emp_gap_index DESC;

-- 4. Count of States in Each Quadrant (GROUP BY + Subquery)
SELECT
    quadrant_category,
    COUNT(*) AS state_count,
    ROUND(AVG(female_literacy_rate), 2) AS avg_female_literacy,
    ROUND(AVG(female_wpr), 2) AS avg_female_wpr
FROM (
    SELECT
        state_name,
        female_literacy_rate,
        female_wpr,
        CASE
            WHEN female_literacy_rate >= (SELECT AVG(female_literacy_rate) FROM states)
             AND female_wpr >= (SELECT AVG(female_wpr) FROM states) THEN 'High Edu - High WPR'
            WHEN female_literacy_rate >= (SELECT AVG(female_literacy_rate) FROM states)
             AND female_wpr < (SELECT AVG(female_wpr) FROM states) THEN 'High Edu - Low WPR (Gap)'
            WHEN female_literacy_rate < (SELECT AVG(female_literacy_rate) FROM states)
             AND female_wpr >= (SELECT AVG(female_wpr) FROM states) THEN 'Low Edu - High WPR'
            ELSE 'Low Edu - Low WPR'
        END AS quadrant_category
    FROM states
) sub
GROUP BY quadrant_category
ORDER BY state_count DESC;

-- 5. JOIN Districts and States: Districts with Above-State-Average Female Literacy but Below-State-Average Female WPR
SELECT
    d.state_name,
    d.district_name,
    d.female_literacy_rate AS dist_fem_lit,
    s.female_literacy_rate AS state_fem_lit,
    d.female_wpr AS dist_fem_wpr,
    s.female_wpr AS state_fem_wpr
FROM districts d
JOIN states s ON d.state_name = s.state_name
WHERE d.female_literacy_rate > s.female_literacy_rate
  AND d.female_wpr < s.female_wpr
ORDER BY (d.female_literacy_rate - d.female_wpr) DESC
LIMIT 15;

-- 6. Agricultural Dependency vs. Female WPR (State-level)
SELECT
    state_name,
    female_wpr,
    agri_worker_share,
    marginal_worker_share,
    graduate_rate
FROM states
WHERE agri_worker_share > 50
ORDER BY female_wpr DESC;
