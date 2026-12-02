# Deep Dive: openid/AppAuth-iOS

> 一言で言うと: AppAuth-iOS は OAuth 2.0 と OpenID Connect のリクエストを iOS、macOS、tvOS に対応付けるクライアント SDK である。3.0.0 以降にマージされ 3.1.0 として準備中の変更で、iOS 17.4 以降の HTTPS リダイレクト、想定外のサーバー応答によるクラッシュの修正、テストで認可サービスを差し替えるためのプロトコルとフェイクが加わった。

## 概要

- ネイティブアプリは、Web ビューやクライアントシークレットを埋め込まずに認可サーバーからトークンを取得する必要がある。AppAuth-iOS は [OAuth 2.0](https://tools.ietf.org/html/rfc6749) と [OpenID Connect](http://openid.net/specs/openid-connect-core-1_0.html) のプロバイダー向けのクライアント SDK で、これを iOS、macOS、tvOS で行う。
- README によれば、このライブラリは各仕様のリクエストとレスポンスを、実装言語らしい書き方でそのまま対応付けることを目指しており、最新のトークンで処理を実行するといった便利なメソッドも備える。
- RFC 8252 (OAuth 2.0 for Native Apps) に従う。iOS では `ASWebAuthenticationSession` を使い、`UIWebView` と `WKWebView` は明示的にサポートしない。理由として RFC 8252 の Section 8.12 を挙げている。
- PKCE (RFC 7636) をサポートし、tvOS では `AppAuthTV` で OAuth 2.0 Device Authorization Grant (RFC 8628) を実装する。
- `OIDAuthState` は認可リクエストとトークンリクエスト、およびそれらのレスポンスを保持する。セッション状態を残すためにアプリがシリアライズするのはこのオブジェクトだけでよい。

## 仕組み

```mermaid
sequenceDiagram
    participant App as App
    participant SDK as AppAuth (OIDAuthState)
    participant UA as External user agent
    participant AS as Authorization server
    App->>SDK: Build OIDAuthorizationRequest from configuration
    SDK->>UA: Present authorization request
    UA->>AS: Authorization request with PKCE S256 challenge
    AS-->>UA: Redirect with authorization response
    UA-->>SDK: Redirect URL resumes the current flow
    SDK->>AS: Token request with code_verifier
    AS-->>SDK: Token response
    SDK-->>App: OIDAuthState via callback
```

1. アプリは、エンドポイントを直接指定するか発行者 URL からのディスカバリーで `OIDServiceConfiguration` を作り、`OIDAuthorizationRequest` を組み立てる。
2. アプリは `authStateByPresentingAuthorizationRequest` を呼ぶ。README によれば、トークン交換はその後自動で行われ、サーバーが対応していれば PKCE で保護される。`OIDAuthorizationRequest` の便利な初期化メソッドは、どのリクエストにも PKCE の verifier と S256 の challenge を生成する (技術分析を参照)。
3. リクエストは外部ユーザーエージェント (iOS の既定は `ASWebAuthenticationSession`) で表示される。アプリは `OIDExternalUserAgent` プロトコルの独自実装を渡すこともできる。
4. リダイレクトは、iOS ではカスタム URI スキームか HTTPS リダイレクトで、macOS ではカスタムスキームかループバック HTTP リスナー (`OIDRedirectHTTPHandler`) で戻る。iOS の既定のユーザーエージェントでは、`ASWebAuthenticationSession` が URL を完了ハンドラーに渡し、AppAuth が自分で `resumeExternalUserAgentFlowWithURL:error:` を呼ぶ。`openURL` 経由でアプリに届いた URL (たとえば `OIDExternalUserAgentIOSCustomBrowser` を使った場合) は、README のサンプルのとおりアプリがこのメソッドに渡す。
5. コールバックが `OIDAuthState` を返す。アプリは API 呼び出しの前に `performActionWithFreshTokens:` を呼び、最新のアクセストークンと ID トークンを得る。
6. tvOS では、代わりに `OIDTVAuthorizationService` がデバイス認可フローを実行する。初期化ブロックと完了ブロックを使う。

## ユースケース

- iOS アプリが OpenID Connect プロバイダーでユーザーをサインインさせ、シリアライズした `OIDAuthState` を一つ保持する。
- macOS アプリが、起動と停止を AppAuth が管理するループバック HTTP リスナーで認可レスポンスを受け取る。
- tvOS アプリが、デバイス認可グラントで、ユーザーを別の端末からサインインさせる。
- 企業向けアプリが `OIDExternalUserAgentIOSCustomBrowser` を使い、リクエストを Chrome や Firefox for iOS で開く。README は、これは一般消費者向けアプリ向けではないと書いている。
- CocoaPods に依存するチームが、移行ガイドに従って Swift Package Manager への移行を計画する。

## なぜ今重要か

- **Trigger**: `subject.json` に `ai_note` はない。このリポジトリは openid トラックの候補で、以前の簡易報告は、テスト用ヘルパーに `OIDFakeAuthorizationService` を追加した新しいコミット (#993) を挙げている。
- **Source evidence**: README は、CocoaPods trunk が 2026 年 12 月 2 日に読み取り専用になること、AppAuth 3.0.0 が CocoaPods で公開する最後のバージョンであることを書いている。最新リリースは 3.0.0 (2026-08-24) である。"Prep for 3.1.0 release" (#998) はオープン中で、それ以降にマージされた変更を並べている。HTTPS リダイレクト (#978)、クラッシュ修正 (#988、#985)、`OIDAuthorizationService` のプロトコル (#997) などである。
- **Expected impact**: CocoaPods の利用者は、新しいリリースを受け取るには Swift Package Manager か Carthage に移る必要がある。HTTPS リダイレクトを使いたいアプリには、3.0.0 より後のリリース (または `master` のビルド)、iOS 17.4 以降、特定の Associated Domains 設定が要る。`OIDAuthorizationService` を使うコードはそのままコンパイルできる。#998 は 3.1.0 をソース互換を壊さないマイナーリリースとしており、既存の呼び出し側に関わる API の変更は、4.0 で削除予定の `OIDAuthorizationService.configuration` の非推奨化だけである。

## 変更点

- Spec/document change summary: リポジトリなので仕様の差分はない。プルリクエストの差分から読んだ内容は次のとおり。iOS 17.4 以降で、`ASWebAuthenticationSession` の HTTPS コールバックによる HTTPS リダイレクト URL (#978)。インスタンスメソッドを宣言する `OIDAuthorizationServiceProtocol` と、`OIDAuthorizationServiceIOSProtocol`、`OIDAuthorizationServiceMacProtocol` の追加。`OIDAuthorizationService` はクラスのままで、これらに準拠する (#997)。クラスメソッドのインスタンス版と公開された `-init` (#990)、iOS と macOS の便利メソッドのインスタンス版 (#991)。`OIDFakeExternalUserAgentSession` (#992) と `OIDFakeAuthorizationService` (#993) を含む `AppAuthTestHelpers` プロダクト。`OIDExternalUserAgentSession` での `resumeExternalUserAgentFlowWithURL:error:` の必須化 (#970、3.0.0 でリリース済み)。トークン、登録、デバイス認可の各エンドポイントが JSON 配列を返したとき、`NSInvalidArgumentException` ではなくエラーを返す修正 (#988)。ディスカバリーの任意の URL フィールドにある `null` や文字列以外の値を、例外を投げずに `nil` として読む修正 (#983)。`ASWebAuthenticationSession` を閉じ終わるまで保持し、キャンセル時のクラッシュを防ぐ修正 (#985)。`canOpenURL:` が NO を返してもカスタムブラウザーのユーザーエージェントがフローを失敗させないようにした修正 (#981)。そのユーザーエージェントで URL を開くオブジェクトの注入 (#984)。認可レスポンスとエンドセッションレスポンスで、`state` がない場合と一致しない場合を区別する検証メッセージ (#977)。3.0.0 の準備 (#974)、CocoaPods の廃止通知と移行ガイド (#986)。
- Compatibility or migration concerns: 最小バージョンは iOS 15、macOS 12、tvOS 15.0 である。CocoaPods では 3.0.0 が最後の pod リリースである。README の Swift Package Manager の例は `.upToNextMajor(from: "3.0.0")` を指定し、Carthage の例は `master` を追う。#970 は 3.0.0 の changelog で BREAKING とされている。`OIDExternalUserAgentSession` の実装側はこのメソッドを実装しなければならず、Swift の呼び出し側はオプショナルチェーンを外す (`resumeExternalUserAgentFlow(_:)`)。#997 は互換性を壊さない。クラスとクラスメソッドは残り、#998 は 3.1.0 をソース互換を壊さないマイナーリリースとしている。

## 技術分析

- Threat model implications: README は設計を RFC 8252 に結び付けており、埋め込み Web ビューを使わないこと (Section 8.12) もその一つである。`OIDAuthorizationRequest` の便利な初期化メソッドは必ず code verifier を生成し、`code_challenge` と `code_challenge_method=S256` を送る。トークンリクエストには `code_verifier` が入る。`Sources/` には `code_challenge_methods_supported` を読むコードがない。PKCE に対応しないサーバーは知らないパラメーターを無視する (RFC 6749 Section 3.1 と 3.2) ので、フローは PKCE の保護なしで完了し、AppAuth はそれを検知できない。これは、クライアントはすべてのサーバーにパラメーターを送るべき (SHOULD) とする RFC 7636 Section 5 と一致する。README のリダイレクト処理のサンプルは `OIDErrorCodeInvalidAuthorizationFlow` をログに出し、`OIDErrorCodeURLMismatch` では何もしない。サンプルのコメントは前者を「an unexpected state」と呼んでいるが、これはフローの状態のことで、コード上の `OIDErrorCodeInvalidAuthorizationFlow` は待っているフローがないことを表す。`state` パラメーターの不一致は別のエラーで、`OIDErrorCodeOAuthAuthorizationClientError` としてコールバックに届く。macOS のループバックリダイレクトは、ユーザーのマシンからのリクエストに限られる。README は、既定のユーザーエージェントは通常システムブラウザーと Cookie を共有すると書いている。
- Protocol flow implications: iOS の HTTPS リダイレクトには、iOS 17.4 以降、リダイレクトホストに対する `webcredentials` サービスの Associated Domains エンタイトルメント、`webcredentials` にアプリを載せた AASA ファイルが要る。`applinks` の関連付けだけでは足りない。iOS 17.4 未満では、HTTPS のリダイレクト URL ではセッションが始まらず、フローは `OIDErrorCodeSafariOpenError` で失敗する。AppAuth はカスタムスキームに切り替えないので、アプリが OS のバージョンに応じてリダイレクト URL を選んでからリクエストを組み立てる必要がある。macOS では、ポートを含む正確なリダイレクト URI がリクエストに入るため、ループバックリスナーをリクエストの組み立て前に起動しなければならない。tvOS は RFC 8628 に従い、デバイス認可エンドポイントを必要とする。
- Interop concerns: README は、すべてのクライアントを Web ベースと想定するサーバーや、クライアントシークレットの秘匿を求めるサーバーではうまく動かない可能性があると書いている。Swift のサンプルは `clientSecret` パラメーター付きでリクエストを組み立てている。最近の修正のいくつか (#988、#983) は、想定外のサーバー応答への耐性に関するものである。#983 は #380 (RFC 8414 の任意メタデータ) の修正の前半とされている。`jwks_uri` を省いた RFC 8414 の文書は今も検証で失敗する。必須のプロパティを nullable にするとソース互換が壊れるため、4.0 に回されている。

## 未解決の問題

- 3.1.0 はいつタグが付くか。#998 は 11 月の休暇明けまで待つとしか書いていない。
- `code` のない code flow のリダイレクトは、`OIDAuthState` の便利なフローで今も例外を投げる (issue #813 はオープン中)。#994 はこれをエラーにする案だったが、2026-11-17 に作者自身が理由を書かずにマージせずクローズした。後の変更で取り込まれるか。
- `OIDAuthState` が注入したサービスを呼ぶようになるのはいつか。#993 は、`OIDAuthState` が今もクラスメソッドを呼ぶため `OIDFakeAuthorizationService` は便利なフローに届かないと書き、その変更を後のリリースに回している。
- #983 の予定どおり、4.0 で RFC 8414 の任意フィールド (`jwks_uri` など) が nullable になるか。
- アプリ間サインイン (#549) は、対象ファイルが移動し、前提にしていた外部ブラウザーへのフォールバックを #954 が削除したためにクローズされた。メンテナーが促した新しい PR を誰かが出すか。

## 実験

- [ ] Lab 1: `master` でビルドした (HTTPS リダイレクトは 3.0.0 に入っていない) iOS 17.4 以降のサンプルアプリに、`webcredentials` の Associated Domains エンタイトルメントと AASA ファイルを設定し、HTTPS リダイレクトで code flow を実行する。次に `webcredentials` を外して `applinks` だけにし、README の書く失敗を確かめる。
- [ ] Lab 2: テスト用の認可サーバーに、JSON 配列のトークンレスポンス、`code` のないリダイレクト、任意フィールドが `null` のディスカバリー文書を返させる。挙動を #988 と #983 と比べ、#994 がエラーに変えるはずだった issue #813 の例外を記録する。
- [ ] Lab 3: 小さな CocoaPods アプリを移行ガイドに従って Swift Package Manager に移し、`AppAuth`、`AppAuthCore`、`AppAuthTV` がアプリ拡張と tvOS で想定どおりビルドできることを確かめる。

## 出典

- <https://github.com/openid/AppAuth-iOS>
- <https://github.com/openid/AppAuth-iOS/blob/master/CHANGELOG.md>
- <https://github.com/openid/AppAuth-iOS/pull/998>
- <https://tools.ietf.org/html/rfc8252>
- <https://tools.ietf.org/html/rfc7636>
- <https://tools.ietf.org/html/rfc8628>
