# Deep Dive: OAuth Identity and Authorization Chaining Across Domains (draft-ietf-oauth-identity-chaining-17)

> 一言で言うと: 信頼ドメイン A のクライアントが、OAuth 2.0 Token Exchange で自ドメインの認可サーバーから JWT 認可グラントを取得し、それを RFC 7523 のアサーションとして信頼ドメイン B の認可サーバーに提示して、B のリソース用アクセストークンを得る。

## 概要

リクエストは複数の信頼ドメインをまたぐことが多く、各ドメインには独自の OAuth 2.0 認可サーバーがある。経路上のすべてのリソースサーバーは、ユーザーが誰か、何が認可されたか、任意で、以前にどのサーバーが呼び出されたかを知る必要がある（Section 1）。本ドラフトはこの情報を保つことを「チェイニング」と呼ぶ。OAuth 2.0 Token Exchange（RFC 8693）と JWT Profile for OAuth 2.0 Client Authentication and Authorization Grants（RFC 7523）を組み合わせた共通のパターンを定義する。クライアントはまず、トークン交換のプロファイルを通じて、自ドメイン A の認可サーバーから JWT 認可グラントを取得する（Section 2.3）。次にそのグラントをアサーションとしてドメイン B の認可サーバーに提示し、検証を経てアクセストークンの発行を受ける（Section 2.4）。このパターンは、B が A の署名鍵と、A がこのようなグラントを発行する権限を信頼するという信頼関係を前提とする（Section 2.1 のステップ 5）。また、認可サーバーメタデータのパラメーター `identity_chaining_requested_token_types_supported` を 1 つ登録する（Section 3、Section 4.1）。

## 仕組み

```mermaid
sequenceDiagram
    participant C as Client in domain A
    participant ASA as Authorization server A
    participant ASB as Authorization server B
    participant RS as Protected resource in domain B
    C->>C: ドメイン B の認可サーバーを検出する
    C->>ASA: subject_token と resource または audience を含むトークン交換リクエスト
    ASA-->>C: aud が認可サーバー B である JWT 認可グラント
    C->>ASB: grant_type jwt-bearer と assertion を含むアクセストークンリクエスト
    ASB-->>C: アクセストークン
    C->>RS: アクセストークンを用いてアクセスする
```

1. ドメイン A のクライアントは、RFC 9728 のメタデータの `authorization_servers`、静的なマッピングなどの手段で、ドメイン B の認可サーバーを検出する（Section 2.2）。
2. クライアントはドメイン A の認可サーバーに、`subject_token` と、ドメイン B の認可サーバーを示す `resource` または `audience` を含むトークン交換リクエストを送る。どちらか一方が REQUIRED である（Section 2.3.1）。
3. A の認可サーバーはポリシーを適用し、クレームを追加、削除、変更でき（Section 2.3.2、Section 2.5）、`aud` クレームが要求された B の認可サーバーを示さなければならない（MUST）JWT 認可グラントを返す（Section 2.3.3）。
4. クライアントは `grant_type` に `urn:ietf:params:oauth:grant-type:jwt-bearer` を、`assertion` にグラントを指定して、B のトークンエンドポイントに送る（Section 2.4.1）。
5. B の認可サーバーは RFC 7523 の Section 3、3.1 に従ってグラントを検証する。`aud` がトークンエンドポイントまたは issuer 識別子で B を示すことを確認しなければならず（MUST）、サブジェクトを識別できない場合はリクエストを拒否しなければならない（MUST）（Section 2.4.2）。
6. B は RFC 6749 の Section 5.1 のとおりアクセストークンを返し（Section 2.4.3）、クライアントはそれを B の保護リソースで使う。

## ユースケース

- マルチクラウドおよびハイブリッド環境をまたいでユーザーコンテキストを保つ。各ワークロードは元のユーザーと中継サービスを考慮したポリシーを適用する（Appendix A.1）。
- 継続的インテグレーションのシステムが、コミットハッシュやリポジトリなどのビルドの識別情報を、別の認可サーバーが保護する外部リソースに、保管した資格情報を使わずに提示する（Appendix A.2）。
- パートナーのダッシュボードが家庭用機器会社の Camera API を呼び出す。カメラ提供者は、許可されたユーザーがリクエストを認可したことを独立に検証しなければならない（Appendix A.3）。
- 企業のシングルサインオンを API アクセスに拡張する。クライアントは企業の IdP から得た ID Token または SAML アサーションを SaaS の認可サーバー向けのグラントに交換し、対話的なフローを省く（Appendix A.4、A.5）。
- ドメイン A のリソースサーバーまたは認可サーバーがドメイン B に対してクライアントとして動作する。DPoP または相互 TLS による委任された鍵バインディングを含む（Appendix B.1、B.2、B.3）。

## なぜ今重要か

- **Trigger**: ドラフトは最終承認待ちであり、`aud` だけでは JWT 認可グラントとアクセストークンを区別できないというテスト済みの事例が、非規範的な修正案とともにメーリングリストで報告された（`subject.json`）。
- **Source evidence**: `subject.json` の datatracker の状態には "RFC Ed Queue"、"Submitted to IESG for Publication"、"Blocked" が含まれる（資料はこれらの関係を説明していない）。リビジョン -17 の日付は 2026 年 7 月 19 日である。メーリングリストのメッセージは、Keycloak 26.8.2 のテストで、B の issuer を `aud` に持つアクセストークンが jwt-bearer のアサーションとして受け入れられたと報告している。
- **Expected impact**: 文面が変更される場合は非規範的なものになる（Section 2.3.3 の注記と、明示的な型付けに関するセキュリティ考慮事項の段落）。B 側で受信を実装する者は、A が発行する他の JWT とグラントを区別するかどうかを、自分で判断する必要がありうる。

## 変更点

- Spec/document change summary: -17 の Document History は、バッククォートを一貫して使う書式変更、例の整合性の更新、HTTP と JSON の例で `<artwork>` の代わりに `<sourcecode>` を使うことを挙げている。差分では、`aud` と `requested_cnf` の一部から引用符が除かれている。例は具体的な値になった。Figure 3 は ES256 で署名されたグラント、新しい Figure 4 はドメイン A の認可サーバーの JWK の例、Figure 5 はアサーションリクエスト内の同じグラント、Figure 6 は不透明なアクセストークンを含むレスポンスである。図番号は振り直され、図中の "[RFC 8693]" は "[RFC8693]" になった。有効期限は 2026 年 12 月 28 日から 2027 年 1 月 20 日に延びた。差分に規範的な要件の変更は見られない。
- Compatibility or migration concerns: 差分から生じるものはない。報告された `aud` と型付けの懸念は、-17 での変更ではなく、既存の文面が未定のままにしている点に関するものである。

## 技術分析

- Threat model implications:
  - Section 2.3.3 は、`aud` の要件は誤用を減らし、クライアントがアクセストークンを認可グラントとして B に提示することを防ぐためにあると述べる。メーリングリストの報告は、これが成り立つのは、ドメイン A が同じ鍵で署名した、`aud` が B の issuer またはトークンエンドポイントである別の JWT を決して発行しない場合に限られると指摘する。Section 2.4.2 はどちらの値も受け入れるためである。
  - 報告者は、管理者がマッパーで audience を追加するケースを試した。B の Keycloak は、`aud` が B の issuer である `at+jwt` のアクセストークンを jwt-bearer のアサーションとして受け入れ、リンクされたユーザー用のアクセストークンを発行した。その audience を持たないトークンは "Invalid token audience" で拒否された。クライアントが RFC 8707 の `resource` でそのようなトークンを要求する経路は試されていない。これらの結果は 1 通のメッセージに基づき、ここでは再現していない。
  - Section 2.3.3 は、B がグラントをドメイン C のサーバーに提示できないように、`aud` を単一の認可サーバーにすることを推奨する。信頼関係がある場合は複数の値も許される。
  - Section 5.3 は、盗まれたトークンによる横移動を抑えるため、A がクライアントを認証し、そのクライアントが `subject_token` を提示してよいか確認することを推奨する。報告者は、A のトークン交換が迂回される場合はこのポリシーが適用されないと指摘する。
  - Section 5.5 はグラントをベアラートークンとして扱い、短い有効期間、単一使用、クライアント認証を緩和策に挙げる。Section 5.4 は、このフローで B がリフレッシュトークンを発行すべきではない（SHOULD NOT）と述べる。
- Protocol flow implications:
  - B はサブジェクトを識別できなければならない（Section 2.4.2）。Section 2.5 は、サブジェクト識別子の対応付けをトークン交換のステップまたはアサーションのステップのどちらでも行えるとし、クレームの表現は未定義のままにしている。
  - グラントはトークン交換以外の手段で取得してもよいが、Section 2.4 の記述どおりに使わなければならない（Section 2）。
  - Appendix B.3 は、グラントに `requested_cnf` クレームを含め、アクセストークンに一致する `cnf` クレームを含めることによる委任された鍵バインディングを述べる。ドラフトはこれを例として挙げている（"can, for example, be accomplished"）。
- Interop concerns:
  - `resource` と `audience` の両方が送られた場合に、A の認可サーバーがどちらを優先するかは明記されていない（Section 2.3.1）。
  - Section 2.4.2 は `aud` としてトークンエンドポイントと issuer 識別子のどちらも受け入れるため、受信側サーバーの選択が、どの A 発行トークンを受け入れるかに影響する。
  - 報告者は、プロファイルの draft-ietf-oauth-identity-assertion-authz-grant がすでに `typ` に `oauth-id-jag+jwt` を使っていると述べる。本ドラフト自体は `typ` の値を定義していない。

## 未解決の問い

- Section 2.3.3 に、`aud` による保護は A の認可サーバーが同じ audience を持つ他の JWT を発行しないことに依存する、と明記すべきか。これはメーリングリストのメッセージが提案している。資料にはワーキンググループの応答は示されていない。
- セキュリティ考慮事項で明示的な型付け（RFC 8725 の Section 3.11）に触れるべきか。その場合、RFC 8725 を参考文献（informative）に戻す必要がある。メッセージは明示的な型付けの文面が -14 で削除されたと述べるが、-14 の Document History は "Remove some extraneous text from IANA Considerations" とのみ記し、-04 の項目は "Added text to recommend use of explicit typing" と記している。
- 報告者が可能だと認めているように、型付けをプロファイルに任せれば十分か。
- リクエストに `resource` と `audience` の両方が含まれる場合はどうなるか（Section 2.3.1）。
- Section 2.3.3 は `aud` が要求されたサーバーを示すことを求めるが、値を単一にすることは RECOMMENDED にとどまる。B は複数の audience を持つグラントをどう扱うべきか。
- Appendix B.3 の `requested_cnf` は例として挙げられているだけで、本ドキュメントでは定義も登録もされていない。
- 変換されたクレームの形式は明示的に定義されていない（Section 2.5）。そのためドメイン間の相互運用性はドラフトの外での合意に依存する。
- `subject.json` の datatracker の状態には "Blocked" と "RFC Ed Queue" の両方がある。何がブロックされているかは資料に示されていない。

## 実験

- [ ] Lab 1: 1 つの Keycloak インスタンス上の 2 つのレルムで、報告されたテストを再現する。レルム B はレルム A を OIDC の IdP として信頼し、1 つのクライアントで JWT 認可グラントを有効にする。レルム A で B の issuer 用の audience マッパーを追加し、得られたアクセストークンを jwt-bearer のアサーションとして B に提示して、その audience を持たないトークンの結果と比較する。
- [ ] Lab 2: 同じ環境で、A のクライアントが通常のトークンリクエストで `resource`（RFC 8707）を送ることにより、`aud` が B の issuer であるトークンを取得できるか確認する。結果の `typ` ヘッダーと `aud` を記録する。報告者はこの経路を試していない。
- [ ] Lab 3: audience が 2 つ（B と C）のグラントと単一のグラントを発行し、それぞれをもう一方の認可サーバーに再利用する場合と、同一のグラントを 2 回再利用する場合を試す。結果を Section 2.3.3 と Section 5.5 と比較する。

## 出典

- [draft-ietf-oauth-identity-chaining-17](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-chaining/17/)
- [OAUTH-WG: draft-ietf-oauth-identity-chaining-17: aud alone does not tell a grant from an access token for the same audience](https://mailarchive.ietf.org/arch/msg/oauth/nxVqVD0i1aJc2WLCDnlHI49k92c/)
