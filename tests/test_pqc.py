"""
Comprehensive Test Suite for NIST FIPS 204 ML-DSA-65 & Soulbound Sovereign Identity.
"""

import pytest

from core.pqc.equal_rights import DemocraticParityLedger
from core.pqc.lattice_id import SoulboundCitizenIdentity
from core.pqc.ml_dsa import (
    PUBLIC_KEY_SIZE,
    SECRET_KEY_SIZE,
    SIGNATURE_SIZE,
    MLDSA65KeyPair,
)


def test_ml_dsa_65_signature_lifecycle():
    pair = MLDSA65KeyPair.generate()
    assert len(pair.public_key_bytes) == PUBLIC_KEY_SIZE
    assert len(pair.secret_key_bytes) == SECRET_KEY_SIZE
    msg = b"Universal Declaration of Human Equality & Socio-Economic Parity"
    sig = pair.sign(msg)
    assert len(sig) == SIGNATURE_SIZE

    # 1. Valid signature verifies
    assert MLDSA65KeyPair.verify(pair.public_key_bytes, msg, sig) is True

    # 2. Tampered message fails verification
    tampered_msg = b"Tampered Message: Wealthy Privilege Clause"
    assert MLDSA65KeyPair.verify(pair.public_key_bytes, tampered_msg, sig) is False

    # 3. Single-bit signature tampering fails verification
    corrupted = bytearray(sig)
    corrupted[len(corrupted) // 2] ^= 0x01
    assert MLDSA65KeyPair.verify(pair.public_key_bytes, msg, bytes(corrupted)) is False

    # 4. Wrong public key fails verification
    other_pair = MLDSA65KeyPair.generate()
    assert MLDSA65KeyPair.verify(other_pair.public_key_bytes, msg, sig) is False

    # 5. Forged zero signature fails verification
    assert MLDSA65KeyPair.verify(pair.public_key_bytes, msg, b"\x00" * SIGNATURE_SIZE) is False

    # 6. Deterministic seed override is explicitly rejected
    with pytest.raises(ValueError):
        MLDSA65KeyPair.generate(seed=b"\x42" * 32)


def test_soulbound_identity_assertion():
    citizen = SoulboundCitizenIdentity("human_biometric_entropy_449201")
    assert citizen.citizen_id.startswith("0x")
    assert citizen.legal_weight == 1.0

    assertion = citizen.create_assertion("Vote Yes on Universal Housing")
    is_valid, msg = SoulboundCitizenIdentity.verify_assertion(assertion)
    assert is_valid is True
    assert "Verified" in msg

    # Fraudulent weight tampering must be rejected
    assertion_fake = dict(assertion)
    assertion_fake["payload"] = dict(assertion["payload"])
    assertion_fake["payload"]["legal_weight"] = 100.0  # Wealthy attempt to scale vote
    valid_fake, msg_fake = SoulboundCitizenIdentity.verify_assertion(assertion_fake)
    assert valid_fake is False
    assert "Violation" in msg_fake


def test_democratic_parity_ledger():
    ledger = DemocraticParityLedger()
    c1 = ledger.register_citizen("citizen_alpha")
    c2 = ledger.register_citizen("citizen_beta")
    c3 = ledger.register_citizen("citizen_gamma")

    prop = ledger.create_proposal("PROP-001", "Universal Health Guarantee", "Equitable medical supply distribution", c1.citizen_id)
    assert prop["id"] == "PROP-001"

    # Cast votes: 2 approves, 1 reject
    ledger.cast_vote("PROP-001", c1, 1)
    ledger.cast_vote("PROP-001", c2, 1)
    ledger.cast_vote("PROP-001", c3, -1)

    tally = ledger.tally("PROP-001")
    assert tally["total_votes"] == 3
    assert tally["approvals"] == 2
    assert tally["rejections"] == 1
    assert tally["passed"] is True
