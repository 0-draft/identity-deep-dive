# Interop Checklist

- [ ] iOS 17.4 以降で、#978 を含むビルド (3.0.0 ではない) を使い、HTTPS リダイレクトが動くのは、アプリがリダイレクトホストに対する `webcredentials` サービスの Associated Domains エンタイトルメントを持ち、AASA ファイルが `webcredentials` にアプリを載せている場合だけであることを確かめる。
- [ ] README のとおり、`applinks` だけの関連付けでは HTTPS リダイレクトのフローが完了しないことを確かめる。
- [ ] iOS 17.4 未満で、HTTPS のリダイレクト URL を使うリクエストが `OIDErrorCodeSafariOpenError` で失敗すること (AppAuth はセッションを始めず、別の方式にも切り替えない) と、カスタム URI スキームのリダイレクトで組み立てたリクエストはそこでも動くことを確かめる。
- [ ] macOS で、リクエストを組み立てる前に `OIDRedirectHTTPHandler` を起動し、リクエスト内のリダイレクト URI に実際のポートが入っていることを確かめる。
- [ ] macOS で、ループバックリスナーがローカルマシンからのリクエストだけを受け付けることを確かめる。
- [ ] リダイレクト URI と一致しない URL を `resumeExternalUserAgentFlowWithURL:error:` に渡して `OIDErrorCodeURLMismatch` になること、待っているフローがないときに渡して `OIDErrorCodeInvalidAuthorizationFlow` になること、`state` が違うレスポンスを返してコールバックが `OIDErrorCodeOAuthAuthorizationClientError` を受け取ることを確かめる。
- [ ] `code` のない code flow のリダイレクトを送り、何が起きるかを記録する。#994 がマージされていないため、今の `master` では `OIDAuthState` のフローが例外を投げる (issue #813)。
- [ ] トークン、登録、デバイス認可のレスポンスとして JSON 配列を返し (#988)、クラッシュせずエラーになることを確かめる (2xx なら `OIDErrorCodeJSONDeserializationError`、4xx なら `OIDErrorCodeServerError`)。
- [ ] 任意の URL フィールドが `null` のディスカバリー文書 (#983) を使い、`nil` として読まれることを確かめる。必須の URL フィールドを `null` にして `OIDErrorCodeInvalidDiscoveryDocument` になることを確かめる。
- [ ] `jwks_uri` のない RFC 8414 のメタデータ文書を使い、#983 の書くとおり今も検証で失敗することを確かめる (nullable への変更は 4.0 の予定)。
- [ ] PKCE に対応しないサーバーに対して実行し、AppAuth が `code_challenge` と `code_verifier` を送り続け、サーバーがそれを無視することを確かめる。AppAuth は `code_challenge_methods_supported` を読まない。
- [ ] `state` のない認可レスポンスやログアウトレスポンスを返し、診断メッセージを確かめる (#977)。
- [ ] `ASWebAuthenticationSession` をキャンセルし、コールバックが一度だけ呼ばれ、クラッシュしないことを確かめる (#985、#917)。
- [ ] `OIDExternalUserAgentIOSCustomBrowser` で、`LSApplicationQueriesSchemes` にないブラウザーのスキームと、`canOpenURL:` が NO を返す場合 (#981) を試す。
- [ ] tvOS で、RFC 8628 対応サーバーに対し、デバイス認可エンドポイント、ポーリング、完了ブロックを確かめる。
- [ ] `AppAuthCore` だけでアプリ拡張がビルドできることを確かめる。
- [ ] CocoaPods から Swift Package Manager に移った後、2.x のアプリでシリアライズした `OIDAuthState` のデータが読み込めることを確かめる。AppAuth はこれを保証すると書いていない。`OIDAuthState.m` のエンコードとデコードのメソッドは 2.0.0 から今の `master` まで変わっていない。
- [ ] テストで `OIDAuthorizationServiceProtocol` を注入する場合、iOS と macOS の便利メソッドで `OIDFakeAuthorizationService` が代わりに使えること (#990、#991、#993) と、#993 の書くとおり `OIDAuthState` は今も本物のクラスメソッドを呼ぶことを確かめる。
