-- Database used by both programs
CREATE DATABASE IF NOT EXISTS login;
USE login;

-- The two programs were written at different times and expect slightly
-- different tables. Run ONE of the blocks below.

-- (a) For login_gui.py (Tkinter app): two columns
CREATE TABLE IF NOT EXISTS login_details (
    Username VARCHAR(50)  NOT NULL,
    Password VARCHAR(100) NOT NULL
);

-- (b) For login_console.py (terminal app): adds an age column
-- DROP TABLE IF EXISTS login_details;
-- CREATE TABLE login_details (
--     username         VARCHAR(50)  NOT NULL,
--     password         VARCHAR(100) NOT NULL,
--     age_verification INT
-- );
