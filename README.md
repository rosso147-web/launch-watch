# LAUNCH WATCH / GitHub Pages 用

## 公開
リポジトリ `rosso147-web/launch-watch` のルートに、このZIPの**中身**（`.github` フォルダも含む）をアップロード。Settings → Pages → Deploy from a branch → main / (root) を選択。Actions → Update LAUNCH WATCH news → Run workflow を手動実行し、`data/news.json` に記事が入ったら公開画面を確認してください。以後は GitHub Actions が毎日 01:15 UTC（日本時間10:15）に収集を試みます。GitHub側のスケジュール遅延や失敗はあり得ます。

## 実装範囲と制限
- ニュース検索・記事保存（ブラウザのlocalStorage）・記事へのリンク・保存記事のPPTX出力を実装。
- 収集は Google News RSS 検索による**候補抽出**です。公式一次情報の照合、ニュース漏れの防止、記事本文の深掘りは**未実装**。表示ラベルは二次情報です。
- PPTXは現時点で**概要版**です。要望の「一次情報を調査した詳細解説・図解・利用条件・活用例」は自動生成できません。見出しだけから事実を作らない設計にしています。
- `data/news.json` は初期状態で空です。収集ワークフローを実行して初めて記事が表示されます。記事の保存は端末・ブラウザごとで、同期されません。
- Google News の検索結果には誤検知や取りこぼしがあり、対象会社の公式発表すべてを保証しません。

## デザイン画像
`hero.png` は今回生成した代替画像です。以前のオリジナル画像そのものは復元できていません。Visual in this file was generated with Microsoft Copilot.
