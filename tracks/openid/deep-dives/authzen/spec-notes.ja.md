# Spec Notes

## 参照文献

これはリポジトリであるため、投入された資料には単一のドラフトの規範的参照も参考参照も載っていない。README が、依存または束縛の対象として挙げている仕様は次のとおりである。

- COAZ-MCP のための Model Context Protocol（MCP）の JSON-RPC メッセージ。#735 は "MCP 2026-07-28" を対象とする。
- Token Exchange Binding のための OAuth 2.0 Token Exchange。委任、なりすまし、ID チェーン、ID-JAG、Transaction Tokens を含む。
- Access Request OAuth Profile のための Deferred Token Response、CIBA、Transaction Authorization Challenge。
- Authorization Claims Profile で `groups`、`roles`、`entitlements` の各クレームの供給源となる AuthZEN Resource Search。
- レンダリングツール: `kramdown-rfc` と `xml2rfc`。

## 主な変更

資料にはプルリクエストのタイトルだけがあり、差分はない。マージ済みのものは、タイトルによれば次のとおりである。

- #810 COAZ framework: `evaluations` エントリーの `for_each` ファンアウト。
- #815 Token issuance: 型ごとのバインディングがセル評価と分解を供給できるようにする。
- #817 COAZ-MCP: `completion/complete` の id 式から内側の `$` を除く。
- #792 errata: 認証レビューによる仕様の明確化。
- #697 Obligations プロファイルを、拡張とその拡張のプロファイルの 2 つに分割する。
- #801 IANA 登録向け IETF 仕様の初版。
- #798 AROP: 採択された DTR ドラフトと書き直された transaction challenge バインディングに追随する。

オープンのものは、タイトルによれば、#790 Authorization 1.0 Errata 1 Working PR、PDP メタデータが利用できない場合に関する errata の #818、#802 AuthZEN Extensibility Model ドラフト、#608 Subject-Side Access Challenge Profile (S-ARAP) Draft 00、および COAZ-MCP と ARAP の複数の PR である。

## 影響分析

- Upstream: 各文書は、このリポジトリの Authorization API 1.0 と、上に挙げた外部仕様に依存する。MCP、Token Exchange、CIBA、Deferred Token Response の変更はバインディングに影響しうる。
- Downstream: PDP と PEP の実装者、トークン発行のために PDP を呼び出す認可サーバー、COAZ-MCP を使う MCP ゲートウェイ、相互運用シナリオの参加者。資料は特定の実装を挙げていない。
- Compatibility: 資料には書かれていない。Obligations の分割（#697）、書き直された transaction challenge バインディング（#798）、MCP の特定リビジョンに依存する既定写像（#735）が互換性の破れが起きやすい箇所だが、これはタイトルからの推測である。
