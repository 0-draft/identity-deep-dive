# Interop Checklist

- [ ] 仕様本文から、実装が 5 つのアクセスモード (agent identity、resource-managed、person identity、PS authorization、federated authorization) のどれをサポートするかを確認し、それぞれを別々にテストする。
- [ ] HTTP Message Signatures が、鍵発見を含め、OpenID Signature Keys の要求どおりに生成・検証されることを確認する。
- [ ] 検証側が JWKS 内の未知のメンバーをどう扱うかを確認する (プルリクエスト #24 "Grease members in a JWKS")。
- [ ] アルゴリズムの扱いをプルリクエスト #23 (ML-DSA-65 for server keys, RS256 for agent keys) に照らして確認する。検証側は、未対応のアルゴリズムを別のアルゴリズムへフォールバックせずに拒否すべきである。
- [ ] プルリクエスト #36 で簡素化された `aauth-resource` link relation を確認し、変更の前後でクライアントが同じ方法で発見できることを確認する。
- [ ] 認可エンドポイントでのアカウントに基づく認可 (プルリクエスト #32) を、three-party モードと four-party モードに照らして確認する。
- [ ] draft-hardt-oauth-aauth-protocol-11 と挙動を比較し、現在のエディターズドラフトとのワイヤーレベルの差異を見つける。
- [ ] governance は直交するレイヤーとされているため、agent governance を実装しないリソースと、それを期待するエージェントの組み合わせをテストする。
