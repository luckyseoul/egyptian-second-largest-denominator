# A proposed resolution of Martin–Shi Conjecture 5.1

**Claim.** For every integer $d\ge5$ there is a finite set of distinct positive integers whose reciprocals sum to one and whose second largest member is $d$.

[Greg Martin in 1998](https://arxiv.org/abs/math/9811112) suggested that only 2 and 4 fail among integers greater than one. [Martin and Shi, §5.2, Conjecture 5.1](https://personal.math.ubc.ca/~gerg/papers/downloads/AEFRRD.pdf) stated the claim and verified it through 6000. This research draft gives a computer-assisted proof with a separately generated base table and a finite sieve. Independent peer review and a priority check remain necessary.

**The exceptions.** At 2 the only possible terms would be $1/2$ and a smaller fraction. At 4, using both $1/2$ and $1/3$ already overshoots with $1/4$, and either alone leaves at least $1/4$ still needed. In contrast, $(2,3,6)$ realizes 3. Thus the exact list of possible second-largest denominators is 3 and every integer at least 5.

**Base cases.** For each $5\le d\le6000$ the accompanying CSV gives a complete list of denominators. Its verifier checks strict order, the second-largest entry and the exact sum after multiplication by the least common multiple. For instance $1=1/2+1/4+1/5+1/20$.

Write $P^*(n)$ for the largest prime power dividing $n$, taking $P^*(1)=1$. All unsubscripted logs are natural. We argue by induction. If $d>6000$ is even, double every denominator for $d/2$ and append 2. Thus suppose $d>6000$ is odd. We seek an integer $c>1$ so that

$$r=1-1/d-1/(cd)$$

can be written with distinct denominators below $d$. In particular $r>0.999$.

## Parameters

Put $Y=(d-1)/K$. Choose the following integers $K$ and $M$.

| Range for $d$ | $K$ | $M$ |
|---|---:|---|
| $d\le3\cdot10^9$ | 75 | $M_0=43243200=2^6 3^3 5^2\cdot7\cdot11\cdot13$ |
| $3\cdot10^9<d\le6\cdot10^{10}$ | 85 | $17M_0$ |
| $6\cdot10^{10}<d\le4\cdot10^{13}$ | 150 | $17\cdot19\cdot23M_0$ |
| $d>4\cdot10^{13}$ | $\max(400,\lfloor400(d/10^{19})^{1/5}\rfloor)$ | as below |

In the last row start with $M_0$ multiplied by $17,19,23,29,31,37$. Raise the exponents of $2,3,5,7$ to the greatest integers $a$ for which $p^a\le K/t_p$, respectively with $t_p=1,2,4,8$. None decreases. In all rows

$$P^*(M)\le\min(K,Y),\qquad Y\le M.$$

For the last row, $M\ge K^4\prod_{11\le p\le37}p/(2\cdot6\cdot20\cdot56)>2.6\cdot10^6 K^4$ (products indexed by $p$ are over primes). The bound follows from $d\le10^{19}((K+1)/400)^5$ and $K\ge400$. The other inequalities follow by substitution.

## A basis of short reciprocal sums

For every integer $h\in[1.5M,3M]$ there is a subset $D$ of the divisors $k\le K$ of $M$ with $\sum_{k\in D}M/k=h$. In the first row this also holds on $[M,3M]$.

For $M_0$, the verifier starts with the singleton sum 0 and for each divisor $k\le75$ takes the union of the current sums and their translate by $M_0/k$. It verifies every integer from $0.37M_0$ to $3M_0$.

When passing from $M$ to $pM$ with $p$ a new prime, the old weights are multiplied by $p$. Adjoin denominators $pi$ for $1\le i\le t$, where $(p,t)$ runs through $(17,5),(19,6),(23,6),(29,6),(31,6),(37,8)$ as required. In each case $pi\le K$, $i\mid M_0$, and the verifier checks that the subset sums of $1/i$ modulo $p$ cover all residues. Since $p\nmid M$, the new weights $M/i$ also cover them.

For a further lift from $M$ to $pM$ when $p^a\Vert M$, use denominators $p^{a+1}2^i$ with $0\le i\le\lfloor\log_2 p\rfloor$ for odd $p$, or just $2^{a+1}$ for $p=2$. These divide the new modulus, obey the bound $K$ and are new. After multiplication by a unit the new weights modulo $p$ are binary digits, so again all residues are covered.

In either lift select the new weights to match the target modulo $p$. Then divide the remaining target by $p$ and use the old interval. Its upper endpoint as a fraction of the modulus stays 3, and the lower endpoint can be raised by at most the sum of the newly allowed reciprocals. The total rise over every lift is bounded by

$$\sum_{(p,t)}\frac1p\sum_{i=1}^t\frac1i+\frac1{64}+\frac2{2\cdot27}+\frac2{4\cdot25}+\frac2{6\cdot7}<0.73.$$

Thus $0.37+0.73<1.5$, as needed.

## Removing prime powers from the denominator

Suppose $P^*(\operatorname{den}(r))\le Y$. In the first row we also require $\operatorname{den}(r)\le200d$. We prove that $r$ is representable below $d$.

Start with $u=r$. Treat odd primes $p$ in decreasing order, repeatedly removing the highest current power $p^a$ in the reduced denominator. A rational with denominator prime to $p$ has a well-defined residue modulo $p$.

* If $p\le K$, let $m$ be the largest power of two at most $(d-1)/p^a$. Then $2m> K\ge p$. Take the representative $z\in[0,p-1]$ of $mp^a u$ modulo $p$. Subtract $z/(mp^a)$ by expanding $z$ in binary. This uses distinct denominators $mp^a/2^i<d$ since $z<2m$. Its cost is at most $2p/(d-1)$.
* If $p>K$, let $m$ be the largest power of two at most $(d-1)/(Kp^a)$. Choose $h$ congruent to $Mmp^a u$ modulo $p$ in $[1.5M,1.5M+p)$, or $[M,M+p)$ in the first row. Since $p\le Y\le M$, the basis above realizes $h/(Mmp^a)$ as a sum with distinct denominators $kmp^a\le d-1$. Subtract this sum. Its cost is at most $5K/(d-1)$, or $4K/(d-1)$ in the first row.

Each subtraction lowers the current $p$-exponent by at least one. The only new odd prime powers divide $M$ and are introduced while handling primes above $K$. Hence all odd powers encountered stay at most $Y$. Each denominator used has largest odd prime $p$ and exact $p$-exponent $a$, so different steps never overlap.

In the first row there are at most $\log_3(200d)$ odd prime powers from the original denominator, counted with multiplicity. The additional odd powers from $M_0$ cost at most $2(3\cdot3+2\cdot5+7+11+13)/(d-1)$. Total cost is at most
$$\frac{300\log_3(200d)+100}{d-1}<0.66.$$
In the other rows $Y>3.52\cdot10^7$. By [Dusart, Theorem 6.9](https://arxiv.org/pdf/1002.0442), $\pi(Y)\le1.08Y/\log Y$. The total number of powers to process is at most $\pi(Y)+\sqrt Y\log_2Y$, giving cost at most
$$5\left(1.08/\log Y+(\log_2Y)/\sqrt Y\right)<0.34.$$

What remains lies in $(0,1)$ and is dyadic, with denominator at most $d-1$ because the largest power of two in any individual denominator is at most $d-1$. Its finite binary expansion completes the construction without reusing any denominators.

## Choosing the two largest denominators in the finite range

When $P^*(d)\le Y$, the choice $c=2$ works since $d$ is odd and $2\le Y$. Otherwise write $d=bQ$ with $Q=q^v>Y$ a prime power. Then $b\le K$ since $KQ>d-1$.

For $d\le3\cdot10^9$, the verifier establishes the following statement for every odd $n$ between 6001 and 450000, and every odd prime power $n$ between 6001 and $3\cdot10^9$.

$$\exists j\in[1,200]\cap\mathbb Z,\quad P^*(jn-1)\le(n-1)/75.$$

It sieves primes, restores their powers, and tests candidate values by removing complete powers of trial primes. A candidate is certified only when all removed powers and the entire remaining cofactor pass the stated bound. A trial division cutoff can only discard candidates. For $d\le450000$ take $n=d$. Otherwise $Q\ge6001$ since $b\le75$, and take $n=Q$. In either case put $c=jn-1$, $B=d/n$. Then
$$r=1-j/(Bc),\qquad P^*(Bc)\le B P^*(c)\le (d-B)/75\le Y,\qquad Bc<200d.$$
This finishes the finite range.

## The infinite range

Assume $d>3\cdot10^9$. The choice $c=2$ handles $P^*(d)\le Y$ as before, so write $d=bq^v$ with $q$ prime and $b\le K$. We will find $c\equiv-1\pmod d$ with $P^*(c)\le Y$. This suffices because $r=1-((c+1)/d)/c$.

Let $G=(\mathbb Z/d\mathbb Z)^\times$, and let $S$ be the set of subset products, including 1, from a sequence containing $\lfloor\log Y/\log p\rfloor$ copies of each prime $p\le Y$ prime to $d$. Write $H$ for the stabilizer of $S$ in $G$, $h=|H|$, and $m=[G:H]$. We can assume $S\ne G$.

Consider first the product set using only one copy of each prime. Its stabilizer is contained in $H$, because multiplying this set by the remaining subset products produces $S$. The quadratic subset-sum bound of [DeVos, Goddyn, Mohar and Šámal, Theorem 1.5](https://arxiv.org/pdf/math/0612045), in multiplicative notation, implies that at most $8\sqrt{|G|}$ of these distinct primes are outside the smaller stabilizer. The primes are distinct modulo $d$ since $Y<d$. Thus, by Dusart's lower bound,
$$h\ge\pi(Y)-\log_2d-8\sqrt d\ge0.78Y/\log Y,\quad m\le1.29 K\log Y.$$
Moreover at most $m$ primes in the sequence lie outside $H$. Indeed, in $G/H$ the projected product set has trivial stabilizer. Each factor $\{1,pH\}$ with $p\notin H$ increases the size of the partial product set by at least one, since otherwise a nontrivial stabilizer would persist to the end.

Take a uniformly random pair $(x,y)$ of units represented in $[1,d-1]$ with $xy\in-H$. Both marginals are uniform. This condition has probability $1/m$ for independent uniform units. Therefore joint event probabilities are at most $m$ times the corresponding probabilities for independent units.

We bound the probability that **any** prime outside $H$ occurs in $xy$ to an exponent larger than its allowed multiplicity, including zero allowed copies for $p>Y$. Put
$$R=d/\varphi(d),\quad E=2^{\omega(d)}R,\quad F=R\sum_{1\le k\le K,\,(k,d)=1}\frac1k.$$
Here $\omega$ counts distinct prime divisors. We have $E\le6\sqrt K$. Indeed, each odd prime $p\mid b$ contributes $2p/(p-1)$, at most $\sqrt p$ except for 3 and 5. Their combined excess factor is less than 2. The additional prime $q$ contributes at most 3. Inclusion-exclusion gives $\Pr(t\mid x)\le 1/t+E/d$ for any integer $t$ prime to $d$.

**Large primes.** If $p>Y$ divides $x$ then $x=kp$ with $k\le K$ and $(k,d)=1$. Counting all possible such primes for both coordinates gives probability at most
$$\frac{2}{\varphi(d)}\sum_{k\le K,\,(k,d)=1}\pi(d/k)\le\frac{2.16 F}{\log Y}<0.80.$$
Here Dusart gives $\pi(t)\le1.08t/\log t$ for $t\ge Y$. Details on $F$ are given below.

**Small primes.** For $p\le\sqrt Y$ put $a=\lfloor\log Y/\log p\rfloor$. If $p^{a+1}\mid xy$, at least one coordinate is a multiple of $p^j$ with $j=\lceil(a+1)/2\rceil\ge2$ and $p^j>\sqrt Y$. Put $w=Y^{1/4}>77$. The probability is bounded by
$$2\sum_p\min(w^{-2},p^{-2})+2\sqrt Y E/d
=4\int_w^\infty\frac{\pi(t)}{t^3}\,dt+2\sqrt Y E/d
\le\frac{5.2}{w\log w}+\frac{12}{\sqrt d}<0.018.$$
We used $\pi(t)\le1.3t/\log t$ for $t\ge77$ by Dusart.

**Intermediate primes.** For $\sqrt Y<p\le Y$, the probability that either coordinate contains $p^2$ for any such $p$ is at most
$$2R\sum_{n>\sqrt Y}n^{-2}\le\frac{12\sqrt K}{\sqrt Y-1}<0.019.$$
For a prime dividing both coordinates, we need only consider the at most $m$ primes outside $H$. The conditioning bound above gives total probability at most
$$m^2(1/\sqrt Y+E/d)^2\le\frac{(1.29 K\log Y)^2}{Y}(1+6/\sqrt d)^2<0.106.$$

The sum of the four bounds is less than 1. For a surviving pair, the product of all prime factors of $xy$ outside $H$, counted with multiplicity, belongs to $S$. The other factors give an element of $H$, so $xy\in S$. As $xy\in-H$ and $SH=S$, it follows that $-1\in S$. An ordinary integer product representing this residue gives $c$ as required. It exceeds 1 since $d>2$.

## Numerical details

For $K=85,150$ the verifier bounds $F$ by $6.30,7.11$ respectively, using all odd $b\le K$ and all odd primes $q\le K$. If $q>K$, it leaves the coprimality restrictions unchanged and contributes at most $(K+1)/K$ to $R$. The verifier rounds each harmonic term upward to a multiple of $10^{-9}$.

For $K\ge400$, Möbius inversion and $|H_{\lfloor t\rfloor}-\log t-\gamma|\le1/t$ for $t>0$ give
$$F\le\log K+\gamma+\sum_{p\mid d}\frac{\log p}{p-1}+E/K
\le1.25\log K+1.8.$$
Here $H_n$ denotes the $n$th harmonic number, $H_0=0$. The error estimate follows for $n=\lfloor t\rfloor\ge1$ by the integral comparison $\log(n+1)-1/(n+1)\le H_n-\gamma\le\log n+1/(2n)$, using $1/(2n)\le1/t$ and $1/(n+1)\le1/t$ as appropriate. For $0<t<1$ it is immediate. To see the inversion, expand $F=R\sum_{e\mid d}\mu(e) H_{\lfloor K/e\rfloor}/e$ and differentiate the finite product $\prod_{p\mid d}(1-p^{-s})$ at $s=1$. For the second inequality, primes of $b$ contribute at most $(\log K+\log 3)/4$ and $q$ at most $(\log 3)/2$. In the last row $\log Y\ge4\log K+1.35$. For $K=400$ this follows from $d>4\cdot10^{13}$, and for $K>400$ use $d\ge10^{19}(K/400)^5$. These bounds yield the advertised $2.16F/\log Y<0.80$.

For clarity, the numerical inequalities involving $h$ and the two intermediate-prime contributions may be checked by substituting the following lower endpoints. The displayed entries are rounded upward.

| $d$ | $K$ | $(\log_2 d+8\sqrt d)\log Y/Y$ | $12\sqrt K/(\sqrt Y-1)$ | $(1.29K\log Y)^2(1+6/\sqrt d)^2/Y$ |
|---:|---:|---:|---:|---:|
| $3\cdot10^9$ | 85 | 0.217 | 0.019 | 0.105 |
| $6\cdot10^{10}$ | 150 | 0.098 | 0.008 | 0.037 |
| $4\cdot10^{13}$ | 400 | 0.013 | 0.001 | 0.002 |

Each expression increases with $K$ at fixed $d$ and decreases with $d$ at fixed $K$ in these ranges. Above $10^{19}$ replace $K$ by its continuous upper bound $400(d/10^{19})^{1/5}$. The expressions still decrease, as follows directly by logarithmic differentiation using $\log Y>17$.

## Reproduction

Compile the accompanying verifier with `g++ -O3 -std=c++17 -fopenmp verify.cpp -o verify` and run `./verify`. OpenMP is optional. The run used under 400 MB for the sieve and reported the following.

```
Base interval OK
Prime extensions OK
Harmonic bound OK for K=85
Harmonic bound OK for K=150
Small odd integers 222000 max j 165
Odd prime powers 144454631 max j 69 failures 0
```

In the same directory run `python3 martin_shi_base.py --verify martin_shi_witnesses.csv` to check all 5,996 base cases. The generator can also recreate that table directly.

**Other ranks.** Every integer at least 2 can occur in every position from third largest onward. Starting with the second-largest case, split the largest denominator $m$ by replacing $1/m$ with $1/(m+1)+1/(m(m+1))$. To start in third place for 2, 3 and 4 use $(2,3,6)$, $(2,3,7,42)$ and $(2,4,5,20)$ respectively. This is the splitting observation in Martin and Shi.
