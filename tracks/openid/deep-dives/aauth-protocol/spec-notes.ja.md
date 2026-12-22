# 仕様ノート

## 参照文献

主な規範的参照（Section 17.1）:

- OpenID Signature Keys 1.0: `Signature-Key` ヘッダー、鍵の発見、署名のエラーコード。
- RFC 9421（HTTP Message Signatures）と RFC 9530（`Content-Digest`）: リクエストへの署名の方法。
- RFC 7519（JWT）、RFC 7515（JWS）、RFC 7517（JWK）、RFC 7638（JWK Thumbprint）、RFC 7800（`cnf`）: トークンの形式と鍵への結び付け。
- RFC 9864 と RFC 9964: アルゴリズムを完全に特定する識別子と、ML-DSA の識別子。
- OpenID Connect Core 1.0: 身元に関するスコープ、クレーム、リクエストのヒント。
- RFC 9457（problem details）と RFC 9651（structured fields）: エラーの本文と `AAuth-Requirement` ヘッダー。

参考情報としての参照と関連仕様（Section 1.5、17.2）:

- AAuth R3（語彙に基づく認可）、AAuth Budgets、AAuth Events、AAuth Supervision、AAuth Bootstrap。
- OpenID Federation Well-Known Binding 1.0 と OpenID Connect Enterprise Extensions 1.0。
- RFC 9449（DPoP）と RFC 9635（GNAP）。Appendix C で比較されている。

## 主な変更

draft 00 が定義するもの:

- `typ` で区別する 4 種類の JWT: `aa-agent+jwt`、`aa-person+jwt`、`aa-resource+jwt`、`aa-auth+jwt`（Section 15.5）。
- トークンの有効期間: agent token は 24 時間を超えるべきではない（SHOULD NOT）。person token と auth token は 1 時間を超えてはならない（MUST NOT）。resource token は 5 分を超えるべきではない（SHOULD NOT）（Section 5.3.1、6.7.1、7.1.2、9.4.1）。
- 3 つの HTTP ヘッダー: `AAuth-Requirement`、`AAuth-Access`、`AAuth-Capabilities`（Section 15.1）。
- 7 つの requirement の値: `agent-token`、`person-token`、`auth-token`、`interaction`、`approval`、`clarification`、`claims`（Section 11.6.2）。
- person server の必須（REQUIRED）エンドポイント 2 つ: `person_token_endpoint` と `auth_token_endpoint`。interaction、permission、audit、mission の各エンドポイントは任意（OPTIONAL）である（Section 7）。
- 任意の mission: 人が承認する説明文であり、SHA-256 ハッシュで識別され、トークンには `mission_s256` として入る（Section 8）。
- 呼び出しの連鎖と、1 段までのサブエージェント（Section 10）。
- `(iss, jti)` をキーとするトークンの失効と、下流のサーバーへの連鎖（Section 11.12）。

2026 年 12 月 23 日の時点で未マージの提案: #23（署名アルゴリズム）、#24（grease の鍵）、#32（アカウント）、#36（リンク関係の文言）。自動化された Supervisor が読む内容についての #26 は、作成者が当日中にクローズした。

## 影響分析

- Upstream: OpenID Signature Keys は署名ヘッダーとそのエラーを定義しているため、そこでの変更はこのプロトコルに直接及ぶ。このドラフトは一部をさらに厳しくしている。エージェントは `jwt` スキームを使わなければならず（MUST）、署名の失敗はすべて `401` となる（Section 11.3.2、11.3.4）。
- Downstream: エージェントには、鍵、agent provider、HTTP 署名のライブラリが必要になる。リソースは署名の検証だけで止めることも、person token、resource token、access server へ進むこともできる（Section 12.3）。最も負担が大きいのは person server で、同意、宛先ごとの識別子、mission、失効の記録を担う。
- Compatibility: リソースは既存の OAuth 環境を `AAuth-Access` の背後に残せる（Section 12.1）。issue #33 が挙げるとおり、どの文書も版やスキーマの識別子を持たない（Section 11.7）。そのため、異なる版のドラフトに基づく 2 つの実装が、版の違いに気付く方法は定義されていない。
