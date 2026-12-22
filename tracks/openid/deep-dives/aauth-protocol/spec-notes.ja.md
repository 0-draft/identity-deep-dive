# Spec Notes

## References

提供された資料には、規範的参照も参考参照も列挙されていない。次の関連文書が挙げられている。

- OpenID Signature Keys: README によれば、このプロトコルは HTTP Message Signatures と鍵発見のためにこれを基盤とする。
- draft-hardt-oauth-aauth-protocol-11: この仕様の寄稿元である IETF ドラフト。
- <https://openid.net/specs/aauth-protocol-1_0.html> の公開ドラフトと、<https://openid.github.io/aauth-protocol/main.html> のエディターズドラフト。

仕様自体の参照リストは提供された資料に含まれない。

## Key Changes

このリポジトリは AAuth Protocol 1.0 仕様を保持している。資料にリビジョン間の差分は示されていない。最近のプルリクエストを題名で示す。

- #22 AAuth Protocol 1.0 – draft 00 (マージ済み)。
- #19 Incorporate resolved issues from dickhardt/AAuth (マージ済み)。
- #26 Agent-asserted content read by an automated Supervisor (クローズ)。
- #24 Grease members in a JWKS (オープン)。
- #36 Simplify aauth-resource link relation description (オープン)。
- #32 Authorize an agent for an account; accounts at the authorization endpoint (オープン)。
- #23 ML-DSA-65 for server keys, RS256 for agent keys (オープン)。

## Impact Analysis

- Upstream: README によれば OpenID Signature Keys と HTTP Message Signatures である。以前の IETF ドラフト draft-hardt-oauth-aauth-protocol-11 が起源である。
- Downstream: 5 つのアクセスモードのいずれかを採用するエージェントクライアントとリソースサーバー。資料には実装が挙げられていない。
- Compatibility: 示されていない。プルリクエスト #23 と #24 はアルゴリズムと鍵セットの扱いに影響する可能性があり、draft-hardt-oauth-aauth-protocol-11 との互換性への影響は仕様本文で確認する必要がある。
