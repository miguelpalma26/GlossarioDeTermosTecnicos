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