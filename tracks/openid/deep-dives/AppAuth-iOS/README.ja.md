# Deep Dive: openid/AppAuth-iOS

> 一言で言うと: AppAuth-iOS は OAuth 2.0 と OpenID Connect のリクエストを iOS、macOS、tvOS に対応付けるクライアント SDK であり、最新の作業では iOS 17.4 以降での HTTPS リダイレクト対応、想定外のサーバー応答によるクラッシュの修正、テスト向けの認可サービスの差し替え対応が加わった。

## 概要

- ネイティブアプリは、Web ビューやクライアントシークレットを埋め込まずに認可サーバーからトークンを取得する必要がある。AppAuth-iOS は [OAuth 2.0](https://tools.ietf.org/html/rfc6749) と [OpenID Connect](http://openid.net/specs/openid-connect-core-1_0.html) のプロバイダー向けのクライアント SDK であり、iOS、macOS、tvOS でこれを行う。
- README によれば、このライブラリは各仕様のリクエストとレスポンスを、実装言語の慣用的な書き方で直接対応付けることを目指しており、最新のトークンでアクションを実行するといった便利なメソッドも備える。
- RFC 8252 (OAuth 2.0 for Native Apps) に従う。iOS では `ASWebAuthenticationSession` を使い、`UIWebView` と `WKWebView` は明示的にサポートしない。その理由として RFC 8252 の Section 8.12 が示されている。
- PKCE (RFC 7636) をサポートし、tvOS では `AppAuthTV` を通じて OAuth 2.0 Device Authorization Grant (RFC 8628) を実装する。
- `OIDAuthState` は認可リクエストとトークンリクエスト、およびそれらのレスポンスを保持する。アプリがセッション状態を保持するためにシリアライズする必要があるのはこのオブジェクトだけである。

## 仕組み

```mermaid
sequenceDiagram
    participant App as App
    participant SDK as AppAuth (OIDAuthState)
    participant UA as External user agent
    participant AS as Authorization server
    App->>SDK: Build OIDAuthorizationRequest from configuration
    SDK->>UA: Present authorization request
    UA->>AS: Authorization request (PKCE if supported)
    AS-->>UA: Redirect with authorization response
    UA-->>App: Redirect URL delivered to the app
    App->>SDK: Resume the current authorization flow with the URL
    SDK->>AS: Token request
    AS-->>SDK: Token response
    SDK-->>App: OIDAuthState via callback
```

1. アプリは、明示的なエンドポイントまたは発行者 URL からのディスカバリーで `OIDServiceConfiguration` を作成し、`OIDAuthorizationRequest` を構築する。
2. アプリは `authStateByPresentingAuthorizationRequest` を呼ぶ。README によれば、その後トークン交換が自動的に行われ、サーバーが対応していれば PKCE で保護される。
3. リクエストは外部ユーザーエージェント (iOS の既定は `ASWebAuthenticationSession`) で表示される。アプリは `OIDExternalUserAgent` プロトコルの独自実装を渡すこともできる。
4. リダイレクトは次の三つのいずれかで戻る。iOS ではカスタム URI スキームまたは HTTPS リダイレクトで、`openURL` 経由で渡される。macOS ではカスタムスキームまたはループバック HTTP リスナー (`OIDRedirectHTTPHandler`) である。アプリはその URL を現在のフローの `resumeExternalUserAgentFlowWithURL:error:` に渡す。
5. コールバックが `OIDAuthState` を返す。アプリは API 呼び出しの前に `performActionWithFreshTokens:` を呼び、最新のアクセストークンと ID トークンを得る。
6. tvOS では、代わりに `OIDTVAuthorizationService` がデバイス認可フローを実行する。初期化ブロックと完了ブロックを使う。

## ユースケース

- iOS アプリが OpenID Connect プロバイダーでユーザーをサインインさせ、シリアライズした `OIDAuthState` を一つ保持する。
- macOS アプリが、AppAuth の起動と停止を管理するループバック HTTP リスナーで認可レスポンスを受け取る。
- tvOS アプリが、デバイス認可グラントにより、ユーザーを別の端末でサインインさせる。
- 企業向けアプリが `OIDExternalUserAgentIOSCustomBrowser` を使い、リクエストを Chrome や Firefox for iOS に送る。README はこれが一般消費者向けアプリを想定したものではないと述べている。
- CocoaPods に依存するチームが、移行ガイドに従って Swift Package Manager への移行を計画する。

## なぜ今重要か

- **Trigger**: `subject.json` に `ai_note` はない。このリポジトリは openid トラックの候補であり、以前の簡易報告は、テスト用ヘルパーに `OIDFakeAuthorizationService` を追加する新しいコミット (#993) を挙げている。
- **Source evidence**: README は、CocoaPods trunk が 2026 年 12 月 2 日に読み取り専用になること、AppAuth 3.0.0 が CocoaPods で公開される最後のバージョンであることを述べている。プルリクエスト一覧には、オープン中の "Prep for 3.1.0 release" (#998) と、HTTPS リダイレクト (#978)、クラッシュ修正 (#988、#985)、プロトコル化された `OIDAuthorizationService` (#997) のマージ済み変更がある。
- **Expected impact**: CocoaPods の利用者は、新しいリリースを受け取るために Swift Package Manager か Carthage に移る必要がある。HTTPS リダイレクトを使うアプリには iOS 17.4 以降と特定の Associated Domains 設定が必要である。`OIDAuthorizationService` を使うアプリやテストは API の変更の影響を受ける可能性がある (未解決の問題を参照)。

## 変更点

- Spec/document change summary: リポジトリには差分がない。プルリクエストのタイトルだけから分かる内容は次のとおりである。iOS 17.4 以降での HTTPS リンクのリダイレクト URL 対応 (#978)、`OIDAuthorizationService` のプロトコル化 (#997)、インスタンスメソッドの追加 (#990)、iOS と macOS 固有の便利メソッドのインスタンス版 (#991)、フェイクセッション付きの `AppAuthTestHelpers` プロダクト (#992)、`OIDFakeAuthorizationService` (#993)、`resumeExternalUserAgentFlowWithURL:error:` の必須化 (#970)、JSON 配列のトークンまたは登録レスポンス (#988)、任意のディスカバリーフィールド (#983)、認証セッションのキャンセル (#985)、`canOpenURL:` が NO を返したときのカスタムブラウザー (#981) に関するクラッシュや例外の修正、カスタムブラウザーのユーザーエージェント向けの注入可能な URL オープナーとテスト (#984)、ログアウトレスポンスで `state` がない場合の診断の更新 (#977)、3.0.0 の準備 (#974)、CocoaPods の廃止通知と移行ガイド (#986)。タイトルしか得られないため、各変更の挙動はここでは検証していない。
- Compatibility or migration concerns: 最小バージョンは iOS 15、macOS 12、tvOS 15.0 である。CocoaPods 3.0.0 が最後の pod リリースである。README の Swift Package Manager の例は `.upToNextMajor(from: "3.0.0")` を指定している。README の Carthage の例は `master` を追跡する。`resumeExternalUserAgentFlowWithURL:error:` の必須化 (#970) と `OIDAuthorizationService` のプロトコル化 (#997) は既存の統合に影響する可能性があるが、資料は破壊的変更かどうかを述べていない。

## 技術分析

- Threat model implications: README は設計を RFC 8252 に結び付けており、埋め込み Web ビューを使わない (Section 8.12) ことを含む。PKCE は「サーバーが対応していれば」使われるため、対応していない場合にどうなるかは資料から分からない。README のリダイレクト処理のサンプルは、ログに残す価値のある `OIDErrorCodeInvalidAuthorizationFlow` (たとえば想定外の state) と、無害な `OIDErrorCodeURLMismatch` を区別している。macOS のループバックリダイレクトは、ユーザーのマシンからのリクエストに限定される。README は、既定のユーザーエージェントが通常システムブラウザーと Cookie を共有すると述べている。
- Protocol flow implications: iOS の HTTPS リダイレクトには、iOS 17.4 以降、`webcredentials` サービスを使うリダイレクトホスト向けの Associated Domains エンタイトルメント、および `webcredentials` の下にアプリを列挙した AASA ファイルが必要である。`applinks` の関連付けだけでは足りない。macOS では、ポートを含む正確なリダイレクト URI がリクエストの一部になるため、ループバックリスナーをリクエスト構築の前に起動しなければならない。tvOS は RFC 8628 に従い、デバイス認可エンドポイントを必要とする。
- Interop concerns: README は、すべてのクライアントを Web ベースと想定するサーバーや、クライアントシークレットの機密性を要求するサーバーでは、うまく動作しない可能性があると述べている。Swift のサンプルは `clientSecret` パラメーター付きでリクエストを構築している。最近の修正のいくつか (#988、#983) は、想定外のサーバー応答への耐性に関するものである。プルリクエスト #380 (オープン中) は RFC 8414 の任意メタデータに関するものである。README は、ライブラリが RFC 8414 のすべてのフィールドをどう扱うかを記載していない。

## 未解決の問題

- `OIDAuthorizationService` のプロトコル化 (#997) と `resumeExternalUserAgentFlowWithURL:error:` の必須化 (#970) は既存のサブクラスや呼び出し側を壊すか。また 3.1.0 でどう説明されるか。資料にはタイトルしかない。
- #994 (クローズ済み、未マージ) はコードのない code flow のリダイレクトについて何を述べているか。その挙動は別の変更で修正されたか。
- サーバーが PKCE に対応しない場合、AppAuth はどう動作するか。README は「サーバーが対応していれば」としか述べていない。
- プルリクエスト #380 は未解決のままである。RFC 8414 のメタデータは現在どこまでサポートされているか。
- `AppAuthTestHelpers` はアプリのテストターゲット向けの公開プロダクトか。資料にはプルリクエストのタイトル (#992、#993) しかない。
- #978 で HTTPS リダイレクトが提供されたのに、app2app (#549) とユニバーサルリンク (#938) のプルリクエストがマージされずにクローズされたのはなぜか。

## 実験

- [ ] Lab 1: iOS 17.4 以降のサンプルアプリに `webcredentials` の Associated Domains エンタイトルメントと AASA ファイルを設定し、HTTPS リダイレクトで code flow を実行する。次に `webcredentials` を削除して `applinks` だけにし、README の述べる失敗を確認する。
- [ ] Lab 2: テスト用の認可サーバーを用意し、JSON 配列のトークンレスポンス、`code` のないリダイレクト、任意フィールドが欠けたディスカバリー文書を返させる。挙動を #988、#994、#983 の修正と比較する。
- [ ] Lab 3: 小さな CocoaPods アプリを移行ガイドに従って Swift Package Manager に移行し、`AppAuth`、`AppAuthCore`、`AppAuthTV` がアプリ拡張と tvOS で想定どおりにビルドされることを確認する。

## 出典

- <https://github.com/openid/AppAuth-iOS>
- <https://tools.ietf.org/html/rfc8252>
- <https://tools.ietf.org/html/rfc7636>
- <https://tools.ietf.org/html/rfc8628>
