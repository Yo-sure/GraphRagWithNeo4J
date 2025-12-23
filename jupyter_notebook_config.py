import os
from jupyter_server.auth import passwd

# Replit의 작업 디렉토리에서 노트북 루트 만들기
if not os.path.exists("notebooks"):
    os.makedirs("notebooks")

c.ServerApp.ip = "0.0.0.0"
c.ServerApp.port = 8888
c.ServerApp.allow_origin = "*"
c.ServerApp.open_browser = False

# Replit iframe에서 열리게 CSP 허용
c.ServerApp.tornado_settings = {
    "headers": {
        "Content-Security-Policy": "frame-ancestors 'self' https://replit.com"
    }
}

c.ServerApp.root_dir = "notebooks"

# 비번 해시는 환경변수로 넣는 걸 권장 (plain 비번 하드코딩 X)
hashed_password = os.environ.get("NOTEBOOK_PASSWORD_HASH")
if not hashed_password:
    # 임시 fallback: replit (원하면 지워도 됨)
    hashed_password = passwd("graph")

c.PasswordIdentityProvider.hashed_password = hashed_password
