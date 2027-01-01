# computerplease.dev: SSH로 여는 작은 리눅스

<https://computerplease.dev/>

HN 토론: <https://news.ycombinator.com/item?id=51127216> (107점, 38개 댓글)

## 소개

SSH 키만으로 접속하는 작은 리눅스 컴퓨터다.
`ssh ssh.computerplease.dev` 명령이 가입의 전부이며,
사용자 이름은 무엇이든 된다.
만든 곳은 사이트에서 장난감이며 사라질 수 있다고 밝힌다.

## 동작 방식

- Cloudflare Worker가 SSH 키를 확인하고, 지문으로 개인 머신을 고른다.
- [unkernel](https://github.com/pithings/unkernel)이 Linux를 실행한다.
- Linux는 WebAssembly로 컴파일되어 Durable Object에서 돈다.
- kwemu가 aarch64를 에뮬레이션해 Alpine과 Bash를 제공한다.
- 디스크는 SQLite에 저장하고, 바깥으로 나가는 인터넷 접속이 된다.

같은 키로 다시 오면 파일이 남아 있고, 다른 키는 별도 디스크를 받는다.

## 사용법

키가 없으면 먼저 만든다.

```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519 -N ""
ssh ssh.computerplease.dev
```

접속한 뒤에는 `agent` 명령으로 코딩 에이전트를 쓸 수 있다.
에이전트는 VM 밖의 같은 Durable Object에서 Workers AI로 돌며,
API 키와 모델 자격 증명은 VM에 들어가지 않는다.

```bash
agent "create hello.sh that prints the date and run it"
agent -c "now make it print UTC"
```

머신마다 시간당 30개, 하루 150개의 프롬프트 제한이 있다.

## 비평

식별 수단이 SSH 키 하나뿐이라 키를 잃으면 디스크에 접근할 수 없고,
사라질 수 있는 서비스이므로 중요한 자료를 둘 곳은 아니다.
안내 명령은 암호 없는 키를 만들기 때문에 기존 `id_ed25519` 경로를
덮어쓰지 않도록 다른 파일 이름을 쓰는 편이 낫다.

HN의 sometimesicomme는 페이지가 장난감이라고
밝힌 범위 안에서 평가해야 한다고 말한다.[^sometimesicomme]
daveloyall은 개인 키를 서버에 주는 것이 아니라 공개 키로
구분하는 방식이라고 설명한다.[^daveloyall]
TZubiri는 권한 상승(LPE)을 시험하기 좋은 환경이 되겠다고 적었고,[^TZubiri]
여러 사람의 머신을 한 서비스가 운영한다는 점에서 격리는 눈여겨볼 지점이다.

---

[^sometimesicomme]: <https://news.ycombinator.com/item?id=51127554>

[^daveloyall]: <https://news.ycombinator.com/item?id=51128025>

[^TZubiri]: <https://news.ycombinator.com/item?id=51127339>
