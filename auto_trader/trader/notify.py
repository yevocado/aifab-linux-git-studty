"""텔레그램 알림 (선택). TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID 가 있을 때만 동작 — 없으면 아무것도 안 함.

매수 체결·매도·하루 한도/목표 도달·오류 로그를 휴대폰으로 보냄. 알림이 실패해도 매매에는 영향 없음.
"""
from __future__ import annotations

import logging
import os
import threading

import requests

KEYWORDS = ("🟢", "🔴", "🛑", "🎉", "실패", "오류", "ERROR")


class TelegramHandler(logging.Handler):
    def __init__(self, token: str, chat_id: str, prefix: str = ""):
        super().__init__(level=logging.INFO)
        self.url = f"https://api.telegram.org/bot{token}/sendMessage"
        self.chat_id, self.prefix = chat_id, prefix

    def emit(self, record: logging.LogRecord) -> None:
        try:
            msg = self.format(record)
            if not any(k in msg for k in KEYWORDS) or "텔레그램" in msg:
                return
            threading.Thread(target=self._send, args=(f"{self.prefix}{msg}",), daemon=True).start()
        except Exception:
            pass

    def _send(self, text: str) -> None:
        try:
            requests.post(self.url, data={"chat_id": self.chat_id, "text": text[:3500]}, timeout=10)
        except Exception:
            logging.getLogger(__name__).debug("텔레그램 알림 실패")


def telegram_handler(prefix: str = "") -> TelegramHandler | None:
    token, chat = os.environ.get("TELEGRAM_BOT_TOKEN", ""), os.environ.get("TELEGRAM_CHAT_ID", "")
    if not token or not chat:
        return None
    return TelegramHandler(token, chat, prefix)


def send(text: str) -> None:
    """한 번 보내기 (시작·마감 요약용). 설정이 없으면 무시."""
    h = telegram_handler()
    if h:
        h._send(text)
