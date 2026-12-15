-- Base de datos del Organizador de Tareas (seccion 3.1 del contrato)
-- Responsable: Aldo (ALD-01)
SET NAMES utf8mb4;
USE organizador;

CREATE TABLE materia (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  codigo VARCHAR(20)
);

CREATE TABLE tarea (
  id INT AUTO_INCREMENT PRIMARY KEY,
  titulo VARCHAR(150) NOT NULL,
  descripcion TEXT,
  fecha_entrega DATE,
  estado ENUM('pendiente','en_progreso','hecha') NOT NULL DEFAULT 'pendiente',
  materia_id INT,
  FOREIGN KEY (materia_id) REFERENCES materia(id)
);

-- Datos de prueba
INSERT INTO materia (id, nombre, codigo) VALUES
  (1, 'Arquitectura Computacional', 'SIS-133'),
  (2, 'Programación', 'SIS-111'),
  (3, 'Cálculo', 'MAT-101');

INSERT INTO tarea (titulo, descripcion, fecha_entrega, estado, materia_id) VALUES
  ('Proyecto Docker', 'Defensa del proyecto final', '2026-12-15', 'en_progreso', 1),
  ('Diagrama E-R', 'Entidades materia y tarea', '2026-12-14', 'pendiente', 1),
  ('Práctica de funciones', 'Resolver los ejercicios', '2026-12-16', 'pendiente', 2),
  ('Guía de integrales', 'Ejercicios de repaso', '2026-12-10', 'hecha', 3);
