# mstack

Codex、Claude Code、Pi で日本語の提案、解説、比較報告、計画を作るためのスキル集。作業する案件フォルダから起動します。スライドの制作・出力には Kumu CLI（検証版 0.11.3）を使用します。

## インストール

### Codex plugin

```sh
codex plugin marketplace add mats16/mstack
codex plugin add mstack@mstack
```

新しいセッションで `$mstack:mats-mode` を指定します。

### Claude Code plugin

```sh
claude plugin marketplace add mats16/mstack
claude plugin install mstack@mstack --scope user
```

新しいセッションで `/mstack:mats-mode` を指定します。

### Pi package

```sh
pi install git:github.com/mats16/mstack
```

新しいセッション、または `/reload` 後に `/skill:mats-mode` を指定します。npm への公開は行わず、GitHub またはローカルのパッケージから導入します。

### ローカルの変更を試す

リポジトリのルートで、Codex は `codex plugin marketplace add "$PWD"` の後に `codex plugin add mstack@mstack`、Claude Code は `claude plugin marketplace add "$PWD"` の後に `claude plugin install mstack@mstack --scope user`、Pi は `pi install "$PWD"` で導入できます。同名の marketplace が登録済みなら先にその登録を削除し、GitHub 版とローカル版を重複登録しないでください。

いずれも同じ `skills/` を読み込みます。導入時に Kumu CLI、Pi、モデル設定を自動インストール・変更する処理はありません。記事検証の `pipelines/article.py` とレビューの `pipelines/review.py` の実行には Python 3 が必要で、後者には Pi も必要です。レビューは Codex / Claude Code の独立委任でも同じ入力境界を守って代替できます。

Pi ではパッケージ登録なしで、一回だけ読み込むこともできます。

```sh
pi --skill ~/Projects/mstack/skills --model isaac/system.ai.claude-opus-5-5 --thinking medium
```

Pi で例えば次のように依頼します。

> /skill:mats-mode このメールを起点に、案内に使える既存資料と導入時の注意点を調べて。調査のみ。

指定されたメールやチャットから原本をたどり、目的に応じて Enterprise Search、Slack、公開文書、技術ブログの類似事例まで調べます。「添付だけ」「公開情報だけ」などの指定があればその範囲に限ります。

> /skill:mats-mode 試験記録.md をもとに、部長会で次の試験を承認するか決めるための資料を4枚で作って。社内用。

スライドは制作中にローカルの描画画像で確認し、完成版は Google Slides の URL で渡します。別形式を希望する場合は形式を指定してください。「ローカルで完成まで」と指定すると Google には送らず、既定では HTML で渡します。

> /skill:mats-mode 同じ資料の判定ページを Arena で3案競わせて、他案の良い部分も採用版に取り込んで。

[Arena](skills/mats-mode/pipelines/arena.md) は指定した頁・章・全編を同じ条件で競作します。対象の指定がなければ判断の鍵になる1頁を既定3案。通常の制作では起動しません。Pi では各候補が初稿を生成し、自分の全頁画像を見て1回だけ自己修正します。3案なら生成3回＋自己修正3回＋独立審査1回。呼び出しを生成だけに限る場合は `--no-self-review` で自己修正を省き、独立審査も別途省きます。候補と採否記録は配布版に含めません。

> /skill:mats-mode 4枚の構成はそのままに、全編の見せ方を3案競わせて。同じ型に収束したら1案だけ再挑戦してよい。

Arena は実行中の Kumu の記法を各候補に渡し、頁単位のスキーマ違反を修復して再検査します。既知の表・棒グラフの違反はローカルで処置し、それ以外は初稿と修正版で各最大1回、同じモデルで修復します（`--no-self-review` では追加呼び出しなし）。失敗時は元のコマンドの `--out` を変え、`--retry-on-convergence` を外し、`--retry-failed 前回の出力先` を付けると失敗した番号だけを同じ戦略で再実行できます。

構成を競う Story、見せ方を競う Design、両方を競う Full を使い分けます。戦略はモデルに固定せず、目的に応じて分析・図解・決裁・物語・編集から選びます。正確さと読みやすさを満たした案を頁ごと・全編で比較します。別戦略での再挑戦は追加の1案が許可された場合だけです。[同じ3モデルでの比較記録](tests/arena.md)

外部サービスへの公開や共有は別の依頼が必要です。

## 最初のモデル選択

Pi で `/skill:setup-mstack` を実行すると、Pi・Python 3・Kumu の有無とモデル一覧を確認し、推論予算と役割ごとの候補を提案します。保存は確認後だけです。設定なしでも標準予算で使えます。

> /skill:setup-mstack 標準予算で、初見読者だけ親と別のモデルにしたい。候補を見せて。

> /skill:setup-mstack 全編を競わせるときの候補を3モデル、審査役を別に1モデル提案して。まだ保存しないで。

競作では今回指定したモデル、保存済みの候補一覧、実行中の親の順で選びます。保存一覧があればその件数が既定です。設定だけで競作は始まりません。

[モデル選択ガイド](skills/mats-mode/models.md) に役割別の選び方、保存先、解除方法の入口があります。親は起動時に選び、レビューは保存した指定を使います。

## 案件をどう進めるか

[mats-mode](skills/mats-mode/SKILL.md) は依頼の種類と読者に応じて作業の開始位置と終了条件を決めます。Pi では明示的に呼び出します。

| 依頼 | 開く手順 | 終了位置 |
|---|---|---|
| 調査のみ・追加調査 | [根拠](skills/mats-evidence/SKILL.md) | 結論と出典、調査範囲、未確認点を返す。資料は作成・更新しない |
| 新規資料・構成相談 | [案件を完成させる](skills/mats-mode/playbooks/produce.md) | 依頼された段階。構成案までなら描画しない |
| 続き・質問・修正 | [途中再開と納品後の変更](skills/mats-mode/playbooks/revise.md) | 理由を聞かれたら回答のみ。訂正なら影響先も検証 |
| 批評・仕上げ | [検証と引き渡し](skills/mats-mode/playbooks/deliver.md) | 批評なら指摘まで。制作なら再出力と振り返りまで |
| やり方の見直し | [振り返り](skills/reflect/SKILL.md) | 今回限りの修正と、別案件でも効く改善を選別 |

親は依頼の確認、方針決定、採否、統合、完成物の確認を担います。通常の調査、構成案作成、試作・制作、修正、描画・検査は原則として子に委任します。Pi では専用ツールがなくても別の Pi を起動するため、独立レビューとは別にモデル呼び出しが発生します。委任を禁止した場合や実行できない場合は、親が理由を記録し、許された範囲で代行します。

[pstack の agents](https://github.com/cursor/plugins/tree/main/pstack/agents) を参考に、Pi では [共通指示](skills/mats-mode/agents/mats-agent.md) と [推敲役](skills/mats-mode/agents/mats-trim.md) をプロンプトとして読み込みます。推敲役は図と重複する文を指摘し、条件や留保を残します。削除は親が判断します。 [分担ルール](skills/mats-mode/worker.md) は、初見の読者に正解が伝わらないよう、役割ごとに渡す情報を分けます。

新規資料では一括実行でも最初に `mats-brief` を読みます。Pi は並列処理を各スクリプトに任せ、決め打ちの秒数ではなく終了を待ちます。Arena では構成レビュー後に採点表を確定し、`arena.py --rubric rubric.md` で生成時の共通課題と採点表を保存します。`review.py judge --arena 生成時の出力先` が保存版の変更を検出した場合は審査を止めます。採点表は候補には渡しません。

## 作業順を決める基準

[案件把握](skills/mats-brief/SKILL.md) で資料の種類、読者、問い、読後の行動を整理します。新規資料で読者や用途が未指定なら、原文を確認してから一案を示し、返答を待ちます。指定済みの事項は聞き直しません。判断を任された場合や明示された一括実行では、仮定を記録して進めます。[調査](skills/mats-evidence/SKILL.md) と試作の順序や並列化はエージェントが選びます。たとえば回答を待つ間に原文を確認でき、構成を審査している間に図の読みやすさを試せます。

## Pipelines

[スライド制作](skills/mats-mode/pipelines/slides.md) では、許可された案件で Python 3 から Pi を初回に構成2役、描画後4役（初見・想定聴講者・推敲・出典）の計6回呼びます。再審査は原則各段階で一巡、`--recheck` で影響する役だけを指定します。任意の指摘だけなら親の確認で終えます。未設定なら親と同じモデルで初見役と聴講者役は medium、他は low。委任しない場合は自己点検と記録します。

## Principles（判断の原則）

- [配布先で情報を分ける](skills/principle-separate-audiences/SKILL.md) — 発言、出典、署名の扱いを決める。
- [読み手の問いから始める](skills/principle-reader-first/SKILL.md) — 新規作成・読者変更時に、読後の判断や操作を決める。
- [根拠の範囲で言い切る](skills/principle-bound-claims/SKILL.md) — 提案や調査で観測と推論が混ざるとき、主張の強さを決める。
- [数字の意味を確かめる](skills/principle-explain-the-number/SKILL.md) — 率・差・順位・合否を示すとき、分母と境界を検算する。
- [関係を図で見せる](skills/principle-show-relationships/SKILL.md) — 仕組み、構成、推移、比較を図表にするときに表現を選ぶ。
- [完成物で確かめる](skills/principle-verify-the-result/SKILL.md) — 納品前と修正後に、読み手が実際に受け取る形式で検証する。

## Playbooks（目的別の手順）

- [記事・発表を解説する](skills/mats-mode/playbooks/article.md) — 一本の原文や SNS のリンクを読者の実践につなげる。
- [承認を求める](skills/mats-mode/playbooks/decision.md) — 提案を採るか、どこまで進めるかを決める
- [同じ条件で比較する](skills/mats-mode/playbooks/comparison.md) — 選択肢の違いや検証結果を理解する
- [一例を最後まで追う](skills/mats-mode/playbooks/explain.md) — 仕組みを理解し、操作を再現する
- [実行できる計画にする](skills/mats-mode/playbooks/plan.md) — 施策の進め方や実習の段取りを決める

## Skills（工程別の入口）

| 入口 | 使う場面 |
|---|---|
| [setup-mstack](skills/setup-mstack/SKILL.md) | モデルと推論予算を確認・変更・解除する |
| [mats-mode](skills/mats-mode/SKILL.md) | 目的を整理し、判断・比較・解説・計画から進め方を選ぶ |
| [mats-brief](skills/mats-brief/SKILL.md) | 前回の判断、対象読者、使える資料を整理する |
| [mats-prototype](skills/mats-prototype/SKILL.md) | 代表ページを実際に描き、読者の問いで選ぶ |
| [mats-reader](skills/mats-reader/SKILL.md) | 配布版だけから判断と誤読を復元する |
| [reflect](skills/reflect/SKILL.md) | 指摘の原因と次回の対応先を決める |
| [mats-evidence](skills/mats-evidence/SKILL.md) | 原典、計算、共有範囲だけ確認する |
| [mats-story](skills/mats-story/SKILL.md) | 構成案や日本語を直す |
| [mats-design](skills/mats-design/SKILL.md) | 図表の選択、JSON と CSS、描画 |
| [mats-japanese](skills/mats-japanese/SKILL.md) | 日本語、翻訳、表記を通読して直す |
| [mats-diagram](skills/mats-diagram/SKILL.md) | 図の種類と全頁の流れを決める |
| [mats-review](skills/mats-review/SKILL.md) | 既存の資料を編集せずに点検する |

[ai-desktools](https://github.com/mats16/ai-desktools/tree/8e99259) の準備、構成照合、長編の代表3枚、全体点検を、[Cursor pstack](https://github.com/cursor/plugins/tree/48669ee/pstack) のように入口と単独でも使える専門スキルに分けました。Documents の旧 recipes のうち顧客向け情報管理、経営判断、図解、技術解説、モデル評価、計画、実習などの判断基準を取り込みました。判断基準は原則、作業方法は専門スキル、目的別の進行はプレイブックに直接記載しています。外部カタログの登録や読込は不要です。

作業用の plan.md には依頼との対応と検証結果を残します。配布するファイルは個別に選んでください。スキルはエージェント向けの指示で、工程を強制する実行エンジンではありません。

## 進め方の根拠

[automate-me](https://github.com/cursor/plugins/blob/48669ee/pstack/skills/automate-me/SKILL.md) に従い、作業上の判断を [どの指摘から採ったか](tests/conventions.md) を整理しました。進め方を更新するときは、例えば次のように依頼します。

> /skill:reflect 今回の指摘のうち、別の案件でも繰り返したものと、今回限りのものを分けて。変更は提案まで。

**自己改善**には Codex で `$mstack:reflect`、Claude Code で `/mstack:reflect`、Pi で `/skill:reflect` を使います。通常の制作では案件内の記録で終了します。改善案を確認したら、例えば「案1だけ承認。編集先は `~/Projects/mstack`。変更前後を比較し、失敗例が直り反例も通った場合だけ反映して」と続けます。評価できない案は保留し、インストール済みのキャッシュは変更しません。

## 同じ条件で再試行する

このフォルダで以下を実行します。モデル利用料が発生します。ログには入力とツールの出力が含まれるため、架空の例を使い、共有しないでください。

```sh
set -e
root="$PWD"
work=$(mktemp -d)
cd "$work"
kumu skills --out "$work/kumu"
for i in A B; do
  mkdir "$i"
  (cd "$i" && KUMU_HOME="$PWD/home" pi -ne --no-mcp -nc -ns --skill "$root/skills" \
    --model isaac/system.ai.claude-opus-5-5 --thinking medium --no-session --mode json \
    -p "/skill:mats-mode $(cat "$root/tests/brief.md") 確認不要の一括実行。作業はカレント内のみ。Kumu 例は ../kumu/kumu-slides/examples を参照可。外部アクセス・委任なし。" > "../$i.log")
done
python3 "$root/tests/check.py" A B
```

[検証記録](tests/results.md) の観点で最後に画像を見ます。自動チェックはモデル設定・工程の痕跡・成果物・主な用語・lint を対象とし、読み手の理解や数値の意味は判定しません。

## 実行費用なしで確認する

`python3 tests/packaging.py` は3ホストの配布定義とスキルの参照先を検査します。`python3 tests/catalog.py` は原則とプレイブックへの導線、リンク切れ、外部ルールへの再依存を検出します。`python3 tests/pipeline.py` は Pi の代役を使い、役割別設定・競作の修復と再実行、初見役・想定聴講者・推敲役に原典を渡さないこと、失敗時に成功扱いしないこと、記録を上書きしないこと、記事の出典重複を検出できることを検査します。

## License

[MIT](LICENSE)
