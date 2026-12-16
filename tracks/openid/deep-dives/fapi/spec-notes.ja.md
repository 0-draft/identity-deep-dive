# Spec Notes

## References

これはリポジトリであり、一つの仕様に依存するのではなく複数の仕様を保持している。README は次を挙げている。

- FAPI 1.0 (OpenID Connect のプロファイル): Part 1 Baseline Security Profile、Part 2 Advanced Security Profile、Client Initiated Backchannel Authentication Profile (`fapi-ciba.md`)、JWT Secured Authorization Response Mode for OAuth 2.0 (JARM、`oauth-v2-jarm.md`)、実装・導入アドバイス (Implementation and Deployment Advice)。
- FAPI 2.0 (OAuth 2.0 のプロファイル): Security Profile、Message Signing、Attacker Model、Grant Management (`oauth-v2-grant-management.md`)、Client Initiated Backchannel Authentication Profile。
- その他の文書: Cross-Browser Payment Initiation Attack、実装・導入アドバイス (Implementation and Deployment Advice)。

各文書の規範的参照は、素材には示されていない。

## Key Changes

文書の本文ではなく、最近のプルリクエストの題名だけに基づく。

- 実装アドバイス: #873 構成を他の FAPI 2.0 ドラフトに合わせる、#874 `x-fapi-interaction-id` の値は UUID の場合のみ返す、#875 組織レベルの証明書、#876 JARM のダウングレード、#877 PKCE のダウングレード (未マージ)、#878 ネイティブアプリケーション、#879 同一エンドユーザーの確認 (未マージ)、#880 エンドユーザーに表示するエラー、#881 同意画面と認可画面、#882 README の項目と文書履歴、#893 #875 から #882 を master に取り込む (未マージ)。
- FAPI-CIBA: #861 参照、安全性分析、著作権表示と注意書き、#865 署名なしのバックチャネル認証リクエストを既定とする、#866 binding message の制限、#867 TLS と JWS/JWE 要件の継承、#869 draft 04 の公開準備。
- リポジトリ: #850 Financial-grade を FAPI に変更し実装アドバイス文書を追加、#855 Bitbucket Pipelines を GitHub Actions に置き換えプルリクエストのプレビューを追加、#858 grant management の誤記修正、#860 Bitbucket のリダイレクトと仮ファイルの削除、#868 と #888 README の修正、#870 `last_updated_at`。

## Impact Analysis

- Upstream: README によれば、FAPI 1.0 は OpenID Connect の上に、FAPI 2.0 は OAuth 2.0 の上に作られている。素材にそれ以上の依存関係は示されていない。
- Downstream: FAPI プロファイルの実装者と導入担当者は <https://openid.github.io/fapi/> のドラフトを読む。公式の仕様は <https://openid.net/specs/> にある。
- Compatibility: 素材からは評価できない。#865 と #874 の題名は挙動の変更を示唆するが、その本文は示されていない。
