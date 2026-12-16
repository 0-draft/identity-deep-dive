# Spec Notes

## 参考文献

Section 17.1 に挙げられた規範的参照:

- RFC 2119、RFC 8174（BCP 14 のキーワード）、RFC 3986（URI）、RFC 8446（TLS 1.3）
- RFC 6749（OAuth 2.0）、RFC 7519（JWT）、RFC 7515（JWS）、RFC 7523（JWT によるクライアント認証）、RFC 7662（Token Introspection）
- RFC 8693（Token Exchange）、RFC 8417（Security Event Token、`txn` のため）、RFC 8705（相互 TLS）
- RFC 9068、RFC 9110（HTTP Semantics）、RFC 9111（HTTP Caching）、RFC 9651（Structured Field Values）
- draft-ietf-oauth-identity-chaining-17
- IANA レジストリ: HTTP Field Names、OAuth Parameters、Media Types
- OpenID Connect Core 1.0（Section 13.11 の鍵ローテーションの実践のため）

Section 17.2 に挙げられた参考情報の参照:

- RFC 8176（Authentication Method Reference Values）
- SPIFFE
- draft-ietf-wimse-arch-08、draft-ietf-wimse-mutual-tls-02、draft-ietf-wimse-http-signature-05、draft-ietf-wimse-wpt-01

RFC 9068、RFC 9111、RFC 9651 は -11 の本文で引用されていない。いずれも Section 17.1 の参照項目にしか現れない。

## 主な変更

リビジョン 10 からリビジョン 11（公開アーカイブの 2 つのテキストの差分）:

- 日付が 2026 年 7 月 29 日から 7 月 30 日に、有効期限が 2027 年 1 月 30 日から 1 月 31 日に変わる。
- リビジョン番号と目次が更新される。
- 文書履歴で、2 つあった "Since Draft 08" の見出しの 2 つ目が "Since Draft 09" になり、"Since Draft 10" の項目が追加される: "Fixed typo in document history"。

規範的な変更はない。

ドラフト全体が定義するもの:

- `txntoken+jwt` ヘッダータイプと、`iat`、`aud`、`exp`、任意の `iss` に加えたボディクレーム `txn`、`sub`、`scope`、`req_wl`、`tctx`、`rctx`（Section 9.1、9.2）。
- トークンタイプ URN の `txn_token`、`self_signed`、`unsigned_json` と、パラメーター `request_context`、`request_details` を持つ RFC 8693 のプロファイル（Section 11.1、11.2）。
- `Txn-Token` HTTP ヘッダー（Section 12.1）。
- 三つの URN、クレーム `tctx` と `rctx`、メディアタイプ、ヘッダーの IANA 登録（Section 16）。

## 影響分析

- Upstream: RFC 8693 のトークン交換、JWT と JWS、および相互 TLS や JWT ベースの認証といった OAuth のクライアント認証に依存する（Section 11、11.5）。ワークロード認証については WIMSE のドラフトを、トラストドメインをまたぐ場合は draft-ietf-oauth-identity-chaining を参照する（Section 11.5、14）。
- Downstream: ゲートウェイ、トークンサービス、内部ワークロードは、リクエストプロファイル、`txntoken+jwt` フォーマット、`Txn-Token` ヘッダー、検証規則を実装しなければならない（Section 11、12）。サービスはこれらのトークンに `Authorization` を使ってはならない（Section 12）。
- Compatibility: リビジョン 11 はリビジョン 10 とワイヤー上で何も変わらない。以前のリビジョンでは、`iss`、`tctx`、`rctx`、追加のリクエストパラメーターの扱いが変わり（リビジョン 09）、`purp` が `scope` に（リビジョン 07）、`azd` が `tctx` に（リビジョン 04）改名された。リビジョン 09 より前のドラフトに基づく実装は、これらの変更に照らして確認すべきである。
