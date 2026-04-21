CREATE DATABASE scraping;
USE scraping;
CREATE TABLE pages 
(
id BIGINT(7) NOT NULL AUTO_INCREMENT, 
title VARCHAR(200),
content VARCHAR(10000),
created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
PRIMARY KEY(id)
); 

Describe pages;

INSERT INTO pages (title, content) VALUES ("Test page titel", 
"This is some test page content. It can be  up to 10000 characters long.");

SELECT * FROM pages;

SHOW DATABASES;

ALTER DATABASE scraping CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci;
ALTER TABLE pages CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
ALTER TABLE pages CHANGE title title VARCHAR(200) CHARACTER SET utf8mb4 COLLATE
utf8mb4_unicode_ci;
ALTER TABLE pages CHANGE content content VARCHAR(10000) CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
