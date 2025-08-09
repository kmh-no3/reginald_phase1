# R.E.G.I.N.A.L.D. (Reginald) - AI執事アシスタント

## 📖 プロジェクト概要

**R.E.G.I.N.A.L.D.**（正式名称: "Robotic Entity for Grandly Intelligent Navigation, Analysis, Logistics, and Diplomacy"）は、OpenAI GPT-4oを活用した執事型AIアシスタントです。

英国紳士的な丁寧な言葉遣いで、ユーザーの様々な要望にお応えします。時々うっかりミスをする"愛されポンコツ"キャラクターとして設計されており、親しみやすいAIアシスタントです。

## ✨ 主な機能

- 🤖 **AI対話**: OpenAI GPT-4oによる自然な会話
- 📅 **Google Calendar連携**: 今日の予定の確認と管理
- 🎭 **執事キャラクター**: 丁寧で紳士的な応答スタイル
- 🔒 **セキュリティ重視**: 機密情報の適切な管理
- 🌍 **日本語対応**: 日本語での自然な会話

## 🚀 セットアップ手順

### 1. リポジトリのクローン
```bash
git clone https://github.com/kmh-no3/reginald-ai-assistant.git
cd reginald-ai-assistant
```

### 2. 仮想環境の作成と有効化
```bash
python -m venv venv
venv\Scripts\Activate.ps1  # Windows PowerShell
# または
source venv/bin/activate    # macOS/Linux
```

### 3. 必要なパッケージのインストール
```bash
pip install -r requirements.txt
```

### 4. 環境変数の設定
`.env`ファイルを作成し、以下の内容を記述：
```env
OPENAI_API_KEY=your_openai_api_key_here
USER_DISPLAY_NAME=あなたの名前
```

### 5. Google Calendar連携の設定（オプション）
1. Google Cloud ConsoleでOAuth 2.0クライアントIDを作成
2. `credentials.json`ファイルをダウンロード
3. プロジェクトルートに配置

## 📁 ファイル構成

```
reginald_phase1/
├── main.py              # メインプログラム
├── .env                 # 環境変数（APIキーなど）
├── .gitignore          # Git除外設定
├── README.md           # このファイル
├── requirements.txt    # 依存パッケージ一覧
├── venv/              # Python仮想環境
└── credentials.json   # Google認証情報（オプション）
```

## 🔧 使用方法

### 基本的な使用方法
```bash
python main.py
```

### 対話例
```
あなた: 今日の予定を教えてください
Reginald: かしこまりました。本日の予定をご案内いたします...
```

### 終了方法
- `exit`
- `quit`
- `終了`

## 📋 依存パッケージ

- `openai` - OpenAI APIクライアント
- `python-dotenv` - 環境変数管理
- `google-auth` - Google認証
- `google-auth-oauthlib` - Google OAuth
- `google-api-python-client` - Google API

## 🆘 トラブルシューティング

### よくある問題

#### OpenAI APIエラー
- APIキーが正しく設定されているか確認
- クォータ（利用制限）を確認
- 支払い情報を確認

#### Google Calendar連携エラー
- `credentials.json`ファイルが正しく配置されているか確認
- OAuth認証の設定を確認

#### パッケージインストールエラー
- 仮想環境が有効化されているか確認
- `pip`が最新版か確認

## 🙏 謝辞

- OpenAI - GPT-4o APIの提供
- Google - Calendar APIの提供
- オープンソースコミュニティ

---

**Reginald**: "本日もお疲れさまでございました。何かご質問がございましたら、どうぞお気軽にお申し付けくださいませ。"
