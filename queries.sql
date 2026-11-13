-- ==================================
-- 1. TABLES
-- ==================================

CREATE TABLE companies (
    id INTEGER PRIMARY KEY,
    name TEXT
);

CREATE TABLE listings (
    id INTEGER PRIMARY KEY,
    title TEXT,
    company_id INTEGER,
    location TEXT,
    posted_date TEXT,
    FOREIGN KEY (company_id) REFERENCES companies(id)
);


-- ==================================
-- 2. DATA
-- ==================================
INSERT INTO companies (id, name)
VALUES
(1, 'TechNova Solutions'),
(2, 'CodeCraft Labs'),
(3, 'ByteWorks');



INSERT INTO listings (id, title, company_id, location, posted_date)
VALUES
(1, 'Python Backend Developer Intern', 1, 'Remote, Pakistan', '2026-11-10'),
(2, 'Junior Software Developer', 1, 'Lahore, Pakistan', '2026-11-08'),
(3, 'Frontend Developer Intern', 2, 'Lahore, Pakistan', '2026-11-09'),
(4, 'Python Automation Intern', 2, 'Remote, Pakistan', '2026-11-11'),
(5, 'Junior Web Developer', 2, 'Islamabad, Pakistan', '2026-11-07'),
(6, 'Python Data Analyst Intern', 3, 'Remote, Pakistan', '2026-11-12'),
(7, 'UI UX Design Intern', 3, 'Karachi, Pakistan', '2026-11-06'),
(8, 'Cloud Engineering Intern', 3, 'Lahore, Pakistan', '2026-11-05'),
(9, 'Software Engineering Intern', 3, 'Islamabad, Pakistan', '2026-11-10'),
(10, 'Python Software Developer Intern', 3, 'Remote, Pakistan', '2026-11-13');


-- ==================================
-- 3. QUERIES
-- ==================================

-- Query 1: Find Python listings
SELECT title
FROM listings
WHERE title LIKE '%Python%';


-- Query 2: Display newest listings first
SELECT *
FROM listings
ORDER BY posted_date DESC;


-- Query 3: Count listings per company
SELECT company_id, COUNT(*)
FROM listings
GROUP BY company_id
ORDER BY company_id ASC;


-- Query 4: Display listings with company names
SELECT listings.title, companies.name
FROM companies
INNER JOIN listings
ON companies.id = listings.company_id;