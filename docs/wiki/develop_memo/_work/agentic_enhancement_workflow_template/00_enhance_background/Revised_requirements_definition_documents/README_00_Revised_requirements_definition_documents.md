# Revised Requirements / Design Snapshot — 作成ガイド

**Document class:** Authoring Guide  
**Self-containment:** MUST — このREADMEだけでsnapshotの目的・対象・作成規則が分かること。

## 1. Purpose

Enhancement開始時点で改定・承認された上位要件・基本設計・公開契約のeffective snapshotを保存する。30内部詳細設計はstock knowledgeとしてCoding工程と同期して更新する。開始時点の設計・計画はGit上の実際の版から再構成できるようにする。

## 2. Standard files

- `00_product_concept_memo.md`
- `10_requirements_definition.md`
- `21_logical_data_design.md`
- `22_product_basic_design.md`
- `23_api_interface_design.md`
- `30_detailed_design.md`

対象外は`N/A`と明示するか、不要templateを削除してよい。

## 3. Authoring rules

- 上位契約snapshot作成時点のapproved effective contentを本文内に保存する。30内部詳細設計は適用可能な既存版があれば初期入力とし、なければCoding工程で作成する。開始時点で全内部詳細設計を完成・固定することを要求しない。
- source document pathはprovenanceとして併記してよい。
- 「原本を参照」の一文だけでsnapshotを代替してはならない。
- snapshotはCoding / Test Agentへの直接execution contractではない。
- Agentへ直接必要なimplementation / acceptance semanticsはGate-local primary contractへ記載する。
- 上位契約snapshotとactive primary contractに意味上の矛盾を発見した場合、上位契約を推測で変更せずHuman / contract ownerへescalateする。委譲内の内部詳細設計不整合はCoding Agentが局所的に修正・検証・同期する。

## 4. Review records navigation (Issue #26 / WF-09)

combined_review はレビュー・判断に至る履歴の保管場所であり、要件/設計snapshotそのものでも、実行時の承認状態を判定する正本でもない。

- combined_review に複数のレビュー記録を保存する場合、参照用の索引を同directoryまたは関連作業記録に作成する。local READMEを使用する場合は既存のpath-derived README naming ruleに従う。索引を別directoryへ置く場合は対象directoryと参照時点を明示する。
- 既存ファイル名・物理pathは維持する。番号順の全記録一覧を基本とし、Gate別・決定種別の検索入口を必要に応じて併記する。複数分類への掲載は許容し、分類不明の記録も一覧から除外しない。
- 各項目は原文へのリンクを含める。履歴保存用の索引では完全commit SHAで固定した原文を参照する。ファイル名による機械分類はその旨を明示する。
- 記録追加時に索引を更新し、リンクの解決、対象範囲、一覧の網羅性を確認する。生成済み索引自身を一覧に再帰掲載しない。既存レビュー記録の内容や承認状態は書き換えない。
- 索引は参照補助であり、契約・承認・候補・判定を新たに確定しない。判断に使う場合は該当原文の内容・対象・権限を確認する。Coding/Test Agentの必須normative inputに索引を追加しない。

## 5. Detailed design as stock knowledge

開始時点のapproved upper contract snapshotと、実装とともに更新される内部詳細設計を区別する。30詳細設計は適用可能な既存設計があれば初期設計として利用し、なければCoding工程で作成する。既存設計に混在する科学的意味・公開契約・重要なArchitecture制約等は事前に保護対象へ移し、内部設計の委譲によって失われないようにする。開始時点の設計はGitで追跡できる。実装完了時には実際の設計と同期したstock documentを残す。承認・進捗・試行の記録は20/30のflow evidence等に置く。
