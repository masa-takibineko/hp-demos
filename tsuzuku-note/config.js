/*
  役割：CTO
  目的：つづくノート募集ページの外部リンク設定（Stripe）
  日付：2026-12-10

  ここが空のあいだは、申し込みボタンが「準備中」表示になります。
  paymentLink と portalUrl は stripe/setup_stripe.py を実行すると自動で書き込まれます。
  ※ ここに入れるのは公開して問題ないURLだけ。APIキーは絶対に入れない。
*/
window.SITE_CONFIG = {
  paymentLink: "https://buy.stripe.com/test_bJe5kFaY67eGcra9XmbjW00",   // Stripe 支払いリンク（月額500円）
  portalUrl: "https://billing.stripe.com/p/login/test_bJe5kFaY67eGcra9XmbjW00"      // Stripe お支払い管理ページ（解約・カード変更）
};
