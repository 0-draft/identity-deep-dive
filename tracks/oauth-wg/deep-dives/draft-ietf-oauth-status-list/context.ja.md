# コンテキスト

## きっかけ

`subject.json` の選定メモには、複数添字によるグループ状態の提案と、それに対する反対意見（トークンごとに 1 つの状態、リンク可能性）が、ドラフトが RFC に近づく中でメーリングリストで議論されている、とある。対象は `oauth-wg` トラックの draft-ietf-oauth-status-list のリビジョン 21 である。記録されている Datatracker の状態は、Active、RFC-Ed-Ack、Expert Reviews OK、Version Changed - Review Needed、RFC Ed Queue、Blocked、Submitted to IESG for Publication である。これらは 1 つの一貫した流れにはならないため、現在の状態は Datatracker で確認すること。メーリングリストの資料は投入されていないため、その提案と反対意見はここでは検討していない。

## なぜ重要か

Token Status List は、SD-JWT VC、SD-CWT、ISO mdoc のエコシステムが失効と一時停止のために参照する状態メカニズムである。ドラフトは意図的に、トークンごとに 1 つの状態と、コンパクトでキャッシュ可能なリストに範囲を絞っている（Section 1.3、7）。このモデルや `status_list` の構造を後から変えると、符号化（Section 4）、Referenced Token のクレーム（Section 6）、プライバシー分析（Section 12）に影響する。リビジョン -21 自体は、Document History と差分によれば編集上の変更のみである。

## 未解決の問い

- グループ状態や複数添字の状態は、トークンごとに 1 つの状態というモデルにどう収まるか（Section 1.3、7）。投入された資料には提案の本文がない。
- バッチ発行、再発行、ランダムな添字、ダミーのエントリーは、`uri` と `idx` の組のリンク可能性をどこまで下げるか（Section 12.5、12.5.1、13.2）。ドラフトは、発行者による追跡可能性は残ると述べている（Section 13.2）。
- 取得に失敗したが、トークン自体は有効である場合、SHOULD による拒否という書き方のもとで、検証者はどうすべきか（Section 8.3）。
- CWT のクレームキー、CoAP Content-Format ID、OID に、IANA がどの値を割り当てるか（Section 14.3.1、14.8、14.9）。
