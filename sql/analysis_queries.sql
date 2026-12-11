```sql
-- 1. Average salary by year
SELECT
    t.work_year,
    COUNT(*) AS total_jobs,
    ROUND(AVG(f.salary_in_usd), 2) AS average_salary_usd
FROM fact_job_salary f
JOIN dim_time t ON f.time_id = t.time_id
GROUP BY t.work_year
ORDER BY t.work_year;


-- 2. Average salary by experience level
SELECT
    e.experience_level_label,
    COUNT(*) AS total_jobs,
    ROUND(AVG(f.salary_in_usd), 2) AS average_salary_usd
FROM fact_job_salary f
JOIN dim_experience e ON f.experience_id = e.experience_id
GROUP BY e.experience_level_label
ORDER BY average_salary_usd DESC;


-- 3. Average salary by employment type
SELECT
    e.employment_type_label,
    COUNT(*) AS total_jobs,
    ROUND(AVG(f.salary_in_usd), 2) AS average_salary_usd
FROM fact_job_salary f
JOIN dim_employment e ON f.employment_id = e.employment_id
GROUP BY e.employment_type_label
ORDER BY average_salary_usd DESC;


-- 4. Average salary by work mode
SELECT
    e.work_mode,
    COUNT(*) AS total_jobs,
    ROUND(AVG(f.salary_in_usd), 2) AS average_salary_usd
FROM fact_job_salary f
JOIN dim_employment e ON f.employment_id = e.employment_id
GROUP BY e.work_mode
ORDER BY average_salary_usd DESC;


-- 5. Average salary by role family
SELECT
    j.role_family,
    COUNT(*) AS total_jobs,
    ROUND(AVG(f.salary_in_usd), 2) AS average_salary_usd
FROM fact_job_salary f
JOIN dim_job j ON f.job_id = j.job_id
GROUP BY j.role_family
HAVING COUNT(*) >= 50
ORDER BY average_salary_usd DESC;
```
