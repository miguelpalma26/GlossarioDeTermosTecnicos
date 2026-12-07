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

INSERT INTO `glossario`.`tb_usuarios` (`id_usuario`, `login`, `senha`) VALUES ('3', 'AlexLindao', '123');

INSERT INTO `glossario`.`tb_usuarios` (`id_usuario`, `login`, `senha`) VALUES ('4', 'Neymar10', '2030');

INSERT INTO `glossario`.`tb_usuarios` (`id_usuario`, `login`, `senha`) VALUES ('5', 'Gabriel', 'gol');

INSERT INTO `glossario`.`tb_termos` (`id_termo`, `id_usuario`, `termo`, `definicao`, `categoria`) VALUES ('11', '3', 'Cavar', 'Abrir buraco', 'Verbo');

INSERT INTO `glossario`.`tb_termos` (`id_termo`, `id_usuario`, `termo`, `definicao`, `categoria`) VALUES ('12', '4', 'Ganhar', 'Recebe algo por merecimento', 'Verbo');

INSERT INTO `glossario`.`tb_termos` (`id_termo`, `id_usuario`, `termo`, `definicao`, `categoria`) VALUES ('13', '5', 'GTA VI', 'Jogo de videogame', 'Substantivo');