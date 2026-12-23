# The fixed height operation for the first Center 35 product

This note supplies the height hypothesis in [merged #218, §4](https://github.com/elliotglazer/diophantine-z-q/blob/f5ee2f8c0d449a8f87dd0ce4ac8c801298988388/research/contributions/jose-brox-center35-first-product/README.md#4-the-fixed-height-operation-and-what-an-isolated-hit-means). The cut is specified by finite symbolic formulas. Its irreducible components are not expanded or analyzed. No computation of defining parameters or of an exceptional-label list is asserted.

We use the coefficient-one [Sernau theorem $`\mathrm{vojta\_explicit}`$](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Vojta.lean), with its [presentation and modulus](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/Presentation.lean) and [absolute truncated count](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/WeilFunction.lean#L55-L74). The pinned theorem was independently [kernel-verified](https://math.mit.edu/~drew/abc-lean/). This is a classical application of the checked theorem, not a Lean term instantiating its presentation or height data.

## Statement

Use the plane surface $`X_s`$, plane boundary $`D_s`$, and rational carrier $`\mathcal A=\operatorname{Res}_{K/\mathbb Q}E_1`$ of #218. Write $`\mathscr D_{e,\tau}=D_s+Z_{e,\tau}+P_{e,\tau}`$; the optional identity fibres of #214 are **not** included. For every rational $`0<\epsilon\le1`$, the following construction specifies a proper rational closed subset $`\mathscr E_\epsilon\subset X_s\times \mathcal A`$ and an explicit integer $`C_\epsilon`$. On the actual rational branch tuples away from the cut and the boundary it gives, with compatible log-canonical heights,

```math
h_K+h_{\mathscr D_{e,\tau}}
 \le N_{\mathscr D_{e,\tau},\mathrm{good}}^{(1)}
                     +\epsilon(H_s+S)+C_\epsilon .
\tag{1}
```

Here $`N^{(1)}`$ is one $`\log p`$ per good rational prime at which the tuple meets the whole product boundary. In particular it is not separately truncated on the two conjugate slots. $`S`$ is the original carrier error height, with coefficient exactly $`\epsilon`$.

## 1. One common model for the four branches

Let $`K=\mathbb Q(\rho)`$ with $`\rho^2=2`$. In the first slot put $`d=7-4\rho,\ \Gamma=3d^2,\ c=4\Gamma=972-672\rho,\ b=12-7\rho`$; the second uses the conjugates. Write $`E_{1,i}:y_i^2=u_i^3+c_i u_i`$, with identity $`O_i`$ and dual-isogeny kernel point $`T_{1,i}=(0,0)`$. Over $`K`$, the carrier splits as the product of these two cubics. For the common branch the marked points on a slot are $`Z_i=(u_i^2=c_i)`$, four distinct points, and $`P_i=(u_i^2=-c_i,\ y_i=0)`$, two distinct points. These are the inverse images under $`\psi_i`$ of the nonzero-abscissa 2-torsion and $`T_i`$, respectively, as in [#214](https://github.com/elliotglazer/diophantine-z-q/blob/222979ebd5e2516fa2f418a8b1de4ec349dcc26a/research/contributions/jose-brox-center35-carrier-height/README.md). In particular neither $`O_i`$ nor $`T_{1,i}`$ is marked.

In $`L=K(\sqrt3,i)`$, $`i^2=-1`$, use the following lifts on the two respective cubics:

```math
\widetilde R_i=(-2+2ib_i,\ 2i(-2+2ib_i)),\qquad
 \widetilde T_i=(2i\sqrt3\,d_i,\ 0).
```

They map under $`\psi_i`$ to $`R_i,T_i`$. In fact the first abscissa satisfies $`u^2+4u+c_i=0`$, so $`\sigma=y/u=2i,\ q=u-c_i/u=4ib_i`$, and the #214 dual formula $`(\sigma^2/4,\sigma q/8)`$ gives $`R_i=(-1,-b_i)`$. The second lift has $`u^2=-c_i,\ y=0`$, hence maps to $`T_i`$. Translate by $`e\widetilde R_i+t\widetilde T_i`$ on each slot, where $`t=1`$ for $`\tau=T`$ and 0 otherwise. The resulting dual image is the exact old center $`\psi_i(H_i)+eR_i+\tau_i`$, so these translations transport the actual divisors $`Z,P`$.

The compositum has degree four over $`K`$ (first adjoin the real $`\sqrt3\notin K`$, then $`i`$). In both slots the $`i`$-sign changes $`\widetilde R_i`$ by $`T_{1,i}`$, while the $`\sqrt3`$-sign fixes it; either single sign changes $`\widetilde T_i`$ by $`T_{1,i}`$. These claims follow because the moved point is the other point of the same dual fibre. Thus the translated **pairs** for $`(0,O),(1,O),(0,T),(1,T)`$ are defined over $`K,K(i),K(i\sqrt3),K(\sqrt3)`$, respectively. Absolute degree is at most four, not two unrelated quadratic degrees per slot. For a quadratic branch $`F=K(\sqrt q)`$, $`q=-1,-3,3`$, the integral order with basis $`1,\rho,\sqrt q,\rho\sqrt q`$ has absolute discriminant $`2^{10}q^2`$; hence $`\log|D_F|/[F:\mathbb Q]\le(10\log2+2\log3)/4<3`$. For the untranslated $`K`$-branch use $`\log8/2<3`$. These fields are unramified outside 2 and 3.

We apply the theorem to the single smooth proper fourfold $`V=(X_s)_K\times E_{1,1}\times E_{1,2}`$ and its reduced SNC divisor $`D=D_s+\sum_i(Z_i+P_i)`$. These divisors are pulled back from the factors. On the carrier the distinct points in one direction are disjoint; the factors give the transverse crossings. The plane pair is exactly the reduced SNC pair of #218. Thus a local equation is a unit times a product of distinct regular parameters, as required by [the divisor normal-crossings predicate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/SmoothProper.lean#L138-L146) and [the stalk criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/SmoothProper.lean#L20-L47).

## 2. Bounded presentation

Let $`H`$ denote the plane blowdown line, $`E_j^*`$ the five first exceptional pullbacks, and $`E'_k`$ the six second exceptions. On the plane write $`x=X/G,\ f=F/G`$, $`L_j=H-E_j^*`$, $`A_1=H+\sum_j L_j`$, and $`M_k=A_1-E'_k`$. Generate $`H`$ by $`X,F,G`$; for the two $`P_\sigma`$ and three $`Q_j`$ of #218 use the respective pencil pairs

```math
(X,F-\sigma G),\qquad (2\alpha_jX+G,F),\qquad\alpha_j=1,3,7 .
```

The first blowup is the closed graph of these pencils, since each pair generates its point ideal twisted by $`H`$ and the centres are disjoint. Its $`A_1`$ tensor tuple has 96 coordinates. At the second centre over $`P_\sigma`$ for primary $`j`$, these coordinates are the tensor of

```math
[0:\sigma:1],\quad [1:2\sigma\alpha_j],\quad [0:2\sigma],
                 \quad [1:\sigma]^3,
```

with the two $`P`$-pencils in their corresponding slots. If the resulting integer tuple is $`w`$, choose the index $`j_0`$ with pivot $`2\sigma`$ (use $`G`$, the first coordinate of its own $`P_\sigma`$ pencil, the second coordinate of the opposite pencil, and the first coordinate of every $`Q`$-pencil). If $`a_i`$ are the 96 first graph sections, generate $`M_k`$ by the at most 95 nonzero forms $`w_{j_0}a_i-w_i a_{j_0}`$ pulled back and divided by the second exceptional section. These generate the point ideal twisted by $`A_1`$, and therefore give the actual closed graph of the second blowup. Discarding identically zero forms needs no basis reduction; the forms have integral coefficients.

On slot $`i`$ include its original cubic embedding and two generated tuples

```math
(u_i,y_i,u_i^2y_i),\qquad (u_i^2-c_i,u_i^2+c_i).
```

The triple is a generator of $`\mathcal O(7O_i-T_{1,i})`$: $`u_i`$ is nonzero away from $`O_i,T_{1,i}`$, $`y_i`$ vanishes simply at $`T_{1,i}`$, and $`u_i^2 y_i`$ has pole order seven at $`O_i`$. Its section $`\sigma_i=y_i(u_i^2-c_i)`$ cuts exactly $`Z_i+P_i`$. The pair generates $`\mathcal O(4O_i)`$, with section $`u_i^2-c_i`$ cutting $`Z_i`$. Adding these two morphisms' graphs to the cubic embedding preserves closedness.

Take the affine atlas of the resulting joint closed graph in the product of all projective factors: one entry nonzero in each factor, with all other entries divided by it as coordinates. Each individual listed section is nonzero and all charts are nonempty by integrality. Closedness in the affine product chart proves that the ratios generate its coordinate ring. There are at most $`3\cdot2^5\cdot95^6\cdot18^2=22{,}864{,}298{,}166{,}000{,}000`$ charts, with at most $`2+5+6\cdot94+10=581`$ coordinates each, uniformly in the chart. Choose chart zero with $`G,W_1,W_2`$ as its reference coordinates. It contains the transcendence basis $`\mathbf t=(x,f,u_1,u_2)`$ among its ratios. Set $`g=2^{55}`$, larger than the required sum of chart index bound and coordinate count. In the [affine coordinate definition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/SmoothProper.lean#L89-L95) this is generation of the regular-function algebra of the chart. The [local-ring and unit definitions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/RationalFunction.lean#L27-L41) specify regularity and invertibility in the stalk.

The rational top form is $`dx\wedge df\wedge du_1/(2y_1)\wedge du_2/(2y_2)`$, with coefficient $`1/(4y_1y_2)`$ relative to $`\mathbf t`$. Its actual divisor on the plane factor is $`-3H_\infty+\sum E_j^*+\sum E'_k`$; the two invariant forms have no divisor. Thus its line is $`8H+5\sum L_j-\sum M_k`$. Write $`a,\ell_j,m_k`$ for chosen plane section values in the dense $`G=1`$ frames (divide by the canonical exceptional sections in each pencil/graph frame), and $`d_i,e_i`$ for the chosen triple/pair entries on slot $`i`$. Put $`\Delta=\prod_{j,\sigma}(1+2\alpha_jx-\sigma f)`$. The chart equations of $`K,D,A`$, where now $`A=H_\infty+Z_1+Z_2`$, are

```math
\frac{\prod m_k}{a^8\prod\ell_j^5},\qquad
 \frac{f\Delta a^4}{\ell_+^3\ell_-^3\prod_Q\ell_Q^2}
              \prod_i\frac{\sigma_i}{d_i},\qquad
 a^{-1}\prod_i\frac{u_i^2-c_i}{e_i}.
\tag{2}
```

Indeed the plane $`D_s`$ section $`f\Delta`$ in its frame accounts for the first exceptional multiplicities $`3,3,2,2,2`$, with full pullback at the second blowup. The canonical frame $`G^{-3}\prod s_{E_j^*}\prod s_{E'_k}`$ corresponds to the plane form by the stated blowup divisor. Dividing these genuine sections by the chosen generating frames gives equations on the whole chart. For the explicit bigness witness with $`m=1`$, use $`1,x,f,(u_1^2+c_1)/(u_1^2-c_1),(u_2^2+c_2)/(u_2^2-c_2)`$ as rational sections of $`A`$. The four ratios to 1 are algebraically independent, since the last two are separate nonconstant functions of the abscissae. The chart equations, top-form generator, and big-divisor sections here are in the sense of [the primary Cartier divisor definitions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/SmoothProper.lean#L107-L136). For the canonical equation, [the top-wedge and regularity definitions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/GeneralType.lean#L32-L51) use the wedge of the parameter differentials and the module generated by wedges of regular functions' differentials.

Each named rational function (ratios, equations, form coefficient, big sections) is $`P/Q`$ in $`\mathbb Z[x,f,u_1,u_2,\rho,y_1,y_2]`$, of degree at most 64 and coefficient $`\ell^1`$ norms at most $`2^{200}`$ for $`P,Q`$. To verify: the simple pencil polynomials have norm at most 16 and degree one; a first tensor section has norm at most $`16^5`$ and degree at most six, so a second graph form with coefficients $`|w_i|\le28`$ has norm at most $`2^{26}`$, degree at most six. The products in (2) have at most six M factors or 25 pencil factors, and each carrier cubic coefficient has norm $`<2^{11}`$. The remaining factors in (2) have the displayed degrees and smaller individual norms, using $`\deg(f\Delta)=7`$ and each primary norm at most 16.

To obtain an **integer** annihilator, norm $`Q\,T-P`$ from $`K(V)`$ down to $`\mathbb Q(\mathbf t)`$. The two radicands $`u_i^3+c_i u_i`$ are independent squareclasses over $`K(\mathbf t)`$ by their respective odd valuations at $`u_1,u_2`$. Multiply by each $`y_i`$-sign conjugate and reduce $`y_i^2=u_i^3+c_i u_i`$, and finally multiply by the $`\rho`$-sign and reduce $`\rho^2=2`$. The leading coefficient is the nonzero norm of $`Q`$. Starting at degree/norm exponent $`(65,201)`$, each cubic reduction costs at most $`(D,H)\mapsto(4D,2H+12D)`$; the final constant quadratic reduction costs at most $`(2D,2H+D)`$. This gives degree $`\le2080`$ and norm $`\le 2^{12008}`$. This is within $`g`$, as required by the size predicate. The [polynomial size and algebraic-size definitions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Size/Polynomial.lean#L21-L43) simultaneously bound total degree by the size and the coefficient norm by two to that size.

## 3. Local modulus and the exact product count

For each generated elementary line use the local section max, and define the Cartier functions for $`K,D,A`$ by combining its logs with the exponents in (2), minus the log of the respective divisor section. This is independent of its intermediate fibre frames; on its support give the local function any value. In the chosen section frame on any chart, after adding the log norm of the corresponding local equation, each elementary contribution is the log of a max of chart ratios including 1. It is between 0 and $`\log(w.\mathrm{bound}(M))`$ under Sernau's coordinate bound. The sums of absolute exponents are 39 for K, 18 for D, and 3 for A. Thus $`N=M^{40}`$ is a common modulus uniformly over **all** extension fields and places. This uses the specified normalized $`\|\cdot\|_w`$, squared at complex places, consistently on both sides. The theorem's [place norm and bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/NumberField/Place.lean#L34-L56) use the local degree for restriction to a lower field.

Summing gives the absolute heights. In particular $`h_A=H_s+S`$ exactly on translated rational inputs. Namely each slot error is the height of $`B_i=(u_i^2-c_i)/(u_i^2+c_i)`$ and

```math
B_i^2=1-\Gamma_i/x(\psi_i(H'_i))^2
```

by the #214 dual coordinates. The dual image is the original center, and the two centers are conjugate, so $`h(B_1)+h(B_2)=h(1-\Gamma/x(C)^2)=S`$. After translation the signed #214 slot function differs from the displayed $`B_i`$ by a root of unity, since their nonzero squares differ by at most a sign. Thus the same absolute error height is retained. The error height in the descended basis of #218 differs from $`H_s+S`$ by at most its explicit $`3\log2+\log3`$, an additive comparison only.

The same compatible max metrics make the plane identity $`2h_K+h_{D_s}=H_s+h_{L_x}+2h_{E_0}`$ exact: use $`h_{L_x}=h_{L_+}+h_{L_-}-h_H`$ and $`h_{E_0}=\sum_k(h_{A_1}-h_{M_k})`$. Take $`h_P=h_{Z+P}-h_Z`$ on the carrier, which is a height of the actual effective $`P`$. The full local functions needed for #218's charges have fixed lower bounds, not just bounds on truncated orders. For $`E'_k`$ the generating linear forms have coefficients $`\le28`$ relative to the first graph sections, so the max comparison gives the lower bound in the divisor frame. For $`L_x`$ the local ratio is $`A_+A_-/(R|x|)`$, where $`A_\sigma=\max(|x|,|f-\sigma|)`$, $`R=\max(1,|x|,|f|)`$; both $`A_\sigma\ge|x|`$ and their max is at least $`R`$ archimedean, $`|2|R`$ nonarchimedean. For $`D_s`$, put $`B_j=\max(|1+2\alpha_jx|,|f|)`$. Each primary is at most a fixed local factor times $`\min(A_\sigma,B_j)`$, while their max is at least $`R/2`$ archimedean and $`R`$ nonarchimedean. Multiplying gives a fixed positive lower bound for $`A_+^3A_-^3\prod B_j^2/(|f\Delta|R^4)`$. For the slot $`P`$, the ratio is

```math
\frac{\max(|u|,|y|,|u^2y|)}{|y|\max(|u^2-c|,|u^2+c|)},
```

at least $`(1+|c|)^{-1}`$ archimedean and 1 with integral nonarchimedean coefficients; the analogous $`Z+P`$ ratio simply has $`|y(u^2-c)|`$ as denominator. At complex places use the respective square. Thus omitted-place contributions of these fixed effective divisors may be retained as in #218; this makes no assertion that their full orders are bounded above.

Use model guards $`\{2,3,5,7,17\}`$. The plane triples, pencil directions, blowup construction and displayed graph generators spread away from $`2,3,5,7`$ by the distinctness checks of #218 and the unit second-centre pivot $`2\sigma`$. No elimination-pivot primes are needed because no basis is compressed in this presentation. The slot cubics, reduced boundary and generated tuples spread off $`2,3,17`$; $`c_i`$ is a unit there, the marked points remain distinct in each direction, and the dual and translations extend over the good group schemes. At each good place select a maximal primitive coordinate in each projective factor. All corresponding max ratios are 1 in norm, and (2) is the literal equation of the integral divisor in the selected frame. Thus the cap $`\min(\lambda_D,\log Nw)`$ is exactly the single reduced hit. This statement does **not** omit primes merely because they divide the large modulus integer $`M`$.

Put both infinite places and all places above the five guards into the theorem's $`S_K`$. At any remaining rational prime $`p`$, all places of the actual field $`F`$ above $`p`$ give the same support hit as the original rational product point, by unramified base change and the actual translations. Their contribution divided by $`[F:\mathbb Q]`$ is $`\log p`$ once on a hit and zero on a miss. In particular the good-prime count in (1) is exactly the original #218 count. Any further fixed comparison primes can be removed afterwards at their single truncated rational log weight. The [absolute height and truncated counting definitions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/WeilFunction.lean#L55-L74) divide sums over the actual field by its absolute degree; each non-omitted local term is capped by the logarithm of the residue-field size in the truncated count.

## 4. The symbolic cut and constant

Let $`\mathrm{tower}_0(a)=a,\ \mathrm{tower}_{j+1}(a)=2^{\mathrm{tower}_j(a)}`$. This is the recursion in [the primary tower definition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Size/Tower.lean#L11-L16). For the chosen rational $`\epsilon`$, take:

```math
\begin{aligned}
 M&=(\mathrm{tower}_5((400(g+1))^2))!,&N&=M^{40},\\
 E&=\mathrm{tower}_3((\lceil 1/\epsilon\rceil+1)^{\,2^{(300(g+4))^4}}).
 \end{aligned}
```

Apply the pinned theorem with $`k_0=\mathbb Q`$ and the actual fields $`[F:\mathbb Q]\le4`$. Its normalized discriminant is $`<3`$, its $`E`$-term is $`E`$, $`6\log N\le240M`$, and $`\sum_{v\in S_K}\log Nv\le2\log(2\cdot3\cdot5\cdot7\cdot17)`$. Thus $`C_\epsilon=E+240M+32`$ suffices in (1), even after comparing to the descended error basis in #218. For additional fixed excluded rational primes add their positive integer bit lengths.

On $`V`$ include the three divisor supports, the zeros of every generator coordinate of the closed graph (the union of chart complements), and the zero loci of the separately homogenized $`H(\mathbf t)`$ for all nonzero $`H\in\mathbb Z[\mathbf t]`$ of total degree $`\le E`$ and coefficient $`\ell^1`$ norm $`\le2^E`$. In the homogenization use the original $`G,W_1,W_2`$; their zeros are already among the chart complements. Off this cut all $`\mathbf t`$ are regular, all those $`H(\mathbf t)`$ are units, and the point lies in every atlas chart, as the theorem requires. Every coordinate section is nonzero and $`\mathbf t`$ is algebraically independent, so the finite union is proper on the geometrically integral fourfold. Pull back by the four stated translations and take the union of all Galois conjugates over $`\mathbb Q`$. This is again proper, descends to a rational closed subset, and serves as $`\mathscr E_\epsilon`$ in (1).

The specification uses bounded integer loops and fixed polynomial operations. It discharges the fixed product height assumption away from this cut; it does not compute its components or prove any bound on a moving component inside the cut.