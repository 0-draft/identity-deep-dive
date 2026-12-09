# Spec Notes

## 参照文献

これはリポジトリなので、参照文献の一覧は 1 つではない。各文書の参照文献の節によれば、次の仕様に依存するか、それに対するバインディングになっている。

- COAZ-MCP 向けの Model Context Protocol（MCP）の JSON-RPC メッセージ。`main` の本文は MCP をリビジョン指定なしで引用している。オープンの #735 は MCP 2026-07-28 を対象にする。
- Token Exchange Binding 向けの OAuth 2.0 Token Exchange（RFC 8693）。ID チェーン、ID-JAG、Transaction Tokens も扱う。
- AROP 向けの Deferred Token Response（`draft-ietf-oauth-deferred-token-response-01`）、CIBA、Transaction Authorization Challenge。
- Authorization Claims Profile 向けの AuthZEN Resource Search。RFC 9068 も引用している。
- レンダリングツール: `kramdown-rfc` と `xml2rfc`。

## 主な変更

`main` にマージ済み:

- #810（2026 年 12 月 3 日）COAZ framework: `evaluations` エントリーに任意の `for_each`。リストの要素ごとに順に 1 つずつ評価を作り、上限はバインディングが決め、上限超えと評価ゼロは写像エラー。
- #815（2026 年 12 月 3 日）Token Issuance: authorization details の型のバインディングは、セルごとの評価を置き換えてよく（MAY）、分解、再構成、構造チェックを定めてよい（MAY）。その再構成は PDP が拒否したものを返してはならない（MUST NOT）。
- #817（2026 年 12 月 7 日）COAZ-MCP: `completion/complete` の id 式で、`params.ref.name` と `params.ref.uri` の内側の `$` を除いた。
- #697（2026 年 11 月 19 日）Obligations プロファイルを Obligations Core と Standard Types Profile に置き換えた。PEP は `supported_mandatory_extensions` でオプトインする。
- #801（2026 年 11 月 6 日）IANA registries の Internet-Draft、`draft-tulshibagwale-authzen-registries-00`。
- #798（2026 年 11 月 4 日）AROP を DTR -01 と Transaction Authorization Challenge -01 に合わせた。

`authorization-1-0-errata` ブランチにマージ済みで、`main` には未反映: #653（2026 年 10 月 29 日）と #792（2026 年 12 月 3 日）。オープン: #790（errata ブランチをマージする PR）、#818（PDP メタデータがない場合の errata。errata ブランチ向け）、#802（Extensibility Model ドラフト）、#608（Subject-Side Access Challenge Profile、Draft 00）、#735、#734、#813（COAZ-MCP）、#756 と #759（ARAP）。

## 影響分析

- Upstream: 各文書は Authorization API 1.0 と上の外部仕様に依存する。#798 が示すように、MCP、Token Exchange、CIBA、Deferred Token Response、Transaction Authorization Challenge の変更はバインディングに及ぶ。
- Downstream: PDP と PEP の実装者、トークン発行のために PDP を呼ぶ認可サーバー、COAZ-MCP を使う MCP ゲートウェイ、相互運用の参加者。ここで読んだ文書は実装名を挙げていない。
- Compatibility: #697 は、オプトインしていない PEP に対する PDP の挙動を変える（義務の代わりに義務なしの DENY）。#798 は transaction challenge のエンドポイントへのバインディングを、トークンエンドポイントのグラントに置き換えた。#810 と #815 は、バインディングが選んだときだけ働く任意の挙動を足す。errata ブランチでは、#792 がいくつかの SHOULD を MUST に強めている。
