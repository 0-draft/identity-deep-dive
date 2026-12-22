# Deep Dive: draft-ietf-oauth-as-metadata-dpop-required

> 一言で言うと: 認可サーバーは RFC 8414 のメタデータで、DPoP バインドされたアクセストークンのみを発行し、トークンリクエストとプッシュ型認可リクエストで DPoP を要求することを広告できるようになり、クライアントはフローの開始前にそれを知ることができる。

## 概要

クライアントは `dpop_signing_alg_values_supported`（RFC 9449 Section 5.1）から認可サーバーが DPoP に対応していることは分かるが、DPoP を要求しているかどうかは分からない（Section 1）。この情報がないと、クライアントは DPoP なしでリクエストを送り、エラーを受け取り、DPoP 付きで再試行するしかない。RFC 9449 は DPoP プルーフがない場合の特定のエラーを定義していないため、クライアントはこの失敗を他の失敗と確実に区別できない（Section 1）。DPoP に対応しないクライアントは、ユーザーが認可リクエストを完了した後で初めて気付く場合がある（Section 1）。RFC 9728 は保護リソース向けに `dpop_bound_access_tokens_required` を登録したが、RFC 8414 の認可サーバーメタデータレジストリには対応するパラメーターがない（Section 1）。本ドラフトはそのパラメーターを、既定値が false の任意の Boolean として定義する（Section 3）。値が true の場合、サーバーは DPoP バインドされていないトークンを発行してはならず、DPoP プルーフのないトークンリクエストを拒否しなければならず、`dpop_signing_alg_values_supported` も公開しなければならない（Section 3）。

## 仕組み

```mermaid
sequenceDiagram
    participant C as Client
    participant AS as Authorization Server
    participant RS as Resource Server
    C->>AS: Fetch authorization server metadata
    AS-->>C: dpop_bound_access_tokens_required true and dpop_signing_alg_values_supported
    C->>AS: Pushed authorization request bound to a DPoP key
    AS-->>C: request_uri
    C->>AS: Token request with DPoP proof
    AS-->>C: DPoP-bound access token
    C->>RS: Request using the DPoP authentication scheme
```

1. クライアントは認可サーバーメタデータを取得し、`dpop_bound_access_tokens_required` を読む（Section 3）。
2. 値が true でクライアントが DPoP に対応していない場合、クライアントは認可リクエストを開始すべきではない（SHOULD NOT）（Section 3）。
3. クライアントがプッシュ型認可リクエストを使う場合、DPoP 鍵にバインドしなければならず（RFC 9449 Section 10.1）、サーバーはバインドされていないものを拒否しなければならない（Section 3）。
4. クライアントはトークンリクエストに DPoP プルーフを含めなければならず、サーバーはプルーフのないリクエストを拒否しなければならない（Section 3）。
5. サーバーは DPoP バインドされていないアクセストークンを発行してはならないため、クライアントは `DPoP` 認証スキームでトークンを提示する（Section 3）。

## ユースケース

- DPoP を必須とする認可サーバーがそれを広告し、DPoP に対応しないクライアントはユーザー操作の後ではなく早期に失敗できる（Section 1）。
- クライアントライブラリがメタデータを読み、ユーザーをリダイレクトする前にフローを完了できるかどうかを判断する（Section 1、3）。
- プッシュ型認可リクエストを必須とする環境では、そのリクエストも DPoP 鍵にバインドする必要があり、このパラメーターがそれを知らせる（Section 3）。
- 一部のクライアントにのみ DPoP を求めたい運用者は、このパラメーターが全クライアントに適用されるため、代わりにクライアントメタデータ `dpop_bound_access_tokens` を使い続ける（Section 3）。

## 今なぜ重要か

- **Trigger**: ワーキンググループがドラフトを採択し、最初の WG リビジョンである -00 を公開した。
- **Source evidence**: Section 1 が発見の欠落と RFC 9449 のエラー未定義を述べ、Section 3 がパラメーターとその要件を定義し、Section 5.1 が「OAuth Authorization Server Metadata」レジストリへの登録を求めている。
- **Expected impact**: クライアントは DPoP 必須のサーバーを事前に検出できる。ドラフトは展開や実装を記述していないため、採用状況は分からない。

## 変更点

- Spec/document change summary: 最初の WG リビジョンである。個人ドラフト `draft-emelia-oauth-as-metadata-dpop-required-00` を置き換えたもので、技術的な本文は同一であり、変わったのはドラフト名、日付、URL だけである。本ドラフトは、保護リソース向けの RFC 9728 の同名パラメーターに対応する、認可サーバーメタデータ用の `dpop_bound_access_tokens_required` を導入する。両者は範囲が異なり、RFC 9728 のものは保護リソースが DPoP バインドされたアクセストークンだけを受け付けることを示すのに対し、こちらはクライアントから認可サーバーへのリクエストも対象とする（Abstract、Section 3）。
- Compatibility or migration concerns: パラメーターは任意で既定値は false のため、既存のメタデータの意味は変わらない（Section 3）。このようなサーバーが発行するトークンは DPoP に対応するリソースサーバーでしか使えず、対応しないものは `DPoP` スキームを拒否する（Section 3）。未知のメタデータを無視するクライアントについては、サーバーがそのリクエストを拒否するという以外、ドラフトは論じていない（Section 4）。

## 技術分析

- Threat model implications: パラメーターは情報提供のみで何も強制しない。メタデータを無視または取得しないクライアントはサーバーに拒否される（Section 4）。リプレイ対策はリソースサーバーがバインドを検証することに依存し、Bearer と DPoP の両方を受け付けるものは、Bearer として提示された DPoP バインドトークンを拒否しなければならない（Section 4 が参照する RFC 9449 Section 7.2）。ドラフトはこれらの要件を変更しないと述べている。
- Protocol flow implications: 要件はトークンリクエストとプッシュ型認可リクエストに及び、`require_pushed_authorization_requests` によって PAR 自体が必須の場合も含む（Section 3）。サーバーは、クライアントが使うアルゴリズムを分かるように `dpop_signing_alg_values_supported` も公開しなければならない（Section 3）。
- Interop concerns: ドラフトは拒否時のエラーコードを定義せず、拒否の挙動は「MUST reject」としか書かれていない（Section 3）。Section 3 の本文は「all requests made to it to obtain access tokens」と述べる一方、IANA の説明はプッシュ型認可リクエストエンドポイントとトークンエンドポイントを挙げている（Section 5.1）。他のエンドポイントは論じられていない。

## 未解決の問題

- DPoP プルーフがない場合、サーバーはどのエラーレスポンスを返すべきか。Section 1 は RFC 9449 に定義がないと述べ、ドラフトも追加していない（Section 3）。
- 「all requests made to it to obtain access tokens」（Section 3）は、Section 5.1 が挙げるプッシュ型認可リクエストエンドポイントとトークンエンドポイントに限られるのか、認可エンドポイントなど他のエンドポイントも含むのか。ドラフトは述べていない。
- DPoP に対応しないクライアントは、フローを開始すべきではない（SHOULD NOT）だけである（Section 3）。代わりに何をすべきかはドラフトに書かれていない。
- true を広告しながら `dpop_signing_alg_values_supported` を省略したサーバーを、クライアントはどう扱うべきか。Section 3 は公開を求めるが、違反時のクライアントの挙動は示さない。
- クライアントごとの規則を望むサーバーとの関係は、`dpop_bound_access_tokens` に触れる程度である（Section 3）。

## 実験

- [ ] Lab 1: テストサーバーから Section 3.1 の例のメタデータを公開し、それを読んで DPoP 非対応時に認可リクエストの開始を拒否するクライアントを書く。
- [ ] Lab 2: フラグが true のサーバーに対して、DPoP 鍵にバインドしないプッシュ型認可リクエストと DPoP プルーフのないトークンリクエストを送り、各実装が返すステータスコードとエラー本文を記録する。
- [ ] Lab 3: DPoP バインドされたトークンを取得し、リソースサーバーに Bearer スキームと DPoP スキームで提示して、両方のスキームに対応するリソースサーバーが Bearer での提示を拒否することを確認する（Section 4 が参照する RFC 9449 Section 7.2）。

## 情報源

- <https://datatracker.ietf.org/doc/draft-ietf-oauth-as-metadata-dpop-required/00/>
- <https://drafts.oauth.net/draft-ietf-oauth-as-metadata-dpop-required/draft-ietf-oauth-as-metadata-dpop-required.html>
- <https://github.com/oauth-wg/draft-ietf-oauth-as-metadata-dpop-required>
