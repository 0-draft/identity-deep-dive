# Spec Notes

## References

これは単一のドラフトではなくリポジトリである。README は次の仕様をリンクしている。

- [RFC 6749](https://tools.ietf.org/html/rfc6749): OAuth 2.0。
- [OpenID Connect Core 1.0](http://openid.net/specs/openid-connect-core-1_0.html)。
- [RFC 8252](https://tools.ietf.org/html/rfc8252): OAuth 2.0 for Native Apps。埋め込みユーザーエージェントに関する Section 8.12 と、claimed https リダイレクト URI を含む。
- [RFC 7636](https://tools.ietf.org/html/rfc7636): PKCE。
- [RFC 8628](https://tools.ietf.org/html/rfc8628): OAuth 2.0 Device Authorization Grant。tvOS の `AppAuthTV` が使う。
- RFC 8414 (認可サーバーメタデータ) は README にリンクされておらず、オープン中のプルリクエスト #380 のタイトルにのみ現れる。

## Key Changes

- プラットフォームのサポート: iOS 15 以降、macOS 12 以降、tvOS 15.0 以降。iOS は `ASWebAuthenticationSession` を使う。
- iOS 17.4 以降の HTTPS リダイレクト (#978) には、`webcredentials` の Associated Domains エンタイトルメントと対応する AASA ファイルが必要であり、`applinks` だけでは足りない。
- macOS は、カスタムスキームと、組み込みサーバーによるループバック HTTP リダイレクトをサポートする。
- プルリクエストのタイトルのみから分かる内容: `OIDAuthorizationService` のプロトコル化 (#997) とインスタンスメソッド (#990、#991)、フェイクセッションと `OIDFakeAuthorizationService` を含む `AppAuthTestHelpers` (#992、#993)、`resumeExternalUserAgentFlowWithURL:error:` の必須化 (#970)、クラッシュ修正 (#988、#983、#985、#981)。
- 配布: CocoaPods は 3.0.0 で終了する。Swift Package Manager のプロダクトは `AppAuth`、`AppAuthCore`、`AppAuthTV` であり、Carthage と静的ライブラリは残る。
- 3.1.0 のリリースを準備中である (#998、オープン)。

## Impact Analysis

- Upstream: ライブラリは上記の仕様の挙動と、Apple プラットフォームの機能 (`ASWebAuthenticationSession`、Associated Domains、AASA) に依存する。資料にはパッケージの依存関係は挙げられていない。
- Downstream: AppAuth を使うアプリ。移行が必要な CocoaPods 利用者、HTTPS リダイレクトを採用するアプリ、`OIDAuthorizationService` や新しいテスト用ヘルパーをテストで使うアプリが含まれる。
- Compatibility: すべてのクライアントを Web ベースと想定するサーバーや、クライアントシークレットの機密性を要求するサーバーでは、うまく動作しない可能性がある。#970 と #997 が互換性を壊すかどうかは資料から分からない。
