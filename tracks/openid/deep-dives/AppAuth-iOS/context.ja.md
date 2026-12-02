# Context

## Trigger

`subject.json` に `ai_note` はないため、選定理由は記録されていない。このリポジトリは openid トラックの候補である。以前の簡易報告は、`AppAuthTestHelpers` に `OIDFakeAuthorizationService` を追加する新しいコミット (#993) を一件挙げている。

## Why This Matters

AppAuth-iOS は Apple プラットフォーム向けの OAuth 2.0 / OpenID Connect クライアント SDK であり、RFC 8252 に従う。README は CocoaPods 配布の終了 (trunk は 2026 年 12 月 2 日に読み取り専用となり、3.0.0 が最後の pod リリース) を告知しており、プルリクエスト一覧からは、3.1.0 のリリース準備、iOS 17.4 以降での HTTPS リダイレクト対応、プロトコル化された認可サービスとテスト用ヘルパーが分かる。

## Open Questions

- 最近の変更 (#970、#997) のうち、既存の統合を壊すものはどれか。資料にはタイトルしかない。
- サーバーが PKCE に対応しない場合、ライブラリはどう動作するか。
- RFC 8414 のメタデータはどこまでサポートされているか (#380 はオープン中)。
- `AppAuthTestHelpers` はアプリのテストターゲットで使うことを想定しているか。
