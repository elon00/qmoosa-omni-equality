"""NIST FIPS 204 ML-DSA-65 digital signatures backed by ``pqcrypto`` (PQClean).

NOTE: Replaces an earlier educational/prototype lattice module that did NOT
verify public-key binding and was vulnerable to signature forgery. This module
delegates all ML-DSA-65 operations to ``pqcrypto.sign.ml_dsa_65`` (real
PQClean C implementation; software library, not FIPS 140-3 CMVP certified).
"""

from __future__ import annotations

from pqcrypto import InvalidSignatureError
from pqcrypto.sign import ml_dsa_65

PUBLIC_KEY_SIZE = ml_dsa_65.PUBLIC_KEY_SIZE
SECRET_KEY_SIZE = ml_dsa_65.SECRET_KEY_SIZE
SIGNATURE_SIZE = ml_dsa_65.SIGNATURE_SIZE


class MLDSA65KeyPair:
    """Real ML-DSA-65 (FIPS 204) keypair backed by ``pqcrypto.sign.ml_dsa_65``."""

    def __init__(self, public_key_bytes: bytes, secret_key_bytes: bytes):
        if len(public_key_bytes) != PUBLIC_KEY_SIZE:
            raise ValueError(f"Expected {PUBLIC_KEY_SIZE}-byte ML-DSA-65 public key, got {len(public_key_bytes)}")
        if len(secret_key_bytes) != SECRET_KEY_SIZE:
            raise ValueError(f"Expected {SECRET_KEY_SIZE}-byte ML-DSA-65 secret key, got {len(secret_key_bytes)}")
        self.public_key_bytes = bytes(public_key_bytes)
        self.secret_key_bytes = bytes(secret_key_bytes)

    @classmethod
    def generate(cls, seed: bytes | None = None) -> MLDSA65KeyPair:
        """Generate a new ML-DSA-65 keypair using the OS CSPRNG.

        Deterministic seeds are intentionally rejected because
        ``pqcrypto.sign.ml_dsa_65.keygen()`` uses OS entropy directly.
        """
        if seed is not None:
            raise ValueError(
                "Deterministic seed is not supported by pqcrypto.sign.ml_dsa_65; omit seed to use OS CSPRNG."
            )
        pk, sk = ml_dsa_65.keygen()
        return cls(pk, sk)

    def sign(self, message: bytes) -> bytes:
        """Sign ``message`` with ML-DSA-65."""
        return bytes(ml_dsa_65.sign(self.secret_key_bytes, message))

    @staticmethod
    def verify(public_key_bytes: bytes, message: bytes, signature_bytes: bytes) -> bool:
        """Verify an ML-DSA-65 signature; returns False on any mismatch or malformed input."""
        if len(public_key_bytes) != PUBLIC_KEY_SIZE or len(signature_bytes) != SIGNATURE_SIZE:
            return False
        try:
            ml_dsa_65.verify(public_key_bytes, message, signature_bytes)
        except (InvalidSignatureError, ValueError, TypeError):
            return False
        return True
