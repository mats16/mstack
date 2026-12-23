# Pi のモデル選択

まずは親だけを選び、他の役は親と同じモデルで始める。別の読み方を試したいときは初見役だけ変える。モデルを変えなくても、初見役には原典や会話を渡さない。設定は委任や外部への入力許可を兼ねない。

| 役（設定キー） | 選ぶ基準 | 節約 `small` | 標準 `medium` | 精査 `large` |
|---|---|---|---|---|
| 親 `parent` | 日本語の構成、ツール操作、描画の確認。既存の試行例は Opus 5.5 | low | medium | high |
| 構成 `plan` | 依頼と構成案の抜けを照合。テキストのみで可 | low | low | medium |
| 出典 `sources` | 原文・原図と数値や留保を照合。両段階で使用 | low | low | medium |
| 初見 `reader` | 全頁画像から結論と誤読を復元。親と別の候補で比較してもよい | low | medium | high |
| 想定聴講者 `audience` | 立場・予備知識と画像だけで判断を再現する | low | medium | high |
| 推敲 `trim` | 配布版から削れる説明を検討する | low | low | medium |
| 競作 `arena` | 同じ課題を解く順序付きのモデル一覧（2件以上、重複可）。比較条件をそろえる | low | medium | high |
| 競作審査 `judge` | 全案の匿名画像と採点表から選ぶ。可能なら制作と別系列。初見役とは別の文脈 | low | medium | high |

短い修正は節約、通常の制作は標準、複数の根拠を突き合わせる判断資料は精査が目安。予算は推論量の目安で、金額の上限でもレビュー数の変更でもない。委任時は初回6呼び出し、再審査は `--recheck` で選んだ役の分だけ追加。

例えば、経営会議向けの提案では親と出典を Opus 5.5 にそろえ、初見だけ Sonnet 5.5 に替えて、画像から承認範囲と中止条件を復元できるか試す。文章の癖まで変えて比べたい場合は初見に GPT-6.1 Sol など別系列を選ぶ。どちらも候補例で、性能の順位ではない。同じ画像で誤読の発見数、誤指摘、所要時間を比べてから常用する。

`pi -ne --no-mcp -nc -ns --list-models` の provider と model を `/` で結ぶ。推論設定には thinking が yes、構成以外は images も yes の候補を選ぶ。原典と全頁が収まる context も確認する。一覧は実際の呼び出し成功や各レベルの対応を保証しない。

## 保存と適用

`review.py --model` に短縮名や部分一致の名前を渡していた場合は、`pi --list-models` に表示される `provider/model` 形式の完全な ID に置き換える。候補が複数でも自動選択しない。

Arena のスキーマ修復はローカルで解決できない場合のみ、候補と同じモデル・推論レベルで初稿と修正版に各最大1回追加する。`--no-self-review` ならモデル修復も省く。失敗枠の再実行はその枠だけに通常の生成・修正費用がかかる。

`/skill:setup-mstack` でユーザーごとに `~/.config/mstack/models.json` へ保存する。`XDG_CONFIG_HOME` が設定されていればその下の `mstack/models.json`。全項目省略可。`/skill:setup-mstack 初見役を親と同じに戻して` で `reader` だけを解除できる。例はこの ID が一覧にある場合のみ。

```json
{
  "budget": "medium",
  "parent": "isaac/system.ai.claude-opus-5-5",
  "reader": "isaac/system.ai.claude-sonnet-5-5",
  "arena": ["isaac/system.ai.claude-opus-5-5", "isaac/system.ai.gpt-6-1-sol", "isaac/system.ai.gpt-6-2-sol"],
  "judge": "isaac/system.ai.gemini-3-8-flash"
}
```

親は起動時の選択が優先。保存値は次回起動の推奨で、実行中の Pi を切り替えない。上の例なら導入済みの案件で `pi --model isaac/system.ai.claude-opus-5-5 --thinking medium`。親の保存値がなければ現在のモデルを使う。単独スキルも現在の親で動く。

[Arena](pipelines/arena.md) は明示された競作だけで起動。今回の `--models` が保存した `arena` 全体に優先し、どちらもなければ実行中の親で指定数（既定3）を独立生成。保存一覧と指定数が違えば勝手に切り詰めたり増やしたりせず、今回使う一覧を確認する。`judge` も今回の `--model`、保存値、実行中の親の順。通常の6呼び出しに各案の生成と同じモデル・推論レベルでの画像自己修正（計2回/案）、独立審査1回が加わる。`--no-self-review` では生成1回/案。追加案も同じ計算。設定だけでは通常のレビュー回数は変わらないが、モデルや推論量によって費用は変わる。

[二段階レビュー](pipelines/slides.md) の `--parent-model` には実際の親 ID を渡す。役ごとの保存値がなければその ID、予算がなければ標準。今回だけ全レビューのモデルを指定する場合は代わりに `--model` を使う。設定の変更は次のレビュー起動から有効。ホストで直接分担する場合も同じ表を使い、指定できない場合は未実施と伝える。
