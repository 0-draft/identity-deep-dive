# コンテキスト

## きっかけ

2026 年 12 月 6 日に、AAuth Protocol 1.0 の draft 00 が `openid/aauth-protocol` にマージされた（#22）。これにより、作業は個人ドラフト `draft-hardt-oauth-aauth-protocol-11` から OpenID Foundation AAuth Working Group に移った。

## なぜ重要か

AAuth はエージェントの認可のための新しいプロトコルであり、OAuth の拡張ではない。各エージェントに、誰でも検証できる鍵と識別子を与えるため、エージェントは登録したことのないリソースも呼び出せる（Section 1.1）。また、人が選ぶサーバー（person server）とリソースが選ぶサーバー（access server）を分け、両者の連携方法を定めている（Section 9.3）。リソースはエージェントの署名の検証から始め、残りは後から加えられる（Section 12）。

ドラフトはまだ動いている。#23 は必須の署名アルゴリズムを置き換える提案で、採用されればすべての実装に影響する。

## 未解決の問い

- #23 によって、PS、AS、リソースの鍵で `ML-DSA-65` が必須になり、エージェントの鍵の既定が `RS256` になるか。
- #32 によって、スコープだけでなくアカウントも人が認可する対象になるか。
- 関連仕様（R3、Budgets、Events、Supervision）と OpenID Signature Keys は、この仕様とどう歩調を合わせて進むか。このドラフトは OpenID Signature Keys に規範的に依存している（Section 1.5）。
