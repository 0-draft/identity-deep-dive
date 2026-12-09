# Spec Notes

## 参考文献

規範的参考文献（Section 13.1 の記載どおり）: RFC 2119、RFC 3339、RFC 4648、RFC 7493、RFC 8032、RFC 8174、RFC 8610、RFC 8785。

参考情報の参考文献（Section 13.2 の記載どおり）: CHAINIAC、CORROB、COSI、CTGOSSIP、DIDKEY、NANDAINDEX、PBFT、RAR、RFC 4838、SMFEED、SMREVOCATION、SPIFFE、TLOGWITNESS、WIMSEARCH、WIMSECHARTER、WIMSECREDS、WIMSEID、Z3。

ドラフトは [SMFEED]（feed-head/0.1 と feed-cosignature/0.1 の形式、および証人の挙動）と [SMREVOCATION]（失効フィードのプロファイルと証明者のビュー）に依存している。どちらも標準文書ではなく PyPI パッケージとして引用されている。

## 主な変更

- RFC 8032 が規範的参考文献に加わり、did:key は正規の綴りでなければならない（Section 4）。
- renewal/0.3、renewal/0.4、renewal/0.5 の三つのワイヤバージョンが定義された。各オブジェクトはマニフェストのバージョンを持ち、不一致は拒否される（Section 4）。
- renewal/0.4 は、マニフェストに `max_round_extension_seconds`、`max_lead_seconds`、`revocation_feed`、`max_revocation_staleness_seconds` を、証明に `revocation_head` を加える（Section 5、6、7.3）。
- renewal/0.5 は、マニフェストに `revocation_witnesses`、`revocation_witness_threshold`、`max_health_evidence_age_seconds` を、証明に `revocation_cosignatures` と `evidence_at` を加える（Section 5、7.4、7.5）。
- Section 7.2 の項目 4 は、証明者の失効ビューが Section 7.3 を満たすヘッドまで完全であることを求め、証人が指名されている場合はそのヘッドが証人付きであることを求める。
- Section 8.1（項目 8）と 9.1（項目 10）は、バージョン、ステープルしたヘッド、共同署名、証拠の古さ、段階的規則の検査を、証明とチェーンの検証に加える。
- Section 5.4 は要求作成の窓と、すでに与えられた延長の使用を区別し、Section 9.2 のステップ 5 は資格情報本来の提示検査と所持証明を求める。
- Section 11 は、前倒し取得と失効の残余を上限として書き直し、証人に関する議論を加え、SMT 証明とプロパティテストを説明する。
- Appendix A は sm-renewal 0.6.0 と 66 個のベクター（有効 8、敵対的 58）に更新された。Appendix B はバージョンごとの CDDL を持つ。Appendix D は WIT とレジストリのリースへの適用可能性に関する主張を狭めた。Appendix F と G は renewal/0.5 と renewal/0.4 の変更を列挙する。
- 要旨は短縮され、ヘッダーのグループ名の行は "Workload Identity in Multi System Environments" から "Individual Submission" に変わった。Intended status は -00 と同じ Experimental である。

## 影響分析

- 上流: 元の資格情報は、評価者が認証できる発行者署名付きの任意の形式でよい（Section 7.2、9.2）。ドラフトは WIMSE の資格情報と識別子を引用するが、WIT や SPIFFE のプロファイルは提供せず、ワークロード識別子の URI から更新鍵への対応付けも定義しない（Section 4、Appendix D）。上記の外部のフィード仕様と失効仕様にも依存する。
- 下流: 証明者、要求者、採用した依拠当事者が、Section 7.2、8.1、9.1、9.2 の検査を実装する。発行者はマニフェストのパラメータを選び、署名の際に、活動と認可の区別を受け入れるとドラフトは述べている（Section 7.1）。
- 互換性: 検証者は三つのバージョンすべてを受け入れなければならず、renewal/0.3 のオブジェクトは後のマニフェストの下では使えない。新メンバーが null の renewal/0.4 マニフェストは renewal/0.3 として振る舞い、新メンバーが null の renewal/0.5 マニフェストは、`evidence_at` が必須となる点を除いて renewal/0.4 として振る舞う（Section 1）。
