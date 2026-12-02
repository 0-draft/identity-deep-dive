# Spec Notes

## References

これは単一のドラフトではなくリポジトリである。README は次の仕様にリンクしている。

- [RFC 6749](https://tools.ietf.org/html/rfc6749): OAuth 2.0。
- [OpenID Connect Core 1.0](http://openid.net/specs/openid-connect-core-1_0.html)。
- [RFC 8252](https://tools.ietf.org/html/rfc8252): OAuth 2.0 for Native Apps。README は Section 8.12 (埋め込みユーザーエージェント) にリンクし、"claimed https" リダイレクト URI に触れている。後者は RFC 8252 の Section 7.2 で定義されている。
- [RFC 7636](https://tools.ietf.org/html/rfc7636): PKCE。
- [RFC 8628](https://tools.ietf.org/html/rfc8628): OAuth 2.0 Device Authorization Grant。tvOS の `AppAuthTV` が使う。
- RFC 8414 (認可サーバーメタデータ) は README にリンクされていない。オープン中のプルリクエスト #380 がその任意メタデータへの対応を求めており、#983 は自らをその修正の前半としている。

## Key Changes

- プラットフォームのサポート: 3.0.0 から iOS 15 以降、macOS 12 以降、tvOS 15.0 以降。iOS は `ASWebAuthenticationSession` を使う。
- iOS 17.4 以降の HTTPS リダイレクト (#978。3.0.0 のリリース後の 2026-09-24 にマージされ、#998 で 3.1.0 に挙がっている) には、`webcredentials` の Associated Domains エンタイトルメントと対応する AASA ファイルが要り、`applinks` だけでは足りない。iOS 17.4 未満では、HTTPS のリダイレクト URL は別の方式に切り替わらず、フローが `OIDErrorCodeSafariOpenError` で失敗する。
- macOS は、カスタムスキームと、組み込みサーバーによるループバック HTTP リダイレクトをサポートする。
- プルリクエストの差分から: `OIDAuthorizationService` クラスが準拠する `OIDAuthorizationServiceProtocol` と iOS / macOS 向けのサブプロトコル (#997)、インスタンスメソッド (#990、#991)。`OIDFakeExternalUserAgentSession` と `OIDFakeAuthorizationService` を含む `AppAuthTestHelpers` (#992、#993)。`resumeExternalUserAgentFlowWithURL:error:` の必須化 (#970、3.0.0 で BREAKING)。クラッシュ修正 (#988、#983、#985、#981)。
- 配布: CocoaPods は 3.0.0 で終わる。Swift Package Manager のプロダクトは `AppAuth`、`AppAuthCore`、`AppAuthTV` と、`master` では `AppAuthTestHelpers`。Carthage と静的ライブラリは残る。
- 3.1.0 のリリースを準備中である (#998、オープン)。ソース互換を壊さないマイナーバージョンの更新とされている。

## Impact Analysis

- Upstream: ライブラリは上記の仕様の挙動と、Apple プラットフォームの機能 (`ASWebAuthenticationSession`、Associated Domains、AASA) に依存する。`Package.swift` はパッケージの依存を宣言していない。
- Downstream: AppAuth を使うアプリ。移行が必要な CocoaPods 利用者、HTTPS リダイレクトを採用するアプリ、`OIDAuthorizationService` や新しいテスト用ヘルパーをテストで使うアプリが含まれる。
- Compatibility: すべてのクライアントを Web ベースと想定するサーバーや、クライアントシークレットの秘匿を求めるサーバーではうまく動かない可能性がある。#970 は 3.0.0 で、`OIDExternalUserAgentSession` の実装側と、オプショナルチェーンを使っていた Swift の呼び出し側の互換性を壊した。#997 ではクラスとクラスメソッドが残り、非推奨になるのは `OIDAuthorizationService.configuration` だけである (#990)。
