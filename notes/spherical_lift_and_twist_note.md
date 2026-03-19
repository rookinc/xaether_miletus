# Spherical Realization of the Lift-and-Twist Construction

## Context

This note records a provisional theorem-level formulation for a spherical version of the lift-and-twist boundary construction being developed as a sequel direction to the AT4val[60,6] paper.

The guiding idea is:

- begin with a marked cyclic return,
- identify an outer boundary by one full traversal,
- apply a lift and a twist,
- identify an inner boundary by the lifted twisted traversal,
- connect matched phases by bridge arcs,
- obtain a first triangular closure,
- reinterpret the planar nested-loop picture as a local chart or projection of an underlying spherical transport system.

The local angular gauge remains triangular, while the global closure law is allowed to absorb curvature.

---

## Informal construction

We start from an oriented marked cycle \(C_0\) with phase parameter
\[
s \in \mathbb{R}/\mathbb{Z}.
\]

One full return determines an outer boundary \(B_{\mathrm{out}}\). A lift sends the return data to a second level, and a nontrivial twist shifts phase on that level. The resulting lifted twisted return determines an inner boundary \(B_{\mathrm{in}}\). A bridge map matches corresponding phases between outer and inner boundaries.

When the first nondegenerate coupled closure is triangular, the planar picture suggests a spherical reinterpretation: the two boundaries become phase-related closed curves on \(S^2\), the twist becomes a rotation, and the bridge becomes a geodesic or transport arc. The first closure cell is then realized as a spherical triangle.

---

## Theorem

**Theorem (Spherical realization of the lift-and-twist construction).**

Let \(C_0\) be an oriented marked cycle with return parameter
\[
s \in \mathbb{R}/\mathbb{Z},
\]
and let a lift-and-twist boundary system be given by:

- an outer return \(R_{\mathrm{out}}\),
- a lift \(L\) to a second level,
- a nontrivial twist \(T_\tau\) with
\[
\tau \neq 0 \pmod 1,
\]
- and a bridge map \(\beta_\tau\) matching phases between the outer and inner returns.

Assume that the first nondegenerate coupled closure is triangular. Then there exists a realization of the resulting boundary pair and bridge system on the sphere \(S^2\) such that:

1. the outer and inner boundaries are realized as phase-related closed curves on \(S^2\),
2. the twist is realized as a rotation of one return structure relative to the other,
3. the bridge is realized by geodesic or transport arcs joining matched phases,
4. the first coupled closure is realized as a spherical triangle \(\Delta_0^{(S)}\).

Moreover, the local angular gauge remains triangular, with canonical normalization
\[
\theta_0 = 60^\circ,
\]
while the global closure law is modified by spherical excess:
\[
\alpha+\beta+\gamma = \pi + \varepsilon,
\qquad \varepsilon \ge 0,
\]
for the angles of \(\Delta_0^{(S)}\).

Thus the lift-and-twist boundary construction admits a spherical model in which local triangular normalization is preserved and global enclosure is encoded by curvature.

---

## Proof sketch

The outer and inner boundaries are each copies of a phase circle, so each may be realized as a closed curve on \(S^2\). A nontrivial twist parameter \(\tau\) defines a phase displacement, and on the sphere such a displacement is naturally represented by a rotation about an axis. The bridge relation between matched phases can then be realized by arcs joining corresponding points on the two phase-related curves.

Because the first nondegenerate coupled closure is triangular by hypothesis, one obtains a three-sided closed cell on the sphere, hence a spherical triangle \(\Delta_0^{(S)}\). The local triangular normalization remains governed by the symmetric three-corner law, so \(60^\circ\) is retained as the canonical local gauge. Since the realization is spherical rather than planar, the angle sum is no longer forced to equal \(\pi\), but instead differs from it by the spherical excess \(\varepsilon\). Therefore the construction separates local triangular normalization from global curvature accumulation.

---

## Corollary

**Corollary.**  
The planar nested-boundary picture may be interpreted as a projection or local chart of an underlying spherical transport system.

---

## Interpretation

This theorem should be read as a structural existence statement, not yet as a fully metrized construction. Its role is to justify the claim that the planar lift-and-twist picture naturally wants to live on a sphere once the following ingredients are present:

- two distinct but phase-related boundary returns,
- a nontrivial twist,
- a bridge relation,
- and a triangular first closure.

The point is not merely that one can draw such a picture on a sphere, but that the sphere is the natural host geometry once twist is reinterpreted as rotation and global enclosure is allowed to register curvature.

---

## Relation to earlier work

This note follows the same broad pattern already visible in related work:

- in the triangle limit construction, local update rules lead after normalization to a global limit shape;
- in the AT4val[60,6] / Thalean setting, local transport produces rigid global structure together with separate loop-level holonomy;
- here, local triangular normalization is preserved while global enclosure migrates from planar accumulation to spherical curvature.

So the spherical theorem is best viewed as a continuation of the same theme: simple local law, richer global closure.

---

## Next tasks

1. Define a concrete spherical model for \(B_{\mathrm{out}}\) and \(B_{\mathrm{in}}\), possibly as latitudinal or rotated great-circle tracks.
2. Specify the bridge class: geodesic, transport arc, or another canonical connector.
3. Determine whether the twist parameter \(\tau\) selects a preferred axis or a family of equivalent realizations.
4. Derive the first explicit spherical seed triangle from a chosen model.
5. Compare the planar cubic closure condition
\[
64x^3 + 64x^2 + 7x - 9 = 0
\]
to any spherical analogue that emerges after curvature is included.

