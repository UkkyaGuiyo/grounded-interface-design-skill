# SOURCES — 出典と来歴

このスキル（Grounded Interface Design）の本文・ルール・構成は、以下の2つの公開スキル（1・2）を読み、その考え方を参考に、すべて新規に書き起こしたものである。1・2については、出典のファイル、データ、文章はコピーしていない。参照はリンクによる。

4は性質が異なる ― 当方が実在サイトを実測して作った自前の解剖記録であり、その逆算を references/construction-recipes.md として取り込んだものである。

これとは別に、3の ui-ux-pro-max は性質が異なる ― こちらは審査を経て、上流のデータとスクリプトの実物を従属配置した上流資産である。本スキルの自作部分（本文・ルール・references・examples）と、従属配置した上流資産（assets/ui-ux-pro-max/）は、明確に区別して扱う。

## 1. anything-frontend-art-direction（AFAD）

- 著者：RNA4219
- URL：https://github.com/RNA4219/anything-frontend-art-direction
- 参照した版：main ブランチ、コミット f39c407d2f9d79dd931023abd61dd53e81945fb6（2026-11-23 取得）
- ライセンス：MIT（リポジトリ同梱の LICENSE を当方が直接読んで確認済み）
- 参考にした考え方：題材に近い見本を自分で探す調査手順／制作側の理由の原文と実物の照合／取得できない資料を「見たことにしない」未確認の扱い／書体の実名候補の同条件比較／方向が未定のときの実画面での比較

## 2. design-taste-frontend（tasteskill v2）

- 著者：Leonxlnx（taste-skill）
- URL：https://github.com/Leonxlnx/taste-skill
- 参照した版：フレームワーク集 agentit（https://github.com/marcmarti9/agentit 、Apache License 2.0）に同梱された複製品。agentit の出典台帳によれば Leonxlnx/taste-skill@6010f91a9935 の複製とされるが、正本との版・来歴の照合は未実施（UNVERIFIED）。
- ライセンス：正本 README に MIT の記載がある旨を監査役が確認。当方では正本の LICENSE 原文を独立には確認していない（UNVERIFIED）。
- 参考にした考え方：制作工程の順序（棚卸し→主張と証拠→方向決定→本文→静止構築→検査→批評→動き→報告）／題材の棚卸し／アイデアの競合テスト／「生きている仕掛け」／装飾を減らした分を規模・内容・実在の画像で埋める考え方／247サイト調査に基づく表現の統計（相関として扱う）

## 3. ui-ux-pro-max（従属配置した上流資産）

- 上流リポジトリ：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill（nextlevelbuilder/ui-ux-pro-max-skill）
- 固定コミット：81926e821c58e2fd2072db285ff21ae68c19d01f（Tree SHA f41ba86451b3ef73173404cbd884e4675c413933）
- コピー元パス：上流リポジトリの .claude/skills/ui-ux-pro-max/（取得物は作成者の手元に保持）
- コピー先パス：本スキルの assets/ui-ux-pro-max/
- ファイル数：88ファイル（合計 3,826,318 バイト）。加えて、88ファイルの対象外であるリポジトリ直下の LICENSE を別途コピーして assets/ui-ux-pro-max/LICENSE に保持する
- SHA-256 マニフェストの参照先：assets/ui-ux-pro-max-manifest.csv（配置先照合済みの写し。原本は作成者の手元に保持）
- ライセンス：MIT（Copyright (c) 2024 Next Level Builder、リポジトリ同梱 LICENSE の原文を確認済み）。収録データの出典・ライセンス情報は、資産内の data/data-provenance.json、data/google-font-licenses.json、data/phosphor-icons-upstream.json、data/catalog-summary.json を保持している（上流の MIT が第三者データのライセンスを置き換えるものではない）
- 取得日：2026-12-05
- 審査経緯：公開スキル受け入れ基準（4ゲート＋U軸）で審査し、外部監査（ChatGPT）の審査で条件付き承認を得て統合した。審査と統合の報告書は作成者の手元に保持
- 位置づけ：従属する参考資料であり、独立した最上位スキルではない。優先順位モデルと運用条件（条件Cの7項目）、実行方法と書き込み制御（条件D、ラッパー scripts/run_ui_ux_pro_max.py）は SKILL.md の「従属資産 ui-ux-pro-max の位置づけ」に明記した
- 上流データ（styles.csv 等）の改変はしない。更新する場合は再度コミット固定と G2・G3 の審査を行う

## 4. 実在サイト10件の解剖記録（自前の実測、当スキルへの取り込み済み）

- 内容：実在する優れたウェブサイト10件の公開トップページを当方が取得・計測した解剖記録と、そこから逆算した構築レシピ。取り込み先は references/construction-recipes.md（要約版）。全文のレシピと解剖の原記録（サイト別10件＋横断まとめ、原データを含む）は作成者の手元に保持し、配布物には含めない
- 対象10件：Stripe／Linear／Aesop／Patagonia／Pentagram／日本デザインセンター／Brittany Chiang／The Pudding／The Creative Independent／GOV.UK
- 選定：外部監査役の ChatGPT が 2026-12-06 に「異なる設計思想を学べる教材セット」として選定
- 取得・計測日：2026-12-06。対象は公開トップページのみで、ログイン・有料の壁の内側には入っていない
- 計測の限界（重要）：Aesop（Cloudflare チャレンジ 403）と Patagonia（Akamai のメンテナンス応答）は CSS が取得できず、解剖はブラウザ経由の構造確認のみ。両サイトの色・書体などのトークンは UNVERIFIED（Aesop の #FFFEF2／#252525／Suisse Intl は監査役の申告値であり当方の実測ではない）。ほかにも Linear のタイプスケール定義値、The Pudding の記事内演出、NDC のフィルター UI、GOV.UK の行長「75文字」は UNVERIFIED であり、レシピ側でも UNVERIFIED のまま扱い、根拠には使っていない
- 位置づけ：当方の実測に基づく自作の記録であり、対象サイトの文章・画像・コードのコピーではない。数値は計測事実として記録したもので、対象サイトのデザインを自サイトへそのまま適用する指定ではない（Muse 環境での扱いは SKILL.md の運用条件6に従う）

## 設計への助言

- 外部監査役の ChatGPT：2026-11-23 の相談への回答。三方向強制生成方式の追加、禁止の3段階分類、評価の二軸（独自性×実用品質）、環境別適応の独立、判断・失敗記録の蓄積、命名 Grounded Interface Design の提案を含む。回答全文は作成者の手元に保持。

## 運用条件（本人決定 2026-11-23）

- 取得した両リポジトリ（上記1・2）は実行リスク検査の対象となったため、読み取りのみで進めた。ファイルのコピー、スクリプトの実行はしていない。このスキルはその条件下で自作されたものである。
- この条件は1・2についてのものである。3の ui-ux-pro-max は別の取得物について別途の審査手続き（隔離試験と監査役の裁定）を経たものであり、この条件の対象ではない。
