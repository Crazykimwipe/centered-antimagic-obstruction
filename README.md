# Can a magic square have an antimagic centre?

**No. Even a border of arbitrary integers, with repetitions allowed, cannot make an antimagic square magic.** Rodolfo Kurchan posed the normal-square case in *A Lifetime of Puzzles* (2008). The proof below covers every size. Over rational numbers the obstruction is sharp: for an inner square of order $m$, a border with denominator $m$ always exists. [Kurchan's chapter, pp. 319–321](https://doi.org/10.1201/b10573-31) · [Publisher](https://www.routledge.com/A-Lifetime-of-Puzzles/Demaine-Rodgers/p/book/9780367386566)

**日本語**　連続整数を並べた反魔方陣を、整数の外枠で一回り大きな魔方陣にできるでしょうか。答えは「できない」です。たとえば中央が 4×4 なら、その対角線 2 本の合計は、外枠の条件からは 4 の倍数、反魔方陣の条件からは 4 で割って余り 1 または 3 になります。外枠に分数を許せば、どんな 4×4 反魔方陣にも 4 分の 1 刻みで枠を作れます。

**Two rings suffice for every order-four core.** Every 4×4 normal antimagic square, with 24 added to each entry, occurs at the centre of a normal 8×8 magic square on 1 through 64. The original arrangement is preserved. 一重の整数枠が不可能だったのに対し、二重ならすべての 4×4 反魔方陣を通常の魔方陣に埋め込めます。[Proof, example and constructor](two-rings/README.md)

## The proof

A line is a row, column or either main diagonal. An **antimagic** square of order $m$ contains $m^2$ consecutive integers exactly once and its $2m+2$ line sums are consecutive integers, also without repetition. We allow any translate of the usual labels $1,\ldots,m^2$. The order-one case cannot have four distinct line sums. Take $m\ge2$.

**What a magic border forces.** Suppose all lines in the enlarged square have sum $M$. Write $I$ for the sum of the core, $C$ for the sum of the four outer corners, and $E$ for the sum of the two core diagonals. The full board sums to $(m+2)M$. Adding the top, bottom, left and right lines counts the border once and its corners twice. Deleting those corners from the two outer diagonals gives the two core diagonals. Therefore

$$4M=(m+2)M-I+C,\qquad E=2M-C,\qquad E=mM-I.$$

This counting works for odd orders too: both diagonal totals count the shared centre twice.

**What the antimagic centre forces.** Denote its average row sum by $R$. With entries $t+1,\ldots,t+m^2$ we have $I=mR$ and $2R=m(2t+m^2+1)$. In particular $R$ is integral (check the two parities of $m$). Let $B$ be the mean of its $2m+2$ consecutive line sums. It is a half-integer. Delete the two diagonal sums. The mean of the remaining rows and columns is $R$. Removing the two largest lowers the mean by exactly one, and removing the two smallest raises it by one. Thus $|B-R|\le1$, so $B-R= \pm1/2$. Summing all lines gives

$$E-2R=2(m+1)(B-R)= \pm(m+1).$$

This diagonal-sum identity for a normal antimagic square is Theorem 2 of Cormie, Linek, Jiang and Chen (2002). Translation adds the same quantity to every line sum, so the identity holds for translated entries as well. [Original paper, Theorem 2](https://combinatorialpress.com/article/jcmcc/Volume%20043/vol-043-paper%2012.pdf)

**The contradiction.** The border requires $E=m(M-R)$, a multiple of $m$. The centre requires $E=2R\pm(m+1)\equiv\pm1\pmod m$. These conditions are incompatible for every $m\ge2$. ∎

## What happens if the border may contain fractions?

For **any** rational square of order $m$, the border identity forces $M=(I+E)/m$. This value also suffices. Call the two core diagonal sums $d_1,d_2$. Choose top corners $a,b$, then set the bottom-right and bottom-left corners to $M-d_1-a$ and $M-d_2-b$. Choose the noncorner top entries to make the top sum $M$, and the noncorner left entries to make the left sum $M$. The entries on the bottom and right are now forced by complementing each core column and row to $M$. Each remaining outer line sums to $M$ by $mM=I+E$.

For an integer antimagic core, $I+E\equiv\pm1\pmod m$. The denominator of $M$ in lowest terms is exactly $m$, so any common denominator for the border entries must be a multiple of $m$. Choosing zero for the free entries above (and placing each required sum in one cell) attains denominator $m$.

## Verify

~~~sh
python verify.py
~~~

Python 3.9+ and the standard library suffice. The checker compares every cell coefficient in the geometric identity for outer orders 3 through 64 and tests every possible diagonal pair for inner orders 2 through 128. It also constructs rational borders with exact fractions. The universal proof is above.

With [Elan](https://github.com/leanprover/elan) installed, run the following from this directory. The Lean file proves the integral mean and the universal contradiction from the border and total-sum equalities and two distinct diagonals inside the consecutive interval. It derives the bounds on the mean from those endpoints. The derivation of the sum identities from board cells and the rational construction are given in the text.

~~~sh
lake update
lake exe cache get Mathlib.Tactic.LinearCombination Mathlib.Tactic.Linarith Mathlib.Tactic.Ring
lake env lean Obstruction.lean
~~~

[Lean proof](Obstruction.lean) · [Python checker](verify.py) · [GitHub Actions](https://github.com/Crazykimwipe/centered-antimagic-obstruction/actions/workflows/verify.yml)

## Problem history

Kurchan exhibited the opposite nesting, with a magic centre inside an antimagic square, before asking about reversing it. His chapter uses consecutive entries and line sums spaced by one. J. C. Rosa's example on Carlos Rivera's Puzzle 263 uses primes and line sums spaced by two. [Puzzle 263 and its solutions](https://www.primepuzzles.net/puzzles/puzz_263.htm)

Research initiated by Crazykimwipe. Proof and verification code prepared with OpenAI Codex. Searches of the author's materials and English and Spanish descriptions of the problem did not identify a prior published resolution under the chapter's definition. Historical priority remains unconfirmed.
