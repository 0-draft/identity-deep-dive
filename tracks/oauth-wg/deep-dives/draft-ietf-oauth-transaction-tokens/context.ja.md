# Context

## Trigger

Shepherd review (on version 11) has open error-code and IANA questions, so a revision is likely. 対象は oauth-wg トラックの draft-ietf-oauth-transaction-tokens のリビジョン 11 である。Datatracker の状態は "Active"、"I-D Exists"、"WG Consensus: Waiting for Write-Up" である。用意された資料にシェパードレビューは含まれていない。

## Why This Matters

このドラフトは、署名された短命のトークンで、ユーザーまたはワークロードの識別情報と認可コンテキストを内部の呼び出しチェーンに運ぶための、Standards Track のプロファイル候補である。OAuth 2.0 Token Exchange を土台とし、WIMSE などのワークロードアイデンティティの取り組みに合わせて書かれている（Section 3、11.5）。リビジョン 11 は文書履歴の誤字を直して日付を更新しただけなので（diff.txt）、レビュー担当者にとって有用なのは下記の未解決の問いである。

## Open Questions

- リクエストが拒否されたとき、どのエラーが返るのか（Section 11.4、13.6、13.14）。ドラフトは RFC 6749 Section 5.2 を指すだけである。
- Section 9.2 は `req_wl` を必須とし、Section 16.2 は `tctx` と `rctx` だけを列挙している。`req_wl` を JWT Claims レジストリに登録すべきか。
- 置換トークンで呼び出しチェーンをどう維持するのか（Section 13.15）。
- Section 12.2 の検証手順に、Section 9.1 の `typ` の確認を含めるべきか。
- どの相互参照と参照タイトルを直す必要があるか（Section 9.2、13.3、16.4）。
