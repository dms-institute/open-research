/-
  Trusted final check. Usage: lean --run tools/Verify.lean <ID>
  Loads the compiled `Proof` module without running any of its code, then checks that
  `solution` is a theorem whose statement is exactly `DMSI.<ID>` and that it uses only
  Lean's standard axioms.
-/
import Lean
open Lean

def allowed : List Name := [``propext, ``Classical.choice, ``Quot.sound]

/-- Every axiom `root` depends on. Walks the declarations themselves, because the axiom
lists stored in a compiled file could have been altered. -/
def axiomsOf (env : Environment) (root : Name) : List Name := Id.run do
  let mut seen : NameSet := {}
  let mut todo := #[root]
  let mut found := []
  while !todo.isEmpty do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    match env.find? n with
    | none => found := n :: found  -- a missing constant is never acceptable
    | some c =>
      if c matches .axiomInfo _ then found := n :: found
      todo := todo ++ c.type.getUsedConstants
      if let some v := c.value? (allowOpaque := true) then todo := todo ++ v.getUsedConstants
      if let .inductInfo i := c then todo := todo ++ i.ctors.toArray
  return found

def main (args : List String) : IO UInt32 := do
  let [id] := args | IO.eprintln "usage: Verify.lean ID"; return 2
  initSearchPath (← findSysroot)
  let env ← importModules #[{ module := `Goals }, { module := `Proof }] {} 0
  let goal := Name.mkStr `DMSI id
  let some g := env.find? goal | IO.println s!"unknown goal {goal}"; return 1
  let some goalIdx := env.getModuleIdxFor? goal | IO.println "goal has no module"; return 1
  unless env.header.moduleNames[goalIdx.toNat]! == `Goals do IO.println "goal is not from Goals.lean"; return 1
  let some s := env.find? `solution | IO.println "no top-level `solution` found"; return 1
  let .thmInfo t := s | IO.println "`solution` must be a theorem"; return 1
  unless t.levelParams.length == g.levelParams.length do
    IO.println "`solution` has the wrong universe parameters"; return 1
  unless t.type == Expr.const goal (t.levelParams.map Level.param) do
    IO.println s!"`solution` must have type exactly {goal}"; return 1
  let bad := (axiomsOf env `solution).filter fun n => !allowed.contains n
  unless bad.isEmpty do IO.println s!"axioms not allowed: {bad}"; return 1
  return 0
