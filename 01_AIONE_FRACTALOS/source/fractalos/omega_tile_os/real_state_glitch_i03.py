"""Read-only validation of AIONE CTX quantum simulation artifacts (I03)."""
import hashlib
import json
import math

SCHEMA = "aione.quantum.ctx.i02"


def inspect_artifact(artifact):
    """Report observable inconsistencies, not their cause. Never modify inputs."""
    issues = []
    try:
        result = artifact["result"]
        encoded = json.dumps(result, sort_keys=True, ensure_ascii=False,
                             separators=(",", ":"), allow_nan=False).encode("utf-8")
        if hashlib.sha256(encoded).hexdigest() != artifact["sha256"]:
            issues.append("digest_mismatch")
        if result["schema"] != SCHEMA or result["backend"] != "offline-statevector":
            issues.append("unsupported_schema_or_backend")
        n, shots = result["qubits"], result["shots"]
        if type(n) is not int or not 1 <= n <= 12:
            return {"status": "inconsistent", "issues": issues + ["qubit_limit"]}
        if type(shots) is not int or not 1 <= shots <= 100000:
            issues.append("shot_limit")
        p, counts = result["probabilities"], result["counts"]
        expected = {format(i, f"0{n}b") for i in range(1 << n)}
        if not isinstance(p, dict) or set(p) != expected:
            issues.append("probability_basis")
        elif any(type(v) not in (int, float) or not math.isfinite(v)
                 or not 0 <= v <= 1 for v in p.values()):
            issues.append("invalid_probability")
        elif not math.isclose(math.fsum(p.values()), 1, abs_tol=1e-9, rel_tol=0):
            issues.append("probability_normalization")
        if (not isinstance(counts, dict) or not set(counts) <= expected
                or any(type(v) is not int or v < 0 for v in counts.values())):
            issues.append("invalid_counts")
        elif sum(counts.values()) != shots:
            issues.append("shot_count_mismatch")
    except (KeyError, TypeError, ValueError, OverflowError, AttributeError):
        issues.append("malformed_artifact")
    return {"status": "inconsistent" if issues else "consistent", "issues": issues}


def compare_replay(artifact, execute, job_factory):
    """Re-execute a bounded local job via the I02 context adapter."""
    report = inspect_artifact(artifact)
    if report["issues"]:
        return report
    r = artifact["result"]
    try:
        job = job_factory(r["qubits"], tuple(tuple(g) for g in r["gates"]),
                          r["shots"], r["seed"])
        replayed = execute(job)
        if replayed != artifact:
            return {"status": "inconsistent", "issues": ["replay_mismatch"]}
    except (KeyError, TypeError, ValueError, OverflowError, IndexError):
        return {"status": "inconsistent", "issues": ["replay_rejected"]}
    return {"status": "reproduced", "issues": []}
