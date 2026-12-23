"""Offline AIONE Quantum Core I01: small state-vector circuits (not a physical QPU)."""
import cmath
import hashlib
import json
import math
import random

class QuantumCore:
    def __init__(self, qubits: int):
        if type(qubits) is not int or not 1 <= qubits <= 12:
            raise ValueError("qubits must be 1..12")
        self.qubits = qubits
        self.state = [0j] * (1 << qubits)
        self.state[0] = 1 + 0j
        self.operations = []

    def _mask(self, qubit):
        if type(qubit) is not int or not 0 <= qubit < self.qubits:
            raise ValueError("invalid qubit")
        return 1 << qubit

    def _gate(self, qubit, matrix, name):
        mask = self._mask(qubit)
        for i in range(len(self.state)):
            if i & mask:
                continue
            j = i | mask
            a, b = self.state[i], self.state[j]
            self.state[i] = matrix[0][0]*a + matrix[0][1]*b
            self.state[j] = matrix[1][0]*a + matrix[1][1]*b
        self.operations.append((name, qubit))
        return self

    def x(self, q):
        return self._gate(q, ((0,1),(1,0)), "X")

    def z(self, q):
        return self._gate(q, ((1,0),(0,-1)), "Z")

    def h(self, q):
        s = 1 / math.sqrt(2)
        return self._gate(q, ((s,s),(s,-s)), "H")

    def phase(self, q, radians):
        if not math.isfinite(radians):
            raise ValueError("phase must be finite")
        return self._gate(q, ((1,0),(0,cmath.exp(1j*radians))), "P")

    def cx(self, control, target):
        c, t = self._mask(control), self._mask(target)
        if c == t:
            raise ValueError("control must differ from target")
        for i in range(len(self.state)):
            if i & c and not i & t:
                j = i | t
                self.state[i], self.state[j] = self.state[j], self.state[i]
        self.operations.append(("CX", control, target))
        return self

    def probabilities(self):
        return {format(i, f"0{self.qubits}b"): abs(a)**2 for i, a in enumerate(self.state)}

    def sample(self, shots=1024, seed=0):
        if type(shots) is not int or not 1 <= shots <= 100000:
            raise ValueError("shots must be 1..100000")
        weights = list(self.probabilities().values())
        rng = random.Random(seed)
        counts = {}
        for i in rng.choices(range(len(weights)), weights=weights, k=shots):
            name = format(i, f"0{self.qubits}b")
            counts[name] = counts.get(name, 0) + 1
        return dict(sorted(counts.items()))

    def manifest(self):
        payload = {"schema": "aione.quantum.i01", "qubits": self.qubits,
                   "operations": self.operations, "probabilities": self.probabilities()}
        serialized = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        return {"sha256": hashlib.sha256(serialized).hexdigest(), **payload}
