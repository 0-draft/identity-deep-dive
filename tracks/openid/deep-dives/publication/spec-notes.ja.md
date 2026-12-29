# Spec Notes

この対象はリポジトリであるため、本ノートは単一の草案ではなく、提供された資料に含まれる仕様を説明する。対象は `sync/specs/fapi-security-profile-2_0-04.md`、`fapi-security-profile-2_0-05.md`、`fapi-security-profile-2_0-final.md` で、いずれもコミット `f4ecd7f45118780829e082b05a50e30f36d4dbc8` のものである。リポジトリ自体の手順は README に記載されている。

## 参照

規範的参照（`-05` のソースで `!` が付くもの）:

- RFC 6749、RFC 6750、RFC 7636、RFC 8705、RFC 9449、RFC 9126、RFC 8414、RFC 9207
- OpenID Connect Core 1.0 incorporating errata set 1、および OpenID Connect Discovery 1.0 incorporating errata set 1
- BCP 195、RFC 9525、RFC 8725、RFC 8252
- RFC 9700（OAuth Security BCP、`-05` の Introduction と Overview で引用）
- FAPI 2.0 Attacker Model、ISO/IEC 29100
- CORS Protocol（WHATWG）

参考情報としての参照:

- `I-D.ietf-oauth-security-topics`（要件の一覧と「Client Impersonating Resource Owner」の節で引き続き引用）
- RFC 7591、RFC 7592、RFC 8659、RFC 6797、RFC 9396、RFC 9068
- OpenID Connect Client-Initiated Backchannel Authentication Flow Core 1.0、FAPI 2.0 Message Signing
- FAPI 1.0 と FAPI 2.0 の形式的解析、NIST SP 800-57 Part 1 Revision 5、ISO/IEC 29134、ISO/IEC Directives Part 2、HSTS preload list

リポジトリの手順: 仕様の命名と内容に関する OIDF のページ、および `ERROR-MODES.md`。

## 主な変更点

- FAPI 2.0 Security Profile の `-04` から `-05`: 「Warning」節が削除された。Document History が削除された。Introduction と Overview で OAuth Security BCP が RFC 9700 として引用される。攻撃者モデルの参照が 2025 年 2 月 18 日付の最終版を指す。「IBA grant」が「CIBA grant」に訂正された。著作権年が 2024 年から 2025 年になり、告知文が書き直された。謝辞に Hideki Ikeda が追加された。`OAuthSecTopics` の参照ブロックが削除された。
- `-04` の Document History は、草案バージョン番号の更新、公開のための編集上の変更、`private_key_jwt` アサーションの audience 要件の明確化を記録している。
- `-final` は `-05` とバイト単位で同一であり、`seriesInfo` の値 `fapi-security-profile-2_0-05` も同じである。
- 三つとも、要件の実質は変わらない。PAR、PKCE `S256`、`iss` の検査、MTLS または DPoP による送信者制約付きトークン、MTLS または `private_key_jwt` によるクライアント認証、最大 60 秒の認可コード、600 秒未満の `request_uri` の `expires_in`、JWT に対する `PS256`、`ES256`、`EdDSA`（Ed25519）である。
- リポジトリの README: プルリクエストはリポジトリ自身の `propose/**` ブランチから出さなければならない。「How to publish a specification」の 10 の手順は、公開ワークフローが `sync/specs/` に書き込み、openid.net/specs に配置して終わる。

## 影響分析

- 上流: FAPI 2.0 プロファイルは、上記の OAuth と OpenID Connect の仕様、および OIDF の攻撃者モデルとその形式的解析の上に成り立つ。リポジトリの手順は、OIDF の命名規則と、GitHub Actions のワークフロー、Pages、openid.net 用の CDN に依存する。
- 下流: FAPI 2.0 への適合を主張する認可サーバー、クライアント、リソースサーバーは公開された本文に従う。他の FAPI 2.0 文書はこのプロファイルの上に構築される。ワーキンググループは、草案の公開にこのリポジトリを使う。
- 互換性: `-05` の変更は編集上のもの、または参照の更新であり、資料からは新規または削除された要件は見えない。この文書に基づくプロファイルは、その必須の動作を削除または上書きしてはならない。リポジトリについては、フォークからのプルリクエストと、2 桁でない草案番号は受け付けられない。
