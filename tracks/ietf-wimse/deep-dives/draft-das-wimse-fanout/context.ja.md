# Context

## きっかけ

トラックの候補は「Review related draft: draft-das-wimse-fanout-00」であった。`subject.json` には Datatracker の状態も、選定理由の追加の注記もない。これは個人投稿（Intended status: Informational、有効期限は 2027 年 6 月 5 日）のリビジョン 00 であり、比較できる前のリビジョンはない。

## なぜ重要か

エージェントの委任チェーンは、WIMSE と OAuth で議論が続いている話題である。ドラフトは深さを制限する 2026 年の三つのドラフト（draft-asor-wimse-agent-delegation-chain、draft-liu-oauth-chain-delegation、draft-coetzee-oauth-spt-txn-tokens。Section 1）を挙げ、確認した抜粋にファンアウトの制限は見つからなかったとしている（Section 5）。深さだけでは幅の広い木を止められず（Section 16）、ファンアウトには共有状態が必要で、オフラインの attenuation 形式では提供できないと論じている（Section 7.2）。

査読者は、この文書の出自について三点を知っておくべきである。係属中の PCT 出願 WO 2026/150381 A2 に基づくと明記し、特許は付与されていないとしている（Abstract、Section 22）。AI 支援ツールを使用しており誤りを含み得ると述べている（Section 22）。引用する調査の説明は「確認すべき手がかりであり、確立した事実ではない」としている（Section 1）。本文の大半（Section 17 から 20）は、複数文書のシリーズで繰り返される共通部分とされており、委任の上限に固有のものではない。

## 未解決の問い

- draft-asor-wimse-agent-delegation-chain-03 の Section 9.4 に対して、本ドラフトは何を加えるのか。同節は、ファンアウトはトークンの外で制限する必要があるとし、原子的な共有台帳と調整された割り当てを既に説明している。引用された他の二つのドラフトが制限するのは深さだけである。
- Section 7.3 の SQL と Section 18.2 のスケッチで、循環検出はどこで強制されるのか。Section 3.2 は要求しているが、どちらの設計にも現れない。
- Section 17 はコードを試験済みの参照コードではないとし、Section 18 はスケッチを試験したとしている。どちらが正しいのか。
- 個人投稿であり作業部会に採用されていない（Section 22）ことを踏まえると、WIMSE との関係は何か。
- 正当なファンアウトに適した上限は何か。木全体の予算はノードごとの上限より優れているか（Section 6）。
