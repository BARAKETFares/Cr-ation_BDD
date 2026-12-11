CREATE DATABASE Games
USE Games

CREATE TABLE GENRE(
	idGenre int PRIMARY KEY NOT NULL,
	nameGenre VARCHAR(100) UNIQUE
)

CREATE TABLE PUBLISHER(
	idPublisher int PRIMARY KEY NOT NULL,
	namePublisher VARCHAR(100) UNIQUE
)

CREATE TABLE PLATFORM(
	idPlatform int PRIMARY KEY NOT NULL,
	platformName VARCHAR(100) UNIQUE
)

CREATE TABLE GAMES(
	idGame int PRIMARY KEY NOT NULL,
	gameName VARCHAR(200) NOT NULL,

	idGenre int FOREIGN KEY REFERENCES GENRE(idGenre) NOT NULL,
	idPlatform int FOREIGN KEY REFERENCES PLATFORM(idPlatform),
	idPublisher int FOREIGN KEY REFERENCES PUBLISHER(idPublisher) NOT NULL,

	year int NOT NULL,
)

CREATE TABLE SALES(
	idSale int PRIMARY KEY NOT NULL,
	
	na_sales decimal(6,2) NOT NULL,
	eu_sales decimal(6,2) NOT NULL,
	jp_sales decimal(6,2) NOT NULL,
	other_sales decimal(6,2) NOT NULL,
	global_sales decimal(6,2) NOT NULL,

	idGame int FOREIGN KEY REFERENCES GAMES(idGame) NOT NULL
)