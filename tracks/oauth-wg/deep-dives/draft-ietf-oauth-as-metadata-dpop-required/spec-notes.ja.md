# 仕様メモ

## 参照

Section 6.1 に挙げられた規範的参照:

- RFC 2119 と RFC 8174（BCP 14 のキーワード）。
- RFC 8414 OAuth 2.0 Authorization Server Metadata。新しいパラメーターはそのレジストリに登録される。
- RFC 9126 OAuth 2.0 Pushed Authorization Requests。`require_pushed_authorization_requests`（同 RFC の Section 5）を含む。
- RFC 9449 OAuth 2.0 Demonstrating Proof of Possession (DPoP)。`dpop_signing_alg_values_supported`（Section 5.1）、トークンエンドポイントでの DPoP プルーフ（Section 5）、クライアントメタデータ `dpop_bound_access_tokens`（Section 5.2）、PAR の鍵へのバインド（Section 10.1）、`DPoP` 認証スキーム（Section 7）が引用されている。

Section 6.2 に挙げられた参考参照:

- RFC 6749 The OAuth 2.0 Authorization Framework。
- RFC 9728 OAuth 2.0 Protected Resource Metadata。保護リソース向けに同名のパラメーターをすでに登録している。

## 主な変更

- 最初の WG リビジョン（-00）。個人ドラフト `draft-emelia-oauth-as-metadata-dpop-required-00` を置き換えたもので、技術的な本文に変更はない。
- 任意の Boolean で既定値が false の `dpop_bound_access_tokens_required` を定義する（Section 3）。
- true の場合: DPoP バインドされていないアクセストークンを発行しない、DPoP プルーフのないトークンリクエストを拒否する、`dpop_signing_alg_values_supported` も公開する、クライアントはトークンリクエストに DPoP プルーフを含める、プッシュ型認可リクエストを DPoP 鍵にバインドしバインドされていないものは拒否する（Section 3）。
- DPoP に対応しないクライアントは、そのようなサーバーとの認可リクエストを開始すべきではない（SHOULD NOT）（Section 3）。
- 全クライアントに適用される。クライアントごとの要件にはクライアントメタデータ `dpop_bound_access_tokens` を使う（Section 3）。
- パラメーターは情報提供のみで強制しないと述べている（Section 4）。
- 変更管理者を IETF として、「OAuth Authorization Server Metadata」レジストリへの登録を求めている（Section 5.1）。

## 影響分析

- Upstream: RFC 8414（メタデータとレジストリ）、RFC 9449（DPoP）、RFC 9126（PAR）を土台とし、RFC 9728 の保護リソース向けパラメーターに対応する。いずれも変更せず、RFC 9449 のリソースサーバー要件は変わらないと述べている（Section 4）。
- Downstream: DPoP を必須とする認可サーバー実装はこのパラメーターを公開し、DPoP 対応クライアントはフロー開始前にそれを読むことになる。リソースサーバーは発行されたトークンを受け付けるために DPoP に対応する必要がある（Section 3）。ドラフトには実装の記載がない。
- Compatibility: 任意で既定値が false のため、既存のメタデータ文書は有効なままである（Section 3）。ドラフトは拒否時のエラーコードを定義しておらず、「requests」の範囲は Section 3 の本文と Section 5.1 のレジストリ説明で表現が異なる。
