# Deep Dive: openid/authzen

> 一言で言うと: OpenID AuthZEN のリポジトリには、Authorization API 1.0（2026 年 1 月から OpenID Final Specification。errata は別ブランチに集めている）、その上に作られたドラフトプロファイル群（COAZ、アクセス要求と承認、義務、OAuth トークン発行）、相互運用ハーネスがある。2026 年 12 月 3 日にマージされた #810 と #815 は、COAZ framework とトークン発行プロファイルに規範的な記述を加えた。

## これは何か

このリポジトリ（コミット `8144cbd`、2026 年 12 月 7 日）には OpenID AuthZEN ワーキンググループの成果物がある。中心は Authorization API で、`api/authorization-api-1_0.md` に markdown で管理され、`.github/workflows/jekyll-gh-pages.yml` が HTML にする。OpenID Foundation は 2026 年 1 月 12 日、会員投票で Authorization API 1.0 が OpenID Final Specification として承認されたと告知した。Final Specification は「これ以上改訂されない」。1.0 への修正は `authorization-1-0-errata` ブランチに入る。#790 "Authorization 1.0 Errata 1 Working PR" は、ワーキンググループが errata 版の公開に合意した時点でこのブランチを `main` にマージする。

API の周りには、どれも "Draft 1" と題したドラフト文書がある。

- COAZ Framework と、その MCP 向けバインディング COAZ-MCP（`profiles/authzen-coaz-framework-1_0.md`、`profiles/authzen-coaz-mcp-binding-1_0.md`）。
- Access Request and Approval Profile（ARAP）と、Catalog、Bulk、Callback、Actor の補助プロファイル、そして Access Request OAuth Profile（AROP）。
- Obligations Core と Standard Types Profile。#697 が 1 つの Obligations プロファイルを分割してできた。
- OAuth 2.0 Token Issuance Profile、その Token Exchange Binding、Authorization Claims Profile（`profiles/authzen-oauth/`）。
- `api/draft-tulshibagwale-authzen-registries.md`。API に必要な IANA レジストリを作る IETF の Internet-Draft（`-00`）。

OpenID Foundation の AuthZEN の仕様ページは、COAZ Framework 1.0、COAZ-MCP Binding 1.0、ARAP 1.0、"AuthZEN Profile for Obligations 1.0"（#697 以前の名前）を Working Group Draft として載せている。ほかのドラフトはリポジトリにはあるが、このページには載っていない。

## 仕組み

図は、各文書の本文から読み取った「どの文書がどの文書の上に作られているか」を示す。メッセージの流れではない。

```mermaid
flowchart LR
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

1. 土台は Authorization API。registries ドラフトは、"AuthZEN" レジストリグループ、PDP Metadata レジストリ、`authzen-configuration` well-known URI、`authzen` URN サブ名前空間を作る。
2. COAZ はプロトコル中立のフレームワークで、宣言的な写像によって操作の入力を AuthZEN のリクエストに投影する。個々のプロトコル向けのバインディングが、フレームワークの適合要件を満たす。COAZ-MCP は MCP の JSON-RPC メッセージ向けのバインディングで、メソッドごとの既定写像（`completion/complete` を含む）と未知のメソッドの規則を持つ。
3. ARAP は、拒否されたが要求可能な決定に対して、PEP がアクセス要求を出せるようにする。完了モードは `reevaluate` の 1 つだけで、実施時も PDP が判断を持ち続ける。AROP はその下流のプロファイルで、トークン発行による完了モードを足す。承認は発行されたアクセストークンとして完了し、待ちは Deferred Token Response、CIBA、Transaction Authorization Challenge のどれかで運ぶ。AROP は、完了モードを承認ごとに選び、2 つを混在させてもよい（MAY）としている。
4. Obligations Core は `obligations` メンバーを理解必須（mandatory-to-understand）と定める。PDP が義務を返すのは、リクエストの `context` の `supported_mandatory_extensions` に `obligations` を載せた PEP に対してだけである。ポリシーが義務を要求するのに PEP がオプトインしていなければ、PDP は義務なしの DENY を返す。Standard Types Profile は `step-up`、`notification`、`session_termination` を定める。
5. Token Issuance Profile は、認可サーバーのトークン発行の判断を外に出し、決定の応答で発行内容を決められるようにする。Token Exchange Binding はこれを OAuth 2.0 Token Exchange（RFC 8693）に当てはめ、gate tuple と scope tuple を使う。Authorization Claims Profile は Resource Search をプロファイルして `groups`、`roles`、`entitlements` を埋める。この文書は Token Issuance Profile から「独立している」と述べ、それを前提にしない。用語だけは借りている。

## ユースケース

- 各 JSON-RPC 呼び出し（ツール呼び出しや `completion/complete` など）を外部の PDP に判断させたい MCP サーバーやゲートウェイが、COAZ-MCP の写像を使う。
- トークンを発行するか、何を含めてよいかを PDP に問い合わせる認可サーバーが、Token Issuance Profile か Token Exchange Binding を使う。
- PEP が要求可能な拒否を受け取り、ユーザーを承認ワークフローに回すアプリケーションが ARAP を使う。AROP なら結果はアクセストークンになる。
- ステップアップ認証やセッション終了などの義務にオプトインする PEP が、Obligations Core と Standard Types Profile を使う。
- 相互運用ハーネス（Todo アプリ、API ゲートウェイ、IdP、検索デモ）で PDP や PEP を試すベンダー。

## 今なぜ重要か

- **Trigger**: #810 と #815 が 2026 年 12 月 3 日、1 分もあけずにマージされた。2026 年 12 月 9 日時点でオープンな PR は 21 件。
- **Source evidence**: #810 は COAZ framework の `evaluations` エントリーに任意の `for_each` メンバーを加える（新しい小節 "Fan-Out"、+142/-5 行）。#815 は Token Issuance Profile に MAY と MUST の記述を加える（+17/-1）。#817（2026 年 12 月 7 日）は COAZ-MCP の `completion/complete` の id 式を直す。2026 年 12 月 9 日時点のオープン: COAZ-MCP の #735、#734、#813、#790（errata 版）、#818（PDP メタデータがない場合の errata）、#802（Extensibility Model ドラフト）、#608（Subject-Side Access Challenge Profile）。
- **Expected impact**: COAZ のバインディングとトークン発行の実装者には、新しい規範的な記述が入った。1.0 API の実装者は errata ブランチを見ておくとよい。そこにある #792 は、いくつかの SHOULD を MUST にしている。

## 変更点

- Spec/document change summary:
  - #810（COAZ framework）: `evaluations` のエントリーは `for_each` を持ってよい（MAY）。これは式で、リストか absent を返さなければならない（MUST）。PEP はエントリーを要素ごとに順に繰り返し、要素を `item` に束縛する。そのため、各決定の位置がどの要素に対するものかを示す。バインディングは `for_each` を許すかどうかを明記する。許すなら、評価数の上限を決めるか、PEP に上限を設定させなければならない（MUST）。上限を超えること、評価が 1 つもできないことは写像エラーになる。PR 本文によれば、きっかけは COAZ-MCP の `subscriptions/listen`（#735）と、リストを値に持つ RAR の `authorization_details`。COAZ-MCP はまだ `for_each` を許していない。
  - #815（Token Issuance）: ある authorization details の型のバインディングは、セルごとに作る評価を置き換えてよい（MAY）。多重度を型固有のメンバーに持つ型なら、独自の分解、再構成、構造チェックを定めてよい（MAY）。gate tuple、バッチの上限、権限を広げない規則はそのまま適用され、バインディングの再構成は PDP が拒否したものを返してはならない（MUST NOT）。
  - #817（COAZ-MCP）: `completion/complete` の既定写像で、式の内側の `$params.ref.name` と `$params.ref.uri` を `params.ref.name` と `params.ref.uri` にした。
  - #697（2026 年 11 月 19 日）: `authzen-obligations-profile-1_0.md` を Obligations Core と Standard Types Profile に置き換えた。PR 本文は挙動の変更を明記している。以前は、義務を実施すると表明していない PEP にも PDP が義務を返せた。今はオプトインした PEP だけが受け取る。
  - #801（2026 年 11 月 6 日）: IANA registries の Internet-Draft を追加。
  - #798（2026 年 11 月 4 日）: AROP を `draft-ietf-oauth-deferred-token-response-01`（`draft-gerber-oauth-deferred-token-response-00` から WG 採択）と Transaction Authorization Challenge -01 に合わせた。後者は独自のエンドポイントをやめ、DTR で待つトークンエンドポイントのグラントに変わった。
  - errata ブランチにあり、まだ `main` にないもの: #653（2026 年 10 月 29 日）は `supported_capabilities` を `capabilities` に直すなどの小さな修正。#792（2026 年 12 月 3 日）は認定シナリオのレビューから出た 10 件の変更で、変更されたページトークンにはエラーを返さなければならない（SHOULD から MUST へ）、PDP は `limit` より多い結果を返してはならない、`type`、`id`、`name` は空であってはならない、などを含む。
- Compatibility or migration concerns: #697 は、オプトインしていない PEP に対する PDP の挙動を変える。#798 は transaction challenge のエンドポイント用パラメータ（`transaction_authorization_endpoint`、`transaction_authorization_id`、`authorization_uri`）をバインディングから外した。`main` の COAZ-MCP は MCP をリビジョン指定なしで引用している。オープンの #735 は対象を MCP 2026-07-28 にし、その版で削除されたメソッドの写像を旧バージョン向けの節に移す。

## 技術分析

- Threat model implications: Obligations Core は、義務を無視する PEP を PDP に見つけさせる作りではない。そうならないようにしている。オプトインがなければ PDP は義務なしの DENY を返し、`supported_mandatory_extensions` を理解しない PDP は義務を出さない。このオプトインは決定に関わるので、認証してリクエストに束縛しなければならない（MUST）。`for_each` ではリストの長さを呼び出し側が決められるので、バインディングは上限を決めなければならない。オープンの #759（issue #737 向け）は、承認の範囲内で取り消せない操作を繰り返す場合のセキュリティ上の考慮を足す。オープンの #756（issue #744 向け）は、アクターを Subject に残し、承認スコープの照合で比較されるようにする。
- Protocol flow implications: AROP のトークン発行による完了では、発行されたアクセストークンが決定そのものを表し、判断は発行時に行われる。トークンの有効期間は、記録された承認の期限を超えてはならない（MUST NOT）。Token Issuance Profile では PDP の応答が発行内容を決め、AS は検証していない型固有の構造をトークンに入れてはならない（MUST NOT）。
- Interop concerns: 文書はマトリクスのジョブで 1 つずつビルドされるので、1 つが失敗してもほかは止まらない。マトリクスは `profiles/authzen-mcp-profile-1_0.md` も公開している。これは COAZ-MCP と同じ題名の、置き換え先を指すだけの廃止済みドラフトで、README には載っていない。README は相互運用ハーネスに「シナリオは 1 つ」（Todo）と書くが、`interop/` には API ゲートウェイ、IdP、検索デモのハーネスもある。

## 未解決の問い

- COAZ-MCP は `subscriptions/listen` に `for_each` を許すか。許すなら上限はいくつか。
- ワーキンググループはいつ 1.0 の errata 版（#790）を出すか。#818 は、PEP だけに関わる自分の変更を errata として扱うか、後の版に回すかを決めていない。
- #802 がマージされたら、ARAP は #753 の提案どおり再帰的な拡張規則を採るか。#753 は #751 の上に積まれ、Extensibility Model を引用しているが、その文書は今は #802 にある。
- #735、#734、#813 のどれが入るか。#734 は宣言された写像の置き場を `inputSchema`（`x-authzen-mapping`）からツールの `_meta` に移すので、既存の宣言された写像の場所が変わる。
- Token Issuance、AROP、Authorization Claims のドラフトは OpenID Foundation のページに Working Group Draft として載るか。

## 実験

- [ ] Lab 1: `profiles/authzen-coaz-framework-1_0.md` を `kramdown-rfc2629` と `xml2rfc` で `cd16cd1`（#810 の前）と `ed90977`（後）でビルドし、"Fan-Out" の小節と節番号を比べる。
- [ ] Lab 2: `completion/complete` のサンプルリクエストを、#817 の前と後の COAZ-MCP 既定写像で CEL の評価器にかけ、どちらの式が評価できるかを見る。
- [ ] Lab 3: PDP に対して Todo の相互運用シナリオを実行し、どのドラフトプロファイルを（あれば）使うかを記録する。

どの Lab もまだ実行していない。`hands-on-log.md` は空。

## 出典

- <https://github.com/openid/authzen>（コミット `8144cbd`）
- <https://openid.github.io/authzen>
- <https://openid.net/authorization-api-1-0-final-specification-approved/>
- <https://openid.net/wg/authzen/specifications/>
- <https://github.com/openid/authzen/pull/810>
- <https://github.com/openid/authzen/pull/815>
- <https://github.com/openid/authzen/pull/817>
- <https://github.com/openid/authzen/pull/697>
- <https://github.com/openid/authzen/pull/798>
- <https://github.com/openid/authzen/pull/790>
- <https://github.com/openid/authzen/pull/792>
- <https://github.com/openid/authzen/pull/818>
- <https://github.com/openid/authzen/pull/735>
- <https://authzen-interop.net>
