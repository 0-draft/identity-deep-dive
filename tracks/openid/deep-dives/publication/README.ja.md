# Deep Dive: openid/publication

> 一言で言うと: ワーキンググループの編集者がプルリクエストで仕様ファイルを提案し、自動化された処理が検査、プレビュー、openid.net/specs への公開を行う OpenID Foundation のリポジトリである。

## 仕組みの概要

OpenID Foundation のワーキンググループには、編集者の草案を、正しい名前を持つ公開仕様へ変換する統制された経路が必要である。このリポジトリがその経路である。編集者はこのリポジトリ内に `propose/{wg-name}` ブランチを作成し（フォークは自動化が動作しないため非対応）、ワーキンググループのサブディレクトリに HTML、`.md` または `.xml` のソース、必要な場合は `.zip` を追加して、`main` へのプルリクエストを作成する。自動検査がプルリクエストにコメントし、プレビューが GitHub Pages に展開され、Secretary チーム（草案の場合はワーキンググループの共同議長）がレビューする。承認後に公開準備ワークフローが公開予定のファイルと URL をプレビューし、マージ時に公開ワークフローが `sync/specs/` に正しい名前のファイルを生成し、<https://openid.net/specs/> に配置して CDN キャッシュを破棄し、公開された URL をコメントする。このリポジトリは同期済みの仕様ソースも保持しており、提供された資料には FAPI 2.0 Security Profile の三つの版（`-04`、`-05`、`-final`）が含まれる。

## 仕組み

```mermaid
sequenceDiagram
    participant E as WG editor
    participant R as openid/publication
    participant A as Publication automation
    participant S as Secretary team or WG co-chair
    participant W as openid.net/specs
    E->>R: HTML、ソース、zip を含む propose/WG-NAME ブランチを push
    E->>R: main へのプルリクエストを作成
    R->>A: 検査を実行しプレビューを構築
    A-->>E: 問題と GitHub Pages プレビューリンクを含む PR コメント
    E->>R: 修正を push
    E->>S: レビューを依頼
    S->>R: 承認
    A-->>R: 公開予定のファイルと URL を示す公開準備コメント
    Note over R: プルリクエストがマージされる
    A->>W: sync/specs にファイルを生成、配置、CDN キャッシュを破棄
    A-->>R: 公開された URL のコメント
```

1. 編集者はフォークではなくこのリポジトリ内に `propose/{wg-name}` ブランチを作成する。書き込み権限がない場合は、ワーキンググループの編集者または OIDF の事務局に push を依頼する。
2. 編集者は、ワーキンググループのサブディレクトリに HTML ファイル、ソースファイル（ファイル名が一致する `.md` または `.xml`）、必要な場合は `.zip` を追加する。
3. `main` へのプルリクエストが検査を起動する。検査は問題の一覧をコメントし、HTML 仕様のプレビューがリンク付きで GitHub Pages に展開される。検査が通るまで修正を push する。
4. 編集者は Secretary チーム、または草案の場合はワーキンググループの共同議長にレビューを依頼する。
5. 承認されると、公開準備ワークフローが公開予定のファイルと URL のプレビューを投稿する。
6. マージ後、公開ワークフローが `sync/specs/` に正しい名前のファイルを生成し、<https://openid.net/specs/> に配置し、CDN キャッシュを破棄して、公開された URL をプルリクエストにコメントする。

## ユースケース

- ワーキンググループの編集者が新しい草案を提出する。例として最近の "Propose OpenID Signature Keys 1.0 Draft 01"（#229）があり、`ERROR-MODES.md` に記載された検査の失敗を修正しながら反復する。
- Secretary のレビュー担当者が、マージ前に公開準備のプレビューで公開されるファイルと URL を確認する。
- OIDF の管理者が新しいワーキンググループを追加する。最近のプルリクエスト "Add AAuth WG"（#218）、"Add dchp wg"（#210）、"Document all steps for adding a new WG"（#217）が、リポジトリ内でのその作業を示している。
- 実装者やレビュー担当者が `sync/specs/` の同期済みソース（FAPI 2.0 Security Profile の `-04`、`-05`、`-final` など）を読み、公開版の間で何が変わったかを確認する。

## なぜ今重要か

- **きっかけ**: `subject.json` はこれをリポジトリ（`kind: repo`、候補 `openid/publication`、トラック `openid`）として挙げている。`ai_note` は空であり、選定理由はそれ以上資料に示されていない。
- **根拠となる資料**: `source.txt` のプルリクエスト一覧は、この経路を通る新しい草案が集中していることを示す。OpenID Signature Keys 1.0 の Draft 00 と 01（#220、#229）、AAuth Protocol、Budgets、Events、Supervision、Rich Resource Requests (R3) の 1.0 Draft 00（#221 から #225）、OpenID Federation Well-Known Binding 1.0 Draft 00（#219）、OpenID Connect Ephemeral Subject Identifier 1.0 Final（#211）である。
- **期待される影響**: 資料に記載のない推論である。このリポジトリは、新しい OpenID の草案や最終仕様が初めて名前を与えられて公開される場所であり、その規則（命名、必須ファイル、レビューの関門）が、実装者がいつ何を取得できるかを決める。

## 変更点

- 仕様・文書の変更の要約: `diff.txt` がないため、資料に示されたものを挙げる。README が現在の流れを説明している。最近のプルリクエストのタイトル（タイトルのみで内容は未提供）には、フォークから開かれたプルリクエストの処理（#201）、PR コメントへの検査診断の表示（#208）、OIDC ブランディング検査の文書化（#197）、ワーキンググループの追加（#210、#218）、その追加手順の文書化（#217）がある。提供された仕様のうち `-05` は `-04` と次の点で異なる。「Warning」節（OIDF の国際標準ではないという注意）と Document History が削除された。Introduction と Overview が OAuth Security BCP をインターネットドラフトではなく `RFC9700` として引用する。攻撃者モデルの参照が 2025 年 2 月 18 日付の最終版を指す。「IBA grant」が「CIBA grant」になった。著作権年が 2024 年から 2025 年になった。謝辞に Hideki Ikeda が追加された。`-final` の本文は `-05` と同一に読めたが、その `seriesInfo` の値は `fapi-security-profile-2_0-05` のままである。
- 互換性または移行上の懸念: フォークからのプルリクエストは非対応である。草案番号は 2 桁のゼロ埋めで、`-00` から始まる。ソースが外部ファイルを参照する場合、または前の版に `.zip` があった場合は `.zip` が必要である。HTML ファイルと、名前が一致するソースファイルは常に必要である。

## 技術分析

- 脅威モデルへの含意: README は、ワーキンググループの共同議長や編集者に自分のワーキンググループのサブディレクトリへのコミット権限のみを与えること、および公開の前に Secretary または共同議長の承認を要求することでアクセスを制御している。`main` へのマージが openid.net への配置と CDN の破棄を起動するため、マージ経路が信頼境界である。README は、フォークでは検査、プレビュー、承認の流れが動作しないため非対応とするが、資料は配置用の認証情報の保護方法や、検査がファイルの有無と命名以外に何を検証するかを述べていない。ここに保持された FAPI 2.0 の文書では、脅威モデルは OIDF の攻撃者モデルであり、「Security considerations」の各節が DPoP proof の再生（攻撃者タイプ A5）、認可リクエストの漏えいによる CSRF（A3）、ブラウザスワッピング、盗まれたアクセストークンの注入を挙げている。
- プロトコルフローへの含意: 保持された仕様が記述する FAPI 2.0 の流れは次のとおりである。クライアントは `redirect_uri` と PKCE の `S256` チャレンジを含む、クライアント認証付きのプッシュ型認可リクエストを送り、`client_id` と `request_uri` のみでブラウザをリダイレクトする。認可サーバーは認可コードと `iss` パラメータを返し、クライアントは `iss` を検査しなければならない。コードの有効期間は最大 60 秒、`request_uri` の `expires_in` は 600 秒未満である。トークンリクエストは MTLS または `private_key_jwt` で認証され、発行されたアクセストークンは MTLS または DPoP で送信者制約され、HTTP ヘッダーでリソースサーバーに提示される。
- 相互運用上の懸念: 公開規則は命名に厳格であり（2 桁の草案番号、一致するソースのファイル名）、不一致は Secretary が直すのではなく自動化で失敗する。FAPI 2.0 では時計のずれが明記されており、認可サーバーは未来に最大 10 秒の `iat` または `nbf` を受理しなければならず、60 秒を超えるものは拒否しなければならない。クライアントアサーションの `aud` は配列ではなく文字列の発行者識別子でなければならず、`-04` の Document History がこの明確化を記録している。サーバーは認可エンドポイントで CORS を支持してはならず、アルゴリズムは `PS256`、`ES256`、`EdDSA`（Ed25519）に限られる。

## 未解決の問題

- README はチェックエラーの修正方法を `ERROR-MODES.md` に委ねているが、そのファイルは資料に含まれないため、どのような検査がどの程度厳格かは不明である。
- 資料は、「Secretary チーム（草案の場合は WG 共同議長）」以外に誰が承認できるか、またサブディレクトリの制限がどう強制されるかを述べていない。
- 保持された `-05` と `-final` の本文では、Introduction と Overview が `RFC9700` を引用する一方、要件の一覧と「Client Impersonating Resource Owner」の節は、オープンリダイレクター、HTTP 307、client_id に関する攻撃について、依然として `I-D.ietf-oauth-security-topics` を引用している。引用された節番号が RFC 9700 と一致するかは、ここでは確認していない。
- `-final` ファイルは `seriesInfo` に `value = "fapi-security-profile-2_0-05"` を残している。これが意図的か見落としかは資料に示されていない。
- `-final` の本文は読んだ範囲で `-05` と同一に読めたが、バイト単位の比較は行っていない。

## 実験

- [ ] Lab 1: `ERROR-MODES.md` を読み、ファイルの組み合わせ（`.zip` の欠落、1 桁の草案番号、HTML と一致しないソースのファイル名）と期待される検査結果の表を作り、実際のまたはサンドボックスのプルリクエストで確認する。
- [ ] Lab 2: `sync/specs/` にある FAPI 2.0 Security Profile の三つのファイルに `diff` を実行し、上記の `-04` から `-05` への変更と、`-final` がメタデータを除いて `-05` と一致することを確認する。
- [ ] Lab 3: FAPI 2.0 の認可サーバーに対し、`iat` を未来に 5 秒、10 秒、61 秒とした `private_key_jwt` アサーション、および `aud` を文字列とした場合と要素 1 つの配列とした場合を送り、時計のずれと `aud` の要件と結果を比較する。

## 出典

- <https://github.com/openid/publication>
- <https://github.com/openid/publication/blob/main/ERROR-MODES.md>
- <https://openid.net/wg/resources/naming-and-contents-of-specifications/>
- リポジトリ内のコミット `f4ecd7f45118780829e082b05a50e30f36d4dbc8` の `sync/specs/fapi-security-profile-2_0-04.md`、`sync/specs/fapi-security-profile-2_0-05.md`、`sync/specs/fapi-security-profile-2_0-final.md`
