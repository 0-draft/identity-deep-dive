# Deep Dive: openid/fapi

> 一言で言うと: FAPI 1.0 と FAPI 2.0 のドラフトおよび関連文書を保持し、公開用ドラフトサイトへ自動ビルドする OpenID Foundation FAPI ワーキンググループの公式リポジトリである。

## What this is

README はこのリポジトリを OpenID Foundation FAPI ワーキンググループの公式リポジトリと説明している。ここには二つの仕様群がある。FAPI 1.0 は OpenID Connect のプロファイル、FAPI 2.0 は OAuth 2.0 のプロファイルとされる。関連文書として、Client Initiated Backchannel Authentication (CIBA) プロファイル、JWT Secured Authorization Response Mode for OAuth 2.0 (JARM)、Grant Management、攻撃者モデル、実装・導入アドバイス (Implementation and Deployment Advice) が並ぶ。最新のドラフトはリポジトリから自動的にビルドされ <https://openid.github.io/fapi/> で公開される。README によれば、これらは編集中の内容を反映したものであり、公式の仕様は <https://openid.net/specs/> で公開される。今回の素材は README と最近のプルリクエストの題名だけであり、各仕様の本文は示されていない。

## How it works

```mermaid
flowchart TD
    C[Contributor] --> CA[Execute Contributor Agreement]
    CA --> I[File an issue in the issue tracker]
    I --> PR[Open a pull request against the repository]
    PR --> R[openid/fapi repository]
    R --> B[Automatic build of the drafts]
    B --> D[In-progress drafts at openid.github.io/fapi]
    R -.-> O[Official specifications at openid.net/specs]
```

1. 貢献者は、電子署名または署名済みの紙の書式をワーキンググループの管理者アドレスへ送る方法で、Contributor Agreement を締結する。
2. 貢献者は、貢献の前に課題管理 (issue tracker) へ issue を登録する。
3. 変更はプルリクエストで届く。README は、貢献するコードがエラーなくコンパイルできることを求めている。
4. マージされた変更は自動的にビルドされ、編集中のドラフトとして <https://openid.github.io/fapi/> で公開される。
5. 公式の仕様は <https://openid.net/specs/> で別途公開される。このリポジトリのドラフトが公式仕様になる手順は、素材には記述がない (図の点線は README が両者を区別していることを示すものであり、記述された手順ではない)。

## Use cases

- 金融グレードの認可サーバーまたはクライアントの実装者が、公式公開が追いつく前に、最新の FAPI 2.0 Security Profile と Message Signing のドラフトの変更を確認する。
- 導入担当者が、実践的な指針を得るために実装・導入アドバイスを読む。プルリクエストの題名によれば、PKCE や JARM のダウングレード、ネイティブアプリケーション、証明書などが扱われている。
- 分離型認証の実装者が FAPI-CIBA プロファイルのドラフトを参照する。最近のプルリクエストは、署名なしのバックチャネル認証リクエストの既定化、binding message の制限、TLS と JWS/JWE 要件の継承を扱っている。
- ワーキンググループの参加者やレビュー担当者が変更を提案するため、契約の締結、issue の登録、プルリクエストという貢献手順を確認する。
- セキュリティレビュー担当者が、プロファイルが対処する脅威を理解するために、攻撃者モデルと Cross-Browser Payment Initiation Attack の文書を読む。

## Why This Matters Now

- **Trigger**: `subject.json` には理由がない (`ai_note` が空である)。このリポジトリは `openid` トラックの候補として選ばれた。
- **Source evidence**: 最近のプルリクエスト一覧には作業の集中が見える。実装アドバイスの多数のプルリクエスト (#873 から #882、#874、#875 から #882 を master に取り込む #893 は未マージ)、FAPI-CIBA の変更 (#865 から #867、#869 の「draft 04 の公開準備」)、ビルドの変更 (#855 は Bitbucket Pipelines を GitHub Actions に置き換え、プルリクエストのプレビューを追加) がある。
- **Expected impact**: 題名だけから判断すると、実装・導入アドバイス文書と FAPI-CIBA ドラフトが現在変化しており、CIBA draft 04 は公開準備中である。素材は変更の本文を示さないため、実装者への影響は素材からは評価できない。

## What Changed

- Spec/document change summary: 比較できる前のリビジョンはない。プルリクエストの題名によれば、実装アドバイスには、組織レベルの証明書 (#875)、JARM のダウングレード (#876)、PKCE のダウングレード (#877、未マージ)、ネイティブアプリケーション (#878)、同一エンドユーザーの確認 (#879、未マージ)、エンドユーザーに表示するエラー (#880)、同意画面と認可画面 (#881)、README の項目と文書履歴 (#882)、`x-fapi-interaction-id` の値を UUID の場合のみ返す制限 (#874) が加わった。FAPI-CIBA には、署名なしのバックチャネル認証リクエストを既定とする変更 (#865)、binding message の制限 (#866)、TLS と JWS/JWE 要件の継承 (#867)、draft 04 の公開準備 (#869) が加わり、参照と安全性分析も更新された (#861)。そのほかの題名として、grant management の誤記修正 (#858)、「Financial-grade を FAPI に変更」と実装アドバイス文書の追加 (#850)、`last_updated_at` の変更 (#870)、README のリンク修正 (#868、#888)、Bitbucket のリダイレクトと仮ファイルの削除 (#860) がある。
- Compatibility or migration concerns: #865 と #874 の題名は挙動の変更を示唆するが、素材には規範的な本文がなく、互換性への影響は未確認である。「Financial-grade」から FAPI への名称変更 (#850) は、文書の呼び方に影響する可能性がある。

## Technical Analysis

- Threat model implications: README は FAPI 2.0 攻撃者モデルと Cross-Browser Payment Initiation Attack の文書を挙げており、プロファイルが特定の攻撃を前提に組み立てられていることが分かる。PKCE のダウングレード (#877) と JARM のダウングレード (#876) というプルリクエストの題名は、ダウングレード攻撃がアドバイスの主題であることを示す。分析の本文は素材に含まれない。
- Protocol flow implications: FAPI 1.0 は OpenID Connect のプロファイル、FAPI 2.0 は OAuth 2.0 のプロファイルとされるため、二つの仕様群は異なる基盤プロトコルの上に作られている。FAPI-CIBA は両方の下に挙げられている。素材にはプロトコルフローは示されていない。
- Interop concerns: FAPI 1.0 と FAPI 2.0 は異なる基盤プロトコルの別個のプロファイルであるため、導入側はどちらを対象にするかを把握する必要がある。編集中のドラフトは公開済みの仕様と異なるため、実装者は試験に使った版を明記すべきである。FAPI 1.0 の Part 1 と Part 2 は名前が挙がるだけで、内容は素材に記述がない。

## Open Questions

- 未マージの各プルリクエスト (#877 PKCE のダウングレード、#879 同一エンドユーザーの確認、#875 から #882 を master に取り込む #893) は実装者に何を求めるか。素材は題名しか示していない。
- 「署名なしのバックチャネル認証リクエストを既定とする」変更 (#865) はどの文面を変えるのか。FAPI 2.0 Message Signing とどう関係するのか。素材には記述がない。
- このリポジトリのドラフトは、どのように、いつ <https://openid.net/specs/> の公式仕様になるのか。README には記述がない。
- README はなぜ FAPI-CIBA を FAPI 1.0 と FAPI 2.0 の両方の下に挙げているのか。README は説明していない。

## Experiments

- [ ] Lab 1: リポジトリを複製して README のリンクを読み、<https://openid.github.io/fapi/> にある編集中の FAPI 2.0 Security Profile ドラフトと <https://openid.net/specs/> の版との差分を取り、まだ公式になっていない内容を確認する。
- [ ] Lab 2: 実装アドバイスのマージ済みおよび未マージのプルリクエスト (#875 から #882、#893) を読み、PKCE のダウングレードについては、`code_challenge` のないリクエストを受け付ける試験用認可サーバーを用意して、アドバイスがそれを指摘するかを確かめる。
- [ ] Lab 3: FAPI-CIBA のプルリクエスト #865 から #867 を読み、署名なしと署名ありのバックチャネル認証リクエストの試験計画を作る。

## Sources

- <https://github.com/openid/fapi>
- <https://openid.github.io/fapi/>
- <https://openid.net/specs/>
- <https://openid.net/wg/fapi/>
