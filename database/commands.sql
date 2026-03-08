/* SCHEMA OF DATABASE */
/* POINTS SYSTEM */
CREATE TABLE points (standing INTEGER PRIMARY KEY, driver_points INTEGER, driver_multiplier INTEGER, team_points INTEGER, team_multiplier INTEGER);
INSERT INTO points VALUES 
    (1, 10, 25, 10, 8),
    (2, 9, 18, 7, 6),
    (3, 8, 15, 5, 4),
    (4, 7, 12, 3, 2),
    (5, 6, 10, 1, 1),
    (6, 5, 8, NULL, NULL),
    (7, 4, 6, NULL, NULL),
    (8, 3, 4, NULL, NULL),
    (9, 2, 2, NULL, NULL),
    (10, 1, 1, NULL, NULL);

/* CORRECT BONUS VALUE */
CREATE TABLE bonus (bonus INTEGER);
INSERT INTO bonus VALUES (25);

/* PLAYERS */
CREATE TABLE players (id INTEGER PRIMARY KEY AUTOINCREMENT, name VARCHAR(10));
INSERT INTO players (name) VALUES ('Martin'), ('Honza'), ('Ladislav');

/* DRIVERS */
CREATE TABLE drivers (id INTEGER PRIMARY KEY AUTOINCREMENT, name VARCHAR(50));
INSERT INTO drivers (name) VALUES 
    ('Pierre Gasly'), ('Franco Colapinto'), ('Fernando Alonso'), ('Lance Stroll'), ('Nico Hulkenberg'), ('Gabriel Bortoleto'), 
    ('Sergio Perez'), ('Valtteri Bottas'), ('Charles Leclerc'), ('Lewis Hamilton'), ('Esteban Ocon'), ('Oliver Bearman'), 
    ('Lando Norris'), ('Oscar Piastri'), ('George Russell'), ('Kimi Antonelli'), ('Liam Lawson'), ('Arvid Lindblad'), 
    ('Max Verstappen'), ('Isack Hadjar'), ('Carlos Sainz'), ('Alexander Albon');

/* TEAMS */
CREATE TABLE teams (id INTEGER PRIMARY KEY AUTOINCREMENT, name VARCHAR(50));
INSERT INTO teams (name) VALUES
    ('Alpine'), ('Aston Martin'), ('Audi'), ('Cadillac'), ('Ferrari'), ('Haas F1 Team'),
    ('McLaren'), ('Mercedes'), ('Racing Bulls'), ('Red Bull Racing'), ('Williams');

/* TIPS */
CREATE TABLE tips (
    player_id INTEGER REFERENCES players(id) ON DELETE CASCADE, 
    standing_tip INTEGER REFERENCES points(standing),
    driver_tip INTEGER REFERENCES drivers(id),
    team_tip INTEGER REFERENCES teams(id),
    PRIMARY KEY (player_id, standing_tip)
);

INSERT INTO tips VALUES
    (1, 1, 19, 7), (1, 2, 15, 8), (1, 3, 14, 10), (1, 4, 13, 11), (1, 5, 16, 5),
    (1, 6, 21, NULL), (1, 7, 9, NULL), (1, 8, 20, NULL), (1, 9, 10, NULL), (1, 10, 6, NULL),
    (2, 1, 19, 8), (2, 2, 14, 10), (2, 3, 15, 7), (2, 4, 13, 2), (2, 5, 3, 11),
    (2, 6, 16, NULL), (2, 7, 9, NULL), (2, 8, 21, NULL), (2, 9, 20, NULL), (2, 10, 6, NULL),
    (3, 1, 15, 8), (3, 2, 19, 7), (3, 3, 14, 10), (3, 4, 13, 2), (3, 5, 16, 5),
    (3, 6, 3, NULL), (3, 7, 9, NULL), (3, 8, 10, NULL), (3, 9, 4, NULL), (3, 10, 1, NULL);