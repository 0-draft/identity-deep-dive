# Spec Notes

## References

これはリポジトリなので、一つの仕様に依存するのではなく複数の仕様を保持している。`master` の README は次を挙げている。

- FAPI 1.0 (「a profile of OpenID Connect」): Part 1 Baseline Security Profile と Part 2 Advanced Security Profile (いずれも Final)、Client Initiated Backchannel Authentication Profile (`fapi-ciba.md`、Implementer's Draft 1。作業版は draft 04)、JWT Secured Authorization Response Mode for OAuth 2.0 (JARM、`oauth-v2-jarm.md`、Final。作業版は「Draft 05 incorporating errata set 1」)、Implementation and Deployment Advice (`Financial_API_Implementation_And_Deployment_Advice.md`、最終更新は 2022 年 1 月)。
- FAPI 2.0 (「a profile of OAuth 2.0」): Security Profile、Message Signing、Attacker Model (いずれも Final)、Grant Management (`oauth-v2-grant-management.md`、Implementer's Draft 1。作業版は -04)、同じ CIBA プロファイル。
- その他の文書: Cross-Browser Payment Initiation Attack と、もう一度 Implementation and Deployment Advice。

状態は <https://openid.net/wg/fapi/specifications/> (2026 年 12 月 16 日) による。FAPI 2.0 Implementation Advice (`FAPI_2_0_Implementation_Advice.md`、`fapi-2_0-implementation_advice-01`) はリポジトリにあり、ドラフトサイトにもビルドされているが、`master` の README に載るのは #893 のマージ後である。FAPI-CIBA の規範的参照は、OpenID Connect CIBA Core、FAPI 1.0 Part 1 と Part 2、FAPI 2.0 Security Profile、RFC 7521、RFC 9396、BCP 247 である。

## Key Changes

プルリクエストの本文と差分による。

- `master` に入った FAPI 2.0 Implementation Advice の変更: #873 前付けを他の FAPI 2.0 ドラフトに合わせる (アドバイス本文の変更なし)。#874 AS と RS は `x-fapi-interaction-id` が UUID のときだけその値を返し、それ以外は新しい UUID を設定する。RFC 4122 の代わりに RFC 9562 を引く。
- stack にあり #893 (未マージ) で入る FAPI 2.0 Implementation Advice の変更: #875 組織単位の証明書、#876 JARM のダウングレード、#877 PKCE のダウングレード (未マージ)、#878 ネイティブアプリとアプリ間連携、#879 同じエンドユーザーかの確認 (未マージ)、#880 エンドユーザーに出すエラー、#881 同意画面と認可画面、#882 README の項目と文書履歴。#875、#876、#878、#880、#881、#882 はマージ済みと表示されるが、入った先は stack の次のブランチで、`master` ではない。
- FAPI-CIBA: #861 参照先を RFC 9396、RFC 9493、RFC 10027/BCP 247、Final 版 FAPI 2.0 Security Profile に更新し、FAPI 2.0 の形式的安全性分析を引用し、著作権表示と注意書きを更新。#865 認可サーバーは、FAPI 2.0 のプロファイルが署名付きを求めない限り署名なしリクエストに対応しなければならず、FAPI 1.0 のサーバーは署名付きにも対応しなければならず、FAPI 2.0 のクライアントは署名なしで送るべきとする。#866 消費デバイスが攻撃者の手にあると binding message では守れない。#867 TLS と JWS/JWE の要件は FAPI 1.0 Part 1 と Part 2、または FAPI 2.0 に従い、CIBA 独自の TLS とアルゴリズムの節を削除。#869 draft 04 にして文書履歴を追加。
- Grant Management: #858 誤記と例の修正。#870 -04 で `last_updated` を `last_updated_at` に改名。
- リポジトリ: #850 と #888 README の見出しと題を「Financial-grade API」から FAPI に変更。#855 Bitbucket Pipelines を GitHub Actions に置き換え、プルリクエストのプレビューと GitHub Pages への公開を追加。#860 Bitbucket へのリダイレクト用ファイルと放棄された仮ファイルを削除。#868 README の CIBA と FAPI 2 へのリンクを修正。

## Impact Analysis

- Upstream: README によれば、FAPI 1.0 は OpenID Connect の上に、FAPI 2.0 は OAuth 2.0 の上に作られている。FAPI-CIBA は OpenID Connect CIBA Core のプロファイルで、クロスデバイスの安全性については BCP 247 (RFC 10027) を参照する。
- Downstream: 実装者は <https://openid.net/specs/> の Final 版を基準にする。<https://openid.github.io/fapi/> のドラフトは、まだ承認されていない編集を含む。
- Compatibility: #865 は FAPI 2.0 での CIBA リクエストの既定を署名なしに変える。#867 は CIBA の TLS とアルゴリズムの規定の出どころを変える。#870 は Grant Management の項目名を変える。#874 は `x-fapi-interaction-id` のどの値を返すかを変えるが、載っている文書は OIDF の標準ではないアドバイスである。
