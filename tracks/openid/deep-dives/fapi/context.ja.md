# Context

## Trigger

`subject.json` には選定理由がない (`ai_note` が空)。`tracks/openid/data/normalized/candidates.json` で、`openid/fapi` は `openid` トラックの deep dive のない候補のうち最上位 (rank 6、score 11.0、直近 30 日のマージ 14 件) である。

## Why This Matters

このリポジトリは、FAPI ワーキンググループが FAPI 1.0 と FAPI 2.0 の仕様の作業版を編集する場所である。FAPI-CIBA draft 04 (2026 年 11 月 18 日マージ) は、署名なしのバックチャネル認証リクエストを既定にし、TLS とアルゴリズムの要件を使っている FAPI プロファイルに任せた。FAPI 2.0 Implementation Advice には、ダウングレード攻撃、ネイティブアプリ、エンドユーザーの同一性についての節が #893 で加わる。#893 は 2026 年 12 月 16 日時点で未マージである。

## Open Questions

- #893 は #877 (PKCE のダウングレード) と #879 (同じエンドユーザーかの確認) を今の文面のまま取り込むか。本文ではどちらも GitHub 上で未承認とある。
- FAPI-CIBA draft 04 は新しい Implementer's Draft として提案されるか。最新の Implementer's Draft は Implementer's Draft 1 (2019 年) である。
