# 40件の個別リポジトリ / Standalone repositories

[Separate index for seven further investigations in discrete mathematics](SEVEN.md).

[日本語で結果を読む](README.ja.md) · [English overview](README.md) · [掲載範囲・先行研究](SOURCES.md)

各番号を開くと、その問題だけで独立して読める原稿と検証コードがあります。全40件、単独版PDFは合計115ページです。[A073348の増補版](https://github.com/retortpasta/oeis-a073348/blob/main/README.ja.md)は平均の補正項、上限近くの値の個数、モーメントの極限、10億項の再計算を含みます。

**[第18章の増補版](https://github.com/retortpasta/oeis-a189814/blob/main/README.ja.md)** では、縦横ともに格子点が増える場合に直角三角形の個数がどう変わるかを調べた。正方形の第2項を閉形式で求め、各辺100,001点まで計算した。[補遺](https://github.com/retortpasta/oeis-a189814/blob/main/paper/criterion.pdf)は特定の長方形での個数の誤差評価とリーマン予想の同値性を論じる。リーマン予想自体の証明は含まない。

Each repository is self-contained. The links in the last column identify the verification run for each linked edition. The two collected volumes preserve the original short versions of Notes 11 and 18. The PDF total includes the five-page supplement to Note 18. The manuscripts are AI-assisted and unrefereed.

## 第1巻 / Volume I

| No. | GitHub | 研究テーマ / Topic | 論文 | 検算 |
|---:|---|---|---:|---|
| 01 | [A399659](https://github.com/retortpasta/oeis-a399659) | パターンを避ける対合と2つの極<br>The first two poles for involutions avoiding 4321 and 4231 | [PDF · 2頁](https://github.com/retortpasta/oeis-a399659/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a399659/actions/runs/48577598899) |
| 02 | [A065560](https://github.com/retortpasta/oeis-a065560) | 初めて条件を満たす指数の誤差<br>A missing logarithmic term in a first-hit conjecture | [PDF · 2頁](https://github.com/retortpasta/oeis-a065560/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a065560/actions/runs/48577668689) |
| 03 | [A403226](https://github.com/retortpasta/oeis-a403226) | 異なる重複度の和を指定した整数分割<br>Partitions with a prescribed sum of distinct multiplicities | [PDF · 4頁](https://github.com/retortpasta/oeis-a403226/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a403226/actions/runs/48577661497) |
| 04 | [A194492](https://github.com/retortpasta/oeis-a194492) | 三角盤に置くナイト<br>When the triangular-board knight count becomes polynomial | [PDF · 2頁](https://github.com/retortpasta/oeis-a194492/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a194492/actions/runs/48577708500) |
| 05 | [A226870](https://github.com/retortpasta/oeis-a226870) | 整列した二値行列の小行列式<br>Distinct arrays of adjacent determinants of sorted binary matrices | [PDF · 2頁](https://github.com/retortpasta/oeis-a226870/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a226870/actions/runs/48577708914) |
| 06 | [A208996](https://github.com/retortpasta/oeis-a208996) | 隣接差を制限した5玉の首飾り<br>A ten-period count of five-bead necklaces | [PDF · 2頁](https://github.com/retortpasta/oeis-a208996/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a208996/actions/runs/48577736797) |
| 07 | [A290377](https://github.com/retortpasta/oeis-a290377) | 反角柱グラフと閉路のべきの極小支配集合<br>Minimal dominating sets in antiprisms and powers of cycles | [PDF · 2頁](https://github.com/retortpasta/oeis-a290377/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a290377/actions/runs/48577745036) |
| 08 | [A288527](https://github.com/retortpasta/oeis-a288527) | 3行格子の単純路<br>The minimal recurrence for paths in a three-row grid | [PDF · 2頁](https://github.com/retortpasta/oeis-a288527/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a288527/actions/runs/48577792095) |
| 09 | [A190033](https://github.com/retortpasta/oeis-a190033) | 可換な3×3ブロック<br>A sharp recurrence for commuting binary blocks at every width | [PDF · 3頁](https://github.com/retortpasta/oeis-a190033/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a190033/actions/runs/48577780223) |
| 10 | [A159226](https://github.com/retortpasta/oeis-a159226) | 2×2の和が26になる平方数配列<br>Counting square-valued arrays with local sum 26 | [PDF · 2頁](https://github.com/retortpasta/oeis-a159226/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a159226/actions/runs/48577820062) |

## 整数の性質と増加率 / Arithmetic and growth

| No. | GitHub | 研究テーマ / Topic | 論文 | 検算 |
|---:|---|---|---:|---|
| 11 | [A073348](https://github.com/retortpasta/oeis-a073348) | 約数和の比を達成する最小整数の平均とモーメント<br>Least witnesses for the abundancy index | [PDF · 13頁](https://github.com/retortpasta/oeis-a073348/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a073348/actions/runs/48579751315) |
| 12 | [A075850](https://github.com/retortpasta/oeis-a075850) | フィボナッチ数で割り切れる最大添字<br>A corrected mean for the largest Fibonacci divisibility index | [PDF · 2頁](https://github.com/retortpasta/oeis-a075850/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a075850/actions/runs/48577830212) |
| 13 | [A327246](https://github.com/retortpasta/oeis-a327246) | 桁数列の初期値と重複<br>Repetition and seed dependence in a decimal concatenation sequence | [PDF · 2頁](https://github.com/retortpasta/oeis-a327246/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a327246/actions/runs/48578179201) |
| 14 | [A376181](https://github.com/retortpasta/oeis-a376181) | 自己記述型のL字配列<br>The growth exponent of a self-describing array of gnomons | [PDF · 2頁](https://github.com/retortpasta/oeis-a376181/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a376181/actions/runs/48578173174) |
| 15 | [A397208](https://github.com/retortpasta/oeis-a397208) | 素数表示の平均と極限定数<br>A density-one constant for a prime representation count | [PDF · 2頁](https://github.com/retortpasta/oeis-a397208/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a397208/actions/runs/48578206556) |

## 盤面と敷き詰め / Boards and tilings

| No. | GitHub | 研究テーマ / Topic | 論文 | 検算 |
|---:|---|---|---:|---|
| 16 | [A187189](https://github.com/retortpasta/oeis-a187189) | 長方形盤でのルークの経路<br>Rook tours as polynomials in two board dimensions | [PDF · 2頁](https://github.com/retortpasta/oeis-a187189/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a187189/actions/runs/48578202134) |
| 17 | [A188783](https://github.com/retortpasta/oeis-a188783) | ビショップの経路と盤の偶奇<br>The parity polynomials of bishop tours and the minimal recurrence for eight visits | [PDF · 2頁](https://github.com/retortpasta/oeis-a188783/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a188783/actions/runs/48578249216) |
| 18 | [A189814](https://github.com/retortpasta/oeis-a189814) | 格子上の直角三角形の個数と漸近式<br>Counting right triangles in rectangular grids | [本文 · 12頁](https://github.com/retortpasta/oeis-a189814/blob/main/paper/main.pdf) · [補遺 · 5頁](https://github.com/retortpasta/oeis-a189814/blob/main/paper/criterion.pdf) | [CI](https://github.com/retortpasta/oeis-a189814/actions/runs/48634229243) |
| 19 | [A220868](https://github.com/retortpasta/oeis-a220868) | 4頂点の閉路をつなぐ24種類の完全マッチング問題<br>Perfect matchings for all 24 permutation seams of a four-cycle strip | [PDF · 2頁](https://github.com/retortpasta/oeis-a220868/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a220868/actions/runs/48578288124) |
| 20 | [A397850](https://github.com/retortpasta/oeis-a397850) | 棒とZ型で敷き詰めるときの枚数<br>The complete tile-count spectrum for four-row tromino and Z-tetromino tilings | [PDF · 2頁](https://github.com/retortpasta/oeis-a397850/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a397850/actions/runs/48578279272) |

## グラフの数え上げ / Graph enumeration

| No. | GitHub | 研究テーマ / Topic | 論文 | 検算 |
|---:|---|---|---:|---|
| 21 | [A285880](https://github.com/retortpasta/oeis-a285880) | 完全グラフの列と支配集合<br>An order drop for dominating sets on a path of cliques | [PDF · 3頁](https://github.com/retortpasta/oeis-a285880/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a285880/actions/runs/48578315838) |
| 22 | [A288030](https://github.com/retortpasta/oeis-a288030) | 格子の極小辺被覆<br>Sharp recurrence orders for minimal edge covers of rectangular grids | [PDF · 2頁](https://github.com/retortpasta/oeis-a288030/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a288030/actions/runs/48578319281) |
| 23 | [A290337](https://github.com/retortpasta/oeis-a290337) | メビウスのはしごと角柱の極小支配集合<br>Odd Möbius ladders and prisms have the same minimal domination polynomial | [PDF · 3頁](https://github.com/retortpasta/oeis-a290337/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a290337/actions/runs/48578347590) |
| 24 | [A290708](https://github.com/retortpasta/oeis-a290708) | 交差角柱の冗長な頂点を含まない集合<br>Irredundant sets in crossed prisms by cardinality | [PDF · 2頁](https://github.com/retortpasta/oeis-a290708/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a290708/actions/runs/48578360586) |
| 25 | [A339117](https://github.com/retortpasta/oeis-a339117) | 5行格子の閉路数と増加率<br>Simple cycles in five-row grids and an algebraic growth constant | [PDF · 3頁](https://github.com/retortpasta/oeis-a339117/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a339117/actions/runs/48578392740) |

## 彩色・配置・順列 / Patterns and permutations

| No. | GitHub | 研究テーマ / Topic | 論文 | 検算 |
|---:|---|---|---:|---|
| 26 | [A069430](https://github.com/retortpasta/oeis-a069430) | 4行の盤を縦断する道のない2色塗り<br>Avoiding crossings in both colours on a four-row strip | [PDF · 2頁](https://github.com/retortpasta/oeis-a069430/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a069430/actions/runs/48578386047) |
| 27 | [A209346](https://github.com/retortpasta/oeis-a209346) | 5玉の腕輪の周期<br>Why a period of four disappears from five-bead bracelets | [PDF · 2頁](https://github.com/retortpasta/oeis-a209346/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a209346/actions/runs/48578428630) |
| 28 | [A244500](https://github.com/retortpasta/oeis-a244500) | 三角格子で距離√3を避ける配置<br>Catalan cubes and near-maximal sets on a triangular grid | [PDF · 3頁](https://github.com/retortpasta/oeis-a244500/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a244500/actions/runs/48578422613) |
| 29 | [A252508](https://github.com/retortpasta/oeis-a252508) | 対角線と縦横の和を制限した配列<br>Counting four-column arrays with opposite diagonal and axial tests | [PDF · 2頁](https://github.com/retortpasta/oeis-a252508/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a252508/actions/runs/48578460492) |
| 30 | [A263637](https://github.com/retortpasta/oeis-a263637) | 移動幅を制限し、連続上昇を避ける順列<br>Bounded displacement with no two successive rises | [PDF · 2頁](https://github.com/retortpasta/oeis-a263637/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a263637/actions/runs/48578456230) |

## 行列と順序条件 / Matrix constraints

| No. | GitHub | 研究テーマ / Topic | 論文 | 検算 |
|---:|---|---|---:|---|
| 31 | [A185466](https://github.com/retortpasta/oeis-a185466) | 隣接する小行列式が異なる9列配列<br>Unequal neighbouring determinants in nine columns | [PDF · 2頁](https://github.com/retortpasta/oeis-a185466/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a185466/actions/runs/48578492770) |
| 32 | [A204651](https://github.com/retortpasta/oeis-a204651) | 隣接する要素の和に単調性がある配列<br>Binary rectangles with monotone adjacent pair sums | [PDF · 3頁](https://github.com/retortpasta/oeis-a204651/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a204651/actions/runs/48578496218) |
| 33 | [A224665](https://github.com/retortpasta/oeis-a224665) | 隣接ブロックが冪等な正方行列<br>Square arrays with idempotent adjacent blocks | [PDF · 2頁](https://github.com/retortpasta/oeis-a224665/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a224665/actions/runs/48578523946) |
| 34 | [A225900](https://github.com/retortpasta/oeis-a225900) | 1か所の加算と2方向の辞書順<br>One increment and two lexicographic orders | [PDF · 2頁](https://github.com/retortpasta/oeis-a225900/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a225900/actions/runs/48578522980) |
| 35 | [A266547](https://github.com/retortpasta/oeis-a266547) | 辞書順と行・列の和<br>Lexicographic order against decreasing line sums | [PDF · 2頁](https://github.com/retortpasta/oeis-a266547/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a266547/actions/runs/48578554068) |

## 格子の規則とセル・オートマトン / Grid rules and cellular automata

| No. | GitHub | 研究テーマ / Topic | 論文 | 検算 |
|---:|---|---|---:|---|
| 36 | [A202400](https://github.com/retortpasta/oeis-a202400) | 000と010を避ける二値配列<br>Minimal recurrences for binary arrays avoiding 000 and 010 | [PDF · 3頁](https://github.com/retortpasta/oeis-a202400/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a202400/actions/runs/48578552640) |
| 37 | [A209539](https://github.com/retortpasta/oeis-a209539) | 右回りのナイト移動による置換<br>A factor of ten for right-handed knight permutations | [PDF · 2頁](https://github.com/retortpasta/oeis-a209539/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a209539/actions/runs/48578588645) |
| 38 | [A253112](https://github.com/retortpasta/oeis-a253112) | ナイトの最短距離に基づく配置<br>Knight-distance labelings on a three-column strip | [PDF · 2頁](https://github.com/retortpasta/oeis-a253112/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a253112/actions/runs/48578585124) |
| 39 | [A267127](https://github.com/retortpasta/oeis-a267127) | 任意の整数基数における規則99<br>Rule 99 in every integer base | [PDF · 2頁](https://github.com/retortpasta/oeis-a267127/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a267127/actions/runs/48578622823) |
| 40 | [A271902](https://github.com/retortpasta/oeis-a271902) | 2次元セル・オートマトン規則427<br>A radial solution of two-dimensional Rule 427 | [PDF · 2頁](https://github.com/retortpasta/oeis-a271902/blob/main/paper/main.pdf) | [CI](https://github.com/retortpasta/oeis-a271902/actions/runs/48578610726) |
