# Shor's algorithm — concept explainer

Documentation-only project that explains how Shor's algorithm reduces integer
factoring to quantum order finding. There is no executable circuit here; the
goal is the mental model and the diagrams behind the algorithm.

- **Level:** 4 (algorithm), with level 5 context for when it is applicable
- **Algorithm family:** phase estimation (`quantum-algorithms`)
- **Scope:** explanation and diagrams only
- **Not:** a factoring implementation, not hardware evidence

## 1. What problem does it solve?

Shor's algorithm factors a composite integer `N` in expected polynomial time on
a quantum computer, using the quantum phase-estimation subroutine to find the
**order** of an element modulo `N`.

Classically, factoring is believed to be hard; quantum order finding is the
step that changes the complexity. The algorithm does not magically output the
factors: it finds an order, and a classical post-processing step turns that
order into factors whenever the order is suitable.

## 2. Big picture

```mermaid
flowchart TD
    A["Input: composite N"] --> B{"Classical checks:<br/>N even? N = p^k?"}
    B -->|yes| Z["Trivial factor found"]
    B -->|no| C["Pick random a with 1 < a < N"]
    C --> D{"gcd(a, N) > 1?"}
    D -->|yes| Z
    D -->|no| E["Quantum subroutine:<br/>find order r of a mod N<br/>(QPE + inverse QFT)"]
    E --> F["Classical continued fractions:<br/>recover candidate order r"]
    F --> G{"r even and<br/>a^(r/2) != -1 mod N?"}
    G -->|yes| H["gcd(a^(r/2) - 1, N)<br/>gcd(a^(r/2) + 1, N)"]
    H --> I["Non-trivial factors of N"]
    G -->|no| C
```

The quantum part is only the box `find order r`. Everything else is classical
number theory.

## 3. Classical reduction: factoring to order finding

For an integer `a` coprime to `N`, the **order** `r` is the smallest positive
integer such that

```text
a^r ≡ 1 (mod N)
```

If `r` is even, write `x = a^(r/2)`. Then `x^2 ≡ 1 (mod N)`, so

```text
(x - 1)(x + 1) ≡ 0 (mod N)
```

When `x` is not `1` or `-1` modulo `N`, `gcd(x - 1, N)` and `gcd(x + 1, N)`
give non-trivial factors. If `r` is odd or `x ≡ -1 (mod N)`, that run is
discarded and a new `a` is chosen.

## 4. Quantum subroutine: order finding

### 4.1 The unitary

Order finding is phase estimation applied to the modular multiplication unitary

```text
U_a |y⟩ = |a · y mod N⟩
```

Its eigenvalues are phases determined by the order `r`: the relevant
eigenstates encode `1/r`-spaced phases, and measuring a phase reveals a
multiple of `1/r`.

### 4.2 Registers and circuit shape

```text
        counting register (t qubits)
        ┌─────────────────────────────────────┐
|0...0> ┤ H     controlled-U^(2^0)           ├── inverse QFT ── measure
        └──────────────────────┬──────────────┘
                               │
        work register (n qubits)
        ┌──────────────────────▼──────────────┐
|1>     ┤ modular multiplication by a mod N  │
        └─────────────────────────────────────┘
```

- **Counting register:** `t` qubits, placed in uniform superposition by
  Hadamard gates.
- **Work register:** enough bits to hold values modulo `N`, initialized to
  `|1⟩` (or an eigenstate-compatible state).
- **Controlled unitaries:** apply `U_a^(2^j)` conditioned on counting qubit
  `j`, so the binary value `k` in the counting register applies `U_a^k`.
- **Inverse QFT:** converts the accumulated phase into an observable bitstring
  in the computational basis.
- **Measurement:** returns an approximation of a phase `s / r`, not `r`
  directly.

```mermaid
flowchart LR
    H["Hadamards<br/>on counting qubits"] --> CU["Controlled U_a^(2^j)<br/>for j = 0 ... t-1"]
    CU --> IQFT["Inverse QFT"]
    IQFT --> M["Measure counting register"]
    M --> P["Phase ≈ s / r"]
```

The phase-estimation relation is:

```text
U_a |ψ_s⟩ = exp(2π i s / r) |ψ_s⟩
```

Measuring the counting register yields a bitstring whose value approximates
`s / r` for some integer `s`. Repeated runs give several such approximations.

## 5. From phase to order

The measured phase is a rational approximation `m / 2^t ≈ s / r`. Using
continued fractions on `m / 2^t` recovers candidate denominators `r`. A
candidate is accepted when

```text
a^r ≡ 1 (mod N)
```

```mermaid
flowchart TD
    P["Measured counting bitstring m"] --> CF["Continued-fraction expansion<br/>of m / 2^t"]
    CF --> C["Candidate denominator r"]
    C --> T{"a^r ≡ 1 (mod N)?"}
    T -->|no| P
    T -->|yes| R["Order found: r"]
```

Because the counting register has finite width, the phase is an approximation;
the algorithm is probabilistic and may need several shots.

## 6. Worked toy example: `N = 15`, `a = 2`

- `N = 15`, choose `a = 2` (coprime to 15).
- Powers of 2 modulo 15 cycle with period 4:

```text
2^1 ≡ 2
2^2 ≡ 4
2^3 ≡ 8
2^4 ≡ 1  (mod 15)
```

So the order is `r = 4`. The QPE subroutine produces phases near `s / 4`
(`0`, `1/4`, `1/2`, `3/4`); continued fractions recover the denominator `4`.

Then `r` is even and

```text
2^(r/2) = 2^2 = 4
gcd(4 - 1, 15) = gcd(3, 15) = 3
gcd(4 + 1, 15) = gcd(5, 15) = 5
```

The factors are `3` and `5`.

```mermaid
flowchart LR
    N["N = 15, a = 2"] --> O["Order r = 4<br/>(2^4 ≡ 1 mod 15)"]
    O --> X["x = a^(r/2) = 4"]
    X --> G1["gcd(4 - 1, 15) = 3"]
    X --> G2["gcd(4 + 1, 15) = 5"]
```

Not every `a` works: if the order is odd or `a^(r/2) ≡ -1 (mod N)`, the run is
discarded. For example, choosing a suitable `a` with a bad order means retrying
with another random `a`.

## 7. Why it is not just "run this circuit"

The diagram hides the hard part: implementing `U_a |y⟩ = |a · y mod N⟩` as a
reversible circuit, and controlling its powers `U_a^(2^j)`. A generic
implementation needs substantial ancilla qubits and fault-tolerant error
correction to be useful at cryptographic sizes.

- Small instances such as `N = 15` are teaching demonstrations, often with
  compiled or precomputed modular multipliers.
- A scalable run needs a large fault-tolerant quantum computer; current
  simulator demos do not imply that RSA-sized factoring is practical.
- The simulation here is ideal and educational; it is not hardware evidence.

## 8. Summary

```text
Factoring N
  -> pick random a coprime to N
  -> quantum phase estimation on U_a |y> = |a*y mod N>
  -> inverse QFT measurement gives a phase near s/r
  -> continued fractions recover candidate order r
  -> gcd(a^(r/2) ± 1, N) gives the factors
```

Shor's algorithm is therefore best remembered as **phase estimation applied to
modular multiplication**, wrapped in a classical reduction from factoring to
order finding.
