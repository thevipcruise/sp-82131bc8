# 2026-12-17 화면(docs/index.html)이 바뀌면 「판」 번호를 내용에 맞춰 저절로 바꾼다.
# 판 번호가 그대로면 폰이 옛 화면을 계속 쓴다 (12-17 댓글 복사 사고의 원인). 커밋할 때마다 .git/hooks/pre-commit 이 부른다.
import hashlib, pathlib, re
f = pathlib.Path(__file__).resolve().parent / 'docs' / 'index.html'
b = f.read_bytes()
pat = rb"var \xed\x8c\x90 = '([^']*)'"
m = re.search(pat, b)
if m:
    body = re.sub(pat, b'', b, count=1).replace(b'\r', b'')
    new = hashlib.md5(body).hexdigest()[:8].encode()
    if m.group(1) != new:
        f.write_bytes(b[:m.start(1)] + new + b[m.end(1):])
        print('판 번호', m.group(1).decode(), '→', new.decode())
