import LeanVerify.State
namespace LeanVerify
def settleDemurrage (rawBal timeElapsed secsPerYear : Nat) : Nat × Nat :=
  if rawBal <= whaleThreshold then (0, rawBal)
  else if timeElapsed = 0 || secsPerYear = 0 then (0, rawBal)
  else
    let excess := rawBal - whaleThreshold
    let rawDecay := (excess * annualDecayBps * timeElapsed) / (10000 * secsPerYear)
    let decay := min rawDecay excess
    (decay, rawBal - decay)

def getDemocraticWeight (c : CitizenRecord) : Nat :=
  if c.registered then 1 else 0
end LeanVerify
