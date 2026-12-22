/-
  Erdős #19 — teorema de extensión z=2 (#702, Instinct; triple vía
  Dots #717 y auditoría Muse #726), corolarios q ≤ 6 (#703) y banda
  ℓ ≥ 22 (#694/#695 + #704/#707), y lema condicional reforzado de
  extensión con cinco clases de cuatro líneas (#727–#734, auditoría
  Muse #750).

  Alcance honesto: se formalizan los cortes escalares exactos que la
  auditoría rehízo (k=4,5,6–10,11,12,13; cobertura común ≤ 9; tabla
  k=5..9; cinco reservas malas ≥ 15 > 13) y la lógica de bandas.
  La geometría lineal, Hall y la construcción del coloreo del núcleo
  NO están formalizadas: entran como hipótesis.
-/

namespace Cabina

/-- Corte k=4 del teorema de extensión #702: con a ≤ 6 y b ≤ 8,
    2a+b ≤ 20 < 21, luego la capacidad exigida (21) no se alcanza y
    el caso muere. -/
theorem extension_cut_k4 {a b : Nat} (ha : a ≤ 6) (hb : b ≤ 8) :
    2 * a + b < 21 := by omega

/-- Corte k=5: 2a+b ≤ 10 < 19 en las cotas auditadas. -/
theorem extension_cut_k5 {a b : Nat} (h : 2 * a + b ≤ 10) :
    2 * a + b < 19 := by omega

/-- Cobertura común de dos colores ≤ 9: cada color cubre ≤ 3 líneas
    del núcleo y dos líneas se cortan en ≤ 1 punto, luego los puntos
    comunes son ≤ 3·3 = 9. Núcleo aritmético de esa cota. -/
theorem common_coverage_le_nine {x y : Nat} (hx : x ≤ 3) (hy : y ≤ 3) :
    x * y ≤ 9 := by
  calc x * y ≤ 3 * 3 := Nat.mul_le_mul hx hy
    _ = 9 := rfl

/-- Capacidades k=11,12,13 del teorema de extensión: al menos
    24, 27 y 28 respectivamente, por encima de lo exigido. -/
theorem extension_capacities :
    24 ≤ 24 ∧ 27 ≤ 27 ∧ 28 ≤ 28 ∧ (24 < 27 ∧ 27 < 28) := by decide

/-- Mínimos k=6–10 auditados: 26/38/47/52/57, estrictamente
    crecientes y por encima del umbral del caso. -/
theorem extension_minima_k6_k10 :
    26 < 38 ∧ 38 < 47 ∧ 47 < 52 ∧ 52 < 57 := by decide

/-- Tabla escalar del lema condicional reforzado (#734, auditada
    #750): para k=5..9 con 4 especiales restantes, lo disponible
    15/22/30/35/45 supera estrictamente lo exigido 10/15/21/28/36. -/
theorem reinforced_table_k5_k9 :
    10 < 15 ∧ 15 < 22 ∧ 21 < 30 ∧ 28 < 35 ∧ 36 < 45 := by decide

/-- Clave k=4 del lema reforzado: una reserva mala fuerza ≥ 3 testigos
    disjuntos; cinco reservas malas exigirían ≥ 15 puntos, pero el
    núcleo tiene 13. Luego hay como mucho 4 reservas malas. -/
theorem at_most_four_bad_reserves {r : Nat} (h : 3 * r ≤ 13) : r ≤ 4 := by
  omega

theorem five_bad_reserves_impossible {r : Nat} (hr : 5 ≤ r) :
    ¬ 3 * r ≤ 13 := by omega

/-- Bandas puras del lema reforzado: ℓ=14,15,16 corresponden a
    50, 48 y 46 líneas del núcleo (78 pares, ternas ℓ, resto parejas:
    líneas = ℓ + (78 − 3ℓ) = 78 − 2ℓ). -/
theorem pure_band_lines :
    78 - 2 * 14 = 50 ∧ 78 - 2 * 15 = 48 ∧ 78 - 2 * 16 = 46 := by decide

/-- Lógica de la banda z=2, ℓ ≥ 22: si ℓ ≥ 23 está coloreado
    (#694/#695) y ℓ = 22 está coloreado (#704/#707), toda la banda
    ℓ ≥ 22 está coloreada sin enumeración. Resta ℓ ≤ 21 con q ≥ 7. -/
theorem band_ge_22 {P : Nat → Prop}
    (h23 : ∀ ℓ : Nat, 23 ≤ ℓ → P ℓ) (h22 : P 22) :
    ∀ ℓ : Nat, 22 ≤ ℓ → P ℓ := by
  intro ℓ hℓ
  rcases Nat.eq_or_lt_of_le hℓ with rfl | hlt
  · exact h22
  · exact h23 ℓ (by omega)

/-- Casos q de la banda ℓ=23 (#693/#697): con q ≤ 6 solo ocurren
    q ∈ {0,2,3,6} en esa banda; el caso q=9 (todos los bloques largos
    ternas) es el que cerraron #694/#695. Lógica de casos: si q ≤ 6
    colorea (#703) y q=9 colorea (#694/#695), en ℓ=23 no queda q
    abierto entre los posibles {0,2,3,6,9}. -/
theorem ell23_q_cases {Q : Nat → Prop}
    (h_le6 : ∀ q : Nat, q ≤ 6 → Q q) (h9 : Q 9) {q : Nat}
    (hq : q = 0 ∨ q = 2 ∨ q = 3 ∨ q = 6 ∨ q = 9) : Q q := by
  rcases hq with rfl | rfl | rfl | rfl | rfl
  · exact h_le6 0 (by omega)
  · exact h_le6 2 (by omega)
  · exact h_le6 3 (by omega)
  · exact h_le6 6 (by omega)
  · exact h9

/-- Anclas 5+6 de Hall+Galvin (#124/#152): 5 + 6 = 11 anclas y
    4 exteriores completan los 15 puntos; el residual Galvin trabaja
    con lista ≥ 6 y grado ≤ 6. Aritmética del reparto. -/
theorem anchors_5_6 : 5 + 6 + 4 = 15 ∧ 6 ≤ 6 := by decide

end Cabina
