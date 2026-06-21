USE ds_project;

SELECT * FROM ds_salaries LIMIT 10;

SELECT COUNT(*) 
FROM ds_salaries;

SELECT AVG(salary_in_usd) AS avg_salary
FROM ds_salaries;

SELECT experience_level, AVG(salary_in_usd) AS avg_salary
FROM ds_salaries
GROUP BY experience_level
ORDER BY avg_salary DESC;

SELECT company_location, AVG(salary_in_usd) AS avg_salary
FROM ds_salaries
GROUP BY company_location
ORDER BY avg_salary DESC;

SELECT job_title, AVG(salary_in_usd) AS avg_salary
FROM ds_salaries
GROUP BY job_title
ORDER BY avg_salary DESC
LIMIT 10;

SELECT remote_ratio, AVG(salary_in_usd) AS avg_salary
FROM ds_salaries
GROUP BY remote_ratio
ORDER BY avg_salary DESC;