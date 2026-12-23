# 資料作成の判断をどこから採ったか

2026-12-23 の見直し。今回の依頼で、案件ごとの判断、制作、レビュー、改善を一貫して扱う方針を確認。旧版は原則と用途別の構成はあったが、再開時の分岐と改善の戻し先がなかった。

Documents の資料用台帳の correction 929件から引用が空でない799件を対象にした。登録順で266、266、267件に分け、下記の語が含まれる行を数えて例を確認し、レシピと突き合わせた。移行時の重複を含み得るため、件数を独立した支持票や時系列の増減とは扱わない。個別の会話や顧客の内容は収録しない。

| 探した語 | 各群の該当行数 | 照合先と採用した判断 | 適用しない場合 |
|---|---|---|---|
| 初見、初めて、知らない | 5 / 3 / 4 | structure と explain/technical。製品の役割を先に示し、読者に操作を追ってもらう | 既知の製品の小修正 |
| 図解、図で、図に | 16 / 14 / 18 | figures と architecture。流れや包含は図で区別する | 厳密な値を調べるなら表 |
| 実物、スクリーンショット、実際の画面 | 1 / 5 / 3 | structure と explain/tool_guide。配布物や操作の説明には実物を添える | 未入手の画面は実測扱いしない |
| 根拠、出典、裏付け | 0 / 8 / 8 | customer と confidential。原典の確認と共有範囲を分ける | 社内情報を出典だけ削って社外に出さない |

再開の分岐は ai-desktools の deck-workflow/revise.md、初見読者と修正の分離は deck-review、指摘の扱いは desk-feedback を参考にした。参考元の開発用モデル、外部送信の権限、PR 操作は引き継がない。

次回はこの時点以降の訂正と反例を先に確認する。単発の語調、特定顧客の好み、特定モデルの癖を全資料の規則にしない。

## 旧資料の判断をどこに移したか

旧 21 件を照合した移行記録。実行時にはこの表を参照しない。旧環境の設定、廃止されたビルド手順、動画制作固有の設定は移植の対象外。既存の指摘と競合した場合、モデル評価の同一標本による過大評価のように、検証できる範囲を優先した。

| 元のテーマ | 判断・作業を保守する場所 |
|---|---|
| customer, cxo | decision の質問回答、経営層への伝え方と代案 |
| account_plan, poc_workshop | plan の製品別試算、題材と班、準備と完了条件 |
| explain/article | article の原文特定、章立て、出典と再現 |
| explain/technical, explain/tool_guide | explain の処理例、実行範囲、端末と画面 |
| model_eval | comparison の出力、判定、全体評価 |
| internal, confidential, unaffiliated | principle-separate-audiences と mats-brief、mats-design |
| gathering, research, codemode | mats-evidence の原典取得と調査記録 |
| structure | mats-story と各目的別の構成 |
| figures, architecture, logos | mats-diagram の経路、配分、素材の検査 |
| bilingual, wording | mats-japanese の対訳、用語、時点 |
| building | mats-design の移行、統合、Kumu 出力 |

## 事前確認と調査の見直し（2026-12-24）

[automate-me](https://github.com/cursor/plugins/blob/main/pstack/skills/automate-me/SKILL.md) の更新手順に沿い、直近の同一記事の比較、制作ログ、今回の明示指示を照合した。ai-desktools の deck-workflow/start.md と materials.md から次の判断を取り込んだ。

| 観察 | mstack での判断 | 適用しない場合 |
|---|---|---|
| 参考版は4点を提案して合意。非対話の試行は15分、12枚と仮定し、点検表を省いた | 用途で構成が分かれるときに案を出す。読後の行動から必要な章を選ぶ | 決定済みの点は再確認しない。明示の枚数制限は守る |
| 参考版は出典と主張を対応付けた。試行では原図が出典担当に届かず移行条件を見落とした | 主張から原図や引用先に戻れる記録を残し、両段階の出典役に必要な素材を渡す | 公開記事だけの説明で無関係な顧客情報を集めない |
| 代表3枚の試作で未作成頁のリンクが解決できなかった | 試作の写しでリンクを保留。画像を見た型だけ展開する | 無関係の調査や別の型の試作を止めない |

確認回数、原典の件数、ページ数を参考版に合わせることは評価条件に含めない。
