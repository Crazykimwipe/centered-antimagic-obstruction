# Two rings suffice for every order-four antimagic square

**任意の 4×4 反魔方陣に一律 24 を加え、その並びを保ったまま、1〜64 を使う 8×8 魔方陣の中央に置けます。** この平行移動を許すと必要な枠の最小幅はちょうど二重です。一重が不可能であることは親ページで証明しています。[一重枠の不可能性](../README.md) · [8×8 の実例を表示](example.csv)

**Theorem.** Let $A$ be any permutation of $1,\ldots,16$ on a square whose four rows, four columns and two diagonals have ten distinct consecutive sums. There exists a permutation of $1,\ldots,64$ on an 8×8 square whose rows, columns and both main diagonals sum to 260 and whose middle 4×4 is exactly $A+24$ entrywise.

## Try it

From the repository root, Python 3.9 or later is sufficient.

~~~sh
python two-rings/extend.py
python two-rings/extend.py my-core.csv
python two-rings/check.py
python two-rings/find_blocks.py
~~~

The first command prints an 8×8 completion of Kurchan's example. The second accepts your own four-line CSV, using each integer from 1 to 16. The third checks the finite certificate. The fourth regenerates all 31 blocks from their required sums. [Kurchan's original chapter](https://doi.org/10.1201/b10573-31)

## Why a finite table covers every input

The four row sums add to 136, as do the four column sums. The mean of those eight sums is 34. Removing two elements from an interval of ten consecutive integers changes its mean by at most one. Its original mean is a half-integer, so it is 33.5 or 34.5. The line sums are consequently either 29 through 38 or 30 through 39. Replacing $x$ with $17-x$ exchanges these intervals. It suffices to complete the first case, since applying $y\mapsto65-y$ to the resulting 8×8 board restores the desired centre.

Choose the four row sums $r$ from 29 through 38 with total 136. Choose four of the remaining six for the column sums $c$, again with total 136. The last two form the diagonal pair $d$. Direct enumeration gives 20 triples of sets when row and column roles are distinguished. Fourteen different four-element sets occur, and the possible diagonal pairs are $(29,34),(30,33),(31,32)$. This list can include any profile consistent with the sums, even if no actual core realizes it.

## The construction

Temporarily list the four inner row indices first, followed by the two top and two bottom indices. Do the same for columns, listing the two left and two right indices last. This packs the four parts of the array into a block matrix

$$\begin{pmatrix} A+24 & X\\ Y & Z\end{pmatrix}.$$

The physical main diagonals meet the corresponding diagonals of $A+24$ and $Z$. Put complementary pairs $\{i,65-i\}$ in the three new blocks, using $i=1,\ldots,8$ for $X$, $9,\ldots,16$ for $Y$ and $17,\ldots,24$ for $Z$. These disjoint blocks use exactly the 48 missing entries. A line through the core needs a further $260-(96+s)=164-s$ when its original sum was $s$.

| Block | Required row sums | Required column sums | Required diagonal sums |
|---|---|---|---|
| $X$ | $164-r_i$ | all 130 | unrestricted |
| $Y$ | 131, 129, 130, 130 | $164-c_i$ | unrestricted |
| $Z$ | 129, 131, 130, 130 | all 130 | $164-d_i$ |

The [31 small matrices](blocks.json) provide the required blocks for every profile. Permute the rows of $X$ to match the actual row sums and the columns of $Y$ to match the actual column sums. Reversing the columns of $Z$ interchanges its diagonal sums while preserving its prescribed row and column sums. Thus the blocks fit any ordering of the core. The table makes every line sum 260. Both the centre and the set of outer labels are exactly as stated. ∎

The verifier enumerates the 20 possible profiles directly and checks the 48 outer entries and all 18 line totals for each of the $20\cdot 4!\cdot4!\cdot2=23{,}040$ ordered signatures. The table itself is a certificate and can be checked without repeating its discovery search. The matrices were found by partitioning 16 labels into four rows of the prescribed sums, then matching the top and bottom two rows by their remaining column and diagonal requirements.

This width-two theorem answers a follow-up to Kurchan's one-ring question. Historical priority for the width-two construction has not been established.
