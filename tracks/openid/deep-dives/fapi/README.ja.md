# Deep Dive: openid/fapi

> 一言で言うと: OpenID Foundation FAPI ワーキンググループの公式リポジトリ。FAPI 1.0 と FAPI 2.0 の仕様と関連文書の作業版を置き、<https://openid.github.io/fapi/> のドラフトサイトへビルドする。

## What this is

README はこのリポジトリを OpenID Foundation FAPI ワーキンググループの公式リポジトリと説明している。仕様群は二つで、FAPI 1.0 は「OpenID Connect のプロファイル」、FAPI 2.0 は「OAuth 2.0 のプロファイル」とされる。FAPI 1.0 の下には Part 1 (Baseline Security Profile)、Part 2 (Advanced Security Profile)、Client Initiated Backchannel Authentication (CIBA) プロファイル、JWT Secured Authorization Response Mode for OAuth 2.0 (JARM)、Implementation and Deployment Advice が並ぶ。FAPI 2.0 の下には Security Profile、Message Signing、Attacker Model、Grant Management、同じ CIBA プロファイルが並ぶ。「Other documents」は Cross-Browser Payment Initiation Attack と、もう一度 Implementation and Deployment Advice である。これとは別の FAPI 2.0 Implementation Advice (`FAPI_2_0_Implementation_Advice.md`) もリポジトリにあるが、`master` の README にはまだ載っていない。載せるのは未マージのプルリクエスト #893 である。

README によれば、リポジトリからビルドしたドラフトは「in-progress edits」を反映したもので、公式の仕様は <https://openid.net/specs/> で公開される。ワーキンググループの仕様ページ (2026 年 12 月 16 日確認) では、FAPI 2.0 の Security Profile、Message Signing、Attacker Model、FAPI 1.0 の Part 1 と Part 2、JARM が Final Specification である。FAPI-CIBA と Grant Management for OAuth 2.0 は Implementer's Draft (いずれも Implementer's Draft 1) である。二つのアドバイス文書はどちらも載っていない。

## How it works

```mermaid
flowchart TD
    C[Contributor] --> CA[Execute Contributor Agreement]
    CA --> I[File an issue in the issue tracker]
    I --> PR[Open a pull request against the repository]
    PR --> R[master branch of openid/fapi]
    PR --> P[PR preview of changed drafts]
    R --> B[GitHub Actions build of all drafts]
    B --> D[In-progress drafts at openid.github.io/fapi]
    R -.-> V[Implementer's Draft or Final Draft: review period and member vote]
    V -.-> O[Official specifications at openid.net/specs]
```

1. 貢献者は Contributor Agreement を締結する。電子署名をして `openid-specs-fapi-owner@lists.openid.net` に知らせるか、紙の書式に署名してそのアドレスへ送る。
2. README は、貢献の前に GitHub の issue tracker へ issue を登録することを「MUST」としている。
3. 変更はプルリクエストで出す。README は、貢献するコードがエラーなくコンパイルできることを確かめるよう「MUST」で求めている。#855 (2026 年 9 月 17 日マージ) 以降、GitHub Actions がプルリクエストと `master` への push のたびに全ドラフトをビルドし、プルリクエストごとのプレビューを `PREVIEW-DO-NOT-USE/pr-<N>/` に置き、`master` のビルドを GitHub Pages に公開する。これで Bitbucket Pipelines と `openid.bitbucket.io` のサイトは置き換えられた。ワーキンググループの仕様ページは、CIBA と Grant Management の作業版として今も `openid.bitbucket.io` を指している。
4. `master` のビルドが <https://openid.github.io/fapi/> の編集中ドラフトになる。
5. ドラフトが公式仕様になる手順は README にはない。OpenID Foundation の「Developing an OpenID Standard」ページに書かれている。ワーキンググループはドラフトを Implementer's Draft として、のちに Final Draft として提案でき、どちらもレビュー期間 (45 日と 60 日) とメンバー投票を経る。承認には「a simple majority representing 20% of OpenID members」が要る。FAPI の各ドラフトの Foreword は、Final への手順を 60 日の公開レビューとメンバー投票とし、「approval by at least 50% of the members casting a vote」が要ると書いている。

## Use cases

- FAPI 2.0 の認可サーバーやクライアントの実装者は、<https://openid.net/specs/> の Final 版 FAPI 2.0 Security Profile と Message Signing を基準にし、その後の編集をここの作業版で確認する (Security Profile の作業版は `fapi-security-profile-2_0-05`、最終更新は 2026 年 4 月 1 日)。
- FAPI 2.0 の導入担当者は FAPI 2.0 Implementation Advice (`FAPI_2_0_Implementation_Advice.md`) を読む。`master` の版は、FAPI 2.0 の構成文書、`x-fapi-interaction-id` と `x-fapi-end-user-present` ヘッダー、DPoP と MTLS の比較、アクセストークンのサイズ、鍵管理、トラブルシューティング、不審なリクエストを扱う。組織単位の証明書、JARM のダウングレード、PKCE のダウングレード、ネイティブアプリ、同じエンドユーザーかの確認、エンドユーザーに出すエラー、同意画面についてのアドバイスは、未マージの #893 にある。
- 分離型認証の実装者は FAPI-CIBA draft 04 に従う。このプロファイルは FAPI 1.0 と FAPI 2.0 のどちらとも組み合わせられる。#865 で署名なしのバックチャネル認証リクエストが既定になり、#866 で、消費デバイスが攻撃者の手にあると binding message では守れないことが加わり、#867 で CIBA 独自の TLS とアルゴリズムの規定が、使っている FAPI プロファイルの規定に置き換わった。
- Grant Management for OAuth 2.0 の実装者は作業版を追う。-04 でグラントの項目名 `last_updated` が `last_updated_at` に変わった (#870)。
- ワーキンググループの参加者やレビュー担当者が変更を提案するとき、契約の締結、issue の登録、プルリクエストという貢献手順を確認する。
- セキュリティレビュー担当者は、プロファイルが対処する脅威を知るために FAPI 2.0 Attacker Model と Cross-Browser Payment Initiation Attack の文書を読む。

## Why This Matters Now

- **Trigger**: `subject.json` には理由がない (`ai_note` が空)。`tracks/openid/data/normalized/candidates.json` で、`openid/fapi` は deep dive のない候補のうち最上位 (rank 6、score 11.0) で、直近 30 日に 14 件のプルリクエストがマージされている。
- **Source evidence**: FAPI-CIBA の #865、#866、#867 が 2026 年 11 月 18 日にマージされ、同じ日に #869 が作業版を draft 04 にした (「Last published text was Implementer's Draft 1 in 2019」)。FAPI 2.0 Implementation Advice の #873 と #874 は 11 月 17 日と 18 日に `master` にマージされた。#875 から #882 は積み重ね (stack) として出され 12 月 9 日にマージされたが、各マージは一つ下のブランチに入っただけで `master` には入っていない。これを `master` に載せ直すのが #893 (未マージ、承認済み) である。#855 はビルドを GitHub Actions に移した。
- **Expected impact**: FAPI-CIBA draft 04 は、FAPI 2.0 で CIBA を使うクライアントとサーバーの既定の動き (署名なしリクエスト) を変え、CIBA 独自の TLS とアルゴリズムの一覧をなくす。#893 が入ると、FAPI 2.0 Implementation Advice に JARM と PKCE のダウングレード、アプリ間連携、同じエンドユーザーかの確認、同意画面のアドバイスが加わり、README の FAPI 2.0 の下に載る。

## What Changed

- Spec/document change summary: 比較できる過去の deep dive はない。`master` に入ったもの: FAPI-CIBA の #861 (参照先を RFC 9396、RFC 9493、RFC 10027/BCP 247、Final 版 FAPI 2.0 Security Profile に更新し、FAPI 2.0 の形式的安全性分析を引用)、#865 (署名なしのバックチャネル認証リクエストを既定に)、#866 (binding message の限界)、#867 (TLS と JWS/JWE の要件を継承)、#869 (draft 04 にして文書履歴を追加)。FAPI 2.0 Implementation Advice の #873 (前付けを他の FAPI 2.0 ドラフトに合わせる。「No advice text changes」) と #874 (`x-fapi-interaction-id` は UUID のときだけそのまま返し、それ以外は新しい UUID を設定。RFC 4122 を RFC 9562 に置き換え)。Grant Management の #858 (誤記と例の修正) と #870 (`last_updated` を `last_updated_at` に改名し draft -04 に)。リポジトリ: #850 と #888 は README を「Financial-grade API」から FAPI 1.0 と FAPI 2.0 の見出しと「FAPI WG Repository」の題に変え、#855 はビルドを GitHub Actions に移してプルリクエストのプレビューを加え、#860 は Bitbucket へのリダイレクト用ファイルと放棄された仮ファイルを削除し、#868 は README の CIBA と FAPI 2 へのリンクを直した。`master` にまだ入っていないもの: #875、#876、#878、#880、#881、#882 (stack 内でのみマージ済み) と #877、#879 (未マージ)。いずれも #893 に含まれる。
- Compatibility or migration concerns: #865 は規範的な変更である。FAPI-CIBA の認可サーバーは「shall support unsigned backchannel authentication endpoint requests ... unless a FAPI 2.0 profile requires signed requests」となり、FAPI 1.0 と組み合わせる場合は署名付きリクエストも「shall also support」で、`nbf` と `exp` で 60 分以内に制限する。FAPI 2.0 と組み合わせる場合、クライアントは「should send unsigned authentication requests」となる。以前から FAPI 1.0 のサーバーは両方の対応が必須で、FAPI 2.0 には両方使えるという注記があるだけだった。#867 は CIBA 独自の TLS 1.2、`PS256`/`ES256`、`RSA1_5` の条項を削ったので、要件は FAPI 1.0 Part 1 と Part 2、または FAPI 2.0 Security Profile から来る。#874 は「if an ecosystem adopts `x-fapi-interaction-id`」の場合に適用される「shall」の条項で、載っている文書は Warning で「not an OIDF International Standard」とするアドバイスのドラフトである。クライアントの値を何でもそのまま返していたサーバーは、UUID でない値を置き換えることになる。#870 はグラントの表現の項目名を変えるので、-03 に合わせて作ったクライアントとサーバーは -04 と合わない。

## Technical Analysis

- Threat model implications: ワーキンググループのページによれば、FAPI 2.0 Attacker Model は Final で、Security Profile は「Formally verified under FAPI 2.0 Attacker Model」とされている。FAPI-CIBA は FAPI 2.0 の形式的安全性分析を引用するようになり (#861)、消費デバイスが攻撃者の手にあると同じ binding message を表示しクライアントの名前やブランドを真似できるため binding message では守れない、と書くようになった (#866)。#893 のアドバイスは、JARM を公開している認可サーバーに JARM を要求したクライアントは、`code` と `state` が `response` JWT の外で届いた応答を拒否すべきとし (#876)、PKCE を使わないクライアントも受け持つ認可サーバーには RFC 9700 Section 4.8.2 を示す。この節は、認可リクエストに `code_challenge` がなかったのに `code_verifier` を含むトークンリクエストを拒否するよう求めている (#877)。
- Protocol flow implications: FAPI 1.0 は OpenID Connect のプロファイル、FAPI 2.0 は OAuth 2.0 のプロファイルとされる。FAPI-CIBA が両方の下に載っているのは、その Introduction が「may be used with either」として FAPI 1.0 Part 1 と Part 2、または FAPI 2.0 Security Profile を挙げているためである。draft 04 の文書履歴にも「Allow this profile to be used with FAPI 2.0 as well as FAPI 1.0」とある。このプロファイルは poll モードと ping モードだけを認め、push モードを禁じている。
- Interop concerns: FAPI-CIBA の要件 (署名付きリクエスト、`nbf`/`exp`、どの TLS とアルゴリズムの規定に従うか) はどちらの仕様群と組み合わせるかで分かれるので、導入側は対象を明示する必要がある。Final、Implementer's Draft、ここの作業版は内容が違う。FAPI-CIBA の最後に承認された版は Implementer's Draft 1 (2019 年) で、作業版は draft 04 である。実装者は試験に使った版を明記すべきである。

## Open Questions

- #893 は #877 (PKCE のダウングレード) と #879 (同じエンドユーザーかの確認) の文面のままマージされるか。本文ではどちらも GitHub 上で未承認とあるが、プルリクエスト全体には承認のレビューが付いている。
- #865 の「require signed requests」とする FAPI 2.0 のプロファイルはどれか。FAPI 2.0 Message Signing の作業版は CIBA に触れていない。
- FAPI-CIBA draft 04 は新しい Implementer's Draft として提案されるか。#869 は「a new working group draft」と呼んでいる。
- ドラフトが `openid.github.io` に移った今、ワーキンググループの仕様ページはいつ `openid.bitbucket.io` の作業版へのリンクをやめるか。

## Experiments

- [ ] Lab 1: <https://openid.github.io/fapi/fapi-security-profile-2_0.html> の FAPI 2.0 Security Profile 作業版と <https://openid.net/specs/fapi-security-profile-2_0-final.html> の Final 版の差分を取り、Final 以降に何が変わったかを見る。
- [ ] Lab 2: #893 の中の #877 を読み、PKCE を使うクライアントと使わないクライアントの両方を受け持つ試験用認可サーバーを動かす。`code_challenge` のない認可リクエストでコードを得て、`code_verifier` を含むトークンリクエストを送り、RFC 9700 Section 4.8.2 のとおりサーバーが拒否するかを確かめる。
- [ ] Lab 3: FAPI-CIBA draft 04 に沿って、FAPI 2.0 用、次に FAPI 1.0 用に設定した試験サーバーへ、署名なしと署名付きのバックチャネル認証リクエストを送る。FAPI 1.0 では、`exp` が `nbf` から 60 分を超える署名付きリクエストも送り、拒否されるかを確かめる。

## Sources

- <https://github.com/openid/fapi> (`master` の README とファイル、2026 年 12 月 16 日)
- openid/fapi のプルリクエスト #850、#855、#858、#860、#861、#865 から #870、#873 から #882、#888、#893 (本文と差分)
- <https://openid.github.io/fapi/>
- <https://openid.net/specs/>
- <https://openid.net/wg/fapi/specifications/>
- <https://openid.net/foundation/developing-openid-standards/>
