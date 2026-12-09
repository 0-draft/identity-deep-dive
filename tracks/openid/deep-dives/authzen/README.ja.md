# Deep Dive: openid/authzen

> 一言で言うと: OpenID AuthZEN のリポジトリは、Authorization API 1.0、その上に構築されるドラフトプロファイル（COAZ、アクセス要求と承認、義務、OAuth トークン発行）、相互運用ハーネスを収めており、仕様本文が急速に変化している。

## これは何か

このリポジトリは OpenID AuthZEN ワーキンググループの成果物を収めている。中核は AuthZEN の認可 API であり、`api/authorization-api-1_0.md` に markdown として版管理され、GitHub のワークフローで HTML にレンダリングされる。その周辺に、この API を再利用するドラフト文書がある。COAZ は他のプロトコル（MCP など）の情報モデルを AuthZEN のリクエストに写像する。Access Request and Approval Profile は拒否の扱いを承認ワークフローで行う。Obligations Core は決定に必須のアクションを付与できるようにする。OAuth 系のプロファイルは認可サーバーのトークン発行の判断を外部化する。この深掘りのために用意された資料は README と最近のプルリクエストのタイトルだけであり、仕様本文そのものは読んでいない。以下で各文書の内容として述べることは README の短い説明に基づいており、それ以上の詳細は未検証として扱う。

## 仕組み

README にはプロトコルのフローが書かれていない。以下の図は、README が述べる文書間の関係だけを示すものであり、メッセージ形式ではない。

```mermaid
flowchart TD
    API[Authorization API 1.0]
    IANA[IANA registries draft]
    COAZ[COAZ framework]
    MCP[COAZ-MCP binding]
    ARAP[Access Request and Approval Profile]
    AROP[Access Request OAuth Profile]
    OBL[Obligations Core]
    STD[Standard Types Profile]
    ISS[OAuth Token Issuance Profile]
    TX[Token Exchange Binding]
    CLM[Authorization Claims Profile]
    IANA --> API
    COAZ --> API
    MCP --> COAZ
    ARAP --> API
    AROP --> ARAP
    OBL --> API
    STD --> OBL
    ISS --> API
    TX --> ISS
    CLM --> API
```

1. Authorization API が基盤である。README によれば、IANA registries ドラフトはこの API に必要なレジストリ、すなわち "AuthZEN" レジストリグループ、PDP Metadata レジストリ、`authzen-configuration` well-known URI、`authzen` URN サブ名前空間を確立する。
2. COAZ はプロトコル中立とされる。COAZ-MCP は MCP 向けのバインディングであり、MCP の JSON-RPC メッセージを Authorization API のリクエストへ写像する方法を定める。
3. Access Request and Approval Profile は拒否に対する承認ワークフローを定める。補完するプロファイルとして、リクエストカタログ、一括リクエスト、コールバック通知、アクター委任がある。OAuth バインディングでは、承認されたリクエストは発行されたアクセストークンとして完了し、Deferred Token Response、CIBA、Transaction Authorization Challenge のいずれかを使う。
4. Obligations Core は、PDP が機械可読の必須の義務を決定に付与できるようにする。PEP は `supported_mandatory_extensions` によってオプトインし、処理はフェイルクローズである。Standard Types Profile は `step-up`、`notification`、`session_termination` を定める。
5. OAuth Token Issuance Profile は認可サーバーのトークン発行の判断を外部化し、応答が発行内容を形作れるようにする。Token Exchange Binding と Authorization Claims Profile（Resource Search から得る `groups`、`roles`、`entitlements` の各クレーム）はこれを土台とする。

## ユースケース

- 外部の PDP に各 JSON-RPC 呼び出し（たとえばツール呼び出しや `completion/complete`）を判断させたい MCP サーバーやゲートウェイが、COAZ-MCP の写像を使う。
- トークンを発行するか、何を含めてよいかを PDP に問い合わせる認可サーバーが、OAuth Token Issuance Profile またはその Token Exchange Binding を使う。
- PEP が拒否を受け取り、ユーザーを承認ワークフローへ誘導するアプリケーションが、Access Request and Approval Profile を使う。OAuth バインディングでは結果がアクセストークンになる。
- ステップアップ認証やセッション終了など、PDP が付与した義務を履行しなければならない PEP が、Obligations Core と Standard Types Profile を使う。
- 相互運用ハーネスの Todo アプリケーションのシナリオで PDP や PEP を試験するベンダー。

## 今なぜ重要か

- **Trigger**: 1 日のうちに 2 件の PR（#810、#815）がマージされた。このワーキンググループの成果物には 22 件のオープン PR があり、仕様本文が動いている。
- **Source evidence**: 最近のプルリクエスト一覧に、マージ済みの #810 "COAZ framework: for_each fan-out for evaluations entries" と #815 "Token issuance: let a per-type binding supply cell evaluations and decomposition" がある。オープンの PR には、COAZ-MCP の #735、#734、#813、#790 "Authorization 1.0 Errata 1 Working PR"、PDP メタデータが利用できない場合を扱う #818、#802 "Add the AuthZEN Extensibility Model draft"、#608 "Add Subject-Side Access Challenge Profile (S-ARAP), Draft 00" がある。
- **Expected impact**: COAZ、トークン発行、ARAP の実装者は本文が変わることを前提にすべきであり、1.0 API には errata の流れがある。資料にはタイトルしかないため、各 PR の影響は分からない。

## 変更点

- Spec/document change summary: 資料に差分はない。タイトルによれば、#810 は COAZ framework の `evaluations` エントリーに `for_each` のファンアウトを加え、#815 はトークン発行で型ごとのバインディングがセル評価と分解を供給できるようにする。同じくマージ済みのものとして、COAZ-MCP で `completion/complete` の id 式から内側の `$` を除く #817、認証レビューによる仕様の明確化を行う #792、Obligations プロファイルを拡張と、その拡張のプロファイルの 2 つに分割する #697、IANA 登録向け IETF 仕様の初版を加える #801、Access Request OAuth Profile で採択された DTR ドラフトと書き直された transaction challenge バインディングに追随する #798 がある。これらが規範的な変更かどうかは示されていない。
- Compatibility or migration concerns: 資料には書かれていない。Obligations の分割（#697）と transaction challenge バインディングの書き直し（#798）は構造的な変更に見える。COAZ-MCP の既定写像の PR（#735）は "MCP 2026-07-28" を対象としており、写像が特定の MCP リビジョンに結び付く。以前の本文を使う実装者は文書の差分を確認すべきである。

## 技術分析

- Threat model implications: README によれば Obligations Core の処理はフェイルクローズであり、PEP はオプトインと交渉によって義務の履行を約束する。義務を無視する PEP を PDP がどう検出するかは README に書かれていない。オープンの #759 は ARAP に繰り返される不可逆なアクションのセキュリティ上の考慮事項を加え、#756 はアクターの束縛と比較を扱う。そのため、アクターと承認スコープは活発にセキュリティ検討されている領域である。詳細は資料にない。
- Protocol flow implications: アクセス要求プロファイルの OAuth バインディングでは、承認は再評価ではなく発行されたトークンとして完了する。トークン発行プロファイルでは PDP の決定応答が発行内容を形作る。どちらも、トークンの内容に対する信頼を PDP の応答に移す。ワイヤ形式は資料にない。
- Interop concerns: 文書は文書ごとのビルドマトリクスでレンダリングされ、失敗した文書はジョブ名に示される。相互運用ハーネスには現在、TypeScript のバックエンドと React のフロントエンドを持つ Todo アプリケーションの 1 シナリオしかない。README はこのシナリオがいずれかのプロファイルを対象にするとは述べていない。

## 未解決の問い

- #810 と #815 は具体的に何を変え、以前のドラフトと互換性があるか。資料にはタイトルしかない。
- 1.0 Errata 1 の作業用 PR（#790）は、すでにマージされた errata の PR（#792、#653）とどう関係するか。資料には書かれていない。
- Extensibility Model ドラフト（#802）は、Obligations Core の `supported_mandatory_extensions` や ARAP の再帰的な拡張規則（#753）の働きを変えるか。タイトルのみで分からない。
- COAZ-MCP には、既定写像（#735）、ツール `_meta` 内の写像（#734）、一覧結果のフィルタリング（#813）の 3 件のオープン PR がある。どれがマージされ、既存の写像を変えるものはあるか。
- README は、"Draft" という表記以外に、どの文書が採択済みのワーキンググループドラフトで、どれが個人の提案かを述べていない。

## 実験

- [ ] Lab 1: README の手順で `kramdown-rfc2629` と `xml2rfc` を使い文書を 1 つローカルでビルドし、#810 の前後で `profiles/authzen-coaz-framework-1_0.md` のレンダリング結果を比較して `for_each` の変更を確認する。
- [ ] Lab 2: COAZ-MCP バインディングを使って `completion/complete` のサンプルリクエストを AuthZEN のリクエストへ写像し、id 式を #817 以前の版と照合する。
- [ ] Lab 3: PDP に対して Todo の相互運用シナリオを実行し、そのシナリオがドラフトプロファイルのどれを（あれば）使うかを記録する。

## 出典

- <https://github.com/openid/authzen>
- <https://openid.github.io/authzen>
- <https://authzen-interop.net>
