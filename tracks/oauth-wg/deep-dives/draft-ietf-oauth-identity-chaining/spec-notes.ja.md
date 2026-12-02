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

ドラフトは参考情報の文献（informative）を挙げていない。-13 までは、Section 4.2（Media Types）の明示的な型付けの文面が引く RFC 8725、RFC 2046、RFC 6838 を規範的参考文献に、IANA.media-types（-06 より前の名前は IANA.MediaTypes）を参考情報の文献に挙げていた。-14 はこの節と 4 つの文献をすべて削除した。2026 年 12 月 1 日のメーリングリストのメッセージは、RFC 8725（Section 3.11、明示的な型付け）を informative な参考文献として戻すことを提案している。

## 主な変更

2026 年 7 月 19 日付のリビジョン -17 の -16 との比較:

- Document History は、バッククォートを一貫して使う書式変更、例の整合性の更新、HTTP と JSON の例で `<artwork>` の代わりに `<sourcecode>` を使うことを挙げている。
- 例は具体的な値になった。ヘッダーが `alg` と `kid` だけの ES256 の JWT 認可グラント（Figure 3 のトークン交換レスポンスが運ぶ。`typ` が `JWT` の HS256 の例を置き換えた）、ドメイン A の認可サーバーの JWK の例（新しい Figure 4）、アサーションリクエスト内の同じグラント（Figure 5）、JWT ではなく不透明なアクセストークンを返すレスポンス（Figure 6）である。Figure 3 の署名は Figure 4 の鍵で検証できる（グラントのヘッダーとペイロードに対する ES256 署名を、Figure 4 の P-256 鍵で検証して確認した）。
- 本文の `aud`、`requested_cnf`、`cnf` から引用符が外れた。
- 図番号が振り直され（Figure 4 以降が 1 つずれる）、図中の "[RFC 8693]" と "[RFC 7523]" から空白が除かれた。
- 有効期限は 2026 年 12 月 28 日から 2027 年 1 月 20 日に延びた。
- 規範的な要件は変わっていない。引用符と改行を無視すれば、BCP 14 のキーワードを含む文は -16 と -17 ですべて同じである（-16 と -17 のテキスト版の行をつなぎ、引用符を除いて文に分け、大文字の BCP 14 キーワードを含む文をすべて比べて確認した。違いは Document History だけだった）。

## 影響分析

- Upstream: ドメイン A のトークン交換は RFC 8693、ドメイン B のアサーショングラントは RFC 7523 に依存する。リソースと issuer の扱いは RFC 8707 と RFC 8414、検出は RFC 9728、クライアント認証と送信者制約は RFC 9700 に依存する。Section 5.4 は、リフレッシュトークンに関する助言について RFC 7521 の Section 4.1 を引用する。
- Downstream: ドラフトは "OAuth Authorization Server Metadata" レジストリに `identity_chaining_requested_token_types_supported` を登録する（Section 3、Section 4.1）。draft-ietf-oauth-identity-assertion-authz-grant（-06、2026 年 10 月 31 日）は本ドラフトのプロファイルであり（同ドラフトの Section 1）、メーリングリストのメッセージのとおり、グラントの `typ` に `oauth-id-jag+jwt` を求める（Section 3.1）。
- Compatibility: -17 は規範的な要件を変更しない。報告された懸念は、Section 2.4.2 が `aud` としてトークンエンドポイントと issuer のどちらも受け入れるため、ドメイン A がその audience を持つ他の JWT を発行する環境では、それらがグラントとして受け入れられうる点である。メッセージが提案する修正は、非規範的な文面のみである。RFC 10070（2026 年 11 月）は RFC 7523 を更新するが、認可グラントについては両方の値を残している。認可サーバーは "MAY be identified by either its issuer identifier or its token endpoint URL" とある（RFC 10070 の Section 4）。
