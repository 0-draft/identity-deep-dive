# 仕様ノート

## 参考文献

規範的参照 (Section 16.1 に記載): RFC 6749、6750、7009、7519、7521、7523、7800、8705、7662、8414、9728、8693、9068、8707、9449、RFC 2119 と RFC 8174 (BCP 14)、OpenID Connect Core 1.0、`draft-ietf-oauth-transaction-tokens-11`、`draft-ietf-wimse-workload-creds-03`、`draft-ietf-wimse-wpt-02`、`draft-ietf-oauth-identity-assertion-authz-grant-06`、`draft-mora-oauth-entity-profiles-02`、`draft-parecki-oauth-jwt-dpop-grant-02`。

参考情報としての参照 (Section 16.2 に記載): RFC 8792、`draft-ietf-oauth-identity-chaining-17`、OpenID Federation 1.0。

## 主な変更

`diff.txt` は提供されていない。ドラフトの Document History によれば、`-00` は作業部会の最初の版で、`draft-mcguinness-oauth-actor-profile-02` から技術的変更なしで採用された。本仕様が定める内容は次のとおり。

- アクターオブジェクト: `sub` と `iss` は必須 (REQUIRED)、`sub_profile` は任意 (OPTIONAL)、`(act.iss, act.sub)` が正規のアクター識別子であり、`client_profile` は `act` の中に現れてはならない (Section 3.4)。
- チェーン: 一本の線形な入れ子の `act` チェーン、深さ 1 を相互運用上の最小とするローカルな深さ上限、内側のアクターは参考情報のみ、黙った切り詰めの禁止 (Section 3.6、3.6.1、3.6.2)。
- リクエストごとの出力チェーン (Table 4) と提示者の遷移、すなわち継続 (束縛またはベアラー) と再束縛 (Table 7、Section 5.4)。
- JWT アサーショングラントの規則: `jti` の必須化、自己発行グラントの既定での拒否、`cnf` の検証と一回限りの再送防止規則 (Section 4.1 から 4.3)。
- subject_token と actor_token の種別ごとの Token Exchange 入力規則、認可入力にのみ使う `may_act`、TTS の規則 (Section 5、7)。
- リソースサーバーの手順、(サブジェクト, アクター) の組によるアクター認可、`chain_complete` を含むイントロスペクションのメンバー (Section 8)。
- エラーコード `actor_unauthorized` とエラーの優先順位 (Section 9)。
- メタデータ `actor_profile_token_exchange` と `actor_profile_required`、およびグラントプロファイル URN `urn:ietf:params:oauth:grant-profile:actor-profile` (Section 10、15)。

## 影響分析

- 上流: RFC 8693 (`act`、`may_act`)、RFC 9068、RFC 7523、RFC 9449、RFC 8705、Transaction Token、ID-JAG、Entity Profiles (`sub_profile`、`entity_profiles_supported.actor`) の上に成り立つ。`cnf` を持たないグラントについての ID-JAG のトークン種別の選択を狭め (Section 4.3)、`jti` を必須とし (Section 4.1)、二つの個人ドラフトを規範的参照とする (Section 16.1)。
- 下流: 委任されたエージェントやワークロードのトークンを扱う認可サーバー、Transaction Token Service、リソースサーバーが処理規則を実装することになる。リソースサーバーは (サブジェクト, アクター) の認可を加え、来歴と省略の印にはコンパニオンプロファイルが想定されている (Section 3.6.3、11)。IANA には URN 一件、メタデータ名二件、エラー一件、イントロスペクションのメンバー一件の登録が求められている (Section 15)。
- 互換性: `act` に `iss` を欠くトークンは準拠せず、準拠が必要な場合は拒否される (Section 3.4)。委任アクセス要件のないリソースは、`act` のないトークンを引き続き受理できる (Section 8.1)。メタデータで対応を公開しても、それだけで個々の交換に準拠が必要になるわけではない (Section 3.1)。コア・プロファイルのみに準拠する実装は、コンパニオンのクレームを無視する (Section 11)。
