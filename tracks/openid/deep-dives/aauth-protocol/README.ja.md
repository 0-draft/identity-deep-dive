# Deep Dive: openid/aauth-protocol

> 一言で言うと: AAuth Protocol 1.0（draft 00）は、すべてのエージェントに固有の署名鍵と識別子を与え、すべてのリクエストに HTTP Message Signatures で署名する。リソースは必要になったときだけ追加の情報を求める。求めるのは、エージェントの身元、人の身元、または人の側のサーバーかリソース側のアクセスサーバーが発行する auth token である。

## 概要

このリポジトリには `aauth-protocol-1_0.md` という仕様が 1 つある。OpenID Foundation AAuth Working Group が作業しており、エディターは Dick Hardt である。draft 00 の日付は 2026 年 12 月 6 日で、`draft-hardt-oauth-aauth-protocol-11` から寄稿された。以下の節番号は、公開されている draft 00 のものである。

ドラフトの出発点は OAuth 2.0 と OpenID Connect の欠落である。クライアントは自分自身の身元を持たず、登録先の各サーバーが発行した `client_id` しか持たない（Section 1.1）。エージェントは実行時にリソースを見つけるため、すべての相手に事前登録することはできない（Section 1.2）。AAuth では、エージェントが署名鍵を持ち、agent provider（AP）が、その鍵を `aauth:local@domain` 形式の識別子に結び付ける agent token を発行する（Section 5.2、5.3）。person server（PS）は人が選ぶサーバーで、その人を代表する。エージェントが誰のために動いているかを示し、同意を集め、エージェントを統制することもできる。リソースは、自身のポリシーを評価する access server（AS）を加えてもよい（Section 3）。どの AAuth トークンもエージェントの鍵に結び付いているため、ベアラートークンではない（Section 13.1）。

## 仕組み

次の図は、リソースが access server を持たない PS authorization（three-party）の流れである（Section 4.2.4）。

```mermaid
sequenceDiagram
    participant Agent
    participant Resource
    participant PS as Person Server
    Agent->>PS: person token を要求（agent token で署名）
    PS-->>Agent: このリソース用の person token
    Agent->>Resource: アクセスを要求（person token で署名）
    Resource-->>Agent: PS 宛ての resource token
    Agent->>PS: resource token と提示済みトークン
    PS->>PS: 同意の取得、mission があればその確認
    PS-->>Agent: auth token
    Agent->>Resource: API 呼び出し（auth token で署名）
    Resource-->>Agent: 自身のポリシーを適用したうえで応答
```

1. エージェントは AP から得た agent token をすでに持っている。1 つのリソースを指定して、PS に person token を要求する。PS は発行前に本人の操作を求めることがある（Section 7.1）。
2. エージェントは person token をリソースの認可エンドポイントに提示するか、リソースを直接呼び出して `requirement=auth-token` 付きの `401` を受け取る。どちらの場合も resource token を得る。これはリソースが署名した JWT で、人、スコープ、エージェントの鍵を示す（Section 6.5 から 6.7）。
3. エージェントは resource token を、リソースに提示したトークン（`presented_token`）とともに PS に送る。PS は同意を処理し、auth token を返す（Section 7.2）。
4. エージェントは同じ鍵で API 呼び出しに署名し、auth token を `Signature-Key` ヘッダーで提示する。リソースは、クレームに対して自身のポリシーも適用しなければならない（MUST）（Section 9.4.2、13.7）。

5 つのアクセスモードの違いは、リソースが何を知るか、それをどの当事者が確立したかにある（Section 4.2）。

| モード | リソースが知ること | 確立した当事者 |
| --- | --- | --- |
| Agent identity | どのエージェントか | agent provider |
| Resource-managed（two-party） | どの人か | リソース自身のログインまたは同意フロー |
| Person identity | どの人か | person server |
| PS authorization（three-party） | 人と、同意されたスコープ | person server |
| Federated authorization（four-party） | 人と、ポリシーの判定 | リソースの access server |

four-party では、resource token の宛先が AS になる。エージェントが AS を呼び出すことはなく、呼び出すのは PS である（Section 9.3）。

## ユースケース

- API が API キーをエージェントの身元に置き換える。エージェントの署名を検証し、既存のアクセス制御を適用する。PS も AS も要らない（Section 12.1）。
- すでに OAuth を運用しているサービスが、アクセストークンを `AAuth-Access` ヘッダーで包んで返す。包まれたトークンは、エージェントの署名がなければ使えない（Section 6.3、12.1）。
- SaaS 製品が person token をエージェント向けのフェデレーションログインとして受け入れ、機微な操作でだけ auth token を求める（Section 4.2.3）。
- 企業がリソースの前に access server を置き、エージェント間で 1 つの PS を共有して、同意と監査を 1 か所に集める（Section 9.3.3）。
- エージェントがメールの送信やファイルへの書き込みをする前に、確認を求めさせたい。PS の permission endpoint は、リモートのリソースが統制しない操作を対象とし、mission の有無を問わず使える（Section 7.7）。

## 今なぜ重要か

- **Trigger**: 2026 年 12 月 6 日に draft 00 がマージされ（#22）、作業が個人の Internet-Draft から OpenID Foundation に移った。
- **Source evidence**: 2026 年 12 月 23 日の時点で、4 件のプルリクエスト（#23、#24、#32、#36）と 30 件の issue がオープンである。#23 は必須の署名アルゴリズムを置き換える提案である。
- **Expected impact**: このドラフトは、OAuth を拡張する方向と競合する。OAuth、GNAP、DPoP、mTLS ではなく新しいプロトコルを選んだ理由は Appendix C にある。ワーキンググループの `resources.md` には、SDK、Keycloak の拡張、person server、適合性テストがすでに並んでいる。これらは自己申告であり、ここでは検証していない。

## 変更点

- Spec/document change summary: draft 00 は OpenID Foundation での最初の版である。Document History によれば、`draft-hardt-oauth-aauth-protocol-11` に -12 のエディター版の変更を加えたものを出発点としている。引用先を OpenID Foundation の仕様に改め、AAuth の値のレジストリを IANA から OpenID Foundation に移し、Implementation Status の節を削除した（Appendix F）。その後の仕様へのコミットは `9a92f16` だけで、ワーキンググループ名を変えたのみである。
- Compatibility or migration concerns: オープンなプルリクエストは、いずれもまだドラフトに入っていない。
  - #23 は、`Ed25519`（MUST）と `ES256`（SHOULD）を置き換える。PS、AS、リソースの鍵は `ML-DSA-65` が必須、AP の鍵は `ML-DSA-65` が SHOULD、エージェントの鍵は `RS256` が SHOULD となる。`Ed25519` や `ES256` を使う環境は鍵を替える必要がある。レビュアーの 1 人は、`ML-DSA-65` のサーバー鍵では一部のレスポンスヘッダーが nginx の既定値を超えることを実測で示している。
  - #24 は SHOULD を 1 つ加える。サーバーは、ランダムで使えない「grease」の鍵を JWKS に公開する。理解できない鍵を検証者が無視するという既存の規則を、普段から働かせるためである。
  - #32 は、スコープだけでなくアカウントも、人が認可する対象にできるようにする。
  - #36 は `aauth-resource` リンク関係の説明文を改めるもので、挙動は変わらない。

## 技術分析

- Threat model implications:
  - 盗まれたトークンは、エージェントの鍵がなければ使えない（Section 13.1）。リプレイへの既定の対策は、署名の `created` の時刻と 60 秒の有効期間である。リプレイキャッシュは MAY にとどまる（Section 11.3.4）。
  - person token と PS が発行した auth token は、`iss`、`dwk`、`aud`、`sub`、`cnf` が同じである。区別できるのは `typ` だけで、これを確認しないリソースは誤って許可してしまう（Section 13.11）。
  - 人が読む `justification` を書くのはエージェントである。PS はそれをエージェントの主張として示さなければならず（MUST）、同じ操作についてリソース側の説明があるときに、それだけで判断してはならない（MUST NOT）（Section 7.4、13.4）。
  - three-party と four-party では、PS がすべての認可リクエストを見る。PS の鍵が盗まれると、その PS を受け入れるすべてのリソースに対して身元を偽造できる（Section 13.7、13.15、14.2）。
- Protocol flow implications:
  - リフレッシュトークンはない。エージェントは毎回新しい resource token を取得するため、更新のたびにリソースが関与する（Section 7.9）。person token と auth token は、その取得に使ったトークンより長くは有効でない。そのため、エージェントは agent token から順に更新する（Section 7.9.1）。
  - 署名の対象は `@method`、`@authority`、`@path`、`signature-key` で、クエリがあれば `@query` も加わる。本文は PS、AS、認可、失効の各エンドポイントでは対象になるが、通常の API 呼び出しではリソースが求めた場合に限られる（Section 11.3.3）。
  - 呼び出しの連鎖では、下流のスコープが上流のスコープの部分集合である必要はない。代わりに PS が各段を評価する（Section 10.1.1）。
- Interop concerns:
  - 多義的な識別子 `EdDSA` は禁止され、すべての鍵に、アルゴリズムを完全に特定する `alg` が必要である。`EdDSA` を使う JWKS や、AAuth が選ぶ鍵に `alg` がない JWKS は変更を要する（Section 11.3.1、11.4）。
  - サーバー識別子にはポートもパスも含められない（Section 11.1.1）。そのため、同じホスト上の 2 つのリソースは識別子を共有する。これについては issue #4 がオープンである。
  - 署名の失敗にはすべて `401` を返す。OpenID Signature Keys では、その多くが `400` である（Section 11.3.4）。

## 未解決の問い

- どの署名アルゴリズムが必須になるか。#23 は `ML-DSA-65` と `RS256` を提案している。エージェントの鍵の `RS256` を SHOULD と MUST のどちらにするかは未決で、ヘッダーの大きさについてもコメントが付いている。
- ハッシュアルゴリズムの変更にどう備えるか。`mission_s256` などの識別子は SHA-256 に固定されている（issue #2）。
- サーバーが対応するドラフトの版を、クライアントはどう知るか。issue #33 が手がかりとなる情報を求めている。
- JWKS にはキャッシュの規則があるが、メタデータ文書にはない（issue #34、Section 11.4）。
- 呼び出しの連鎖で、中継者が別の呼び出し元の `upstream_token` を提示したことを、受信側は検出できるか（issue #10、Section 10.1.1）。
- mission で承認されたツールの一覧を、プロトコルは強制しない（Section 8.2）。issue #37 は、各ツールの出所と定義のハッシュを加えることを提案している。

## 実験

- [ ] Lab 1: agent identity だけを受け入れるリソースを作る。正しく署名したリクエストを送り、次にパスを変えたもの、`created` が 60 秒より古いもの、別の鍵で署名したトークンを使うものを送る。それぞれの `Signature-Error` の値を記録する。
- [ ] Lab 2: three-party のフローを実行し、auth token が必要な場所に person token を提示する。リソースが `typ` を見て拒否することを確認する。
- [ ] Lab 3: #24 の提案どおり、有効な `Ed25519` の鍵 1 つと未知の種類の鍵 1 つを含む JWKS を公開し、既存の SDK が有効な鍵で検証を続けられるかを確認する。

どの実験もまだ実施していない。`hands-on-log.md` は空である。

## 出典

- <https://github.com/openid/aauth-protocol>（コミット `9a92f16`）
- <https://openid.net/specs/aauth-protocol-1_0.html>
- <https://datatracker.ietf.org/doc/draft-hardt-oauth-aauth-protocol/11/>
- <https://github.com/openid/aauth/blob/main/resources.md>
- <https://github.com/openid/aauth-protocol/pull/22>
- <https://github.com/openid/aauth-protocol/pull/23>
- <https://github.com/openid/aauth-protocol/pull/24>
- <https://github.com/openid/aauth-protocol/pull/32>
- <https://github.com/openid/aauth-protocol/pull/36>
