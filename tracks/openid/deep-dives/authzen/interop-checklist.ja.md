# Interop Checklist

- [ ] `build-rfc` マトリクスの全文書をビルドし、どれもレンダリングできることを確かめる。1 つの文書が失敗してもほかのビルドは止まらないため。
- [ ] README に載っている全文書に、マトリクスのエントリーと公開された HTML へのリンクがあることを確かめる（マトリクスは README に載っていない廃止済みの `authzen-mcp-profile-1_0` も公開している）。
- [ ] `for_each` を許すバインディング（#810）で、上限より長いリストと空のリストを送り、PEP がどちらも写像エラーとして扱い、フェイルクローズすることを確かめる。
- [ ] COAZ-MCP の `completion/complete` の id 式を、#817 の前の版と後の版で比べる。
- [ ] COAZ-MCP のデプロイがどの MCP リビジョンを前提にしているかを記録する。`main` の本文はリビジョンを指定しておらず、#735 は 2026-07-28 を対象にする。
- [ ] 独自の分解を定めるトークン発行のバインディング（#815）で、再構成した `authorization_details` に PDP が拒否したものが入っていないことを確かめる。
- [ ] ポリシーが義務を要求し、PEP が `supported_mandatory_extensions` に `obligations` を載せていないとき、PDP が `obligations` メンバーなしの DENY を返すことを確かめる。
- [ ] オプトインした PEP に対し、`supported_obligations` に載っていない型の義務を PDP が送らないことを確かめる。
- [ ] Standard Types Profile の `step-up`、`notification`、`session_termination` の義務の型を、実行できる PEP とできない PEP の両方で試す。
- [ ] メタデータを持たない PDP に対して、#818 の提案どおりの挙動を確かめる。メタデータが「ない」とされるのは `404` のときだけで、タイムアウト、`5xx`、検証に失敗したメタデータでは PEP は既定のパスに切り替えない。
- [ ] AROP を 3 つのバインディング（Deferred Token Response、CIBA、Transaction Authorization Challenge）それぞれで試し、発行されたトークンの有効期間が記録された承認の期限を超えないことを確かめる。
- [ ] #756 が入ったら、承認スコープの照合が `subject.properties.act` を比較し、あるアクターで得た承認が別のアクターに使えないことを確かめる。
- [ ] ある主体について、Authorization Claims Profile が出す `groups`、`roles`、`entitlements` が、置き換え前のディレクトリのものと一致することを確かめる。
- [ ] PDP に対して Todo の相互運用シナリオを実行し、どのプロファイルを（あれば）使うかを記録する。
