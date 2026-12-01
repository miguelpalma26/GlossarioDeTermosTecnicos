CREATE DATABASE if not exists glossario;

USE glossario;

CREATE TABLE tb_usuarios (
 id_usuario INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
 login VARCHAR(20),
 senha VARCHAR(20)
);


CREATE TABLE tb_termos (
 id_termo INT PRIMARY KEY AUTO_INCREMENT,
 id_usuario INT NOT NULL,
 termo VARCHAR(500),
 definicao VARCHAR(500),
 categoria VARCHAR(500),

 FOREIGN KEY (id_usuario) REFERENCES tb_usuarios (id_usuario)
);

INSERT INTO tb_usuarios (id_usuario, login, senha)
VALUES (1, 'JamesOTop', 'SIXSEVEN');

INSERT INTO tb_usuarios (id_usuario, login, senha)
VALUES (2, 'Ronaldo', 'cafe');

INSERT INTO tb_usuarios (id_usuario, login, senha)
VALUES (3, 'JL123', 'seis');

INSERT INTO `glossario`.`tb_termos` (`id_usuario`, `termo`, `definicao`, `categoria`) 
VALUES ('1', 'Jogar', 'participar de um jogo ou esporte, lançar ou atirar algo, apostar dinheiro ou arriscar-se em alguma situação.', 'verbo');

INSERT INTO `glossario`.`tb_termos` (`id_usuario`, `termo`, `definicao`, `categoria`) 
VALUES ('2', 'Bonito', ' algo ou alguém que possui beleza, harmonia, elegância ou que agrada aos sentidos e à mente.', 'adjetivo');

INSERT INTO `glossario`.`tb_termos` (`id_usuario`, `termo`, `definicao`, `categoria`) 
VALUES ('3', 'Cavalo', 'mamífero quadrúpede, herbívoro e domesticado', 'substantivo');