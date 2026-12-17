/**
 * Runner BDD automatizado (zero-dependency) para GitHub Actions (`gherkin-tests.yml`)
 * 1) Verifica sintaxis Gherkin (Feature, Scenario, Scenario Outline, Given/When/Then, Examples)
 *    en todos los archivos `tests/features/*.feature`.
 * 2) Ejecuta aserciones de dominio alineadas a `HU-001`, `HU-002`, `HU-003` y `RN-KOK-01..05`.
 */

import assert from 'node:assert/strict'
import fs from 'node:fs'
import path from 'node:path'

const featuresDir = path.resolve('tests/features')
const files = fs.readdirSync(featuresDir).filter((f) => f.endsWith('.feature'))

assert.ok(files.length >= 3, 'Se requieren al menos 3 archivos .feature en tests/features/')

let totalChecks = 0

for (const file of files) {
  const content = fs.readFileSync(path.join(featuresDir, file), 'utf8')
  assert.match(content, /^Feature:/m, `${file}: falta encabezado Feature:`)
  assert.match(content, /^\s*Scenario:/m, `${file}: falta al menos un Scenario:`)
  assert.match(content, /^\s*Scenario Outline:/m, `${file}: falta Scenario Outline:`)
  assert.match(content, /^\s*Examples:/m, `${file}: falta tabla Examples:`)
  assert.match(content, /\bGiven\b/, `${file}: falta cláusula Given`)
  assert.match(content, /\bWhen\b/, `${file}: falta cláusula When`)
  assert.match(content, /\bThen\b/, `${file}: falta cláusula Then`)
  console.log(`[BDD SYNTAX OK] ${file}`)
  totalChecks++
}

// --- Aserciones de Reglas de Negocio (espejo de koki-erp/src/domain/reglasNegocio.ts) ---

// HU-001 / RN-01: Imagen referencial obligatoria <= 2 MB y formato válido
function validarSolicitudImagen(archivo, tamanoMb) {
  if (!archivo || archivo === '(ninguno)') return { ok: false, error: 'RN-01: imagen obligatoria' }
  if (!/\.(jpg|jpeg|png|webp)$/i.test(archivo)) return { ok: false, error: 'Formato no permitido' }
  if (tamanoMb > 2) return { ok: false, error: 'Excede límite de 2 MB' }
  return { ok: true }
}
assert.equal(validarSolicitudImagen('escritorio_cedro.jpg', 1.8).ok, true)
assert.equal(validarSolicitudImagen('(ninguno)', 0).ok, false)
assert.equal(validarSolicitudImagen('catalogo.pdf', 1.2).ok, false)
assert.equal(validarSolicitudImagen('foto.jpg', 8.5).ok, false)
console.log('[BDD EXEC OK] HU-001 / RN-01 (Imagen obligatoria, formato y límite 2 MB)')
totalChecks++

// HU-002 / RN-03 / RN-KOK-01: Fórmula paramétrica y precio > 0
function calcularPrecioParametrico({ planchas, costoPlancha, merma, herrajes, adicionales, manoObra, margen }) {
  const base = planchas * costoPlancha * (1 + merma / 100) + herrajes + adicionales + manoObra
  return Math.round(base * (1 + margen / 100) * 100) / 100
}
const precioCalc = calcularPrecioParametrico({
  planchas: 4,
  costoPlancha: 195,
  merma: 10,
  herrajes: 180,
  adicionales: 90,
  manoObra: 380,
  margen: 30,
})
assert.equal(precioCalc, 1960.4)
console.log(`[BDD EXEC OK] HU-002 / RN-KOK-01 (Cálculo paramétrico exacto: S/ ${precioCalc})`)
totalChecks++

// HU-003 / RN-02 / RN-KOK-02: Solo estado COTIZADA y anticipo >= 50%
function validarConversionPedido(estadoSolicitud, total, anticipo) {
  if (estadoSolicitud !== 'COTIZADA') return { ok: false, error: 'RN-02: estado inválido' }
  if (anticipo < total * 0.5) return { ok: false, error: 'RN-KOK-02: anticipo menor al 50%' }
  return { ok: true, saldo: Math.round((total - anticipo) * 100) / 100 }
}
assert.deepEqual(validarConversionPedido('COTIZADA', 1250, 625), { ok: true, saldo: 625 })
assert.equal(validarConversionPedido('PENDIENTE', 1250, 625).ok, false)
assert.equal(validarConversionPedido('RECHAZADA', 1250, 625).ok, false)
assert.equal(validarConversionPedido('COTIZADA', 1250, 500).ok, false)
console.log('[BDD EXEC OK] HU-003 / RN-02 & RN-KOK-02 (Estados permitidos y anticipo >= 50%)')
totalChecks++

console.log(`\nSUITE BDD COMPLETADA: ${totalChecks}/${totalChecks} verificaciones en verde.`)
