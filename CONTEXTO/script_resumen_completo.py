# -*- coding: utf-8 -*-
"""
Script de Resumen y Sintesis Tecnica:
1. Caso 'Analisis de Sistemas . INICIO-FIN' (Muebleria Koki)
2. Sintesis Tematica por Bloques de las 39 Fuentes del Cuaderno
3. Matriz Cruzada de Alineacion Normativa (UNJBG - ESIS 2026)
"""

RESUMEN_INICIO_FIN_Y_FUENTES = """
================================================================================
COMPENDIO INTEGRAL DE INGENIERÍA DE SISTEMAS: CASO INICIO-FIN Y FUENTES (2026)
================================================================================

1. PARTE I: SÍNTESIS EJECUTIVA DE "ANÁLISIS DE SISTEMAS . INICIO-FIN" (MUEBLERÍA KOKI)
--------------------------------------------------------------------------------
- Diagnóstico: Sobrecarga en caja, registros manuales en cuadernos, retrasos en taller
  por bosquejos erróneos y llamadas constantes de clientes.
- Alcance MVP: Panel web para solicitudes con foto obligatoria, cola de cotizador humano,
  inventario con semáforo, monitoreo de caja, panel Kanban de taller y rastreo web.
- Stakeholders: Dueño (ST-001), Cotizador (ST-002), Vendedor (ST-003), Carpintero (ST-004),
  Cajera (ST-005), Cliente (ST-006), Admin TI (ST-007).
- Reglas de Negocio (RN-01 a RN-08):
  * RN-01: Foto referencial obligatoria en toda solicitud.
  * RN-02: Solo solicitudes COTIZADAS pasan a taller.
  * RN-03: Cotizador humano fija precio final; cálculo automático es solo sugerencia.
  * RN-04: Semáforo de stock (ROJO <= min, AMARILLO <= 1.5*min, VERDE resto).
  * RN-05: Movimiento de caja es INGRESO o EGRESO > 0.
  * RN-06: Comprobantes: BOLETA, FACTURA, BOLETA_SIMPLE.
  * RN-07: Flujo taller: EN_ESPERA -> CORTE_MELAMINA -> EN_ARMADO -> TERMINADO.
  * RN-08: Medios de pago: Efectivo, Yape, Plin, Transferencia, Tarjeta.
- Requisitos Funcionales: RF-01 (Solicitud), RF-02 (Cotizar), RF-03 (Pedido/Orden),
  RF-04 (Inventario/Semáforo), RF-05 (Caja), RF-06 (Taller Kanban), RF-07 (Rastreo UUID).
- Modelado UML & Arquitectura: Clases de dominio, Paquetes, Despliegue (Astro + React
  + Supabase / PostgreSQL / Storage) y diagramas de actividades/secuencia.

2. PARTE II: DESGLOSE TEMÁTICO DE LAS 39 FUENTES POR BLOQUES
--------------------------------------------------------------------------------
- Bloque 1: Fundamentos de Ingeniería de Requisitos, Rol del Analista y Educción vs. Ilación
  * Intérprete Bidireccional. Requerimiento (crudo) vs. Requisito (formal).
  * Educción (descubrimiento) e Ilación (deducción lógica de reglas implícitas).
  * Taxonomía BABOK v3 (B, S, SF, SNF, T) e ISO/IEC 25010:2023 (9 dimensiones).
- Bloque 2: Modelado Estructurado DFD (Yourdon) y Auditoría SQA
  * DFD Contexto 0.0, Nivel 0, Nivel 1 y Nivel 2. Regla de Balanceo.
  * Inspección SQA y Hallazgos H-01 a H-08 (Orphan Requirements, Gold Plating, Gaps).
- Bloque 3: Modelado Orientado a Objetos (UML 2.5.1) y SRS (ISO/IEC/IEEE 29148:2018)
  * UCD (Actores, Casos de Uso, Boundary, <<include>>, <<extend>>, Generalización).
  * Estrategia de la SRS ISO 29148 (5 secciones) como contrato técnico.
- Bloque 4: Requisitos Vivos, BDD Gherkin, Arquitectura de la Certeza y V&V
  * Living Requirements en BDD (.feature), Given-When-Then, Scenario Outline.
  * Criterios INVEST, "The Three Amigos", Walkthroughs y Triangulación (6 lentes).
  * Verificación (plano técnico) vs. Validación (mundo real) - IEEE Std 1012.
- Bloque 5: Marcos Híbridos (RUP + Scrum), Gobernanza y Trazabilidad de 18 Eslabones
  * RUP para Gobierno/Arquitectura/RTM; Scrum para iteraciones de 1 semana (28 días).
  * Cadena End-to-End de 18 Eslabones (NEC -> RF -> RN -> DFD -> CU -> MA -> DIS -> HU -> S -> TK -> BR/C -> PR -> COMP -> B -> CP -> EV -> REL -> ENV/D -> AC).
  * Puertas DoR / DoD, Matriz RACI, GitFlow y Commits Semánticos.
- Bloque 6: Estimación de Software (IFPUG / PERT / Monte Carlo) y Riesgos (ISO 16085)
  * IFPUG FPA (EI, EO, EQ, ILF, EIF), DET/RET/FTR, Monte Carlo P50/P80.
  * Gestión de Riesgos ISO 16085: Matriz 5x5, Umbral ER >= 12, Mitigación vs Contingencia.
  * Expediente de Planificación Preliminar v1.0 (6 componentes).
- Bloque 7: Estándares Institucionales de Arquitectura, Codificación y BD (UNJBG ESIS 2026)
  * Stack: Angular 21 + PHP 8.4 Laravel 12/13 + SQL Server 2019 / PostgreSQL 17.
  * Nomenclatura (camelCase, PascalCase, kebab-case, SCREAMING_SNAKE_CASE).
  * Esquemas BD (`acad`, `matr`, `docen`, `tram`, `segu`, `audi`), audit fields (`UsuarioIngreso`, `FechaIngreso`, `EquipoIngreso`).
- Bloque 8: Auditoría SQA, Perfil VSE ISO/IEC 29110, PDCA y Rúbrica de Evaluación
  * Inspección ISO 20246, Auditoría IEEE 730, Causa Raíz 5 Porqués, PDCA (MEJ-01..04).
  * Evaluación VSE ISO 29110 (Procesos PM y SI) y Rúbrica de Exposición (27 criterios).

3. PARTE III: MATRIZ CRUZADA DE ALINEACIÓN (MUEBLERÍA KOKI VS. NORMAS TÉCNICAS)
--------------------------------------------------------------------------------
- Sintaxis ISO 29148: RF-01 a RF-07 redactados con sujeto imperativo 'El sistema debe...'.
- Calidad ISO 25010: RNF-01 con umbral cuantitativo <= 1.5s.
- Reglas de Negocio: RN-01 a RN-08 integradas en flujos de datos DFD y métodos UML.
- Trazabilidad RTM: Mapeo completo 100% de NEC -> RU -> RN -> RF -> UML -> MVP.
================================================================================
"""

def main():
    print(RESUMEN_INICIO_FIN_Y_FUENTES)

if __name__ == "__main__":
    main()
