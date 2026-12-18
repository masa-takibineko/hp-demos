# 縦型ショート動画テンプレート
楽天アフィリエイト (@make_your_lifeeasy) 用の縦型動画（1080×1920）生成スクリプト。

Threads / Instagram Reels / YouTube Shorts に対応。

---

## 動画の構成（全24秒）

| シーン | 秒数 | 内容 |
|--------|------|------|
| hook | 3秒 | 冒頭3秒で結論 — 商品名＋ベネフィット |
| features | 6秒 | 特徴・スペック3点 |
| cost | 7秒 | コスパ計算（価格・寿命・1日あたり）|
| cta | 5秒 | 楽天リンクへの誘導 |
| pr | 3秒 | #PR 表記（必須）|

---

## 使い方

### 1. 依存パッケージの確認
```bash
pip install pillow
# ffmpeg が必要（macOS: brew install ffmpeg）
```

### 2. 台本ファイルを作る
`sample_script.json` をコピーして商品情報を書き換えるだけ。
```bash
cp sample_script.json my_product.json
# テキストを商品に合わせて編集
```

### 3. 動画を生成
```bash
python3 generate_video.py my_product.json output/my_product.mp4
```

### 4. 動画を投稿
生成されたMP4をThreads / Reels / Shortsにアップロード。
投稿文は **むぎが作成**、投稿も **むぎが実施**。

---

## ファイル構成

```
affiliate-video-template/
├── generate_video.py    # 動画生成スクリプト（触らなくてOK）
├── template.json        # シーン構成のテンプレート（構造の参考用）
├── sample_script.json   # サンプル台本（モニタースタンド紹介）
└── output/
    └── sample.mp4       # サンプル動画（24秒・1080×1920）
```

---

## 台本の書き方

`sample_script.json` の `"text"` フィールドを変えるだけ。
シーン構成（5シーン）・秒数・レイアウトはそのまま使える。

```json
{
  "scenes": [
    {
      "id": "hook",
      "duration": 3,
      "elements": [
        { "type": "text", "text": "在宅デスクを整えるなら", ... },
        { "type": "text", "text": "モニタースタンド", ... },
        ...
      ]
    },
    ...
  ]
}
```

---

## 約束事
- 使っていない物を「使ってよかった」と書かない
- コスパ計算は実際の数字で（捏造しない）
- PR表記は必ず最後のシーンに入れる
- 投稿はむぎが行う（Claude Codeは投稿しない）
