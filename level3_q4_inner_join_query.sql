-- ==========================================================================
-- Course: Database Systems
-- Level: Level 3 - Joins & Indexes
-- Question: Inner Join Query
-- Description:
-- Write SQL joining COURSES and USERS on id.
-- ==========================================================================

-- --- Boilerplate / Starter Code ---
-- SELECT * FROM COURSES 

-- --- Solution Code ---
SELECT * FROM COURSES INNER JOIN USERS ON COURSES.id = USERS.id;