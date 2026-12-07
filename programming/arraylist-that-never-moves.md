# 이동하지 않는 ArrayList 구현

원문: [The Arraylist That Never Moves](https://shkhuz.github.io/blog/the-arraylist-that-never-moves.html)

HN 토론: <https://news.ycombinator.com/item?id=50758346> (17점, 3개 댓글)

## 요약

C로 만든 일반 arraylist는 용량이 차면 `realloc`으로 데이터를 새 위치로 옮긴다.
글은 `malloc`이 관리하는 버퍼에서 다른 할당이 바로 뒤에 붙어 있으면
제자리에서 늘릴 수 없고, 이동을 천 번 되풀이하면 비어 있는 블록과 쓰는
블록이 뒤섞여 총 여유가 충분해도 큰 요청이 실패할 수 있다고 말한다.
수명이 같은 할당을 묶어 한꺼번에 반납하는 arena가 도움이 되지만,
토크나이저처럼 최종 크기를 모르는 리스트와 같은
arena를 쓰는 리스트가 많은 경우에는 여전히 충돌한다고 한다.

글이 내놓는 해법은 데이터를 옮기지 않는 arraylist다.
리스트가 차면 기존 데이터는 그대로 두고 arena에서 새 청크(chunk)를
받아 이어 붙이며, 청크의 주소는 헤더가 가리키는 표에 적어 둔다.
인덱스는 상위 비트로 청크를, 하위 16비트로 청크 안의
위치를 고르므로 나눗셈 없이 접근한다.
리스트 포인터를 함수 포인터 타입으로 선언해 `list[i]`라고
잘못 쓰면 컴파일이 실패하게 만드는 기법도 함께 소개한다.

## 동작 방식

### 청크와 포인터 표

리스트 헤더는 arena 포인터, 청크 포인터 표,
용량과 길이, 청크 개수와 표의 용량을 가진다.
표는 헤더 안이 아니라 따로 할당하며, 처음에는 포인터 4개 크기이고
가득 차면 두 배 크기의 새 표를 만들어 복사한다.
글은 표를 복사하며 버려지는 낭비를 청크당 8바이트로 계산하고,
청크가 65,536개 원소일 때 원소 100만 개를 담는 데 96바이트만 잃는다고 말한다.

청크는 크기가 같은 고정 블록이다.
리스트는 원소를 하나만 담아도 청크 하나를 통째로 받고,
다른 코드가 같은 arena에서 받는 메모리는 그 청크 뒤에 놓인다.
그래서 청크들이 메모리에서 연속하지 않아도 문제가 없다.

### 인덱스를 둘로 나누기

원소 70,384번은 첫 청크가 65,535번에서 끝나므로 둘째 청크에 있다.
이 계산을 CPU가 빠르게 하도록 청크 크기를 2의
거듭제곱(65,536)으로 두고 비트 이동과 마스크를 쓴다.
`i >> LIST_CHUNK_SHIFT`가 청크 번호이고
`i & LIST_CHUNK_MASK`가 청크 안의 번호다.

접근은 두 번의 읽기가 된다.
표에서 청크 포인터를 읽고, 그 청크에서 원소를 읽는다.
글은 이 간접 접근이 캐시 지역성과 접근 시간을 해치지만
추가와 삭제에는 훨씬 유리하다고 평가한다.

### 타입 안전성을 위한 함수 포인터

일반 arraylist는 `int* list`로 선언해 `list[i]`가 원소 크기를 알게 한다.
청크 리스트에서는 같은 선언이 위험하다.
`[]`로 접근해도 컴파일러가 막지 않지만,
데이터는 청크에 흩어져 있어 엉뚱한 메모리를 읽는다.

글은 리스트를 구조체로 만드는 시도를 접었다고 한다.
익명 구조체를 선언할 때마다 C에서는 서로 다른 타입이 생겨서
리스트를 도우미 함수에 넘길 수 없기 때문이다.
대신 `int (*list)()` 같은 함수 포인터로 선언하면,
함수 포인터에는 첨자를 붙일 수 없으므로 `list[i]`가 컴파일 오류가 되고,
`__typeof__((p)())`로 반환 타입, 곧 원소 타입을 꺼낼 수 있다.

## 구현하기

아래는 글의 구현을 한 파일로 모은 예제다.
글에서 생략한 부분은 헤더와 타입 정의,
리스트 길이와 용량을 읽는 함수에서 널 검사를 뺀 것이다.
`gcc`나 `clang`에서 `-std=gnu11`로 컴파일하며,
`__typeof__`와 `MAP_NORESERVE`를 쓰므로 GNU 확장과 POSIX 환경이 필요하다.

```c
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>

typedef uint32_t u32;
typedef uint64_t u64;
typedef size_t usize;

typedef struct {
    const char* name;
    char* base;
    usize capacity;
    usize pos;
} Arena;

Arena arena_create(const char* name, u64 reserve) {
    Arena arena = (Arena){0};
    arena.name = name;
    void* ptr = mmap(NULL, reserve, PROT_READ | PROT_WRITE,
        MAP_PRIVATE | MAP_ANONYMOUS | MAP_NORESERVE, -1, 0);
    if (ptr != MAP_FAILED) {
        arena.base = ptr;
        arena.capacity = reserve;
    }
    return arena;
}

void* arena_push(Arena* arena, u64 size) {
    u64 aligned_size = (size + 7) & ~7;
    assert(arena->pos + aligned_size <= arena->capacity && "Arena out of memory!");
    void* ptr = arena->base + arena->pos;
    arena->pos += aligned_size;
    return ptr;
}

void arena_destroy(Arena* arena) {
    if (arena->base) munmap(arena->base, arena->capacity);
}

#define LIST_CHUNK_SHIFT 16
#define LIST_CHUNK_SIZE  (1ULL << LIST_CHUNK_SHIFT)
#define LIST_CHUNK_MASK  (LIST_CHUNK_SIZE - 1)

typedef struct {
    Arena* arena;
    void** chunks;
    usize cap;
    usize len;
    u32 chunkcount;
    u32 chunkcap;
} listhdr;

#define DefineList(name, type) type (*name)()
#define ListType(p) __typeof__((p)())

#define listinit(arena, p) ((p) = _listgrow((arena), NULL, 0, sizeof(ListType((p)))))

#define listget(p, i) (((ListType((p))*)(_listhdr((p))->chunks[(i) >> LIST_CHUNK_SHIFT]))[(i) & LIST_CHUNK_MASK])

#define listfit(p, n) \
    (((p) && (listcap((p))) >= (n)) ? 0 : \
    ((p) = _listgrow(_listhdr((p))->arena, (p), (n), sizeof(ListType((p))))))

#define listpush(p, ...) \
    (listfit((p), 1 + listlen((p))), \
    (listget((p), _listhdr((p))->len) = __VA_ARGS__), \
    _listhdr((p))->len++)

listhdr* _listhdr(const void* list) {
    return (listhdr*)((char*)list - sizeof(listhdr));
}

usize listlen(const void* list) { return _listhdr(list)->len; }
usize listcap(const void* list) { return _listhdr(list)->cap; }

void* _listgrow(Arena* arena, const void* list, usize new_len, usize elem_size) {
    listhdr* hdr = list ? _listhdr(list) : NULL;
    if (!hdr) {
        hdr = (listhdr*)arena_push(arena, sizeof(listhdr));
        hdr->arena = arena;
        hdr->len = 0;
        hdr->cap = 0;
        hdr->chunkcap = 0;
        hdr->chunkcount = 0;
        hdr->chunks = NULL;
    }
    while (new_len > hdr->cap) {
        if (hdr->chunkcount >= hdr->chunkcap) {
            u32 oldcap = hdr->chunkcap;
            hdr->chunkcap = hdr->chunkcap == 0 ? 4 : hdr->chunkcap * 2;
            void** newchunks = arena_push(hdr->arena, hdr->chunkcap * sizeof(void*));
            if (oldcap > 0) memcpy(newchunks, hdr->chunks, oldcap * sizeof(void*));
            hdr->chunks = newchunks;
        }
        hdr->cap += LIST_CHUNK_SIZE;
        hdr->chunks[hdr->chunkcount] = arena_push(hdr->arena, LIST_CHUNK_SIZE * elem_size);
        hdr->chunkcount++;
    }
    return (void*)((char*)hdr + sizeof(listhdr));
}

int main(void) {
    Arena arena = arena_create("main", 1ULL << 30);
    DefineList(list, int) = NULL;
    listinit(&arena, list);
    for (int i = 0; i < 200000; i++) listpush(list, i * 2);
    listpush(list, 42);
    assert(listlen(list) == 200001);
    assert(listget(list, 70384) == 70384 * 2);
    assert(listget(list, 200000) == 42);
    printf("len=%zu cap=%zu chunks=%u\n", listlen(list), listcap(list), _listhdr(list)->chunkcount);
    arena_destroy(&arena);
    return 0;
}
```

예제의 `main`은 정수 20만 개를 넣고 70,384번째와 마지막 원소를 읽는다.
이 입력에서는 청크가 4개이고 용량이 262,144로 출력된다.
`main`의 `listget` 대신 `list[100000]`을 쓰면 컴파일러가
함수 포인터 타입에 첨자를 붙였다는 오류를 낸다.

## 값 정하기

| 값                      | 예제의 시작값      | 근거                                                                       |
| ----------------------- | ------------------ | -------------------------------------------------------------------------- |
| `LIST_CHUNK_SHIFT`      | 16                 | 청크당 65,536개이며 2의 거듭제곱이어야 비트 연산으로 인덱스를 나눌 수 있다 |
| 청크 표의 처음 크기     | 포인터 4개         | 글이 정한 시작값이며, 가득 차면 두 배로 늘린다                             |
| arena `reserve`         | 1GiB(`1ULL << 30`) | 예제가 정한 값이다. 프로그램이 쓸 총량 이상이어야 한다                     |
| 청크 하나의 바이트 크기 | 65,536 × 원소 크기 | `int`이면 256KiB, 64바이트 구조체이면 4MiB다                               |

## 트레이드오프

### 읽기 비용과 쓰기 이득

원소를 읽을 때마다 포인터 표를 한 번 더 거치므로,
순차 접근 위주의 코드에서는 일반 arraylist보다 느리다.
같은 청크 안의 원소는 연속해 있어서 순차 접근에서는 캐시 적중이
대체로 유지되지만, 청크 경계마다 표를 다시 읽는다.
반대로 추가는 복사 없이 청크 하나를 받으면 끝나서,
리스트가 클수록 일반 arraylist의 재할당 비용이 사라지는 이득이 커진다.

어려운 점은 삽입과 삭제다.
글은 맨 뒤의 추가와 `listpop`, `listclear`만 구현하고 나머지는 독자에게 맡긴다.
가운데에 삽입하려면 원소를 밀어야 하는데, 청크가 여러 개이면 그 이동이
청크 경계를 넘어 일어나므로 일반 arraylist의 `memmove` 한 번으로 끝나지 않는다.

HN 댓글에서 cyberax는 이것이 C++의
`std::deque`와 같은 구조가 아니냐고 물었다.[^cyberax]
maleldil은 글의 구현에는 `push_back`만 있고
`push_front`가 없다는 차이를 짚었다.[^maleldil]
둘 다 고정 크기 블록을 표로 엮는다는 점에서 닮았고,
앞쪽 삽입을 지원하느냐가 갈린다는 이야기다.

### 작은 리스트의 낭비

리스트는 원소가 하나여도 청크 하나를 통째로 받는다.
`int` 리스트라면 첫 `listpush` 하나로 arena에서 256KiB가 소비되고,
이런 리스트가 1만 개이면 약 2.5GiB의 주소 공간이 필요하다.
`mmap`의 요구 페이징 덕분에 물리 메모리는 쓰는 만큼만 차지하지만,
arena의 `reserve`가 이 주소 공간을 감당해야 한다.

그래서 이 구조는 큰 리스트 몇 개를 오래 키우는 프로그램에 맞는다.
글도 이 구조가 끊임없이 돌며
단편화를 피해야 하는 서비스 데몬에 잘 맞는다고 말한다.
작은 리스트가 많다면 청크 크기를 줄이거나 첫 청크만 작게 두는
변형이 필요한데, 글은 이 문제를 다루지 않는다.

### 거대한 가상 주소 예약이 답이 되지 않는 이유

가장 단순한 해법은 `mmap`으로 1TB 같은 거대한 가상 주소 블록을
예약해 리스트마다 구간을 나누는 것이다.
글은 이 방식이 네 가지 이유로 어렵다고 말한다.
요구 페이징을 지원하지 않는 임베디드 시스템에서는
예약이 곧 물리 메모리 점유가 된다.
데스크톱 리눅스에서도 `vm.overcommit_memory` 같은 커널 설정에
따라 스왑과 램에 비례한 한도를 넘는 예약이 거부된다.
커널은 4단계 또는 5단계 페이지 테이블을
쓰므로 먼 주소에 한 바이트만 써도 중간 테이블이 4KiB씩 할당된다.
마지막으로 1TB를 나눈 구간의 크기가 리스트 하나의 최대 크기를 정해,
10GB를 담고 싶어도 구간이 1GB이면 담지 못한다.

청크 방식은 리스트마다 구간을 나누지 않으므로 마지막 이유,
곧 리스트 최대 크기의 상한에서 자유롭다.
앞의 세 이유는 arena의 `reserve`도 같은 `mmap`이므로
사라지지 않고 예약 크기가 작아질 뿐이다.
요구 페이징을 쓸 수 없는 환경에서는 `reserve`를 실제로 쓸 크기에 맞춰야 한다.

## 함정

### 매크로가 인수를 두 번 평가한다

`listget(p, i)`는 `i`를 청크 번호와 청크 안의 번호를 계산하는 데 두 번 쓴다.
`listget(list, i++)`처럼 부작용이 있는 식을 넘기면 첨자가 두 번 증가한다.
인덱스는 변수에 담아 넘긴다.

### 이동하지 않는 것은 원소와 리스트 포인터다

`listfit`가 `p`에 `_listgrow`의 결과를 다시 대입하지만,
헤더는 옮겨지지 않으므로 값은 그대로다.
원소도 청크 안에 머물러 있어서,
리스트에 추가해도 이미 얻은 원소의 주소는 유효하다.
일반 arraylist에서는 `realloc` 뒤에 원소 포인터가 무효가 되므로,
이 성질을 이용해 원소를 가리키는 포인터를 다른 자료구조에 저장해도 된다.
청크 포인터 표만 복사되며, 표를 가리키는 포인터를 밖에서 붙잡고 있으면 안 된다.

### 컴파일러 경고와 이식성

`-Wpedantic`을 켜면 `void *`와 함수 포인터 사이의 변환 경고가 `listinit`,
`listfit`, `listlen` 같은 사용처마다 나온다.
`-Wstrict-prototypes`는 `int (*list)()` 선언 자체에 경고를 낸다.
`__typeof__`는 GNU 확장이고 표준 `typeof`는 C23부터다.
경고를 켜 두는 프로젝트라면 이 기법을 쓰는 파일에서만 경고를 끄는 편이 낫다.

### arena는 고갈되면 중단한다

`arena_push`는 용량이 모자라면 `assert`로 멈춘다.
릴리스 빌드에서 `NDEBUG`를 켜면 이 검사가 사라지고,
용량을 넘은 포인터를 돌려준다.
`reserve`를 정할 때 여유를 두고,
고갈을 오류로 돌려주는 경로가 필요하면 `arena_push`를 고쳐야 한다.

Joker_vD는 `arena_push`의 검사 자체에 구멍이 있다고 지적했다.
`size`에 `INT64_MAX`를 넘는 값을 넘기면 정렬한 크기를 더하는 과정에서 값이
한 바퀴 돌아, `pos + aligned_size <= capacity` 검사를 통과할 수 있다는 것이다.
`pos + aligned_size >= pos` 조건을 함께 검사하라는 수정안과, `capacity`와
`pos`는 `usize`인데 `size`만 `u64`인 이유가 무엇이냐는 질문도 남겼다.[^Joker_vD]

## 체크리스트

- 리스트 최종 크기를 예측하기 어렵고, 같은 arena에 다른 할당이 섞이는가
- 원소 접근이 순차적이어서 청크 경계의 표 읽기가 문제가 되지 않는가
- 작은 리스트의 개수에 곱해도 `reserve`가 주소 공간을 감당하는가
- 목표 플랫폼이 `mmap`의 요구 페이징과 GNU 확장을 지원하는가
- 삽입과 삭제가 맨 뒤에만 일어나는가

## 기억할 원칙

### 옮길 수 없다면 옮기지 않는 구조를 만든다

단편화를 피하려고 할당자를 고도화하는 대신,
확장 때 데이터를 옮기는 가정 자체를 버린 구조다.
옮기지 않으면 충돌이 없고, 복사가 없고,
원소의 주소가 안정되는 이득이 한꺼번에 따라온다.
대가는 접근마다 한 번 더 거치는 표 읽기이며,
이 대가를 감당할 수 있는 곳이 이 구조의 적용 범위다.

Joker_vD는 글이 arena 위에 쌓아 올린 구조가 결국 가상 메모리 위에서 자기만의
1단계 페이지 테이블을 갖게 되었다는 점이 웃기다고 덧붙였다.[^Joker_vD]
청크 번호로 표를 읽고 청크 안의 번호로 원소를 읽는
구조는 실제로 주소 변환과 같은 모양이다.
운영체제가 하는 일을 응용 프로그램이 한 층 더 하는 셈이어서,
이 구조의 비용과 이득도 페이지 테이블의 것과 닮는다.

---

[^cyberax]: <https://news.ycombinator.com/item?id=50790596>

[^maleldil]: <https://news.ycombinator.com/item?id=50790777>

[^Joker_vD]: <https://news.ycombinator.com/item?id=50790916>
