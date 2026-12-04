import LeanVerify.Invariants
namespace LeanVerify
theorem democratic_parity_one_human_one_vote (c : CitizenRecord) (hReg : c.registered = true) :
    getDemocraticWeight c = 1 := by
  simp [getDemocraticWeight, hReg]

theorem unregistered_zero_democratic_weight (c : CitizenRecord) (hUnreg : c.registered = false) :
    getDemocraticWeight c = 0 := by
  simp [getDemocraticWeight, hUnreg]
end LeanVerify
