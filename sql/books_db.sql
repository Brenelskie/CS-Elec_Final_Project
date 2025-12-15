-- Create Database
CREATE DATABASE IF NOT EXISTS books_db;
USE books_db;

-- Create Table
CREATE TABLE IF NOT EXISTS books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    genre VARCHAR(150) NOT NULL,
    year_published INT NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert 20 Sample Books
INSERT INTO books (title, author, genre, year_published, description) VALUES
('The Great Gatsby', 'F. Scott Fitzgerald', 'Classic', 1925, 'A story of wealth, love, and the American dream.'),
('To Kill a Mockingbird', 'Harper Lee', 'Classic', 1960, 'A novel about racial injustice in the Deep South.'),
('1984', 'George Orwell', 'Dystopian', 1949, 'A chilling depiction of totalitarian society.'),
('Brave New World', 'Aldous Huxley', 'Dystopian', 1932, 'A futuristic world controlled by technology and conditioning.'),
('The Catcher in the Rye', 'J.D. Salinger', 'Coming-of-Age', 1951, 'A teenager’s struggle with identity and society.'),
('Moby-Dick', 'Herman Melville', 'Adventure', 1851, 'A sea captain’s obsession with a white whale.'),
('Pride and Prejudice', 'Jane Austen', 'Romance', 1813, 'A classic romance and social commentary.'),
('The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 1937, 'Bilbo Baggins embarks on a dangerous adventure.'),
('Harry Potter and the Sorcerer''s Stone', 'J.K. Rowling', 'Fantasy', 1997, 'The beginning of Harry Potter’s journey.'),
('The Fellowship of the Ring', 'J.R.R. Tolkien', 'Fantasy', 1954, 'The first part of the Lord of the Rings trilogy.'),
('The Da Vinci Code', 'Dan Brown', 'Thriller', 2003, 'A mystery involving secret societies and hidden messages.'),
('The Alchemist', 'Paulo Coelho', 'Adventure', 1988, 'A journey of personal legend and self-discovery.'),
('The Hunger Games', 'Suzanne Collins', 'Dystopian', 2008, 'A fight for survival in a brutal televised competition.'),
('Dune', 'Frank Herbert', 'Science Fiction', 1965, 'Epic political and ecological sci-fi adventure.'),
('The Girl with the Dragon Tattoo', 'Stieg Larsson', 'Thriller', 2005, 'A dark mystery involving crime and corruption.'),
('The Fault in Our Stars', 'John Green', 'Young Adult', 2012, 'A touching love story between two teenagers.'),
('The Maze Runner', 'James Dashner', 'Science Fiction', 2009, 'A boy wakes in a maze with no memory.'),
('Gone Girl', 'Gillian Flynn', 'Thriller', 2012, 'A psychological thriller about a missing woman.'),
('The Silent Patient', 'Alex Michaelides', 'Psychological Thriller', 2019, 'A woman stops speaking after her husband is killed.'),
('Atomic Habits', 'James Clear', 'Self-Help', 2018, 'A guide to building good habits and breaking bad ones.');
