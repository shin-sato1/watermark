# Watermark Editor (Tkinter)

画像に透かし文字やロゴを重ねて、位置・サイズ・透明度を調整し、元の解像度で保存できるデスクトップアプリです。  
Python / Tkinter / Pillow で作成した学習用プロジェクトです。

## Features

- 画像ファイルを選択してプレビュー表示（メインウィンドウの横に表示）
- 透かしテキストの追加（サイズ・透明度の調整）
- 透かしロゴ画像の追加（サイズ・透明度の調整）
- プレビュー上でマウスドラッグしてテキスト／ロゴの位置を変更
- リセット（透かしをすべてクリア）
- 合成結果を元画像と同じ解像度で PNG 保存（`test_1.png`, `test_2.png`, … と連番）

## Requirements

- Python 3.10+（推奨）
- [Pillow](https://pypi.org/project/Pillow/)
- **macOS**（テキスト描画に macOS 標準フォントを使用）

tkinter は Python 標準ライブラリに含まれます（別途インストール不要なことが多いです）。

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd day85

python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install Pillow
```

## Usage

```bash
python main.py
```

### 基本的な流れ

1. **画像を選択** — 編集したい元画像を開く（プレビューウィンドウが表示されます）
2. **透かし文字** — テキストを入力し、サイズ・透明度を調整して「テキスト入力」
3. **透かしロゴ** — ロゴ用画像を選び、サイズ・透明度を調整
4. **位置調整** — プレビュー上でクリック＆ドラッグして移動
5. **保存** — 「保存」で元解像度の PNG を出力（カレントディレクトリに `test_N.png`）

### その他

- **リセットする** — 追加したテキスト・ロゴをすべて削除
- 別の画像を選び直すと、透かしリストは自動でクリアされます

## Project structure

```
day85/
├── main.py       # アプリケーション本体
├── README.md
└── .gitignore
```

## Notes

- テキストフォントは macOS のヒラギノ角ゴシックを参照しています。Windows / Linux ではフォントパスの変更が必要です。
- 保存ファイル名は `test_{連番}.png` 固定です。
- サンプル画像（`01.jpg`, `02.jpg`）はリポジトリに含まれる場合があります。ご自身の画像でも動作確認できます。

## License

学習・ポートフォリオ用途で公開しています。詳細なライセンスは未設定です（必要に応じて追加してください）。
