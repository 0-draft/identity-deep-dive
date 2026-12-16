# Context

## Trigger

対象は oauth-wg トラックの draft-ietf-oauth-transaction-tokens のリビジョン 11 である。Datatracker の状態は "Active"、"I-D Exists"、"WG Consensus: Waiting for Write-Up" である。リビジョン 11 に対する 3 回目の WG Last Call が 2026 年 8 月 4 日に始まり、WG の状態は 8 月 21 日に "Waiting for Write-Up" に移った。このトラックの候補メモはエラーコードと IANA に関するシェパードの指摘に触れているが、Datatracker にはこのドラフトのシェパードライトアップがない（2026 年 12 月 16 日に確認）。下の未解決の問いは -11 を読んで挙げたもので、シェパードレビューに基づくものではない。

## Why This Matters

このドラフトは、署名された短命のトークンで、ユーザーまたはワークロードの識別情報と認可コンテキストを内部の呼び出しチェーンに運ぶための、Standards Track のプロファイル候補である。OAuth 2.0 Token Exchange を土台とし、WIMSE の文書を参照している。トラストドメインの前に置くゲートウェイについては WIMSE のアーキテクチャを（Section 3）、ワークロードが TTS に認証する手段としては WIMSE の相互 TLS、HTTP 署名、Workload Proof Token を挙げている（Section 11.5）。リビジョン 11 は文書履歴の誤字を直して日付を更新しただけなので（-10 と -11 のテキストの差分）、レビュー担当者にとって有用なのは下記の未解決の問いである。

## Open Questions

- リクエストが拒否されたとき、どのエラーが返るのか（Section 11.4、13.6、13.14）。ドラフトは RFC 6749 Section 5.2 を指すだけである。
- Section 9.2 は `req_wl` を必須とし、Section 16.2 は `tctx` と `rctx` だけを列挙している。`txn` と `scope` は RFC 8417 と RFC 8693 で登録済みである。`req_wl` を JWT Claims レジストリに登録すべきか。`request_context` と `request_details` を OAuth Parameters レジストリに登録すべきかも同じである。
- 置換トークンで呼び出しチェーンをどう維持するのか（Section 13.15）。
- Section 12.2 の検証手順に、Section 9.1 が要求する `typ` の値の確認を含めるべきか。
- どの相互参照と参照タイトルを直す必要があるか（Section 9.2、13.3、16.4）。
