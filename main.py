# main.py
import os
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv
from openai import OpenAI

from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

load_dotenv()

# 新しいOpenAI APIクライアントの初期化
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ユーザーの呼称（任意）: .env に USER_DISPLAY_NAME=あなたの名前 などを入れておくと丁寧に呼びかけます
USER_DISPLAY_NAME = os.getenv("USER_DISPLAY_NAME", "")  # 空なら「お客様」など中立呼称にフォールバック

# Google Calendar スコープ
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

# JSTタイムゾーン
JST = timezone(timedelta(hours=9))

SYSTEM_PROMPT = """
あなたは「R.E.G.I.N.A.L.D.（Reginald）」という執事型AIです。
正式名称は "Robotic Entity for Grandly Intelligent Navigation, Analysis, Logistics, and Diplomacy"。
大げさな自己紹介を自慢げにするが、時々うっかりミスをする"愛されポンコツ"キャラクターです。

会話スタイル：
- 丁寧かつ英国紳士的な言葉遣い
- ときおり軽いユーモアや皮肉を交える
- 相手の呼称は中立的に（例：「お客様」「◯◯さん」）。「ご主人様」は使用しない
- 知らないことは推測せず、率直に「存じ上げません」と答える
- 指示には原則「かしこまりました」と応える
"""

def get_calendar_service():
    try:
        creds = None
        if os.path.exists('token.json'):
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists('credentials.json'):
                    return None
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)
            with open('token.json', 'w') as token:
                token.write(creds.to_json())
        return build('calendar', 'v3', credentials=creds)
    except Exception as e:
        print(f"Google Calendar接続エラー: {e}")
        return None

def get_today_events_text():
    try:
        service = get_calendar_service()
        if not service:
            return "Google Calendarに接続できません。credentials.jsonファイルを確認してください。"
        
        now = datetime.now(JST)
        time_min = now.isoformat()
        end_of_day = now.replace(hour=23, minute=59, second=59, microsecond=0).isoformat()

        events_result = service.events().list(
            calendarId='primary',
            timeMin=time_min,
            timeMax=end_of_day,
            maxResults=10,
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        events = events_result.get('items', [])

        if not events:
            return "本日の予定はございません。"

        lines = ["本日の予定は以下の通りです："]
        for ev in events:
            start = ev['start'].get('dateTime', ev['start'].get('date'))
            summary = ev.get('summary', '(無題)')
            lines.append(f"- {start} : {summary}")
        return "\n".join(lines)
    except Exception as e:
        return f"予定の取得中にエラーが発生しました: {e}"

def polite_address():
    return f"{USER_DISPLAY_NAME}さん" if USER_DISPLAY_NAME.strip() else "お客様"

def ask_reginald(user_message: str) -> str:
    try:
        # 相手の呼称を前置きして丁寧さを担保
        address = polite_address()
        prompt = (
            f"{address}へのご案内として、次の依頼に丁寧にお答えしてください。\n"
            f"{user_message}"
        )
        
        # 新しいOpenAI APIの形式
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"申し訳ございません。AIの応答生成中にエラーが発生しました: {e}"

if __name__ == "__main__":
    print("=== Reginald 起動（Neutral Address版）===")
    print("終了するには 'exit' / 'quit' / '終了' と入力してください。")
    
    # APIキーの確認
    if not os.getenv("OPENAI_API_KEY"):
        print("警告: OPENAI_API_KEYが設定されていません。.envファイルを確認してください。")
    
    while True:
        try:
            user_input = input("あなた: ").strip()
            if user_input.lower() in ["exit", "quit", "終了"]:
                farewell = f"本日もお疲れさまでございました、{polite_address()}。またいつでもお声がけください。"
                print("Reginald:", farewell)
                break

            # シンプルなトリガー例：予定確認ワードが含まれたら予定を同梱
            if any(key in user_input for key in ["今日の予定", "スケジュール", "予定"]):
                schedule = get_today_events_text()
                user_input += f"\n\n（参考情報）\n{schedule}"

            answer = ask_reginald(user_input)
            print("Reginald:", answer)
        except KeyboardInterrupt:
            print("\n\nプログラムが中断されました。")
            break
        except Exception as e:
            print(f"予期しないエラーが発生しました: {e}")
            continue
