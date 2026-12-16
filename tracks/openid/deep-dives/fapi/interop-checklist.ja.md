# Interop Checklist

- [ ] 試験対象の文書と版を記録する。FAPI 1.0 (OpenID Connect のプロファイル) か FAPI 2.0 (OAuth 2.0 のプロファイル) か、また <https://openid.net/specs/> の Final か Implementer's Draft か、<https://openid.github.io/fapi/> の作業版かを明記する。
- [ ] FAPI 2.0 Implementation Advice の変更に依拠する前に、それが `master` にあるかを確認する。#873 と #874 はある。#875 から #882 が `master` に入るのは #893 経由で、#893 は 2026 年 12 月 16 日時点で未マージである。
- [ ] エコシステムが `x-fapi-interaction-id` を採用している場合、UUID を送って AS や RS がそれを返すことを確認し、次に UUID でない値を送って、応答に代わりの新しい UUID が入ることを確認する (#874)。
- [ ] FAPI 2.0 と組み合わせた FAPI-CIBA draft 04 について、エコシステムの FAPI 2.0 プロファイルが署名付きを求めていない限り、認可サーバーが署名なしのバックチャネル認証リクエストを受け付けることを確認する (#865)。
- [ ] FAPI 1.0 と組み合わせた FAPI-CIBA draft 04 について、認可サーバーが署名なしと署名付きの両方を受け付け、`nbf` と `exp` で 60 分を超える有効期間を許す署名付きリクエストを拒否することを確認する。
- [ ] FAPI-CIBA のサーバーが push モードに対応せず、poll モードに対応していることを確認する。
- [ ] TLS と JWS/JWE の設定は、#867 で FAPI-CIBA から削られた TLS とアルゴリズムの節ではなく、FAPI 1.0 Part 1 と Part 2、または FAPI 2.0 Security Profile に照らして確認する。
- [ ] Grant Management では、相手が `last_updated` (-03 以前) と `last_updated_at` (-04、#870) のどちらを使っているかを確認する。
- [ ] PKCE を使わないクライアントも受け持つ認可サーバーでは、認可リクエストに `code_challenge` がなかったのに `code_verifier` を含むトークンリクエストが拒否されることを確認する (#877 が引く RFC 9700 Section 4.8.2)。
- [ ] JARM を公開しているサーバーに JARM を要求するクライアントでは、`code` と `state` が `response` JWT の外で届いた認可応答を拒否することを確認する (#876)。
- [ ] FAPI 2.0 Implementation Advice を標準として扱わない。条項に「shall」を使っていても、Warning は「not an OIDF International Standard」としている。
