# Moving-product estimates for Center 35: resolved threefold log wedges and comparison blowup

This note treats a fixed rational moving threefold with dominant projections in one of the four alternate Center 35 branches. It proves the conditional deductions in Mass §6 (8)–(11) and the comparison blowup on the complement of the cut in §7. It does not construct either height cut, treat its remaining dominant components in §8, or establish defining parameters. Mass §6 (7) and the upstairs incidence inequality are imported from merged #214.

Sources: [pinned Mass §§6–7](https://raw.githubusercontent.com/JoseBrox/diophantine-z-q_fork/5a352fc5522d8fa1cd34c4f5f2505b07e09f4b82/research/contributions/jose-brox/conditional-compact35-20261214/source/papers/conditional_few_variables/center35_20261212/mass.md), [merged #214, upstairs incidence and residual-Z estimate](https://github.com/elliotglazer/diophantine-z-q/blob/222979ebd5e2516fa2f418a8b1de4ec349dcc26a/research/contributions/jose-brox-center35-carrier-height/README.md#second-consequence-the-full-upstairs-incidence-height), [merged #218, plane marker table and presentation](https://github.com/elliotglazer/diophantine-z-q/blob/f5ee2f8c0d449a8f87dd0ce4ac8c801298988388/research/contributions/jose-brox-center35-first-product/README.md), [merged #217, signed comparison](https://github.com/elliotglazer/diophantine-z-q/blob/8adff383e4be7b8b0718c12d6b5065e932c8947d/research/contributions/center35-signed-comparison/README.md). All constructions are in characteristic 0. The height inequalities below are explicit premises on the named models, not already-run solver outputs.

## 1. Domain and smaller-dimensional omissions

Fix any of the four branches and a geometrically integral moving threefold $`Y_0/\mathbf Q`$ in the actual first product cut, dominant over both $`X_s`$ and $`A`$. Resolve its graph and the supports below, giving a smooth proper $`Y`$ with $`f:Y\to X_s,\ g:Y\to A`$. The combined map is generically finite onto its three-dimensional image, because the datum is a resolution of that subvariety of $`X_s\times A`$. A later finite cover must satisfy the same property. We apply all arithmetic estimates only to nondegenerate literal tuples with $`W\ne n`$, where $`n`$ is the same nonzero signed label as in #217. Outside a smaller-dimensional closed set the lifts through the resolution are unique. A $`\mathbf Q`$-irreducible component not geometrically integral has no rational points on the dense open where its distinct geometric components are disjoint, by Galois conjugacy. Its rational points lie in smaller-dimensional intersections; retain those and all birational omissions for §5.

Over a fixed splitting field write $`Z=Z_1+Z_2,\ P=P_1+P_2`$, where $`Z_i,P_i`$ consist of parallel elliptic fibres, $`Z_i\cap P_i=\varnothing`$, and conjugacy interchanges the directions. Write
```math
D_d=f^*D_s,\quad D_r=(D_d)_{\rm red},\quad
B_i^Z=\sum_{E\subset D_r,\,g(E)\subset Z_i}E,\quad
B_i^P=\sum_{E\subset D_r,\,g(E)\subset P_i}E.
```
Put $`B_i=B_i^Z+B_i^P`$ (the two sums are disjoint for each $`i`$), $`T_Z=(g^*Z)_{\rm red}\setminus D_r,\ T_P=(g^*P)_{\rm red}\setminus D_r`$ as reduced divisor sums, $`J`$ the reduced sum of shared prime components of $`T_Z,T_P`$, and $`T=T_Z+T_P-J`$. $`J`$ is not the whole scheme-theoretic intersection. Boundaries are rational; separate divisor heights over a splitting field are normalized absolute heights, so conjugate sums agree with rational Cartier valuations at each retained rational prime. At bad and archimedean places use fixed local presentations and lower bounds off the support. Spread out all assertions at good primes and fix the omitted support, enlarged by the fixed split packet later, never by the moving inert prime.

## 2. Effective sections and (8)

Let $`\eta_i`$ be the nonzero invariant differential on $`A`$ pulled from the elliptic quotient defining the parallel fibres in $`Z_i,P_i`$; it annihilates their tangent direction. Choose them conjugate. Pullback of a logarithmic top form from $`X_s`$, wedged with $`g^*\eta_i`$, gives a regular map $`f^*\omega_{X_s}(D_s)\to\omega_Y(D_r)`$. Indeed pullback of $`da/a`$ under a full-multiplicity Cartier divisor still has only log poles on the reduced pullback. At the generic point $`df`$ has rank two. If both wedge maps were zero, $`\ker df`$ would be annihilated by both $`g^*\eta_i`$ and hence by $`dg`$, against rank three of the combined differential. Because $`Y`$ is geometrically integral over $`\mathbf Q`$, Galois interchanges the maps; neither vanishes identically. This distinguishes simultaneous nonvanishing from the geometric one-direction case.

At a generic regular point of $`E\subset B_i`$, let $`s=0`$ be its local equation. Its image is in an indicated fibre, so the tangential restriction of $`g^*\eta_i=a\,ds+\sum b_j\,dx_j`$ to $`E`$ is zero. All $`b_j`$ are divisible by $`s`$; in the logarithmic basis $`ds/s,dx_j`$ the normal coefficient $`sa`$ is divisible by $`s`$ as well. The wedge therefore vanishes along $`E`$, separately for each $`i`$ even when the directions share a component. Subtract $`B_i`$ from the actual zero divisor to obtain an effective
```math
 D'_i\sim K_Y+D_r-f^*(K_{X_s}+D_s)-B_i.
```
Omit the support of $`D'_i`$ as a proper lower-dimensional locus before using lower bounds for its effective height. Set $`Q_i=g^*Z_i-B_i^Z`$, effective since every such component occurs with positive integral pullback multiplicity. Then
```math
 (D'_2+Q_1)-(D'_1+Q_2)\sim g^*(Z_1-Z_2)+B_1^P-B_2^P .
```
In particular the P term has positive coefficient in its own direction before taking the difference.

## 3. Weighted contact count, (10) and (11)

Apply the conditional reduced-boundary height theorem to $`(Y,D_r+T)`$. Pull back the #218 big generated presentation $`\operatorname{pr}_{X_s}^*\mathcal H+\operatorname{pr}_A^*Z`$ via $`(f,g)`$; its map is generically finite on $`Y`$ because the plane blowdown is birational and the carrier presentation is finite onto its image. Its height differs from $`H_s+S`$ by the same fixed comparison as in #218. This avoids an arbitrary ample error height near exceptional loci.

Double the estimate and subtract $`h_{D_d}+h_T`$. By the two log-wedge identities the left-hand class is
```math
 f^*(2K_{X_s}+D_s)+B_1+B_2+D'_1+D'_2+T_Z+T_P-J .
```
Use $`2K_{X_s}+D_s\sim\mathcal H+L_x+2E_0`$. By already merged #214, $`h_J\le\eta S+C_\eta`$ since common components map into a pairwise $`Z_i\cap P_j`$, and $`h_{Q_1}+h_{Q_2}\le h_{T_Z}+\eta S+C_\eta`$, the existing (7).

At a retained good p let $`d=\operatorname{ord}_p(D_d), b=\operatorname{ord}_p(T)`$; the true weight is $`2\mathbf1_{d+b>0}-d-b`$, using support equivalence between full $`D_d`$ and $`D_r`$. Only $`d+b=1`$ contributes positively:
- $`d=0,b=1`$, with a $`T_P`$ hit: charge $`h_{T_P}`$, including a genuine common component. Otherwise it is solely $`T_Z`$. There is no P hit even upstairs (every such component is in $`T_P`$ or $`D_r`$); plane source markers are absent and F is a unit. If the full carrier order z is 1 at a good $`p\ne\Lambda`$, then $`v_p(t)=1`$ contradicts $`W^2=\Lambda Ft`$. If $`z\ge2`$, charge the single term to the full carrier excess $`z-\mathbf1_{z>0}`$ in #214. This also covers simultaneous Z hits, without disjointness assertions upstairs.
- $`d=1,b=0`$: if carrier Z or P is hit it lies on one of the actual $`B_i^Z,B_i^P`$, and its local order pays the charge. With carrier clean, a sole $`E_0`$ is paid by $`h_{E_0}`$; a sole plane source marker gives $`v_p(F)=\pm1`$, impossible by parity away from $`\Lambda`$. Otherwise it is the sole strict primary case of #218, in the ordinary affine locus where W,F,t are units; charge the genuine #217 congruence $`W\equiv n\bmod p`$ to $`\mathcal R`$. No high-depth comparison is asserted.
- At eligible $`\Lambda`$ the full pulled-back plane order $`d`$ is at least 2: odd F order forces a source marker, and if there were exactly one simple full plane source marker the full primary multiplicity would be zero or two by #218, against the odd primary sum. Two marker orders still add in $`D_d`$ when one upstairs component maps into their intersection. Hence no positive weight at $`\Lambda`$, including polar t.

Sum, cancel $`B_1+B_2,T_P`$ and one $`E_0`$; absorb $`J`$, the carrier excess and the small error using $`S\ll H_s+1`$. The last bound follows from #214 simple positive t-prime weight and $`W^2=\Lambda Ft`$: those primes and the distinct $`\Lambda`$ give odd order in F, whose sum of absolute prime valuations weighted by logs is at most $`2h(F)`$. We obtain
```math
 H_s+h_{L_x}+h_{E_0}+h_{D'_1}+h_{D'_2}+h_{T_Z}
 \le\mathcal R+\epsilon H_s+C_\epsilon .\qquad (10)
```
For the next deduction $`V\le H+\eta S+C_\eta`$ holds also in both inert sectors: if $`v_\Lambda(t)=0`$, $`\Lambda`$ adds $`\log\Lambda`$ to the unit-depth mass and $`h(\Lambda t)\le S+\log\Lambda`$; when $`v_\Lambda(t)\le-4`$, multiplying by $`\Lambda`$ shortens the denominator with $`h(\Lambda t)\le S`$, requiring no such addition. Of measured unit-depth primes all but weight at most H have negative F order and cancel once in $`h(\Lambda tF)=2V`$. Now $`\mathcal R\le V+\log(1+|n|)`$, $`H\le H_s`$ and $`S\ge2n^2-3`$. Shrink tolerances, absorb the logarithm, use lower bounds for the remaining effective terms and add (7) to obtain
```math
 h_{D'_1}+h_{D'_2}+h_{Q_1}+h_{Q_2}\le\epsilon H_s+C_\epsilon .\qquad (11)
```
All constants may be enlarged on these fixed models. No cut, finite label list, or parameter pair was computed in this proof.

## 4. §7: comparison blowup removes the ordinary R charge

Take $`X=Y\times\mathbf P^1_u`$, $`B=\operatorname{pr}_Y^*(D_r+T)+(u=0)+(u=\infty)`$. Its log canonical line is pulled back from Y since $`K_{\mathbf P^1}+[0]+[\infty]\sim0`$. On the open containing the good isolated primary hits of §3, with plane full multiplicity one, carrier clear and $`u,t,F`$ units, blow up the centres $`(D_d,utF-1)`$. Locally the component of $`D_d`$ has a regular parameter s; $`utF-1`$ has unit derivative $`tF`$ in u. Each centre is smooth of codimension two and lies on just one old boundary component. The centres are disjoint **on this open**. Their closures lie inside the old boundary. Blow up their closure ideals and take a relative log resolution retaining an isomorphism over these already log-smooth open blowups and over $`X\setminus B`$. This feature is essential: an arbitrary resolution there could reintroduce a charged component. Mark the reduced full inverse image boundary except the strict transforms of the named open exceptional divisors.

For the smooth snc pair $`(X,B)`$, each log discrepancy is nonnegative. When exceptional divisors are kept in the reduced full inverse image boundary the corresponding discrepancy coefficient is $`A_{X,B}`$. Each omitted divisor has $`A_{X,B}=1`$ at its smooth codimension-two centre contained with multiplicity one in one component; omitting it subtracts one, leaving zero. Thus $`K_{\widetilde X}+\widetilde B-\pi^*(K_X+B)`$ is effective. This checks the coefficient of each omitted divisor at its generic centre, not a claim that closures never meet multiple components. All other exceptionals are retained with nonnegative coefficient. Use the pullback of the big Y presentation plus $`O(1)`$ on the u-line; still big because the morphism has four-dimensional generic image before birational pullback. With $`u=\Lambda/n^2`$, $`h(u)\le\log\Lambda+2\log|n|\le H_s+2\log|n|`$. The new error can be absorbed by choosing the initial tolerances sufficiently small.

At a genuine ordinary sole strict-primary hit retained in $`\mathcal R`$ with $`p\nmid n`$, $`utF=W^2/n^2`$ and the #217 congruence give $`utF\equiv1\bmod p`$. The local section has order exactly 1 in the first centre generator s and at least 1 in $`utF-1`$. Its blowup lift is in the s-chart: once their common valuation is removed the first projective coordinate is a unit. In this chart the total primary transform is the exceptional divisor and its strict transform is absent. The exceptional is unmarked, and there is no other marked local component. This applies even if $`utF-1`$ vanishes identically on the section; no division by it is needed. The model is an isomorphism near that open chart once the finitely many fixed bad primes are excluded.

Double the new reduced-boundary inequality, subtract the full pullback of $`D_d+T`$ from Y as in §3, and use the effective log discrepancy for the same lower bound. At good primes away from the u-boundary no new boundary hit appears over a point with $`d+b=0`$; where $`d+b\ge1`$, the old right-hand weight dominates all other new weights since the truncated coefficient is at most 2. Each prior $`\mathcal R`$ hit now contributes nonpositively, unless p divides n or is in the fixed support. At a u-boundary prime away from $`\Lambda`$, the possible charge is at most $`2\log p`$ even when $`d+b=0`$; such varying primes divide n, so the total is at most $`2\log(1+|n|)`$. At $`\Lambda`$ the full D-order was already at least two. Carry fixed omitted/arch places as before. Thus (10) holds with $`\mathcal R`$ replaced by zero once the n-charge is absorbed, and with adjustable small losses. Lower bounds off the supports of the effective divisors give
```math
 H_s\le\epsilon H_s+C_\epsilon
```
off the actual proper returned comparison cut. Hence this open contains no eligible tuple at sufficiently large $`\Lambda`$ once constants have been supplied. No use of an uncomputed determinant of fibre points occurs in this part.

The comparison cut now has dimension at most three. A component projecting properly to Y goes to §5. A proper projection to $`A\times\mathbf P^1_u`$ belongs to Covers §2, not to an already computed finite list. The remaining components dominate both threefolds and are generically finite onto each by dimension. This is exactly the §8 handoff. Finer proper cuts in the preceding estimates are carried as smaller-dimensional cases, not fed back to choose another open comparison blowup. The proof uses the two named height operations as hypotheses and supplies the geometric and height deductions, not actual comparator output.
