# 仕様メモ

## 参考文献

ドラフトが挙げる規範的参考文献（Section 7）:

- RFC 6749, The OAuth 2.0 Authorization Framework
- RFC 8693, OAuth 2.0 Token Exchange
- RFC 7521, Assertion Framework for OAuth 2.0 Client Authentication and Authorization Grants
- RFC 7523, JSON Web Token (JWT) Profile for OAuth 2.0 Client Authentication and Authorization Grants
- RFC 8707, Resource Indicators for OAuth 2.0
- RFC 8414, OAuth 2.0 Authorization Server Metadata
- RFC 9700, Best Current Practice for OAuth 2.0 Security
- RFC 9728, OAuth 2.0 Protected Resource Metadata
- RFC 2119 と RFC 8174（BCP 14）

ドラフトは参考情報の文献（informative）を挙げていない。メーリングリストのメッセージは、RFC 8725（Section 3.11、明示的な型付け）を informative な参考文献として追加することを提案している。

## 主な変更

2026 年 7 月 19 日付のリビジョン -17 の -16 との比較:

- Document History は、バッククォートを一貫して使う書式変更、例の整合性の更新、HTTP と JSON の例で `<artwork>` の代わりに `<sourcecode>` を使うことを挙げている。
- 例は具体的な値になった。ES256 の JWT 認可グラント（Figure 3）、ドメイン A の認可サーバーの JWK の例（新しい Figure 4）、アサーションリクエスト内の同じグラント（Figure 5）、レスポンス内の不透明なアクセストークン（Figure 6）である。
- 図番号が振り直され（Figure 4 以降が 1 つずれる）、図中の "[RFC 8693]" と "[RFC 7523]" から空白が除かれた。
- 有効期限は 2026 年 12 月 28 日から 2027 年 1 月 20 日に延びた。
- 差分に規範的な要件の変更は見られない。

## 影響分析

- Upstream: ドメイン A のトークン交換は RFC 8693、ドメイン B のアサーショングラントは RFC 7523 に依存する。リソースと issuer の扱いは RFC 8707 と RFC 8414、検出は RFC 9728、クライアント認証と送信者制約は RFC 9700 に依存する。Section 5.4 は、リフレッシュトークンに関する助言について RFC 7521 の Section 4.1 を引用する。
- Downstream: ドラフトは "OAuth Authorization Server Metadata" レジストリに `identity_chaining_requested_token_types_supported` を登録する（Section 3、Section 4.1.1）。メーリングリストのメッセージは、`typ` に `oauth-id-jag+jwt` をすでに使うプロファイルとして draft-ietf-oauth-identity-assertion-authz-grant を挙げている。そのプロファイルについて、資料はこれ以上説明していない。
- Compatibility: -17 は規範的な要件を変更しない。報告された懸念は、Section 2.4.2 が `aud` としてトークンエンドポイントと issuer のどちらも受け入れるため、ドメイン A がその audience を持つ他の JWT を発行する環境では、それらがグラントとして受け入れられうる点である。メッセージが提案する修正は、非規範的な文面のみである。
