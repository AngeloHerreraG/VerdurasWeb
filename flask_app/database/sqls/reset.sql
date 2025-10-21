-- Vamos a hacer todas las queries necesarias para resetear la base de datos
-- Resetearemos todos los inputs de la base de datos, todo lo que el el usuario
-- ha ingresado, se borrará.

-- Borrar todas las inscripciones de los pedidos
DELETE FROM `tarea2`.`pedido_verdura_fruta`;

-- Borrar todos las inscripciones de los productos
DELETE FROM `tarea2`.`producto_verdura_fruta`;

-- Borrar todas las fotos
DELETE FROM `tarea2`.`foto`;

-- Borrar todos los productos
DELETE FROM `tarea2`.`producto`;

-- Borrar todos los pedidos
DELETE FROM `tarea2`.`pedido`;

