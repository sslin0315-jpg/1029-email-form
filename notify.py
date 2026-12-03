import json
import os
import urllib.parse
import urllib.request


def send_telegram_message(message: str) -> None:
  token = os.environ.get("TELEGRAM_BOT_TOKEN")
  chat_id = os.environ.get("TELEGRAM_CHAT_ID")

  if not token or not chat_id:
    raise ValueError("缺少 TELEGRAM_BOT_TOKEN 或 TELEGRAM_CHAT_ID 環境變數")

  url = f"https://api.telegram.org/bot{token}/sendMessage"
  payload = urllib.parse.urlencode({
      "chat_id": chat_id,
      "text": message,
  }).encode("utf-8")

  req = urllib.request.Request(url, data=payload, method="POST")
  with urllib.request.urlopen(req, timeout=15) as resp:
    result = json.loads(resp.read().decode("utf-8"))
    if not result.get("ok"):
      raise RuntimeError(f"Telegram API 回傳失敗: {result}")


if __name__ == "__main__":
  repo = os.environ.get("GITHUB_REPOSITORY", "unknown/repo")
  workflow = os.environ.get("GITHUB_WORKFLOW", "workflow")
  run_id = os.environ.get("GITHUB_RUN_ID", "")
  run_url = (
      f"https://github.com/{repo}/actions/runs/{run_id}" if run_id else ""
  )

  text = f"GitHub Actions 通知\n專案：{repo}\n工作流程：{workflow}"
  if run_url:
    text += f"\n執行紀錄：{run_url}"

  send_telegram_message(text)
  print("Telegram 通知發送成功")
