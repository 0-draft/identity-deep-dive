# Deep Dive: openid/aauth-protocol

> 一言で言うと: AAuth Protocol 1.0 のドラフトは、エージェントからリソースへの認可と ID クレームの取得を 5 つのアクセスモードで定義し、HTTP Message Signatures と鍵発見に OpenID Signature Keys を用いる。

## 仕組みの前提

この節見出しは英語版の `## What this is` に対応する。以下に本文を記す。

## What this is

- このリポジトリは AAuth Protocol 1.0 ドラフト仕様を保持している。OpenID Foundation AAuth Working Group が作業している。draft-hardt-oauth-aauth-protocol-11 として寄稿された。
- README はこのプロトコルを、エージェントからリソースへの認可と ID クレームの取得のための認可プロトコルとして説明している。
- リソースへのアクセスモードは 5 つある。agent identity、resource-managed (two-party)、person identity、PS authorization (three-party)、federated authorization (four-party) である。agent governance は直交するレイヤーである。
- HTTP Message Signatures と鍵発見には OpenID Signature Keys を用いる。
- 提供された資料は README と最近のプルリクエストの題名だけである。仕様本文は含まれないため、メッセージ形式、「PS」の意味、governance レイヤーはここでは説明しない。

## How it works

提供された資料にはプロトコルのフローが含まれない。次の図は README が述べている内容だけを示す。5 つのアクセスモードと、その基盤である OpenID Signature Keys である。

```mermaid
flowchart TD
    Spec[AAuth Protocol 1.0] --> Modes[Five resource access modes]
    Modes --> M1[Agent identity]
    Modes --> M2[Resource-managed, two-party]
    Modes --> M3[Person identity]
    Modes --> M4[PS authorization, three-party]
    Modes --> M5[Federated authorization, four-party]
    Spec --> Gov[Agent governance, orthogonal layer]
    Spec --> Sig[Builds on OpenID Signature Keys]
```

1. 仕様は、エージェントとリソースの間の認可プロトコルと ID クレームの取得を定義する。
2. アクセスモードは、関与する当事者の数 (2、3、4) と、エージェントと人のどちらを識別するかによって異なる。
3. リクエストは、HTTP Message Signatures と鍵発見のために OpenID Signature Keys に依存する。
4. agent governance はどのモードにも重ねて適用される。
5. 正確なメッセージ、エンドポイント、クレームは提供された資料に含まれないため、公開ドラフトで確認する必要がある。

## Use cases

- エージェントが、自身でアクセスを判断するリソースを呼び出す (two-party の resource-managed モード)。
- リソースが、エージェントが誰か (agent identity モード) またはその背後の人が誰か (person identity モード) を知る必要がある。
- リソースが判断を第三者 (PS authorization モード、three-party) またはパーティーの連合 (four-party) に委ねる。README は PS が何の略かを述べていない。
- 運用者が、モードを横断してエージェントに governance ルールを適用する (直交する governance レイヤー)。README は governance の範囲を説明していない。

## Why This Matters Now

- **Trigger**: リポジトリ `openid/aauth-protocol` が deep dive の候補として選ばれた。`subject.json` には他の理由が書かれていない (`ai_note` は空である)。
- **Source evidence**: README は、このドラフトが OpenID Foundation AAuth Working Group で作業されており、draft-hardt-oauth-aauth-protocol-11 として寄稿されたと述べている。オープンなプルリクエストは #24、#36、#32、#23 である。
- **Expected impact**: 作業が進めば、エージェントクライアントとリソースサーバーの実装者は、エージェントを認可する標準的な方法を得られる。資料は採用状況や日程を示していないため、これは所見ではなく見込みである。

## What Changed

- Spec/document change summary: リビジョン間の差分は提供されていない。最近のプルリクエストは、#22 "AAuth Protocol 1.0 – draft 00" (マージ済み)、#19 "Incorporate resolved issues from dickhardt/AAuth" (マージ済み)、#26 "Agent-asserted content read by an automated Supervisor" (クローズ)、およびオープンの #24 "Grease members in a JWKS"、#36 "Simplify aauth-resource link relation description"、#32 "Authorize an agent for an account; accounts at the authorization endpoint"、#23 "ML-DSA-65 for server keys, RS256 for agent keys" である。題名しか得られないため、内容は不明である。
- Compatibility or migration concerns: #23 の題名は、サーバー鍵とエージェント鍵の署名アルゴリズムの選択を示唆し、#24 は鍵セットの拡張性を示唆する。いずれかが draft-hardt-oauth-aauth-protocol-11 とのワイヤー互換性を変えるかどうかは示されていない。

## Technical Analysis

- Threat model implications: 資料には脅威モデルの節がない。HTTP Message Signatures を用いることはリクエストが鍵に結び付けられることを意味するが、提供された本文には記載がない。クローズされた #26 の題名は、自動化された Supervisor がエージェントの表明したコンテンツを読むことに触れており、信頼できないエージェントのコンテンツへの懸念を示唆するが、内容は示されていない。
- Protocol flow implications: 当事者が増える (3 者と 4 者) と、two-party モードに比べて依存関係と信頼関係が増える。フロー自体は資料に含まれない。
- Interop concerns: OpenID Signature Keys への依存により、実装者は互換性のある鍵発見と署名の実装を必要とする。プルリクエスト #23 と #24 はアルゴリズムと JWKS の扱いに関わり、これらは相互運用の典型的な接点である。詳細は資料に示されていない。

## Open Questions

- ドラフトの各節は 5 つのモードそれぞれに何を定義しているか、また「PS」とは何か。README は述べていない。
- agent governance は何を対象とし、モードにどのように重ねられるか。
- IETF の draft-hardt-oauth-aauth-protocol-11 との関係は今後どのように管理されるか。README は、そこから寄稿されたとだけ述べている。
- プルリクエスト #23、#24、#32、#36 は何を変更するか。題名しか提供されていない。

## Experiments

- [ ] Lab 1: エディターズドラフトを読み、5 つのモードそれぞれについて、メッセージ、当事者、必要な署名を対応付ける。
- [ ] Lab 2: OpenID Signature Keys で発見した鍵を用いて HTTP Message Signature 付きのリクエストに署名し、ドラフトに従うリソースがそれを受理するかを確認する。
- [ ] Lab 3: プルリクエスト #23 と #24 を読み、クライアントが扱う必要のあるアルゴリズムと鍵セットの挙動を列挙する。

## Sources

- <https://github.com/openid/aauth-protocol>
- <https://openid.net/specs/aauth-protocol-1_0.html>
- <https://openid.github.io/aauth-protocol/main.html>
- <https://datatracker.ietf.org/doc/draft-hardt-oauth-aauth-protocol/11/>
