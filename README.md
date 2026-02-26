# Sistema de Gestión de Inventario (Arquitectura en Capas)

Este proyecto es una solución web para el control de stock, categorías y proveedores, desarrollada bajo un estilo arquitectónico de **N-Capas**. El objetivo principal es garantizar la mantenibilidad y portabilidad del sistema.

## 🏗️ Arquitectura del Sistema

El sistema sigue una separación estricta de responsabilidades:
- **/core**: Reglas de negocio y entidades puras (Dominio).
- **/data**: Persistencia y acceso a datos (Infraestructura).
- **/web**: Interfaz de API y esquemas de validación (Presentación).

```mermaid
graph TD
    User((Usuario)) --> Web[Capa de Presentación /web]
    Web --> Core[Capa de Dominio /core]
    Core --> Data[Capa de Datos /data]
    Data --> DB[(SQLite)]
