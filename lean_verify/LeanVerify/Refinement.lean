import LeanVerify.Correctness
namespace LeanVerify
example : (settleDemurrage 2000000 31536000 31536000) = (50000, 1950000) := by decide
example : getDemocraticWeight { registered := true, democraticWeight := 1 } = 1 := by decide
end LeanVerify
