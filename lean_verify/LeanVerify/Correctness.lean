import LeanVerify.Security
namespace LeanVerify
theorem demurrage_preserves_whale_floor (rawBal t sy decay newBal : Nat)
    (hAbove : rawBal > whaleThreshold)
    (hRes : settleDemurrage rawBal t sy = (decay, newBal)) :
    aboveWhaleFloor newBal := by
  unfold settleDemurrage at hRes
  split at hRes
  · omega
  · split at hRes
    · injection hRes with _ hEq
      subst hEq
      unfold aboveWhaleFloor
      omega
    · injection hRes with _ hEq
      subst hEq
      unfold aboveWhaleFloor
      omega

theorem ml_dsa_65_lattice_params_exact :
    mldsaQ = 2 ^ 23 - 2 ^ 13 + 1 /\ mldsaBeta = mldsaTau * mldsaEta := by
  decide
end LeanVerify
