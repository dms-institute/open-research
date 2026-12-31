/-
  Goals.lean: the official Lean statements for DMSI Open Research.

  Each goal is a `def <ID> : Prop`. Prove one by submitting
  `results/lean/<ID>/<handle>/Proof.lean` that defines `theorem solution : DMSI.<ID>`.
  The checker reads statements from this file only, so a submission cannot change them.
  Same statements as `lean_goals/` in DMSI/dmst-wm. Lean core only, no Mathlib.
-/

set_option linter.unusedVariables false

universe u

namespace DMSI

/-- Minimal associative unital ring (e.g. finite matrix algebras M_N(C) on causal sets). -/
class AssocRing (α : Type u) where
  zero : α
  one  : α
  add  : α → α → α
  neg  : α → α
  mul  : α → α → α
  add_assoc     : ∀ x y z, add (add x y) z = add x (add y z)
  add_comm      : ∀ x y, add x y = add y x
  zero_add      : ∀ x, add zero x = x
  add_neg       : ∀ x, add x (neg x) = zero
  mul_assoc     : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  one_mul       : ∀ x, mul one x = x
  mul_one       : ∀ x, mul x one = x
  left_distrib  : ∀ x y z, mul x (add y z) = add (mul x y) (mul x z)
  right_distrib : ∀ x y z, mul (add x y) z = add (mul x z) (mul y z)

/-- Associative unital *-ring (models Hermitian adjoint `adj` on finite matrix algebras). -/
class StarRing (α : Type u) extends AssocRing α where
  adj       : α → α
  adj_adj   : ∀ x, adj (adj x) = x
  adj_add   : ∀ x y, adj (add x y) = add (adj x) (adj y)
  adj_neg   : ∀ x, adj (neg x) = neg (adj x)
  adj_mul   : ∀ x y, adj (mul x y) = mul (adj y) (adj x)
  adj_one   : adj one = one

/-- Power `x^k` in an `AssocRing`. -/
def rpow {α : Type u} [AssocRing α] (x : α) : Nat → α
  | 0     => AssocRing.one
  | n + 1 => AssocRing.mul x (rpow x n)

/-- Truncated Neumann series `∑_{k=0}^{n-1} x^k` in an `AssocRing`. -/
def neumannSum {α : Type u} [AssocRing α] (x : α) : Nat → α
  | 0     => AssocRing.zero
  | n + 1 => AssocRing.add (neumannSum x n) (rpow x n)

/- ============================================================================
   GOAL P1: Exact cutoff-free finiteness of the RCD v0.2 nilpotent resolvent
   ============================================================================ -/
/-- **Goal P1 (Warmup — Causal-Set Resolvent):**
    If `X^n = 0` (e.g. `X = z * A` on a finite DAG), then `(1 - X) * (∑_{k=0}^{n-1} X^k) = 1`.
    This guarantees that the RCD v0.2 indirect resolvent `(I - z A)^{-1}` is exact and finite
    at `z = 1` with no path-length cutoff. -/
def P1 : Prop :=
  ∀ {α : Type u} [AssocRing α]
    (X : α) (n : Nat) (hnil : rpow X n = AssocRing.zero),
    AssocRing.mul (AssocRing.add AssocRing.one (AssocRing.neg X)) (neumannSum X n) = AssocRing.one

/- ============================================================================
   GOAL P2: 1+0D serial chain has zero lateral branching width
   ============================================================================ -/
/-- Number of strictly intermediate vertices in a 1D chain `0 < 1 < ... < N-1` between `i` and `j`. -/
def chainIntervalCount (i j : Nat) : Nat :=
  if i + 1 < j then j - i - 1 else 0

/-- **Goal P2 (Warmup — RCD v0.2 1+0D Suppression):**
    In a 1D serial chain, for any indirect pair `i + 2 ≤ j`, the number of intermediate
    vertices equals `depth(i, j) - 1 = (j - i) - 1`, leaving zero excess lateral branching
    entropy (`H_spatial = 0`). -/
def P2 : Prop :=
  ∀ (i j : Nat) (h : i + 2 ≤ j),
    chainIntervalCount i j = (j - i) - 1

/- ============================================================================
   GOAL P3: Height-3 posets (KR-3 & sparse h=3) have zero deep intervals
   ============================================================================ -/
/-- A 3-layer poset assigns every vertex to layer 0, 1, or 2, with edges strictly increasing layer. -/
structure ThreeLayerDAG (V : Type) where
  layer : V → Fin 3
  edge  : V → V → Prop
  strict_layer : ∀ u v, edge u v → (layer u).val < (layer v).val

/-- **Goal P3 (Solid — KR-3 / Sparse h=3 Loophole Seal):**
    In any 3-layer DAG (`KR-3` or any thinned height-3 poset), no directed path of length 3
    (`v0 → v1 → v2 → v3`) can exist. Hence the deep-interval set `{d(i, j) ≥ 3}` is empty
    and `Bal = RCD * <H_deep> ≡ 0` identically. -/
def P3 : Prop :=
  ∀ {V : Type} (G : ThreeLayerDAG V)
    (v0 v1 v2 v3 : V)
    (h01 : G.edge v0 v1) (h12 : G.edge v1 v2) (h23 : G.edge v2 v3),
    False

/- ============================================================================
   GOAL P4: Pauli-Jordan commutator skew-Hermiticity
   ============================================================================ -/
/-- **Goal P4 (Warmup — Sorkin-Johnston QFT):**
    For any retarded Green's function `G_R` in a `*-ring`, the Pauli-Jordan operator
    `Δ = G_R - G_R†` is strictly skew-Hermitian: `Δ† = -Δ`. -/
def P4 : Prop :=
  ∀ {α : Type u} [StarRing α] (G_R : α),
    StarRing.adj (AssocRing.add G_R (AssocRing.neg (StarRing.adj G_R))) =
    AssocRing.neg (AssocRing.add G_R (AssocRing.neg (StarRing.adj G_R)))

/- ============================================================================
   GOAL P5: Dirac CAR projector idempotence from spectral split
   ============================================================================ -/
/-- **Goal P5 (Solid — 3+1D Dirac CAR Vacuum):**
    If two elements `P_pos, P_neg` satisfy completeness `P_pos + P_neg = 1` and orthogonality
    `P_pos * P_neg = 0`, then `P_pos` is an idempotent projector: `P_pos * P_pos = P_pos`. -/
def P5 : Prop :=
  ∀ {α : Type u} [AssocRing α] (P_pos P_neg : α)
    (hsum : AssocRing.add P_pos P_neg = AssocRing.one)
    (horth : AssocRing.mul P_pos P_neg = AssocRing.zero),
    AssocRing.mul P_pos P_pos = P_pos

/- ============================================================================
   GOAL P6: Non-Abelian closed Wilson loop gauge covariance
   ============================================================================ -/
/-- **Goal P6 (Solid — Non-Abelian SU(N_c) Gauge Theory on Causal Sets):**
    Under local site-dependent gauge transformations `U'_{ij} = g_i * U_{ij} * g_j^{-1}`
    around a 3-link closed loop `(v0 -> v1 -> v2 -> v0)`, the transformed loop holonomy
    conjugates covariantly: `W' = g0 * W * g0^{-1}`. -/
def P6 : Prop :=
  ∀ {α : Type u} [AssocRing α]
    (U01 U12 U20 g0 g1 g2 g0_inv g1_inv g2_inv : α)
    (h1 : AssocRing.mul g1_inv g1 = AssocRing.one)
    (h2 : AssocRing.mul g2_inv g2 = AssocRing.one),
    AssocRing.mul
      (AssocRing.mul (AssocRing.mul (AssocRing.mul g0 U01) g1_inv)
                     (AssocRing.mul (AssocRing.mul g1 U12) g2_inv))
      (AssocRing.mul (AssocRing.mul g2 U20) g0_inv) =
    AssocRing.mul (AssocRing.mul g0 (AssocRing.mul (AssocRing.mul U01 U12) U20)) g0_inv

/- ============================================================================
   GOAL P7: First-order Ricci sign of uniform diamond-scaling perturbation
   ============================================================================ -/
/-- **Goal P7 (Research — RCD v0.2 Ricci Sign Mechanism):**
    For any real-valued positive weight `w > 0` and scalar scaling perturbation `δ = -c`
    (modeling Gibbons-Solodukhin diamond shrinkage under `R > 0`), `w * δ < 0` when `c > 0`
    and `w * δ > 0` when `c < 0` (stated over `Int` for zero-Mathlib kernel purity). -/
def P7 : Prop :=
  ∀ (w c : Int) (hw : 0 < w),
    (0 < c → w * (-c) < 0) ∧ (c < 0 → 0 < w * (-c))

/- ============================================================================
   GOAL M1: Positive-Cone Invariance under Discrete Nagumo / Metzler Drift
   (Positive Geometry × Dynamical Systems)
   ============================================================================ -/
/-- A state in `Fin n → Int` lies in the positive cone if every coordinate is non-negative. -/
def InPosCone {n : Nat} (x : Fin n → Int) : Prop := ∀ i, 0 ≤ x i

/-- **Goal M1 (Warmup — Positive Geometry × Dynamical Systems):**
    If a discrete flow `F` satisfies the boundary-inward condition (`∀ x, InPosCone x → InPosCone (F x)`),
    then iterating `F` any number of steps `k` preserves the positive cone `InPosCone`. -/
def iterFlow {α : Type} (F : α → α) : Nat → α → α
  | 0, x     => x
  | k + 1, x => F (iterFlow F k x)

def M1 : Prop :=
  ∀ {n : Nat} (F : (Fin n → Int) → (Fin n → Int))
    (hstep : ∀ x, InPosCone x → InPosCone (F x))
    (x0 : Fin n → Int) (hx0 : InPosCone x0) (k : Nat),
    InPosCone (iterFlow F k x0)

/- ============================================================================
   GOAL M2: Positive-Simplex Mass Conservation (Replicator / Projective Flow)
   (Positive Geometry × Dynamical Systems)
   ============================================================================ -/
/-- Sum of a list of integers (discrete total mass on a finite simplex). -/
def listSum : List Int → Int
  | []      => 0
  | a :: as => a + listSum as

/-- **Goal M2 (Warmup — Simplex Conservation):**
    If a pairwise flux transfer updates coordinates `(a, b) ↦ (a - δ, b + δ)`, the total
    simplex mass is conserved identically. -/
def M2 : Prop :=
  ∀ (a b δ : Int) (rest : List Int),
    listSum ((a - δ) :: (b + δ) :: rest) = listSum (a :: b :: rest)

/- ============================================================================
   GOAL M3: Canonical Form Triangulation Additivity on 1D Positive Geometry
   (Positive Geometry)
   ============================================================================ -/
/-- Cleared-denominator numerator of the 1D canonical form `ω_[a,b](x) = (b - a) / ((x - a)(b - x))`. -/
def canonFormNum (a b : Int) : Int := b - a

/-- **Goal M3 (Solid — Positive Geometry Triangulation Additivity):**
    For any interior split `a < c < b` of the 1D positive geometry `[a, b]` and any point `x`,
    clearing denominators in `ω_[a,c](x) + ω_[c,b](x) = ω_[a,b](x)` gives the identity
    `(c - a)(x - b) + (b - c)(x - a) = (b - a)(x - c)`. -/
def M3 : Prop :=
  ∀ (a b c x : Int),
    (c - a) * (x - b) + (b - c) * (x - a) = (b - a) * (x - c)

/- ============================================================================
   GOAL M4: Riemannian Metric Gradient Descent / Lyapunov Monotonicity
   (Differential Geometry × Dynamical Systems)
   ============================================================================ -/
/-- Abstract Riemannian metric inner product on a tangent space `T` (over `Int` for kernel purity). -/
structure MetricSpace (T : Type) where
  zero : T
  inner : T → T → Int
  symm : ∀ u v, inner u v = inner v u
  pos_def : ∀ u, u ≠ zero → 0 < inner u u
  inner_zero : inner zero zero = 0

/-- **Goal M4 (Solid — Diff Geo × Dynamical Systems):**
    Along a Riemannian gradient flow `v = -grad V` with directional derivative `dV = -⟨g, g⟩`,
    the potential strictly decreases (`dV < 0`) at every non-critical point (`g ≠ 0`) and is
    stationary (`dV = 0`) at every critical point (`g = 0`). -/
def M4 : Prop :=
  ∀ {T : Type} (M : MetricSpace T) (g : T),
    (g ≠ M.zero → -M.inner g g < 0) ∧ (g = M.zero → -M.inner g g = 0)

/- ============================================================================
   GOAL M5: Lie Bracket Antisymmetry & Jacobi Identity for Dynamical Vector Fields
   (Differential Geometry × Dynamical Systems)
   ============================================================================ -/
/-- Minimal associative ring of differential operators / derivations on observables. -/
class DiffOpRing (α : Type u) where
  zero : α
  add  : α → α → α
  neg  : α → α
  mul  : α → α → α
  add_assoc     : ∀ x y z, add (add x y) z = add x (add y z)
  add_comm      : ∀ x y, add x y = add y x
  zero_add      : ∀ x, add zero x = x
  add_neg       : ∀ x, add x (neg x) = zero
  mul_assoc     : ∀ x y z, mul (mul x y) z = mul x (mul y z)
  left_distrib  : ∀ x y z, mul x (add y z) = add (mul x y) (mul x z)
  right_distrib : ∀ x y z, mul (add x y) z = add (mul x z) (mul y z)

def lieBracket {α : Type u} [DiffOpRing α] (X Y : α) : α :=
  DiffOpRing.add (DiffOpRing.mul X Y) (DiffOpRing.neg (DiffOpRing.mul Y X))

/-- **Goal M5 (Research — Diff Geo × Dynamical Systems):**
    The commutator Lie bracket `[X, Y] = XY - YX` of dynamical vector fields satisfies
    the exact Jacobi identity: `[X, [Y, Z]] + [Y, [Z, X]] + [Z, [X, Y]] = 0`. -/
def M5 : Prop :=
  ∀ {α : Type u} [DiffOpRing α] (X Y Z : α),
    DiffOpRing.add
      (DiffOpRing.add (lieBracket X (lieBracket Y Z)) (lieBracket Y (lieBracket Z X)))
      (lieBracket Z (lieBracket X Y)) = DiffOpRing.zero

/- ============================================================================
   GOAL M6: Hilbert Projective Cross-Ratio Non-Negativity on Positive Cone
   (Differential Geometry × Positive Geometry)
   ============================================================================ -/
/-- **Goal M6 (Solid — Hilbert Projective Metric on Positive Geometry):**
    For any two positive points `(x1, x2)` and `(y1, y2)` in `ℝ_{>0}^2` (modeled in `Int`),
    the Hilbert cross-ratio product `max(x1*y2, x2*y1) ≥ min(x1*y2, x2*y1)`, and the
    log-free excess `M_hi * N_hi - M_lo * N_lo ≥ 0` holds whenever `M_hi ≥ M_lo > 0` and
    `N_hi ≥ N_lo > 0`, ensuring `d_H(x, y) ≥ 0` on the positive cone. -/
def M6 : Prop :=
  ∀ (x1 x2 y1 y2 : Int)
    (hx1 : 0 < x1) (hx2 : 0 < x2) (hy1 : 0 < y1) (hy2 : 0 < y2),
    0 ≤ (max (x1 * y2) (x2 * y1)) - (min (x1 * y2) (x2 * y1))

/- ============================================================================
   GOAL M7: Coupled First/Second-Order (Metacognitive) Flow Energy Dissipation
   (Differential Geometry × Positive Geometry × Dynamical Systems)
   ============================================================================ -/
/-- **Goal M7 (Research — Geometric Cognition / Second-Order Flow Stability):**
    In a coupled first-order + second-order (metacognitive) dynamical system with discrete
    energy sequence `E : Nat → Int` and positive Rayleigh dissipation `D : Nat → Int`
    (`∀ t, 0 ≤ D t` and `E (t + 1) = E t - D t`), energy is monotonically non-increasing
    across all horizons `t1 ≤ t2`, trapping trajectories inside initial sublevel sets. -/
def M7 : Prop :=
  ∀ (E D : Nat → Int)
    (hD : ∀ t, 0 ≤ D t)
    (hstep : ∀ t, E (t + 1) = E t - D t)
    (t1 t2 : Nat) (hle : t1 ≤ t2),
    E t2 ≤ E t1

end DMSI
