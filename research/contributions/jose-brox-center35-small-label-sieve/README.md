# Center 35: the prime sieve for small relative carrier height

This note proves the sparse-prime estimate of [Mass §4](https://github.com/JoseBrox/diophantine-z-q_fork/blob/5a352fc5522d8fa1cd34c4f5f2505b07e09f4b82/research/contributions/jose-brox/conditional-compact35-20261214/source/papers/conditional_few_variables/center35_20261212/mass.md#4-the-small-label-sieve) for the [alternate carrier](https://github.com/JoseBrox/diophantine-z-q_fork/blob/5a352fc5522d8fa1cd34c4f5f2505b07e09f4b82/research/contributions/jose-brox/conditional-compact35-20261214/source/papers/conditional_few_variables/alternate_carrier_20261213/transfer.md). It uses the actual unit-contact test of [merged #217, §1](https://github.com/elliotglazer/diophantine-z-q/blob/8adff383e4be7b8b0718c12d6b5065e932c8947d/research/contributions/center35-signed-comparison/README.md#1-result-and-notation), and takes the height entry inequalities in its statement as premises. [Merged #218, §6](https://github.com/elliotglazer/diophantine-z-q/blob/f5ee2f8c0d449a8f87dd0ce4ac8c801298988388/research/contributions/jose-brox-center35-first-product/README.md#6-consequence-on-the-complement-with-the-constants-that-enter-4) supplies them off the specified first product cut, once its height operation has returned. The proof does not use the large-height/relative-cover or small-height cover estimates of Mass §8. It only counts primes admitting screened tuples in the indicated range; it does not assemble coverage or certify a prime.

## 1. Hypotheses and the primitive plane section

Fix the actual shifts $`\alpha=(1,3,7)`$ and the auxiliary packet. The ordinary bad-prime support is fixed independently of $`\Lambda`$, as in #217 and [#218, §5](https://github.com/elliotglazer/diophantine-z-q/blob/f5ee2f8c0d449a8f87dd0ce4ac8c801298988388/research/contributions/jose-brox-center35-first-product/README.md#5-why-the-omission-constants-stay-fixed-after-the-split-packet). In particular no moving numerator of $`C_0`$ is omitted as a fixed coefficient. For each nonzero signed $`n`$, use its actual branch $`e=n\bmod2`$ and torsion choice $`\tau`$, with $`a_n=[(n-e)/2]R_1`$ and $`t`$ the corresponding signed source evaluated at $`a_n`$. The rational carrier point avoids $`Z+P`$ in characteristic zero. We use $`xFt\ne0`$, $`W\ne n`$, and $`W^2=\Lambda tF`$, and require that none of the six primaries $`1+2\alpha_jx-\sigma F`$ is zero. In the primitive plane frame their sum of orders at $`\Lambda`$ is odd; at that prime $`v_\Lambda(t)=0`$ or is even and at most $`-4`$. These are the local tests of #217, with $`\ell=\Lambda`$; they are not derived from the height assumptions.

Let $`H=h(F)`$, $`H_s=h([x:F:1])`$, $`V=h(W)`$ and $`S`$ be the carrier height in [#214](https://github.com/elliotglazer/diophantine-z-q/blob/222979ebd5e2516fa2f418a8b1de4ec349dcc26a/research/contributions/jose-brox-center35-carrier-height/README.md). Let $`\mathcal R`$ be the sum of $`\log p`$ over the counted ordinary simple-primary primes, excluding $`\Lambda`$. At each such prime the plane entries and $`W`$ are units, the carrier avoids $`Z+P`$ on reduction, precisely one primary order is one, and $`W\equiv n\bmod p`$ by #217. Require the same congruence at every ordinary prime meeting those hypotheses when using this as a finite screen rather than for a solution of the original rows.

Take $`\delta=10^{-5}`$, $`\tau_0=10^{-2}\delta`$, and $`D\le\Lambda\le2D`$. Assume
```math
H_s\le\mathcal R+\epsilon H_s+C_\epsilon,\qquad
S\le\tau_0 H_s+C,\qquad S\ge 2n^2-3,\qquad h(t)\le S .
```
As $`W\ne n`$, the counted primes divide the reduced numerator of $`W-n`$; hence $`\mathcal R\le V+\log(1+|n|)`$. Also $`2V\le H+S+\log\Lambda`$ and $`H\le H_s`$. Absorb $`\log(1+|n|)\le\eta H_s+C_\eta`$ using $`n^2\ll1+S`$. Taking $`\epsilon,\eta\le\delta/100`$ gives $`(1-\tau_0-2\epsilon-2\eta)H_s\le\log\Lambda+O(1)`$. The order of $`F`$ at $`\Lambda`$ is odd by $`W^2=\Lambda tF`$ and the even order of $`t`$, so $`H\ge\log\Lambda`$. With strict slack for constants, for large $`D`$ we have
```math
\log\Lambda\le H\le H_s\le(1+\delta)\log D,\quad S\le\delta\log D,\quad
\mathcal R,V\ge(1-2\delta)\log D,\quad V\le(1+2\delta)\log D.
```
The polar alternative at $`\Lambda`$ would give $`h(t)\ge4\log\Lambda`$, so $`t`$ is a $`\Lambda`$-unit. The sole possibilities for $`v_\Lambda(F)`$ are $`1,-1`$. In the negative case the factor $`\Lambda`$ cancels between the reduced denominator of $`F`$ and the reduced numerator of $`\Lambda t`$ in $`W^2=\Lambda tF`$, giving $`2V\le H+S`$, a contradiction. Thus $`v_\Lambda(F)=v_\Lambda(W)=1`$.

In a primitive integer frame $`[X_0:F_0:G_0]`$, $`G_0>0`$, the prime $`\Lambda`$ cannot divide $`G_0`$: otherwise the reduction is $`[1:0:0]`$, where all six primaries are units. Therefore the reduction lies on $`F=0`$; oddness of the sum of primary orders puts it at one of the distinct $`Q_i`$ with $`x_i=-1/(2\alpha_i)`$. For $`y=(x-x_i)/F`$, the numerator and denominator of
```math
 y=\frac{2\alpha_i X_0+G_0}{2\alpha_i F_0}
```
both have the common factor $`\Lambda`$. They have size $`O(D^{1+\delta})`$ before cancellation by the primitive plane height, hence $`h(y)\le2\delta\log D`$, including $`y=0`$.

Write $`W=\Lambda b/d`$ reduced with $`d>0`$ and $`\gcd(\Lambda b,d)=1`$, and $`t=a/c`$ reduced with $`c>0`$. We have $`0<|b|\le D^{2\delta}`$. Since $`F=\Lambda b^2c/(ad^2)`$, at a prime of $`d`$ the factor $`\Lambda b`$ is a unit. In particular $`d^2/\gcd(d^2,c)`$ divides the reduced denominator of $`F`$. Thus $`d^2\le c\,\operatorname{den}(F)`$ and $`d\le D^{1/2+3\delta}`$ with slack. The number of possible $`n`$ is $`O(\sqrt{\log D})`$ counting both signs, and $`t`$ is fixed by $`n,e,\tau`$, not an additional variable.

## 2. Case I: all six comparison numbers are nonzero

Write $`A_j=1+2\alpha_jx_i`$ and $`B_{j\sigma}=2\alpha_jy-\sigma`$. The primary along $`x=x_i+yF`$ is $`A_j+B_{j\sigma}F`$. For the fixed tuple define
```math
 L_{j\sigma}=A_jdt+B_{j\sigma}nb .
```
At a counted prime the identity $`F=Wb/(dt)`$ and $`W\equiv n`$ imply that some $`L_{j\sigma}`$ has zero reduction, provided the prime is outside the fixed denominators and the supports of $`t`$ and the denominator of $`y`$. The unit $`W`$, reduction of the fraction and $`p\ne\Lambda`$ give unit $`b,d`$. The lost weight is at most $`2h(t)+h(y)+O(1)`$. Therefore the distinct-prime product $`R_0`$ of retained primes is at least $`D^{1-10\delta}`$. In this case it divides the product of the six nonzero cleared numerators, an integer of size $`D^{O(1)}`$ fixed by the tuple. There are $`D^{o(1)}`$ choices for $`R_0`$ by the divisor bound. Each fixes one residue class for $`\Lambda`$ by $`\Lambda b\equiv nd\bmod R_0`$, so gives $`O(D^{10\delta}+1)`$ integers in the dyadic interval.

Counting reduced rationals $`y`$ of the indicated height costs $`O(D^{4\delta})`$. The other tuple choices $`(n,i,\tau,b,d)`$ give $`D^{1/2+5\delta+o(1)}`$, hence this case excludes at most $`D^{1/2+19\delta+o(1)}`$ integer prime arguments.

## 3. Case II: a zero comparison and a separate good contact

For $`j=i`$ one has $`A_i=0`$, but $`B_{i\sigma}\ne0`$, since otherwise this primary would vanish identically along the actual section. Also $`nb\ne0`$. A zero $`L_{j\sigma}`$ therefore has $`j\ne i`$, with $`A_j\ne0`$, and gives $`d=|B_{j\sigma}nb/(A_j t)|\le D^{9\delta}`$.

We need a finite isolated contact among the four primaries with $`j\ne i`$. The possible slopes $`y`$ for one of their contacts at infinity are the distinct values $`\pm1/(2\alpha_j)`$ for the two other indices. Same-sign primaries meet at $`P_\sigma=(0,\sigma)`$; the section through $`Q_i,P_\sigma`$ would itself be the prohibited $`i,\sigma`$ primary. The two signs of one other index meet at $`Q_j`$, not $`Q_i`$, so cannot coincide along the section. For the two other indices $`j,k`$, solving the opposite-sign primary equations and taking the slope from $`Q_i`$ gives
```math
 y=\pm\frac{\alpha_j+\alpha_k-2\alpha_i}
                  {2\alpha_i(\alpha_k-\alpha_j)} .
```
For $`i=1,2,3`$ the absolute values are $`1,1/18,5/14`$, respectively. They are nonzero and distinct from the corresponding pairs of infinity absolute values $`(1/6,1/14),(1/2,1/14),(1/2,1/6)`$. Thus at most one opposite-sign coincidence occurs, using two contacts, and there is no simultaneous infinity loss there. Every other finite contact is simple (nonzero coefficient of $`F`$ on the section). Neither $`i`$-primary meets it, since both $`i`$-primaries vanish on the section only at $`Q_i`$. Moreover $`F=0`$ would give $`Q_i`$ and $`x=0`$ would give $`P_\sigma`$, both excluded. These points are away from the plane centres of #218. We have at least two finite isolated contacts. Vanishing $`L_{j\sigma}`$ at such a contact prescribes the same coordinate $`F=nb/(dt)`$, so removes at most one of them. Fix a surviving one, with nonzero $`L=L_{j\sigma}`$, $`B_{j\sigma}\ne0`$, and $`F_*=-A_j/B_{j\sigma}`$, $`x_*=x_i+yF_*`$.

Clear denominators by a positive integer $`k`$ to form
```math
 P(z)=k\big(A_j d^2t+B_{j\sigma}z b^2\big)\in\mathbf Z[z].
```
This is nonconstant with nonzero constant term. A common denominator $`k`$ costs at most fixed factors times the denominators of $`y,t`$. The bounds from §1, $`d\le D^{9\delta}`$, and $`|B_{j\sigma}|\ll D^{2\delta}`$ give both coefficients at most $`D^{40\delta}`$ for large $`D`$. The actual primary is nonzero, so $`P(\Lambda)\ne0`$; also $`\Lambda\nmid P(\Lambda)`$ since $`0<|P(0)|<\Lambda`$.

The exceptional primes for this tuple are supported on a fixed nonzero integer of size $`D^{O(1)}`$. Include the fixed model and ordinary coefficient support, $`k,|b|,d`$, the numerator and denominator of $`t`$ and the denominator of $`y`$. Include the numerators and denominators of $`x_*,F_*`$ and of the **five other primaries evaluated at** $`(x_*,F_*)`$, and the numerator and denominator of $`B_{j\sigma}`$. All these values used in the product are nonzero by the contact selection. For the carrier condition, choose a fixed finite list of homogeneous equations cutting out $`Z+P`$ in a fixed projective embedding of the carrier. Include one nonzero value of these equations at primitive coordinates of $`a_n`$, on the actual branch, and the fixed primes of the integral models. Such a value exists because $`a_n\notin Z+P`$ over $`\mathbf Q`$; outside its support the reduction misses $`Z+P`$. This is a condition on the actual carrier point, not merely on the valuation of its norm $`t`$. The carrier evaluation has size $`D^{O(1)}`$ since the embedding height is $`O(1+S)`$, and the other factors have this size by the tuple bounds. Include also the nonzero cleared numerator of $`L`$. Nothing here uses the moving numerator of $`C_0`$.

To check the valuation exactly, let $`p`$ occur to the first power in $`P(\Lambda)`$ outside the listed factors. It is not $`\Lambda`$. The identity
```math
 A_j+B_{j\sigma}F=\frac{P(\Lambda)}{k d^2t}
```
has unit denominator at $`p`$, giving primary order exactly one. Reduction forces $`F=F_*`$ and $`x=x_*`$ modulo $`p`$, so the other five orders are zero and the primitive plane entries are units. Also $`W=\Lambda b/d`$ is a unit and the carrier misses $`Z+P`$. These are precisely the ordinary hypotheses of #217. Thus $`\Lambda b\equiv nd\bmod p`$, which gives $`P(\Lambda)/k\equiv dL\bmod p`$, contrary to the exclusion of the nonzero numerator of $`L`$. Therefore every first-power prime of $`P(\Lambda)`$ belongs to the recorded tuple product.

The squarefree product of the first-power primes has $`D^{o(1)}`$ possibilities. After removing it the absolute remaining value is powerful, meaning that every nonzero prime exponent is at least two. Each positive powerful integer is a square times the cube of a squarefree integer, so there are $`O(X^{1/2})`$ such integers up to $`X`$. Applying this to $`|P(\Lambda)|\le D^{1+40\delta+o(1)}`$, allowing both signs, gives at most $`D^{1/2+21\delta+o(1)}`$ integer arguments per tuple, since $`P`$ is nonconstant linear. The choices of $`b,d,y`$ now cost $`D^{2\delta+9\delta+4\delta}`$, and the remaining choices $`D^{o(1)}`$; thus this case excludes at most $`D^{1/2+36\delta+o(1)}`$ eligible prime arguments.

Together the cases give $`o(D/\log D)`$ primes in the screened small-relative-height region. This is a sieve on the stated necessary arithmetic tests and height region. It proves neither that all false tuples are covered by this region nor that any particular surviving prime passes the other tests.
