# methods.md — diagram name × method × output

このファイルは `visualize2` スキルが「ユーザーが要求した図の名前」から **どの手法を選ぶか** を決めるためのルックアップテーブル。

## Table of contents
- [1. データ系チャート](#1-データ系チャート) → Plotly
- [2. UML系図](#2-uml系図) → PlantUML
- [3. ソフトウェア・アーキテクチャ](#3-ソフトウェアアーキテクチャ) → D2 / PlantUML / Mermaid
- [4. プロセス・フロー系](#4-プロセスフロー系) → Mermaid / D2
- [5. プロジェクト管理系](#5-プロジェクト管理系) → Mermaid / PlantUML
- [6. 議論・スケッチ系](#6-議論スケッチ系) → Excalidraw
- [7. 精密グラフィック系](#7-精密グラフィック系) → svg-precision
- [8. アニメーション系](#8-アニメーション系) → matplotlib / Manim

---

## 1. データ系チャート → Plotly

| 図名 (日本語) | 図名 (英語) | Plotlyトレース |
|---|---|---|
| 折れ線グラフ | line chart | `go.Scatter(mode="lines"|"lines+markers")` |
| 棒グラフ（縦） | vertical bar | `go.Bar()` |
| 棒グラフ（横） | horizontal bar | `go.Bar(orientation="h")` |
| 積み上げ棒 | stacked bar | `go.Bar(...)` + `barmode="stack"` |
| グループ棒 | grouped bar | `barmode="group"` |
| 散布図 | scatter | `go.Scatter(mode="markers")` |
| バブルチャート | bubble | `go.Scatter(mode="markers", marker_size=...)` |
| ヒストグラム | histogram | `go.Histogram()` |
| 箱ひげ図 | box plot | `go.Box()` |
| バイオリンプロット | violin | `go.Violin()` |
| 円グラフ | pie | `go.Pie()` |
| ドーナツチャート | donut | `go.Pie(hole=0.5)` |
| ヒートマップ | heatmap | `go.Heatmap()` |
| 等高線 | contour | `go.Contour()` |
| レーダーチャート | radar | `go.Scatterpolar(fill="toself")` |
| Sankey図 | Sankey | `go.Sankey()` |
| ファネル | funnel | `go.Funnel()` |
| ツリーマップ | treemap | `go.Treemap()` |
| サンバースト | sunburst | `go.Sunburst()` |
| 平行座標 | parallel coordinates | `go.Parcoords()` |
| ローソク足 | candlestick | `go.Candlestick()` |
| OHLC | OHLC | `go.Ohlc()` |
| 3D散布図 | 3D scatter | `go.Scatter3d()` |
| 3Dサーフェス | 3D surface | `go.Surface()` |
| 地図（コロプレス） | choropleth | `go.Choropleth()` |
| 地図（散布） | scatter mapbox | `go.Scattermapbox()` |
| 複数サブプロット | subplots | `make_subplots(...)` |
| アニメーション付きチャート | animated chart | `frames=[...]` |
| 移動平均グラフ | rolling line | `pandas.rolling().mean()` + line |

**ロード**: `references/plotly.md`

---

## 2. UML系図 → PlantUML

| 図名 (日本語) | UML種別 | PlantUMLキーワード |
|---|---|---|
| シーケンス図 | sequence diagram | `participant`, `->`, `alt`, `loop`, `par` |
| クラス図 | class diagram | `class`, `interface`, `abstract`, `--`, `..>` |
| ユースケース図 | use case diagram | `usecase`, `actor`, `:User: --> (Login)` |
| アクティビティ図 | activity diagram | `start`, `:step;`, `if/then/else`, `stop` |
| 状態遷移図 | state diagram | `state`, `[*] -->`, `-->` |
| コンポーネント図 | component diagram | `component`, `interface`, `()`, `[]` |
| デプロイメント図 | deployment diagram | `node`, `database`, `cloud`, `<<...>>` |
| オブジェクト図 | object diagram | `object`, `--` |
| パッケージ図 | package diagram | `package "X" { ... }` |
| タイミング図 | timing diagram | `robust`, `concise` |
| ER図 (情報工学記法) | ER diagram (IE) | `entity`, `}|--||` |
| C4 Context | C4 L1 | `!include <C4/C4_Context>` |
| C4 Container | C4 L2 | `!include <C4/C4_Container>` |
| C4 Component | C4 L3 | `!include <C4/C4_Component>` |
| ガントチャート | Gantt | `@startgantt` |
| マインドマップ | mindmap | `@startmindmap`, `*`, `**` |
| WBS | wbs | `@startwbs` |
| JSON可視化 | JSON | `@startjson` |
| YAML可視化 | YAML | `@startyaml` |
| ワイヤフレーム | salt | `@startsalt` |

**注意**: UML名で要求されたら基本PlantUML。例外として **flowchart はMermaid**, **C4で見栄え重視はD2**。

**ロード**: `references/plantuml.md`

---

## 3. ソフトウェア・アーキテクチャ → D2 / PlantUML / Mermaid

| 図名 | 第一候補 | 第二候補 | 補足 |
|---|---|---|---|
| アーキテクチャ図（シンプル） | **D2** | Mermaid flowchart | D2のデフォルト品質が高い |
| マイクロサービス図 | **D2** | PlantUML component | コンテナ階層が綺麗 |
| ネットワーク図 | **D2** | PlantUML deployment | shape: cloud / cylinder 等が豊富 |
| データフロー図 | **D2** | Mermaid flowchart | 矢印の表現が直感的 |
| AWS / GCP / Azure構成図 | **D2** | PlantUML | アイコンライブラリも使用可 |
| C4 Context/Container | **D2** または **PlantUML** | — | 見栄え重視 D2 / 標準準拠 PlantUML |
| ER図（厳密） | **PlantUML** | Mermaid ER | IE記法・カーディナリティ |
| ER図（サクッと） | **Mermaid ER** | PlantUML | DSLが軽量 |

**ロード**: `references/mermaid_d2.md`, `references/plantuml.md`

---

## 4. プロセス・フロー系 → Mermaid / D2

| 図名 | 第一候補 | キーワード/構文 |
|---|---|---|
| フローチャート | **Mermaid** | `flowchart LR/TB`, `A --> B`, `A{cond}` |
| シーケンス図（軽量） | **Mermaid** | `sequenceDiagram`, `A->>B:` |
| 状態遷移（軽量） | **Mermaid** | `stateDiagram-v2` |
| ユーザージャーニー | **Mermaid** | `journey`, `section`, `task: 5: Me` |
| pie chart | **Mermaid** | `pie title X` |
| サンキー（軽量） | **Mermaid** | `sankey-beta` |
| マインドマップ | **Mermaid** または **PlantUML** | `mindmap` / `@startmindmap` |
| タイムライン | **Mermaid** | `timeline` |
| 4象限チャート | **Mermaid** | `quadrantChart` |
| 要件図 | **Mermaid** | `requirementDiagram` |
| Gitグラフ | **Mermaid** | `gitGraph` |

**ロード**: `references/mermaid_d2.md`

---

## 5. プロジェクト管理系 → Mermaid / PlantUML

| 図名 | 第一候補 |
|---|---|
| ガントチャート | **Mermaid** `gantt` または **PlantUML** `@startgantt` |
| ロードマップ（タイムライン） | **Mermaid** `timeline` |
| WBS | **PlantUML** `@startwbs` |
| マイルストーン図 | **Mermaid** `gantt` (milestone) |

---

## 6. 議論・スケッチ系 → Excalidraw

| 図名 | Excalidrawの強み |
|---|---|
| ホワイトボード風システム図 | 後で人が手描き編集できる |
| ブレストスケッチ | 「らしさ」が議論を生む |
| ユーザーフロー（議論用） | 自由配置、矢印もラフ |
| ER図（議論用） | 厳密性より速度 |
| 概念マップ | 思考の途中段階を共有 |
| ワークショップ用図 | 編集権を全員に渡せる |

**ロード**: `references/excalidraw.md`

---

## 7. 精密グラフィック系 → svg-precision

| 図名 | svg-precisionの強み |
|---|---|
| アイコン | 1px単位の制御、軽量SVG |
| バッジ | テキスト+図形の精密配置 |
| ロゴ（シンプル） | spec.json再利用 |
| 技術ブロック図（精密） | 4pxグリッドでズレなし |
| データパイプライン図（ミニマル） | 余計な装飾なし |
| インフォグラフィック小要素 | 寸法が決まっている |

**ロード**: `references/svg_precision.md`

---

## 8. アニメーション系 → matplotlib / Manim

| 図名 | 第一候補 | 第二候補 |
|---|---|---|
| アルゴリズム動作（ソート、グラフ探索） | matplotlib FuncAnimation | Manim |
| データの時系列変化（株価が動く） | matplotlib | Plotly `frames=[...]` |
| 数学的証明アニメ（ピタゴラス等） | **Manim** | matplotlib |
| 物理シミュレーション動画 | matplotlib | Manim |
| ステップ説明動画（手順A→B→C） | matplotlib | Manim |
| パケット流動アニメ | matplotlib | — |
| 教材動画（3Blue1Brown風） | **Manim** | — |

**Manimは依存（LaTeX/Cairo/ffmpeg）が重いので、明示的に指定された場合のみ。** デフォルトはmatplotlib。

**ロード**: `references/animation.md`

---

## 9. 競合する場合の優先順位

同じ図名が複数のmethodで作れる時の優先順（タイブレーカー）:

```
PlantUML > D2 > Mermaid > Plotly > Excalidraw > svg-precision > animation
```

理由: 「最もカノニカルな描画 (canonical rendering) になる手法」を上位とする。
