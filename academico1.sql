-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 01-12-2026 a las 08:53:02
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academico`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(6, 'Ingeniería de Sistemas', 'Formación en desarrollo de software, bases de datos, redes y administración de sistemas.'),
(7, 'Ingeniería Electrónica', 'Diseño y desarrollo de sistemas electrónicos, automatización y telecomunicaciones'),
(8, 'Ingeniera Civil', 'Formación en diseño, construcción y gestión de proyectos de infraestructura.');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(16, 'Valeria', 'Rojas Pérez Editado', 'valeria.rojas@umsa.bo', 8),
(17, 'Sebastián', 'Flores Quispe', 'sebastian.flores@umsa.bo', 8),
(18, 'Camila', 'Mendoza Cruz', 'camila.mendoza@umsa.bo', 8),
(20, 'Fernanda', 'Salazar Choque', 'fernanda.salazar@umsa.bo', 6),
(21, 'Diego', 'Aguilar Vargas', 'diego.aguilar@umsa.bo', 6),
(22, 'Gabriel', 'Torres Nina', 'gabriel.torres@umsa.bo', 6),
(23, 'Daniela', 'Morales Apaza', 'daniela.morales@umsa.bo', 6),
(24, 'José', 'Gutiérrez Mamani', 'jose.gutierrez@umsa.bo', 6),
(25, 'Mariana', 'Castro Condori', 'mariana.castro@umsa.bo', 8),
(26, 'Rodrigo', 'Herrera López', 'rodrigo.herrera@umsa.bo', 8),
(27, 'Paula', 'Vega Ramos', 'paula.vega@umsa.bo', 7),
(28, 'Nicolás', 'Paredes Aliaga', 'nicolas.paredes@umsa.bo', 7),
(29, 'Adriana', 'Suárez Villca', 'adriana.suarez@umsa.bo', 7),
(30, 'Martín', 'Cabrera Huanca', 'martin.cabrera@umsa.bo', 7),
(34, 'Juan', 'Pérez', 'juan@correo.com', 8);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('admin','editor') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id`, `username`, `password_hash`, `rol`) VALUES
(1, 'admin', 'scrypt:32768:8:1$ojt90ACMxEQzfSXt$561df4c7a70105fc38a4da920cca91c99738780d41064df8478666a4a62f9b2ab26460d1cec8924ecc21e60e24aacd98df4f57dc26fc18e05dbd3e47111c3665', 'admin'),
(2, 'editor', 'scrypt:32768:8:1$Jdi7j4eib8lj2OX7$411940b0fdb7e6405a61c5a48f3cceba59c4f80ac44c09454b1eff76c97b5174ef7b16f3e18760cab4894a5a374a4e5067aef1d5deead25d0b94b98f6b70507c', 'editor');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `fk_estudiantes_carreras` (`carrera_id`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=35;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `fk_estudiantes_carreras` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`) ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
