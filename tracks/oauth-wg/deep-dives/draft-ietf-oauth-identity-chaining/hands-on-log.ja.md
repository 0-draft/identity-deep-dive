# 検証ログ

## 環境

- ランタイム: Keycloak 26.8.2。イメージは `quay.io/keycloak/keycloak:26.8.2`（digest `sha256:7e66a96e4739239070aeaf72e4c5decf0f7f682cfc725b9f7ea2b336eaba38b3`）で、Docker 29.9.2（サーバーのバージョンは `docker version` で確認したもので、ログには出ていない）上の 1 つのコンテナを `start-dev` モードで動かし、`http://localhost:18180` で待ち受けた。スクリプトは Python 3.15.2 で `python3 -I` として実行した。Python と Keycloak のバージョンは `vectors/` の各ログの先頭に出力される。
- ツール: Python 標準ライブラリのみ。`vectors/` のスクリプトはどれもこのログのために書いたもので、レルムは `vectors/setup.py` が管理 REST API だけを使って作る。秘密情報は使い捨てのラボ用の値である。メーリングリストのメッセージの著者のコードや設定は使っていない。メッセージはセットアップスクリプトの提供を申し出ているが、求めていない。
- バージョン: draft-ietf-oauth-identity-chaining-17。タグ 26.8.2 の Keycloak 自身のガイド（`docs/guides/securing-apps/jwt-authorization-grant.adoc`、`oauth-identity-authorization-chaining-across-domains.adoc`、`token-exchange.adoc`）。結果の説明が必要な箇所では同じタグの Keycloak のソースを読んだ（パスと行番号は下に書く）。
- 機能: 有効にする必要のある機能はなかった。26.8.2 では `JWT_AUTHORIZATION_GRANT` と `TOKEN_EXCHANGE_STANDARD_V2` が既定の機能で、有効になっている。`IDENTITY_ASSERTION_JWT`（experimental）と旧来の `TOKEN_EXCHANGE`（preview）は無効である（`vectors/setup.log`。管理 API の `serverinfo` から読んだ）。
- 日付: 2026 年 12 月 2 日

## 手順

1. Keycloak を取得して起動する: `docker pull quay.io/keycloak/keycloak:26.8.2` のあと `docker run -d --name kc-identity-chaining-lab -p 127.0.0.1:18180:18180 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=lab-admin quay.io/keycloak/keycloak:26.8.2 start-dev --http-port=18180`。コンテナはホストと同じポートで待ち受けるので、issuer の `http://localhost:18180/realms/a` は、レルム b がコンテナ内でレルム a の鍵を取りに行く URL としてもそのまま使える。
2. レルムを作る: `python3 -I vectors/setup.py > vectors/setup.log`。レルム a がトラストドメイン A、レルム b と c がトラストドメイン B と C である。レルム b と c はそれぞれ、JWT Authorization Grant を有効にした OpenID Connect の IdP としてレルム a を信頼する（レルム a の issuer と `jwksUrl`、署名検証は有効）。またその IdP を使える機密クライアントを 1 つずつ持つ（`b-client`、`c-client`）。ユーザー `alice` は 3 つのレルムすべてにいて、b と c では管理 API でレルム a のユーザー ID にリンクしてあるので、ブラウザーでのログインは要らない。レルム a には、B と C を表すクライアント（Keycloak のチェイニングのガイドと同じく、クライアント ID は B と C の issuer）、クライアントスコープ `access-b` と `access-c`（それぞれ audience マッパーを 1 つ持つ）、トークン交換用のクライアント `te-client`、B 用の audience マッパーを持つクライアントと持たないクライアントがある。`te-client` 以外のクライアントは、名前が `-full` で終わるものを除いて "full scope allowed" を無効にしてある。
3. Lab 1: `python3 -I vectors/lab1_access_token_as_grant.py > vectors/lab1_access_token_as_grant.log`。レルム a からパスワードグラントで（メッセージと同じく）トークンを得て、それぞれを `grant_type` `urn:ietf:params:oauth:grant-type:jwt-bearer`、クライアント `b-client` でレルム b のトークンエンドポイントに提示する。
4. Lab 2: `python3 -I vectors/lab2_resource_indicator.py > vectors/lab2_resource_indicator.log`。パスワードグラント、認可コードフロー（認可リクエストとトークンリクエストの両方。ブラウザーなしで動かす）、トークン交換のリクエストで `resource` を送り、得られた結果をレルム b に提示する。
5. Lab 3: `python3 -I vectors/lab3_audience_and_replay.py > vectors/lab3_audience_and_replay.log`。グラントはレルム a のトークン交換で得る。再利用の事例以外は、事例ごとに新しいグラントを使う。事例 5 では管理 API でレルム c の IdP の "Allow assertion reuse" を有効にし、終わったら元に戻す。
6. Lab 3 の事例 7 の続き: `python3 -I vectors/lab3_lifetime_wait.py > vectors/lab3_lifetime_wait.log`。`aud` が B の issuer で有効期間 600 秒のトークンを 2 つ発行し、1 つ目はすぐに、2 つ目は発行から 305 秒後に提示する。5 分ほどかかる。
7. `python3 -m compileall -q vectors` を実行し、セットアップとすべての Lab をもう一度作業用ディレクトリに出力して、`cmp` で比べる。
8. `docker rm -f kc-identity-chaining-lab`。

## 結果

- Lab 1: レルム b への提示 8 回のうち 5 回が受け入れられた。
  - 受け入れられたもの: レルム a のトークン交換で得たグラント（`typ` `JWT`、`aud` は B の issuer。Keycloak のチェイニングのガイドどおりの基準ケース）、パスワードグラントで得た `typ` `at+jwt`、`aud` が B の issuer のアクセストークン（audience マッパー）、その `typ` `JWT` 版、`typ` `JWT` で `aud` が B のトークンエンドポイント URL のアクセストークン、そして ID トークン（ヘッダーの `typ` は `JWT`、ペイロードの `typ` は `ID`）。この ID トークンは、クライアント ID が B の issuer であるレルム a のクライアントに発行されたもので、その `aud` は B の issuer になる。受け入れられた応答はどれも、alice のレルム b のユーザーに対するレルム b のアクセストークンで、リフレッシュトークンは含まない。
  - 拒否されたもの: `aud` のない `at+jwt` アクセストークン（"Invalid token audience"）と、full scope allowed を有効にしたマッパー付きクライアント 2 つのトークン。後者は `aud` が [B の issuer, `account`] になり、`at+jwt` でも `JWT` でも "Multiple audiences not allowed" で拒否された。
  - トークン交換で得たグラントと、`jwt-mapper` クライアントのアクセストークンは、レルム b から見て区別がつかない。ヘッダーのキー（`alg`、`kid`、`typ`）も `kid` も同じで、ヘッダーの `typ` は `JWT`、ペイロードの `typ` は `Bearer`、`aud` も同じである。トークン交換の応答は `issued_token_type` が `urn:ietf:params:oauth:token-type:access_token`、`token_type` が `Bearer` だった。-17 の Figure 3 の型である `urn:ietf:params:oauth:token-type:jwt` を `requested_token_type` で求めると、400 "requested_token_type unsupported" が返った。違いは `jti` の接頭辞（トークン交換は `onrtte:`、パスワードグラントは `onrtro:`）と、`te-client` の full scope allowed から来る `realm_access` と `resource_access` だけである。
  - タグ 26.8.2 のソースでは、`services/src/main/java/org/keycloak/protocol/oidc/grants/JWTAuthorizationGrantType.java` がヘッダーの `typ` を読むのは（88 行目）、experimental の `IDENTITY_ASSERTION_JWT` 機能が有効なときに `oauth-id-jag+jwt` のアサーションを ID-JAG 用の検証器に回すためだけである（94 行目と 95 行目）。既定の検証器は `typ` を見ない。
- Lab 2: レルム a は 9 件のリクエストのうち 8 件にトークンを返したが、`resource` を含む 7 件のどれも、`resource` を反映したトークンにはならなかった。レルム b に提示した 6 件のうち、受け入れられたのは 1 件だった。
  - `resource` を B の issuer にしたパスワードグラントと、B のトークンエンドポイントにしたパスワードグラント: 200、`typ` `at+jwt`、`aud` クレームなし。レルム b は "Invalid token audience"。
  - 認可リクエストとトークンリクエストの両方で `resource` を B の issuer にした認可コードフロー: 200、`aud` なし。レルム b は "Invalid token audience"。
  - `resource` に B の issuer だけを指定したトークン交換: 200、`aud` は `account`。レルム b は "Invalid token audience"。`resource` とスコープ `access-b` を指定すると、`aud` はスコープのマッパーから来る [B の issuer, `account`] になり、レルム b は "Multiple audiences not allowed"。
  - `resource` も `audience` もないトークン交換: 200。`resource` を `https://unknown.example/as` にしたもの: 200。
  - `audience` を B の issuer にし、スコープ `access-b` を付けないトークン交換: 400 `invalid_request` "Requested audience not available"。`audience` パラメーターは、スコープやロールがすでに加えた audience を絞り込むだけである。Keycloak のトークン交換のガイドもそう書いており、さらに "Token exchange does not yet have support for the `resource` parameter" と書いている。
  - `audience` を B の issuer、`resource` を C の issuer、スコープを `access-b access-c` にしたトークン交換: `aud` は B の issuer だけで、レルム b は受け入れた。
- Lab 3: `vectors/lab3_audience_and_replay.log` では提示 14 回のうち 6 回、`vectors/lab3_lifetime_wait.log` では 2 回のうち 1 回が受け入れられた。
  - B 宛ての単一 audience のグラント: B で受け入れられ、その後は B でも C でも "Token reuse detected"。
  - 新しい B 宛ての単一 audience のグラントを先に C に提示: C で "Invalid token audience"、その後 B で "Token reuse detected"。C での失敗した提示がグラントを使い切った。`JWTAuthorizationGrantType.java` では、`jti` を記録する `validateTokenActive`（144 行目）が `validateTokenAudience`（185 行目）より先に動く。`services/src/main/java/org/keycloak/authentication/authenticators/client/AbstractBaseJWTValidator.java` では、一度きりの使用を記録するキーが検証器のクラス名と `jti` だけでできていて（110 行目と 111 行目）、レルムを含まない。そのため 1 つの Keycloak インスタンス上のレルムはこのキーを共有する。
  - audience が 2 つのグラント（`audience` に B と C を指定してレルム a のトークン交換が発行した `aud` [C の issuer, B の issuer]）: B でも C でも "Multiple audiences not allowed"。Keycloak の JWT Authorization Grant のガイドは、`aud` に複数の値を持つアサーションを拒否すると書いている。`validateTokenAudience` は複数の audience を許さない設定で呼ばれる（185 行目。検査は `AbstractBaseJWTValidator.java` の 132 行目）。
  - C 宛ての単一 audience のグラント: B で "Invalid token audience"、C で受け入れられた。
  - レルム c で "Allow assertion reuse" を有効にすると、C 宛ての 1 つのグラントが 3 回中 3 回受け入れられた。
  - レルム b が発行したアクセストークンをレルム c に提示: "No Identity Provider for provided issuer"。
  - `aud` が B の issuer で有効期間 600 秒のアクセストークンを発行直後に提示: 受け入れられた。IdP のアサーションの最大有効期間は既定で 300 秒である。`validateTokenActive` は再利用キャッシュの保持期間をその最大値で切り詰め、現在時刻が `iat` に最大値を足した時刻を過ぎたときだけアサーションを拒否する（85 行目から 91 行目）。`vectors/lab3_lifetime_wait.log` では、同じ種類の 2 つ目のトークンを発行から 305 秒後（`exp` まではまだ 295 秒ある）に提示すると、"Token was issued too far in the past to be used now" で拒否された。
- 2026 年 12 月 1 日のメッセージとの比較: メッセージが報告する 3 つの事例では結果が一致した。`aud` が B の issuer の `at+jwt` アクセストークンは受け入れられ、B はリンクされたユーザー用のトークンを発行した。同じマッパーの `JWT` トークンも受け入れられ、`aud` のない `at+jwt` トークンは同じ文言の "Invalid token audience" で拒否された。設定に 1 つ違いがある。Keycloak の新しいクライアントの既定（full scope allowed が有効）では、マッパーのトークンに `aud` `account` も入り、レルム b は "Multiple audiences not allowed" で拒否する。再現には full scope allowed を無効にする必要があった。メッセージは、そのトークンの `aud` がどうやって 1 つになったかを書いていない。メッセージにない結果として、レルム b は `aud` が自身のトークンエンドポイントのトークンも、`aud` が自身の issuer の ID トークンも受け入れた。また、チェイニングのガイドがグラントとして使う Keycloak 自身のトークン交換の出力も、`typ` `JWT` のアクセストークンそのものだった。
- -17 との比較: Section 2.3.3 は、`aud` の要件は "to prevent clients from, among other things, presenting access tokens as an authorization grant" のためにあると書いている。この環境では、その要件はそれを防がなかった。B は、Section 2.4.2 が認める 2 つの `aud` の形のどちらでも、A のアクセストークンと ID トークンを受け入れた。Section 2.3.1 は `resource` か `audience` のどちらかを REQUIRED とし、Section 2.3.2 は指定された resource が未知なら A は "MUST deny the request" としている。レルム a のトークン交換はその両方のリクエストを受け付けた（Lab 2）。Keycloak のチェイニングのガイドはこのフローを標準のトークン交換から組み立てており、トークン交換のガイドは `resource` に対応していないと明記している。Section 2.3.3 は `aud` に複数の認可サーバーを入れることを認め、1 つにすることを RECOMMENDED としている。Keycloak の受け取り側は 1 つしか受け入れない。Section 5.5 は緩和策の 1 つに一度きりの使用を挙げている。レルム b は既定でそれを強制し、再利用を許すと 1 つのグラントを 3 回受け入れた。Section 5.4 は B がリフレッシュトークンを発行すべきでない（SHOULD NOT）としている。レルム b は受け入れたどの事例でもリフレッシュトークンを発行しなかった。

## 失敗パターン

- "full scope allowed"（Keycloak の新しいクライアントの既定）が有効なクライアントの audience マッパーは、B の issuer に加えて `account` を入れる。するとレルム b は複数の audience を理由にトークンを拒否するので、メッセージの結果は `aud` が 1 つのトークンでしか再現しない。
- `audience` だけを指定したトークン交換は "Requested audience not available" を返す。その audience を加えるクライアントスコープ（ここでは `access-b`）も一緒に要求する必要がある。
- Keycloak はログイン用の Cookie に `Secure` を付ける。ブラウザーは `http://localhost` にも送るが、Python の Cookie jar は送らないので、`kc.authorize` が手で転送している。
- `python3 -I` はスクリプトのディレクトリを `sys.path` から外すので、各 Lab のスクリプトは `kc.py` をパスで読み込む。
- 実行ごとに変わる値: ログでは UUID、鍵 ID、時刻を置き換えている。トークン交換の結果の `exp` はサブジェクトトークンの `exp` で頭打ちになる（別に確かめたところ、3 秒前のサブジェクトトークンからは 297 秒のグラントが返った）。そのため 2 つのリクエストの間で秒の境目をまたぐと、`expires_in` と `exp` が 300 ではなく 299 になる。Lab 2 の 2 回目の実行で違ったのはこの値だけで、セットアップのログとほかの Lab のログはバイト単位で一致した。
- このマシンではポート 18080 を別のローカルサーバーが使っていたので、18180 を使った。

## 次にやること

- `IDENTITY_ASSERTION_JWT` を有効にし、ID-JAG のプロファイルが求めるとおり、レルム b が `typ` `oauth-id-jag+jwt` のアサーションを Lab 1 のトークンと区別して扱うかを確かめる。
- クライアントポリシー（`jwt-claim-enforcer` の executor）で、トークン交換の出力だけが持つクレームをレルム b に要求させられるかを確かめる。
- `jti` が早い段階で記録され、しかもレルム間で共有されるため、グラントを持つ者は同じインスタンスの別のレルムでそれを使い切り、B での本来の利用を止められる。これはドラフトではなく Keycloak の問題である。まだどこにも報告していない。
