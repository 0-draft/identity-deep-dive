# コンテキスト

## きっかけ

このドラフトが選ばれたのは、最終承認待ちであること、また、`aud` だけでは JWT 認可グラントとアクセストークンを区別できないというテスト済みの事例が、非規範的な修正案とともにメーリングリストで報告されたためである。Datatracker 上のこのドラフトの状態は、Active、RFC-Ed-Ack、Expert Reviews OK、"IANA OK - Actions Needed"、RFC Ed Queue、Blocked、Submitted to IESG for Publication である。これらは別々の状態機械に属する。IESG はドラフトを承認済み（RFC Ed Queue）、IANA の作業は完了（RFC-Ed-Ack）で、"Blocked" は RFC Editor の状態であり、Datatracker では "blocked: Final Approval Pending" と表示される（2026 年 12 月 2 日に確認）。

## なぜ重要か

このドラフトは、OAuth の信頼ドメインをまたいで ID をチェイニングするための汎用の基盤である。ドメイン A でのトークン交換により JWT 認可グラントを得て、ドメイン B への RFC 7523 のリクエストによりアクセストークンを得る。アクセストークンをグラントとして提示することへの防御は、Section 2.3.3 の `aud` の要件に依拠している。報告によれば、この防御が成り立つのは、ドメイン A が B の issuer またはトークンエンドポイントを `aud` に持つ他の JWT を決して発行しない場合に限られる。リビジョン -17 自体は書式と例を変更するだけなので、この懸念は既存の文面に関するものである。

## 未解決の問い

- ワーキンググループは、提案された非規範的な文面を Section 2.3.3 とセキュリティ考慮事項に追加するか、型付けをプロファイルに任せるか。
- メッセージは明示的な型付けの文面が -14 で削除されたと述べる。これは事実である。-13 では Section 4.2（Media Types）にあり、-14 が Document History の "Remove some extraneous text from IANA Considerations" の項目で削除した。ワーキンググループは、今度はセキュリティ考慮事項に戻すか。
- 報告された結果は、2026 年 12 月 1 日のメッセージが述べる 1 つの Keycloak 26.8.2 環境に基づく。別に Keycloak 26.8.2 で行った実行（`hands-on-log.md`、2026 年 12 月 2 日）では、トークンの `aud` が 1 つのとき 3 つとも同じ結果になった。報告者が試していない RFC 8707 の `resource` を通る経路は、Keycloak 26.8.2 が `resource` を無視するため、そのようなトークンを生まなかった。他の実装は試していない。
- RFC Editor の状態が "blocked: Final Approval Pending" である今、提案された文面を公開前に入れられるか。
