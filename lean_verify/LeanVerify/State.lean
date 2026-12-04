import LeanVerify.Types
namespace LeanVerify
structure CitizenRecord where
  registered : Bool
  democraticWeight : Nat
  deriving Repr, DecidableEq

structure LedgerAccount where
  rawBalance : Nat
  decayComputed : Nat
  deriving Repr, DecidableEq
end LeanVerify
