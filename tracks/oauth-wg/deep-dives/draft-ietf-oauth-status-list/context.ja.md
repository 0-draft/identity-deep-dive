# コンテキスト

## きっかけ

2026 年 12 月 4 日、Justin Richer が OAuth のメーリングリストで、`status` クレームに 1 つの Status List への添字を複数持たせ、1 つの添字でトークンの集まりをまとめて失効できるようにする案を出した。同じ日に Kieran Sweeney が -21 を根拠に 3 点を挙げて返した。トークンごとに 1 つの状態（Section 1.3、7）、意図的な添字の再利用（Section 13.3）、リンク可能性（Section 12.5）であり、各添字の値の OR で判定すべきではないかとも指摘している。12 月 9 日には共著者の Christian Bormann が、`status` の意味を広げずに `status_policy` のような別のクレームを定義する案を出した。対象は `oauth-wg` トラックの draft-ietf-oauth-status-list のリビジョン 21（2026 年 6 月 21 日）である。Datatracker の状態は別々の状態機械に属する。IESG は承認済み（IESG の状態は "RFC Ed Queue"）、IANA は作業を終えており（IANA action の状態は "RFC-Ed-Ack"）、RFC Editor の状態は "blocked: Final Approval Pending" である（2026 年 12 月 9 日に確認）。

## なぜ重要か

SD-JWT VC（draft-ietf-oauth-sd-jwt-vc-28、Section 2.2.2.3）と SD-CWT（draft-ietf-spice-sd-cwt-09、Section 16.6）は、状態と失効について Token Status List を参照している。ドラフトは意図的に、トークンごとに 1 つの状態と、コンパクトでキャッシュ可能なリストに範囲を絞っている（Section 1.3、7）。このモデルや `status_list` の構造を後から変えると、符号化（Section 4）、Referenced Token のクレーム（Section 6）、プライバシー分析（Section 12）に影響する。リビジョン -21 自体は、Document History と差分によれば編集上の変更のみである。

## 未解決の問い

- グループ状態は、共著者の提案どおり別のクレームになるのか、`status` の拡張になるのか。`status` を使う場合、複数の添字の値をどう組み合わせるのか（Section 1.3、7、13.3）。
- バッチ発行、再発行、ランダムな添字、ダミーのエントリーは、`uri` と `idx` の組のリンク可能性をどこまで下げるか（Section 12.5、12.5.1、13.2）。ドラフトは、発行者による追跡可能性は残ると述べている（Section 13.2）。
- 取得に失敗したが、トークン自体は有効である場合、SHOULD による拒否という書き方のもとで、検証者はどうすべきか（Section 8.3）。
