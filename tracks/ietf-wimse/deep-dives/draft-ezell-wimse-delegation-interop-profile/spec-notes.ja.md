# Spec Notes

## 参照

Section 10.1 に挙げられた規範的参照:

- A2A Protocol Specification v1.0.0。
- `draft-asor-wimse-agent-delegation-chain-04`。
- MCP Specification、リビジョン 2025-03-26。
- RFC 2119、RFC 8174、RFC 6750、RFC 8693、RFC 8785、RFC 9396、RFC 9449、RFC 9457。

Section 10.2 に挙げられた参考参照:

- `draft-gilda-audit-agent-audit-record-04`。
- `draft-hulea-wimse-agent-mandate-01`。
- `draft-ietf-oauth-identity-chaining-17`。
- `draft-ietf-oauth-status-list-21`。
- `draft-ietf-wimse-identifier-04`。

Section 10.1 は委任チェーンのドラフトを規範的参照としており、チェーンの検証 (Section 3.3) はその型付きの包含規則、`par_hash`、`cnf` に依存する。Status List のドラフトは参考参照だが、Section 4.2 はそれに基づく MUST の規則を置いている。

## 主な変更

これは最初のリビジョン (-00) なので差分はない。ドラフトが導入するもの:

- ワークロード ID と Delegation Authority の鍵のための別々の信頼ストア、および発行者ごとの鍵、アルゴリズム、スコープ上限、任意の主体ドメイン、深さ上限を持つ帯域外の TDA ポリシーテーブル (Section 3.1、3.2)。
- 七項目のチェーン検証: 署名とアルゴリズム、定数時間での `par_hash`、深さと `sub` の不変性、未知の制約と集計上限をフェイルクローズで扱う型付きの減衰、時刻の単調性、リーフの DPoP 証明、リーフの `aud` (Section 3.3)。
- ドメインをまたぐ推移的な信頼の禁止。連携は明示的な TDA エントリーまたは RFC 8693 の交換による (Section 3.4)。
- 401/403 のポリシークラスと 503 の可用性クラスを持つフェイルクローズの意味。どちらも RFC 9457 を使う (Section 4.1)。
- 鮮度の階層: `max_status_age`、チェーン全体のステータス確認、影響の大きい操作に対する同期確認または短命の単回使用リーフ (Section 4.2)。
- MCP への対応付け: DPoP に ES256 を必須とすること、`WWW-Authenticate: DPoP algs`、`cnf.jkt` による鍵の継続、`WIMSE-Delegation-Chain`、`WIMSE-Chain-Id`、`WIMSE-Invocation-Id` の各ヘッダー (Section 5.1)。
- A2A への対応付け: Agent Card の `securitySchemes`、拡張 URI `urn:ietf:params:wimse:a2a:delegation:v1`、`A2A-Version: 1.0` ヘッダー、`Message.metadata` 内のチェーン、資格情報の置き換えの禁止 (Section 5.2)。
- PROVISIONAL の来歴: 長さ前置きの SHA-256 から導く `chain_id`、リクエストごとの `invocation_id`、JCS 上の JWS として署名され、`prev_record_hash` の連鎖と外部へのアンカリングを持つ、対の `gate_decision` と `execution_outcome` のレコード (Section 6)。
- 12 件の否定マトリクスにおける `reason_code` の閉じた集合。各ケースで、下流呼び出しがゼロであること、期待する HTTP の種類、拒否レコードが求められる (Section 7、Table 1)。

-00 にはないがメーリングリストで挙げられたもの: DPoP 証明キャッシュと、UNSEEN から IN_FLIGHT、COMMITTED へ進むリーフの `jti` の状態機械の分離、ABORTED 状態、`receiver_observation` の証拠スキーマ、Section 4.2 の `max_status_age` の境界値 (299、300、301 秒)。これらはドラフトの本文ではなく、著者とレビュアーの返信に由来する。

著者のリポジトリにある -01 作業版 (`draft/draft-ezell-wimse-delegation-interop-profile.-01.md`、最終コミットは 2026 年 12 月 14 日、Datatracker には未提出) には、ABORTED 状態、NEG-10a から NEG-10c、299 秒と 300 秒を有効、301 秒を期限切れとする閉区間 `[0, max_status_age]` のキャッシュ経過時間、複数経路の受信側観測ルール、共著者 Mikhail Sergeev がすでに入っている。UNSEEN 状態、DPoP 証明キャッシュの分離、`receiver_observation` のスキーマはない。

## 影響分析

- 上流: このプロファイルは、クレーム名と包含規則について委任チェーンのドラフトに、許可と証明の形式について RFC 9396 と RFC 9449 に、失効について Status List のドラフトに依存する。これらのドラフトの変更、たとえば `par_hash` の入力や `max_subtree` の変更は、ゲートが検証すべき内容を変える。また A2A v1.0.0 と MCP 2025-03-26 を固定バージョンとして依存する。
- 下流: ゲートやゲートウェイの実装者、MCP と A2A のサーバーの作者、対のレコードを読む監査担当者が影響を受ける。クライアントは DPoP に結び付いたトークンと追加のヘッダーを送る必要がある。Bearer のみの MCP クライアントはフェイルクローズする (Section 5.1)。
- 互換性: 対象は HTTP トランスポートだけである。MCP の stdio、A2A の gRPC、mTLS による `cnf` の結び付けは対象外である。ドラフトは対の監査レコードを提案する一方、`draft-gilda-audit-agent-audit-record` は単一の統合レコードを使い、Section 6 はその差分がまだ文書化されていないと述べている。Section 9 は IANA への要求をしないが、レジストリが作られた場合には `reason_code` の値をそこに登録する意図があると述べている。-01 作業版はすでにリプレイ状態、エラー処理、NEG の番号を変えているため、-00 の挙動を確定したものとして扱ってはならない。
