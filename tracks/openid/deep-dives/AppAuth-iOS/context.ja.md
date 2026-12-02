# Context

## Trigger

`subject.json` に `ai_note` はないため、選定理由は記録されていない。このリポジトリは openid トラックの候補である。以前の簡易報告は、`AppAuthTestHelpers` に `OIDFakeAuthorizationService` を追加する新しいコミット (#993) を一件挙げている。

## Why This Matters

AppAuth-iOS は Apple プラットフォーム向けの OAuth 2.0 / OpenID Connect クライアント SDK で、RFC 8252 に従う。README は CocoaPods 配布の終了 (trunk は 2026 年 12 月 2 日に読み取り専用になり、3.0.0 が最後の pod リリース) を告知している。2026-08-24 の 3.0.0 リリース以降、`master` には iOS 17.4 以降の HTTPS リダイレクト対応、認可サービスのプロトコル、テスト用ヘルパーのプロダクトが入った。これらを出すための "Prep for 3.1.0 release" (#998) がオープン中である。

## Open Questions

- 3.1.0 はいつタグが付くか (#998 はオープン中)。
- #994 がマージされずにクローズされた今、`OIDAuthState` のフローで `code` がないときに投げる例外 (issue #813) は直るか。
- 必須プロパティが nullable になった後、4.0 は RFC 8414 のメタデータをどこまで受け付けるか (#983、#380)。
- `OIDAuthState` が注入した `OIDAuthorizationServiceProtocol` を使い、`OIDFakeAuthorizationService` が便利なフローまで届くようになるのはいつか (#993)。
