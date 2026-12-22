# 相互運用チェックリスト

- [ ] 検証者がトークンを使う前に `typ` を確認し、auth token が必要な場所に提示された `aa-person+jwt` を拒否する（Section 7.1.4、13.11）。
- [ ] トークンの `cnf.jwk` の鍵が、リクエストに署名した鍵と一致する。resource token は代わりに `agent_jkt` で確認する（Section 6.7.2、9.4.3）。
- [ ] 署名が `@method`、`@authority`、`@path`、`signature-key` を対象とし、クエリがある場合は `@query` も対象とする。不足があれば `required_input` 付きの `invalid_input` を返す（Section 11.3.3、11.3.4）。
- [ ] PS、AS、認可、失効の各エンドポイントでは、本文のあるリクエストの署名が `content-digest` と `content-type` も対象とする（Section 11.3.3）。
- [ ] `created` が有効期間（既定は 60 秒）より古ければ `invalid_signature` を、先に進みすぎていれば `clock_skew` を返す（Section 11.3.4）。
- [ ] `Ed25519` に対応し（MUST）、`ES256` にも対応すべきである（SHOULD）。`alg` のない鍵や `EdDSA` の鍵は `unsupported_algorithm` で拒否する（Section 11.3.1、11.3.4）。
- [ ] 未知の種類の鍵を含む JWKS でも、`kid` で指定された鍵が使えれば検証できる（Section 11.4）。
- [ ] リソースは、person token の `aud` が自身の識別子であることを確認し、記録のキーに `(iss, sub)` を使う。auth token では `(ps, sub)` を使い、AS の `iss` は使わない（Section 7.1.4、9.4.3）。
- [ ] PS は、`presented_token` の `jti` が `presented_jti` と一致し、`sub`、`tenant`、`mission_s256` が resource token と完全に一致することを確認する。`mission_s256` が抜け落ちていれば拒否する（Section 6.7.2）。
- [ ] エージェントは、`401` と `202` のどちらで返された `requirement=auth-token` も処理できる。同じ auth token を保留中の URL に再度提示しても、操作は二重に実行されない（Section 6.5.1）。
- [ ] `AAuth-Access` のセッショントークンは、`authorization` を対象に含む有効なエージェントの署名がなければ拒否される（Section 6.3）。
- [ ] auth token の有効期限が、取得に使った agent token と `presented_token` の期限を超えない（Section 9.4.1）。
- [ ] auth token のスコープが resource token のスコープより広くない。four-party では、PS がトークンを渡す前にこれを確認する（Section 9.1.3、11.10）。
- [ ] サブエージェントが署名したトークンリクエストは `denied` で拒否される。親が `subagent_token` を付けて要求しなければならない（Section 10.2）。
- [ ] `Signature-Key` に入った失効済みトークンには、一般的な失敗ではなく `revoked_jwt` 付きの `401` を返す（Section 11.12.5）。
- [ ] サーバー識別子は文字列の完全一致で比較し、ポート、パス、末尾のスラッシュを含むものは拒否する（Section 11.1.1）。
