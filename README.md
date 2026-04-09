# devine

LINE Messaging API を使った通知送信スクリプト。

## セットアップ

1. [LINE Developers Console](https://developers.line.biz/console/) で Messaging API チャネルを作成し、**Channel Access Token** を発行する。
2. 通知を受け取るユーザー/グループで Bot を友だち追加 or 招待して、送信先 ID を取得する（Webhook で受信するか、`/v2/bot/followers/ids` で確認可能）。
3. 依存ライブラリをインストール。

   ```bash
   pip install -r requirements.txt
   ```

4. `.env.example` を `.env` にコピーして値を埋める。

   ```bash
   cp .env.example .env
   ```

## 使い方

### CLI から送る

```bash
# 引数で渡す
python line_notify.py "デプロイが完了しました"

# stdin からパイプ
echo "ビルド成功" | python line_notify.py

# 宛先を上書き
python line_notify.py --to Uxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx "Hello"
```

`LINE_TO` が未設定かつ `--to` も渡さなかった場合は、Bot の全友だちへブロードキャストされます。

### Python コードから送る

```python
from line_notify import send_line_message

send_line_message("タスクが完了しました")
send_line_message("個別通知", to="Uxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
```

## 注意

- **LINE Notify は 2025 年 3 月 31 日にサービス終了**しています。このスクリプトは後継である LINE Messaging API を利用します。
- `.env` は `.gitignore` でコミット対象外にしています。トークンを誤って公開しないようご注意ください。
- プッシュ送信には LINE の月次無料枠（現行プランにより変動）があります。上限を超えると課金 or 失敗します。
