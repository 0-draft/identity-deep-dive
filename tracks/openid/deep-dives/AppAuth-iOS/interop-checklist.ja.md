# Interop Checklist

- [ ] iOS 17.4 以降で、HTTPS リダイレクトが動作するのは、アプリがリダイレクトホスト向けに `webcredentials` サービスの Associated Domains エンタイトルメントを持ち、AASA ファイルが `webcredentials` の下にアプリを列挙している場合に限られることを確認する。
- [ ] README の記述どおり、`applinks` のみの関連付けでは HTTPS リダイレクトのフローが完了しないことを確認する。
- [ ] iOS 17.4 未満のバージョンでは HTTPS リダイレクトの経路が使われず、カスタム URI スキームのリダイレクトが引き続き動作することを確認する。
- [ ] macOS で、リクエストを構築する前に `OIDRedirectHTTPHandler` を起動し、リクエスト内のリダイレクト URI に実際のポートが含まれることを確認する。
- [ ] macOS で、ループバックリスナーがローカルマシンからのリクエストだけを受け付けることを確認する。
- [ ] 現在のフローに属さない URL を `resumeExternalUserAgentFlowWithURL:error:` に渡してエラーが `OIDErrorCodeURLMismatch` であることを確認し、想定外の state を持つ URL では `OIDErrorCodeInvalidAuthorizationFlow` であることを確認する。
- [ ] `code` のないリダイレクト (#994) を送り、フローがクラッシュせずエラーで失敗することを確認する。
- [ ] トークンレスポンスと登録レスポンスとして JSON 配列を返し (#988)、クラッシュせずエラーになることを確認する。
- [ ] 任意フィールドが欠けたディスカバリー文書 (#983) を使い、例外が発生しないことを確認する。
- [ ] RFC 8414 の任意メタデータを含むディスカバリー文書を使い、どのフィールドが保持されるかを記録する (#380 はオープン中)。
- [ ] PKCE に対応しないサーバーに対して実行し、PKCE なしでリクエストが進むかどうかを記録する。
- [ ] `state` のないログアウトレスポンスを返し、診断メッセージを確認する (#977)。
- [ ] `ASWebAuthenticationSession` をキャンセルし、コールバックが一度だけ呼ばれ、クラッシュしないことを確認する (#985、#917)。
- [ ] `OIDExternalUserAgentIOSCustomBrowser` で、`LSApplicationQueriesSchemes` にないブラウザースキームの場合と、`canOpenURL:` の結果が NO の場合 (#981) を試す。
- [ ] tvOS で、RFC 8628 対応サーバーに対し、デバイス認可エンドポイント、ポーリング、完了ブロックを確認する。
- [ ] `AppAuthCore` だけがアプリ拡張でビルドできることを確認する。
- [ ] CocoaPods から Swift Package Manager に移行した後、2.x のアプリでシリアライズした `OIDAuthState` のデータがまだ読み込めることを確認する。
- [ ] テストで `OIDAuthorizationService` をプロトコルとして使う場合、`OIDFakeAuthorizationService` が iOS と macOS の便利メソッドで代わりに使えることを確認する (#990、#991、#993)。
