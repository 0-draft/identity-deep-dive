# Deep Dive: draft-ietf-oauth-transaction-tokens

> 一言で言うと: Transaction Token（Txn-Token）は、トラストドメインの Transaction Token Service が発行する短命の署名付き JWT であり、ユーザーまたはワークロードの識別情報と認可コンテキストを呼び出しチェーン全体で保つ。

## これは何か

現代のシステムでは、一つの外部リクエストに応答するために多数の内部ワークロードが呼び出される。どのワークロードも侵害され得るため、なりすまし、パラメーターの改ざん、盗まれたトークンの利用が起こり得る（Section 1）。本ドラフトは Txn-Token を定義する。Txn-Token は短い有効期間を持つ署名付き JWT であり、サブジェクト、絞り込まれたスコープ、リクエストコンテキストを運び、呼び出しチェーン上の各ワークロードが独立に検証する（Section 4、7、9）。トラストドメインごとに論理的に一つの Transaction Token Service（TTS）がトークンを発行する（Section 3、10）。リクエストを HTTP で行う場合、ドラフトは RFC 8693 の OAuth 2.0 Token Exchange プロファイルを必須とする（Section 5.1、11）。ワークロードはトークンを `Authorization` ではなく専用の `Txn-Token` HTTP ヘッダーで渡す（Section 12）。ドラフトは、Txn-Token が認証用の資格情報でも OAuth のアクセストークンでもないと述べている（Section 13.12、13.13）。

## 仕組み

```mermaid
sequenceDiagram
    participant C as External client
    participant E as External endpoint
    participant T as Txn-Token Service
    participant W1 as Internal workload A
    participant W2 as Internal workload B

    C->>E: Call with an access token
    E->>T: Token Exchange request with subject_token, scope, request_context, request_details
    T-->>E: Txn-Token
    E->>W1: Call with Txn-Token header
    W1->>W2: Call with the same Txn-Token
    W2-->>W1: Response
    W1-->>E: Response
    E-->>C: Response
```

1. 外部エンドポイントが、OAuth 2.0 のアクセストークンなど従来の資格情報で呼び出される（Section 8.1）。
2. エンドポイントは TTS にトークン交換リクエストを送る。パラメーターは `grant_type`、`audience`（トラストドメイン名）、`scope`、`requested_token_type`、`subject_token`、`subject_token_type` であり、推奨される `request_context` と `request_details` も付く（Section 11.1）。
3. TTS は要求元を認証し、`subject_token` を検証し、`sub`、`aud`、`exp`、`txn`、`scope`、`rctx`、`tctx` を決定する。そして Txn-Token を `token_type` が `N_A` の `access_token` として返す（Section 11.3、11.4）。
4. エンドポイントは最初の内部ワークロードを呼び出し、トークンを `Txn-Token` ヘッダーで提示する（Section 12.1）。
5. 各ワークロードは署名を検証し、`aud` が自身のトラストドメインを指し有効期限内であることを確認し、外向きの呼び出しではトークンを変更せずに転送する（Section 12.2）。
6. レスポンスは同じチェーンを逆にたどって返る（Section 8.1）。

トランザクションがトラストドメイン内部で始まる場合、起点のワークロードが TTS に認証してトークンを自ら要求する。サブジェクトトークンには、自己署名 JWT または署名なし JSON オブジェクトを使える（Section 8.2、11.2.1、11.2.2）。

## ユースケース

- API ゲートウェイが受信した OAuth アクセストークンを Txn-Token に交換する。内部マイクロサービスはアクセストークンではなく、ユーザー、絞り込まれたスコープ、元のリクエストパラメーターを受け取る（Section 5.1、13.4）。
- スケジュールされたジョブやイベント駆動のワークロードが、自身のために、またはユーザーに代わって、自己署名 JWT をサブジェクトトークンとしてトランザクションを開始する（Section 8.2、11.2.1）。
- 取引系サービスが注文パラメーター（action、ticker、quantity）と計算された顧客属性を `tctx` で渡し、下流サービスがそれらを信頼して使えるようにする（Section 9.2.3）。
- デプロイ環境が TTS の発行ポリシーを設け、ゲートウェイなど一部のワークロードだけが機微なリクエストコンテキストを含むトークンを取得できるようにする（Section 13.10）。
- トランザクションが別のトラストドメインへ続く場合。ドラフトはトークンの再利用ではなく、OAuth Identity and Authorization Chaining Across Domains の利用を示している（Section 14）。

## なぜ今重要か

- **Trigger**: リビジョン 11 に対する 3 回目の WG Last Call が 2026 年 8 月 4 日に始まり、WG の状態は 8 月 21 日に "WG Consensus: Waiting for Write-Up" に移った（Datatracker の履歴）。このトラックの候補メモはエラーコードと IANA に関するシェパードの指摘に触れているが、Datatracker にはこのドラフトのシェパードライトアップがない（2026 年 12 月 16 日に確認）。下の論点は、このページが -11 を読んで挙げたものである。
- **Source evidence**: Datatracker の状態は "Active"、"I-D Exists"、"WG Consensus: Waiting for Write-Up" である。ドラフトは Standards Track で、最後の発行は 2026 年 7 月 30 日（リビジョン 11、有効期限は 2027 年 1 月 31 日）である。これより新しいリビジョンはない。
- **Expected impact**: これは見通しであり、ドラフトに書かれていることではない。ドラフトが公開されれば、ワークロードアイデンティティやゼロトラストの実装者は、トラストドメイン内で識別情報とコンテキストを運ぶ単一のプロファイルを得る。実装者は `txntoken+jwt` タイプ、三つの新しいトークンタイプ URN、新しいクレーム `req_wl`、`tctx`、`rctx`、二つの新しいリクエストパラメーター、新しい HTTP ヘッダーに対応する必要がある。未解決の論点による変更は、これらの実装者に及ぶ。

## 変更点

リビジョン 11 には、リビジョン 10 からの実質的な変更はない。公開アーカイブの 2 つのテキストの差分に現れるのは、日付が 2026 年 7 月 29 日から 7 月 30 日に、有効期限が 2027 年 1 月 30 日から 1 月 31 日に変わったこと、リビジョン番号、目次、そして Document History だけである。履歴では、2 つあった "Since Draft 08" の見出しの 2 つ目が "Since Draft 09" になり、「Fixed typo in document history」という "Since Draft 10" の項目が加わった。

ワイヤーフォーマット、要件レベル、IANA 登録の変更はなく、リビジョン 10 と 11 の間に互換性や移行上の懸念はない。累積の履歴には、古いリビジョンの読者が知っておくべき過去の変更が載っている。公開アーカイブの各リビジョンを比べると、リビジョン 09 で `request_context`、`request_details`、`tctx`、`rctx` が OPTIONAL から RECOMMENDED になり、rctx 固有のクレーム（`req_ip`、`authn`）が削除され、署名鍵が事前に決まっていない場合に `iss` を使わなければならない（MUST）という規則がなくなった。リビジョン 07 で `purp` クレームが `scope` に、リビジョン 04 で `azd` が `tctx` に改名された。Document History はこれらを "Since Draft 08"、"Since Draft 07"、"Since Draft 06"、"Since Draft 04" の下に載せており、見出しの番号が変更の入ったリビジョンと一致するとは限らない。

## 技術分析

**脅威モデル。** ドラフトは、侵害されたワークロード、なりすまし、パラメーターの改変、アクセストークンの窃取を挙げている（Section 1）。対策は、短い有効期間と単一トランザクションへの紐付け（Section 6、7）、署名されたコンテキスト（Section 7）、絞り込んだスコープ（Section 4.1、13.6）、そして Txn-Token に受信したアクセストークンを含めてはならない（MUST NOT）という規則である（Section 13.4）。ドラフトは、トークン自体はリプレイを防がないと述べている（Section 13.1）。`txn` 値による任意の単回利用チェックを提示するが、ワークロードのインスタンス間で状態を共有しない場合は現実的でないことがあるとも述べている（Section 13.2）。Section 13.9 と Section 11.5 は不正な TTS のリスクを扱い、Section 13.7 は信頼できる構成情報源からの TTS 探索を扱う。

**プロトコルフロー。** リクエストは OAuth のトークンエンドポイントへの RFC 8693 トークン交換である（Section 11.1）。`subject_token_type` には、リフレッシュトークンを除く RFC 8693 の任意のタイプ、`urn:ietf:params:oauth:token-type:self_signed`、`urn:ietf:params:oauth:token-type:unsigned_json`、またはカスタム URN を使える（Section 11.2）。自己署名 JWT には `iss`、`sub`、`aud`（TTS の識別子）、`iat`、`exp` が必要である（Section 11.2.1）。署名なし JSON オブジェクトに必要なのは `sub` だけである（Section 11.2.2）。`rctx` と `tctx` の内容については TTS が権威を持つ（Section 11.3）。レスポンスは `issued_token_type` に `urn:ietf:params:oauth:token-type:txn_token` を持ち、リフレッシュトークンを含んではならない（Section 11.4）。

**トークンフォーマット。** JWT ヘッダーの `typ` は `txntoken+jwt` でなければならない（Section 9.1）。必須のボディクレームは `iat`、`aud`、`exp`、`txn`、`sub`、`scope`、`req_wl` である。`iss` は任意で、`tctx` と `rctx` は推奨である（Section 9.2）。受信者は理解できないクレームを無視しなければならない（Section 9.2）。

**置換トークン。** Txn-Token を `subject_token` として受け取った TTS は、置換トークンを発行できる。許可される動作を広げること、`txn`、`sub`、`aud` を変更すること、期限切れのトークンを置換することはできず、呼び出しチェーンを維持しなければならない（Section 13.15）。呼び出しチェーンを維持する仕組みは対象外である。

**相互運用性への影響。**

- Section 12.2 の検証項目は署名、`aud`、有効期限である。Section 9.1 が `txntoken+jwt` であることを要求する `typ` の確認は含まれていない。-11 で `typ` が出てくるのは Section 9.1 だけである。
- `iss` は任意であるため、検証者は署名鍵を見つける別の手段が必要である（Section 9.2、13.16）。
- 認可ポリシーは複数の箇所で対象外とされており（Section 11.3、12.2、13.10）、認可動作の相互運用性はデプロイ環境間の合意に依存する。
- エラーレスポンスは RFC 6749 Section 5.2 に従う（Section 11.4）。ドラフトは Txn-Token 固有のエラーコードを定義していない。

## 未解決の問い

- ドラフトは独自のエラーコードを定義していない。Section 11.4 は RFC 6749 Section 5.2 を参照する。Section 13.14 は、`subject_token` のスコープを判定できないリクエストを TTS が拒否しなければならない（MUST）と述べ、Section 13.6 は、要求されたスコープが `subject_token` のスコープ以下であることを TTS が保証しなければならない（MUST）と述べる。クライアントがどのエラーを受け取るかは書かれていない。
- IANA Considerations（Section 16）は `tctx` と `rctx` をクレームとして登録するが、Section 9.2 で必須とされる `req_wl` は登録しない。他の必須クレームは IANA の JWT Claims レジストリに登録済みで、`iat`、`aud`、`exp`、`sub` は RFC 7519、`txn` は RFC 8417、`scope` は RFC 8693 による（レジストリの更新日は 2026 年 12 月 10 日）。`req_wl` はレジストリにも Section 16.2 にもなく、意図的かどうかはドラフトに書かれていない。同様に、Section 16 はリクエストパラメーター `request_context` と `request_details`（Section 11.1）を OAuth Parameters レジストリに登録しておらず、現在のレジストリにもない（レジストリの更新日は 2026 年 11 月 10 日）。また Section 16.4 は `[IANA.HTTP.FieldNames]` の参照タイトルを "HTTP Authentication Schemes" としており、誤りと思われる。
- 相互参照に不整合がある。Section 9.2 の `tctx` の項目は Request Context である Section 9.2.2 を指し、`rctx` の項目は Transaction Context である Section 9.2.3 を指している。Section 13.3 には、Section 11.2 への参照で閉じられていない括弧がある。
- "Since Draft 08" の履歴項目には、`req_wl` で複数のワークロードをどう表すかを明確にしたとある（issue #331）。リビジョン 08 は `req_wl` にカンマ区切りで複数のワークロード識別子を入れることを認めていた。リビジョン 09 はこの記述を削除し、-11 の Section 9.2 は `req_wl` を「Txn-Token を要求したワークロードを識別する文字列値」としか定義していない。一つの値で複数のワークロードを示せるかどうかは、もう書かれていない。
- Section 13.15 は置換トークンで呼び出しチェーンを維持することを要求するが、そのためのクレームも仕組みも定義されていない。
- リプレイ対策は任意の単回利用チェックに委ねられている（Section 13.2）。状態を共有しないデプロイ環境で同等の保護をどう得るかは、ドラフトに書かれていない。
- Section 13.6 は、要求されたスコープが元の `subject_token` のスコープ以下でなければならない（MUST）と述べ、Section 9.2.1 は、スコープ値が外部のスコープと意味の上で異なってよいと述べる。TTS がこの二つをどう比較するかは規定されていない。
- Section 13.5 の題名は "Subject Token Types" だが、内容はセキュリティ上の考慮というより説明文に読める。
- Section 17.1 は RFC 9068、RFC 9111、RFC 9651 を規範的参照に挙げているが、-11 の本文はどれも引用していない。いずれも自身の参照項目にしか現れない。

## 実験

- [ ] RFC 8693 の実装の上に最小の TTS を立てる。アクセストークンを `subject_token` としてリクエストを送り、レスポンスの `token_type` が `N_A` で、`issued_token_type` の URN があり、`refresh_token` がないことを確認する（Section 11.1、11.4）。
- [ ] 各サブジェクトトークンタイプ（アクセストークン、`self_signed`、`unsigned_json`、リフレッシュトークン、未知の URN）を送り、TTS がどれを受け付け、どのエラーを返すかを記録する（Section 11.2、13.3、13.14）。
- [ ] Txn-Token を `Txn-Token` ヘッダーで三つのワークロードに通す。さらに、期限切れのトークン、誤った `aud`、誤った `typ`、`Authorization: Bearer` で送ったトークンを試し、各ワークロードがどれを拒否するかを確認する（Section 9.1、12.1、12.2）。
- [ ] 一つの Txn-Token を、`txn` の共有ストアがある場合とない場合で、ワークロードの二つのインスタンスに再送し、Section 13.2 の単回利用チェックがどの程度有効かを確認する。

## 情報源

- <https://datatracker.ietf.org/doc/draft-ietf-oauth-transaction-tokens/11/>
- <https://github.com/oauth-wg/oauth-transaction-tokens>
