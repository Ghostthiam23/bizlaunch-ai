-- Create Database
CREATE DATABASE IF NOT EXISTS bizlaunch_ai;
USE bizlaunch_ai;

-- Drop existing tables (for fresh setup)
DROP TABLE IF EXISTS proposals;
DROP TABLE IF EXISTS users;

-- Users Table
-- Stores user account information and authentication details
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'Unique user identifier',
    fullname VARCHAR(120) NOT NULL COMMENT 'Full name of the user',
    email VARCHAR(120) UNIQUE NOT NULL COMMENT 'Unique email address',
    password_hash VARCHAR(255) NOT NULL COMMENT 'Hashed password for security',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Account creation timestamp',
    INDEX idx_email (email) COMMENT 'Index for faster email lookups'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Stores user account information';

-- Proposals Table
-- Stores generated business proposals for each user
CREATE TABLE proposals (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'Unique proposal identifier',
    user_id INT NOT NULL COMMENT 'Foreign key reference to user',
    business_name VARCHAR(255) NOT NULL COMMENT 'Name of the business',
    product_description TEXT NOT NULL COMMENT 'Description of the product/service',
    target_market VARCHAR(255) NOT NULL COMMENT 'Target market for the business',
    problem_solved TEXT NOT NULL COMMENT 'The problem being addressed',
    revenue_model VARCHAR(255) NOT NULL COMMENT 'How the business generates revenue',
    budget DECIMAL(10, 2) NOT NULL COMMENT 'Budget allocated for the business',
    generated_proposal LONGTEXT NOT NULL COMMENT 'Complete AI-generated proposal',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Proposal generation timestamp',
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE COMMENT 'Cascade delete when user is deleted',
    INDEX idx_user_id (user_id) COMMENT 'Index for faster user proposal lookups',
    INDEX idx_created_at (created_at) COMMENT 'Index for sorting by date'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Stores AI-generated business proposals';

-- Create views for useful queries

-- View: User Proposal Statistics
CREATE OR REPLACE VIEW user_proposal_stats AS
SELECT 
    u.id,
    u.fullname,
    u.email,
    COUNT(p.id) as total_proposals,
    MAX(p.created_at) as last_proposal_date,
    u.created_at as member_since
FROM users u
LEFT JOIN proposals p ON u.id = p.user_id
GROUP BY u.id, u.fullname, u.email, u.created_at;

-- View: Recent Proposals
CREATE OR REPLACE VIEW recent_proposals AS
SELECT 
    p.id,
    p.user_id,
    u.fullname as user_name,
    p.business_name,
    p.created_at,
    CHAR_LENGTH(p.generated_proposal) as proposal_length
FROM proposals p
JOIN users u ON p.user_id = u.id
ORDER BY p.created_at DESC;

-- Display confirmation
SELECT 'BizLaunch AI Database Setup Complete!' as status;
SHOW TABLES;
