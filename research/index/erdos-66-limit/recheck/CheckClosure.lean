import Lean

/- Standalone command-line audit. No theorem imports this program.
   Load the private view so that theorem bodies can be traversed as expressions.
   Include every constant in each of the 203 modules, even unused lemmas. -/

open Lean

private def inScope (m : Name) : Bool :=
  [`Erdos66, `FormalConjectures, `FormalConjecturesForMathlib, `Verify, `StatementCheck].contains m.getRoot

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Verify}, {module := `StatementCheck}] {}
  let mut roots : NameSet := {}
  let mut modules := 0
  let mut bodies := 0
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if inScope mod then
      modules := modules + 1
      for ci in data.constants do
        roots := roots.insert ci.name
        if ci matches .thmInfo _ then bodies := bodies + 1
      IO.println s!"{mod} {data.constants.size}"
  unless modules == 203 && bodies > 0 && roots.contains `Erdos66.erdos_66 do
    throw (IO.userError "The proof module inventory is incomplete")
  let mut todo := roots.toArray
  let mut seen : NameSet := {}
  let mut axs : NameSet := {}
  let mut thms := 0
  while !todo.isEmpty do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.constants.find? n
      | throw (IO.userError s!"Missing declaration {n}")
    match ci with
    | .axiomInfo _ => axs := axs.insert n
    | .inductInfo v => todo := todo ++ v.ctors.toArray
    | .thmInfo _ => thms := thms + 1
    | _ => pure ()
    for used in ci.getUsedConstantsAsSet do
      if !seen.contains used then todo := todo.push used
  IO.println s!"Proof modules {modules}, constants {roots.toArray.size}, theorem bodies {bodies}"
  IO.println s!"Transitive closure {seen.toArray.size}, theorem bodies {thms}"
  let found := axs.toArray.qsort Name.lt
  IO.println s!"Axioms {found}"
  unless found == (#[`propext, `Classical.choice, `Quot.sound] : Array Name).qsort Name.lt do
    throw (IO.userError "Unexpected dependencies")
