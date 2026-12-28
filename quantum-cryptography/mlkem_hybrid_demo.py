#!/usr/bin/env python3
"""Classical X25519 vs Hybrid X25519 + ML-KEM-768 (FIPS 203 educational) demo.

Course: Advanced AI and Cybersecurity (CSA) — Quantum-Era Cryptography

Implements:
  1. Classical ephemeral X25519 key exchange (via Python 'cryptography') + HKDF-SHA256.
  2. Educational Module-LWE KEM over the exact FIPS 203 ML-KEM-768 ring parameters
     (q=3329, n=256, k=3, eta1=2, eta2=2) combined with X25519 via domain-separated
     HKDF-SHA256 (hybrid key exchange).

IMPORTANT: The pure-Python/NumPy Module-LWE routine here is an educational reference
for teaching lattice encapsulation mechanics and FIPS 203 wire sizes — NOT a
constant-time production library. Production deployments use vetted C/Rust
implementations (OpenSSL 3.5+, BoringSSL, liboqs, aws-lc).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import secrets
import time
from dataclasses import asdict, dataclass

import numpy as np
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# Exact FIPS 203 ML-KEM-768 parameters and wire sizes (bytes)
Q = 3329
N = 256
K = 3
ETA1 = 2
ETA2 = 2
FIPS203_MLKEM768_EK_BYTES = 1184
FIPS203_MLKEM768_DK_BYTES = 2400
FIPS203_MLKEM768_CT_BYTES = 1088
FIPS203_MLKEM768_SS_BYTES = 32
X25519_KEY_BYTES = 32


def _poly_mul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Multiply two polynomials in Z_q[X] / (X^N + 1)."""
    conv = np.convolve(a.astype(np.int64), b.astype(np.int64))
    res = conv[:N].copy()
    if len(conv) > N:
        res[: len(conv) - N] -= conv[N:]
    return np.mod(res, Q).astype(np.int32)


def _cbd(eta: int, rng: np.random.Generator) -> np.ndarray:
    """Centered binomial distribution CBD_eta over Z_q."""
    a = rng.integers(0, 2, size=(N, eta)).sum(axis=1)
    b = rng.integers(0, 2, size=(N, eta)).sum(axis=1)
    return np.mod(a - b, Q).astype(np.int32)


def _mat_vec_mul(mat: np.ndarray, vec: np.ndarray) -> np.ndarray:
    out = np.zeros((K, N), dtype=np.int32)
    for i in range(K):
        acc = np.zeros(N, dtype=np.int64)
        for j in range(K):
            acc += _poly_mul(mat[i, j], vec[j])
        out[i] = np.mod(acc, Q).astype(np.int32)
    return out


def _vec_dot(u: np.ndarray, v: np.ndarray) -> np.ndarray:
    acc = np.zeros(N, dtype=np.int64)
    for i in range(K):
        acc += _poly_mul(u[i], v[i])
    return np.mod(acc, Q).astype(np.int32)


def _encode_msg(msg32: bytes) -> np.ndarray:
    bits = np.unpackbits(np.frombuffer(msg32, dtype=np.uint8), bitorder="little")
    return (bits.astype(np.int32) * ((Q + 1) // 2)) % Q


def _decode_msg(poly: np.ndarray) -> bytes:
    # Distance to (Q+1)//2 = 1665 vs 0 mod Q
    half = (Q + 1) // 2
    centered = np.mod(poly, Q)
    dist_one = np.minimum(np.abs(centered - half), Q - np.abs(centered - half))
    dist_zero = np.minimum(centered, Q - centered)
    bits = (dist_one < dist_zero).astype(np.uint8)
    return np.packbits(bits, bitorder="little").tobytes()


class EducationalMLKEM768:
    """Educational Module-LWE KEM using ML-KEM-768 ring parameters (q=3329, n=256, k=3)."""

    @staticmethod
    def keygen(seed: int | None = None) -> tuple[dict, dict]:
        rng = np.random.default_rng(seed)
        A = rng.integers(0, Q, size=(K, K, N), dtype=np.int32)
        s = np.stack([_cbd(ETA1, rng) for _ in range(K)])
        e = np.stack([_cbd(ETA1, rng) for _ in range(K)])
        t = np.mod(_mat_vec_mul(A, s) + e, Q).astype(np.int32)
        ek = {"A": A, "t": t, "wire_bytes": FIPS203_MLKEM768_EK_BYTES}
        dk = {"s": s, "ek": ek, "wire_bytes": FIPS203_MLKEM768_DK_BYTES}
        return ek, dk

    @staticmethod
    def encaps(ek: dict, seed: int | None = None) -> tuple[dict, bytes]:
        rng = np.random.default_rng(seed)
        msg = rng.bytes(32) if seed is not None else secrets.token_bytes(32)
        A_T = np.transpose(ek["A"], (1, 0, 2))
        r = np.stack([_cbd(ETA1, rng) for _ in range(K)])
        e1 = np.stack([_cbd(ETA2, rng) for _ in range(K)])
        e2 = _cbd(ETA2, rng)
        u = np.mod(_mat_vec_mul(A_T, r) + e1, Q).astype(np.int32)
        v = np.mod(_vec_dot(ek["t"], r) + e2 + _encode_msg(msg), Q).astype(np.int32)
        ct = {"u": u, "v": v, "wire_bytes": FIPS203_MLKEM768_CT_BYTES}
        ss = hashlib.sha3_256(b"ML-KEM-768-EDU-SS" + msg).digest()
        return ct, ss

    @staticmethod
    def decaps(dk: dict, ct: dict) -> bytes:
        s = dk["s"]
        noisy_m = np.mod(ct["v"] - _vec_dot(s, ct["u"]), Q).astype(np.int32)
        msg = _decode_msg(noisy_m)
        return hashlib.sha3_256(b"ML-KEM-768-EDU-SS" + msg).digest()


def _hkdf_combine(ikm: bytes, info: bytes) -> bytes:
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=info,
    ).derive(ikm)


def run_classical_x25519() -> tuple[bytes, bytes]:
    c_priv = X25519PrivateKey.generate()
    s_priv = X25519PrivateKey.generate()
    c_pub = c_priv.public_key().public_bytes_raw()
    s_pub = s_priv.public_key().public_bytes_raw()
    transcript = c_pub + s_pub
    c_ss = _hkdf_combine(c_priv.exchange(X25519PublicKey.from_public_bytes(s_pub)), b"CSA-X25519" + transcript)
    s_ss = _hkdf_combine(s_priv.exchange(X25519PublicKey.from_public_bytes(c_pub)), b"CSA-X25519" + transcript)
    return c_ss, s_ss


def run_hybrid_x25519_mlkem(seed: int) -> tuple[bytes, bytes, bool]:
    # Client generates X25519 + ML-KEM-768 keypairs
    c_x_priv = X25519PrivateKey.generate()
    c_x_pub = c_x_priv.public_key().public_bytes_raw()
    ek, dk = EducationalMLKEM768.keygen(seed=seed)

    # Server generates X25519 keypair + encapsulates to client's ML-KEM ek
    s_x_priv = X25519PrivateKey.generate()
    s_x_pub = s_x_priv.public_key().public_bytes_raw()
    ct, s_pq_ss = EducationalMLKEM768.encaps(ek, seed=seed + 1000)

    # Both derive classical X25519 secret
    c_cl_ss = c_x_priv.exchange(X25519PublicKey.from_public_bytes(s_x_pub))
    s_cl_ss = s_x_priv.exchange(X25519PublicKey.from_public_bytes(c_x_pub))

    # Client decapsulates ML-KEM ciphertext
    c_pq_ss = EducationalMLKEM768.decaps(dk, ct)

    # Domain-separated hybrid combiner (X25519 || ML-KEM-768)
    context = b"CSA-HYBRID-X25519-MLKEM768" + c_x_pub + s_x_pub
    c_hybrid = _hkdf_combine(c_cl_ss + c_pq_ss, context)
    s_hybrid = _hkdf_combine(s_cl_ss + s_pq_ss, context)

    # Tamper check: flip one polynomial coefficient in ct["v"]
    bad_ct = {"u": ct["u"].copy(), "v": ct["v"].copy(), "wire_bytes": ct["wire_bytes"]}
    bad_ct["v"][0] = (bad_ct["v"][0] + (Q // 2)) % Q
    bad_pq_ss = EducationalMLKEM768.decaps(dk, bad_ct)
    bad_hybrid = _hkdf_combine(c_cl_ss + bad_pq_ss, context)
    tamper_rejected = bad_hybrid != s_hybrid

    return c_hybrid, s_hybrid, tamper_rejected


@dataclass
class BenchmarkSummary:
    trials: int
    classical_agreements: int
    hybrid_agreements: int
    tamper_rejections: int
    classical_client_wire_bytes: int
    classical_server_wire_bytes: int
    hybrid_client_wire_bytes: int
    hybrid_server_wire_bytes: int
    wire_overhead_factor: float
    classical_mean_ms: float
    hybrid_edu_python_mean_ms: float


def run_benchmark(trials: int = 20, base_seed: int = 2026) -> BenchmarkSummary:
    cl_ok = 0
    t0 = time.perf_counter()
    for _ in range(trials):
        a, b = run_classical_x25519()
        if a == b:
            cl_ok += 1
    cl_ms = (time.perf_counter() - t0) * 1000.0 / trials

    hy_ok = 0
    tamper_ok = 0
    t1 = time.perf_counter()
    for i in range(trials):
        a, b, rej = run_hybrid_x25519_mlkem(base_seed + i)
        if a == b:
            hy_ok += 1
        if rej:
            tamper_ok += 1
    hy_ms = (time.perf_counter() - t1) * 1000.0 / trials

    cl_c = X25519_KEY_BYTES
    cl_s = X25519_KEY_BYTES
    hy_c = X25519_KEY_BYTES + FIPS203_MLKEM768_EK_BYTES
    hy_s = X25519_KEY_BYTES + FIPS203_MLKEM768_CT_BYTES

    return BenchmarkSummary(
        trials=trials,
        classical_agreements=cl_ok,
        hybrid_agreements=hy_ok,
        tamper_rejections=tamper_ok,
        classical_client_wire_bytes=cl_c,
        classical_server_wire_bytes=cl_s,
        hybrid_client_wire_bytes=hy_c,
        hybrid_server_wire_bytes=hy_s,
        wire_overhead_factor=round((hy_c + hy_s) / (cl_c + cl_s), 2),
        classical_mean_ms=round(cl_ms, 3),
        hybrid_edu_python_mean_ms=round(hy_ms, 3),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Classical X25519 vs Hybrid X25519+ML-KEM-768 demo")
    parser.add_argument("--trials", type=int, default=20)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    summary = run_benchmark(trials=args.trials)
    if args.json:
        print(json.dumps(asdict(summary), indent=2))
        return

    print("Key-Exchange Comparison: Classical X25519 vs Hybrid X25519 + ML-KEM-768 (FIPS 203)")
    print("-" * 82)
    print(f"Trials run: {summary.trials}")
    print(f"Classical X25519 agreements:        {summary.classical_agreements}/{summary.trials}")
    print(f"Hybrid X25519+ML-KEM-768 agreements:{summary.hybrid_agreements}/{summary.trials}")
    print(f"Ciphertext tamper rejections:       {summary.tamper_rejections}/{summary.trials}")
    print(f"Classical wire bytes (C / S):       {summary.classical_client_wire_bytes} / {summary.classical_server_wire_bytes} bytes")
    print(f"Hybrid FIPS 203 wire bytes (C / S): {summary.hybrid_client_wire_bytes} / {summary.hybrid_server_wire_bytes} bytes ({summary.wire_overhead_factor}x total)")
    print(f"Classical X25519 mean time:         {summary.classical_mean_ms:.3f} ms")
    print(f"Hybrid educational Python mean time:{summary.hybrid_edu_python_mean_ms:.3f} ms")
    print("-" * 82)
    print("Note: Pure-Python Module-LWE timing is for teaching mechanics only;")
    print("production C/Rust ML-KEM-768 (BoringSSL / OpenSSL 3.5+ / liboqs) runs in sub-millisecond time.")


if __name__ == "__main__":
    main()
