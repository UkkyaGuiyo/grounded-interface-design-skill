# Grounded Interface Design ― 根拠に基づくインターフェース設計

ウェブサイトやページを作るときの設計スキルです。感覚や流行ではなく、題材そのものの固有情報と、実在サイトの実測から逆算した型を根拠に設計します。

## これは何か

- 制作の工程を「棚卸し → 主張と証拠 → 方向決定（三方向の比較と競合テスト）→ 本文 → 静止構築 → 検査 → 批評 → 動き → 報告」の順に固定し、各工程に判断の規則を持たせた手順書です。
- 実在する優れたサイト10件を実測・解剖し、効いている規則を「型」として逆算した構築レシピ（references/construction-recipes.md）を同梱しています。実測できなかった項目は UNVERIFIED と明記し、根拠には使わない決まりです。
- 判断と失敗の記録を examples/ に残し、1件の成功を一般原則にしない運用を含みます。

## 入れ方

このフォルダ一式を、スキル置き場に `grounded-interface-design` という名前で置いてください。

- Muse：`~/.claude/skills/grounded-interface-design/`
- Muse（カスタムスキル）：`~/workspace/custom-skills/grounded-interface-design/`

置いたあとは、サイト制作の依頼で自動的に参照されるか、スキル名を指定して呼び出せます。

## 中身

| パス | 内容 |
|---|---|
| SKILL.md | スキル本体。工程と判断規則 |
| references/ | 設計原則、構築レシピ（実在サイト10件の解剖からの逆算）、調査と書体、批評と検証、環境適応 |
| examples/ | 作成者の公開サイト3件を作例として記録したもの＋記録の書式 |
| SOURCES.md | 出典と来歴。参考にした公開スキルと、取り込んだ実測記録の素性 |
| assets/ui-ux-pro-max/ | 従属配置した上流スキル ui-ux-pro-max のデータとスクリプト（MIT、ライセンスは資産内の LICENSE） |
| scripts/ | ui-ux-pro-max の実行ラッパー（書き込み制御つき） |

## 作例（作成者の公開サイト）

- 声優・ナレーターの公式HP：https://totekakeru.pages.dev/
- 検証つき記事サイト「根刮ぎ検証室」：https://nekosogi.pages.dev/
- 鑑定書生成サイト「年月日紋譜」：https://nenmon.pages.dev/

## ライセンス

- 本スキル自作部分（SKILL.md、references、examples、scripts、SOURCES.md）は MIT ライセンスです（LICENSE を参照）。
- assets/ui-ux-pro-max/ は上流プロジェクト（Next Level Builder）の MIT ライセンスに従います。資産内の LICENSE と data/ 配下の出典情報をそのまま保持してください。収録データには第三者の出典・ライセンス情報が含まれ、上流の MIT がそれらを置き換えるものではありません。
- 参考にした公開スキル2件については、考え方のみを参照し、文章やデータのコピーはしていません（詳細は SOURCES.md）。
