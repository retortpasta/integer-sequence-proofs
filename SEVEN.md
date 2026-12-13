# 七つの未解決問題を追う / Seven investigations in discrete mathematics

**Yusuke Saito · 11 December 2026 · Updated 13 December 2026 · AI-assisted with OpenAI Codex · Unrefereed**

一次資料で出題を確かめた7件を、それぞれ独立した公開リポジトリにまとめました。約数の立方和は出題された第3項の最小値を求めています。他の6件では、証明した範囲と残る問いを下表に記しました。従来の整数列40件は[別の一覧](REPOSITORIES.md)にあります。

| 問題・リポジトリ | 結果 | 一次資料・論文・検算 |
|---|---|---|
| [約数の立方和 / Cubic divisor sums](https://github.com/retortpasta/sigma3-triple-preimages) | a(3) = 6806892590103792184352269913088。ちょうど3個の逆像をもつ最小値を計算で確定。 | [一次資料](https://www.primepuzzles.net/puzzles/puzz_1288.htm) · [PDF](https://github.com/retortpasta/sigma3-triple-preimages/blob/main/paper/main.pdf) · [検算](https://github.com/retortpasta/sigma3-triple-preimages/actions) |
| [抵抗値によるグラフの特定 / Resistance spectra](https://github.com/retortpasta/complete-bipartite-resistance-spectrum) | 12月13日改訂。予想4.1について、任意の正整数 m,n で完全二部グラフの一意性を示す証明案を掲載。全列挙を使わず、比較対象をすべての連結単純グラフに広げた。 | [一次資料](https://arxiv.org/html/2512.14195v1#S4) · [PDF](https://github.com/retortpasta/complete-bipartite-resistance-spectrum/blob/main/paper/main.pdf) · [検算](https://github.com/retortpasta/complete-bipartite-resistance-spectrum/actions) |
| [9次元立方体の最長誘導路 / Snake-in-the-box](https://github.com/retortpasta/nine-cube-induced-paths) | 上限を247辺から245辺に改善。191辺の構成を再検算。 | [一次資料](https://leapsinbounds.org/constants/snake-in-the-box-9/) · [PDF](https://github.com/retortpasta/nine-cube-induced-paths/blob/main/paper/main.pdf) · [検算](https://github.com/retortpasta/nine-cube-induced-paths/actions) |
| [正八角形の切り分け / Octagon dissections](https://github.com/retortpasta/regular-octagon-three-piece-dissection) | すべてのピースが凸なら最小は4片。縦横比が√2の長方形への組み替え座標を掲載。非凸を許すと3片か4片。 | [一次資料](https://arxiv.org/abs/2309.14866) · [PDF](https://github.com/retortpasta/regular-octagon-three-piece-dissection/blob/main/paper/main.pdf) · [検算](https://github.com/retortpasta/regular-octagon-three-piece-dissection/actions) |
| [fe70タイル / Decaomino tilings](https://github.com/retortpasta/fe70-rectangle-tilings) | 符号付きタイルで可能な長方形の全寸法を分類。通常のタイルでは第一象限の敷き詰めを構成。有限長方形での存在は未解決。 | [一次資料](https://github.com/eklhad/trec/blob/386d959df672da036df7308575bf9c9f6942f9f1/theorems/gun#L933-L939) · [PDF](https://github.com/retortpasta/fe70-rectangle-tilings/blob/main/paper/main.pdf) · [検算](https://github.com/retortpasta/fe70-rectangle-tilings/actions) |
| [7×7×7格子 / No three collinear](https://github.com/retortpasta/no-three-collinear-cube7) | 立方体の対称変換4個以上で不変な配置の最大は73点。既知74点配置を変えて74点以上に保つには少なくとも12点の削除が必要。全体は74〜90点。 | [一次資料](https://arxiv.org/html/2612.00585v1#S5) · [PDF](https://github.com/retortpasta/no-three-collinear-cube7/blob/main/paper/main.pdf) · [検算](https://github.com/retortpasta/no-three-collinear-cube7/actions) |
| [75×75格子 / No three in line](https://github.com/retortpasta/no-three-in-line-75) | 4種の148点配置から149点にするには各々13点以上の削除が必要。1億2826万1250通りの座標変更も検査。全体は148〜150点。 | [一次資料](https://einsteinarena.com/problems/no-three-in-line-75) · [PDF](https://github.com/retortpasta/no-three-in-line-75/blob/main/paper/main.pdf) · [検算](https://github.com/retortpasta/no-three-in-line-75/actions) |

## 約数の立方和の最小性

約数をそれぞれ3乗して足す関数を σ₃ とします。基準値 6806892590103792184352269913088 は、17983498722、18202944242、18896550805 の3整数から得られます。これより小さい値に3個の逆像がある可能性を調べるには、入力は18,951,763,692未満です。出力を316区間に分け、上限の立方未満に入る18,475,998,363入力を列挙しました。3個以上の逆像をもつ値は基準値だけでした。[出題](https://www.primepuzzles.net/puzzles/puzz_1080.htm) · [既報の上界](https://github.com/basvandorst/praime/blob/main/writeup/1080.md) · [区間ごとの集計](https://github.com/retortpasta/sigma3-triple-preimages/blob/main/results/bands.csv)

## English abstracts

- **Cubic divisor sums**. First value with exactly three preimages, verified by complete enumeration. [Proof and sources](https://github.com/retortpasta/sigma3-triple-preimages/blob/main/research.md).
- **Resistance spectra**. The 13 December revision gives a proposed analytic proof of Conjecture 4.1 for all positive part sizes, among all connected simple graphs. [Proof and sources](https://github.com/retortpasta/complete-bipartite-resistance-spectrum/blob/main/research.md).
- **Snake-in-the-box**. Two integer certificates exclude paths with 247 or more edges and then with 246 or more edges. The remaining interval is 191–245 edges. [Proof and sources](https://github.com/retortpasta/nine-cube-induced-paths/blob/main/research.md).
- **Octagon dissections**. Four convex pieces are necessary and sufficient. Whether three pieces suffice when a piece may be nonconvex remains open. [Proof and sources](https://github.com/retortpasta/regular-octagon-three-piece-dissection/blob/main/research.md).
- **Decaomino tilings**. Classifies signed rectangle tilings, both confined and unrestricted, and constructs a positive quadrant tiling. [Proof and sources](https://github.com/retortpasta/fe70-rectangle-tilings/blob/main/research.md).
- **No three collinear**. Exact optima across 26 subgroup classes and a certified exchange obstruction around the 74-point construction. [Proof and sources](https://github.com/retortpasta/no-three-collinear-cube7/blob/main/research.md).
- **No three in line**. Certified local exclusion and a complete coordinate-splicing search around four neighboring-board configurations. [Proof and sources](https://github.com/retortpasta/no-three-in-line-75/blob/main/research.md).
