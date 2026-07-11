# Quantum Math

## Qubit State Vectors

QSym represents a single qubit as a normalized complex vector:

```text
|psi> = alpha|0> + beta|1>
```

The amplitudes `alpha` and `beta` are complex numbers. The state is valid when:

```text
|alpha|^2 + |beta|^2 = 1
```

The implementation normalizes accepted non-zero vectors and rejects invalid
shapes, zero vectors, and non-finite values.

## Measurement Probabilities

The computational-basis probabilities are:

```text
P(0) = |alpha|^2
P(1) = |beta|^2
```

Measurement samples those probabilities and collapses the state to either `|0>`
or `|1>`. Randomness is injectable so tests can force deterministic collapse.

## Bloch-Sphere Coordinates

Pure states map to a point on the Bloch sphere:

```text
x = 2 Re(conj(alpha) beta)
y = 2 Im(conj(alpha) beta)
z = |alpha|^2 - |beta|^2
```

Canonical states:

- `|0>` is the north pole `(0, 0, 1)`.
- `|1>` is the south pole `(0, 0, -1)`.
- `|+>` is `(1, 0, 0)`.
- `|->` is `(-1, 0, 0)`.
- `|+i>` is `(0, 1, 0)`.
- `|-i>` is `(0, -1, 0)`.

## Gate Matrices

The core gate catalog includes:

```text
I = [[1, 0], [0, 1]]
X = [[0, 1], [1, 0]]
Y = [[0, -i], [i, 0]]
Z = [[1, 0], [0, -1]]
H = (1/sqrt(2)) [[1, 1], [1, -1]]
S = [[1, 0], [0, i]]
T = [[1, 0], [0, exp(i pi/4)]]
```

Inverse phase gates use the conjugate phase. Rx, Ry, and Rz are generated from
the SU(2) rotation formula.

## SU(2) Rotations

A rotation around unit axis `n` by angle `theta` is:

```text
U(theta) = cos(theta / 2) I - i sin(theta / 2) (n . sigma)
```

where `sigma` is the vector of Pauli matrices. Animation evaluates the same
formula at fractions of the requested angle:

```text
U(t theta), 0 <= t <= 1
```

This makes the arrow follow a physical path on the sphere rather than a straight
Cartesian interpolation.

## Global Phase

States that differ by an overall complex phase represent the same physical
state:

```text
|psi> and exp(i gamma)|psi>
```

They produce the same Bloch coordinates and measurement probabilities.
QSym's tests compare states up to global phase where appropriate.
