# Interop Checklist

- [ ] `build-rfc` マトリクスの全文書をビルドし、それぞれがレンダリングできることを確認する。1 つの文書の失敗は他の文書のビルドを止めないためである。
- [ ] README に挙げられた全文書にマトリクスのエントリーと公開された HTML へのリンクがあることを確認する。
- [ ] `for_each` を使う COAZ の `evaluations` エントリー（#810）を、ファンアウトに対応しない PDP に対して試し、失敗の様子を記録する。
- [ ] COAZ-MCP の `completion/complete` の id 式を、#817 より前の版と後の版で照合する。
- [ ] COAZ-MCP の既定写像が対象とする MCP のリビジョンを明記していることを確認する（#735 は 2026-07-28 を挙げている）。
- [ ] 認可サーバーからトークン発行の決定リクエストを送り、型ごとのバインディングがセル評価と分解を供給できることを確認する（#815）。
- [ ] `supported_mandatory_extensions` に義務の型を載せていない PEP に、その型に依存する決定が送られないこと、および義務を実行できない PEP がフェイルクローズすることを検証する。
- [ ] Standard Types Profile の `step-up`、`notification`、`session_termination` の義務の型を、適合する PEP と適合しない PEP の両方に対して試験する。
- [ ] メタデータを提供しない PDP を #818 で提案された挙動に照らして確認し、`authzen-configuration` による探索がどう失敗するかを確認する。
- [ ] Access Request OAuth Profile を 3 つの完了メカニズム（Deferred Token Response、CIBA、Transaction Authorization Challenge）のそれぞれで確認し、承認が発行されたトークンで終わることを確認する。
- [ ] 承認後に発行されたトークンが、#756 と #737 で議論されているとおり、アクターと承認スコープに結び付いていることを確認する。
- [ ] ある主体について、Authorization Claims Profile が生成する `groups`、`roles`、`entitlements` が、置き換え対象のディレクトリのものと一致することを確認する。
- [ ] PDP に対して Todo の相互運用シナリオを実行し、それがどのプロファイルを（あれば）対象とするかを記録する。
