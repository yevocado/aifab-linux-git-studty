# Git 기초 강의

> Git을 **전혀 써 본 적 없는 분**도 따라올 수 있도록 만든 자료입니다.
> 본편은 4부 구성으로, Git이 왜 필요한지 → 기록하는 법 → 가지 치기(브랜치) → 원격 저장소로 협업하는 법 순서로 배웁니다.
> 본편 앞에는 **실습 환경 준비(0부)**, 뒤에는 **오류 해결·용어 사전·치트시트(부록)** 를 두었습니다.

---

## 커리큘럼

| 부 | 주제 | 배우는 내용 |
|---|---|---|
| **0부** | 실습 환경 준비 | Git을 설치하고 이름·이메일을 설정합니다. 연습용 폴더와 GitHub 계정을 준비합니다 |
| **1부** | Git이란? | 버전 관리가 왜 필요한지, Git이 다른 도구와 무엇이 다른지 알아보고 첫 저장소를 만듭니다 |
| **2부** | Git 시작하기 | 세 가지 영역과 파일 상태를 이해하고 `add` → `commit` → `log`의 기본 흐름을 손에 익힙니다 |
| **3부** | Git 가지 치기 | 브랜치를 만들어 독립적으로 작업하고, 병합하고, 충돌을 해결합니다 |
| **4부** | Git 원격 저장소 | 원격 저장소를 연결해 `push`·`pull`로 다른 사람과 협업합니다 |
| **부록** | 오류 해결·용어·치트시트 | 자주 만나는 오류 메시지의 해결법, 용어 사전, 전체 명령어 한 장 요약, 다음 학습 단계 |

## 수강 대상

- 코드나 문서의 버전을 관리해야 하는 모든 분
- Git으로 프로젝트를 관리하고 싶은 개발자
- GitHub·GitLab 같은 Git 호스팅 서비스로 협업하려는 분
- 터미널(명령줄)을 조금은 다룰 수 있는 분. `cd`, `ls`, `mkdir` 정도면 충분합니다

## 수강 목표

1. Git을 사용하는 이유를 설명할 수 있다.
2. Git 환경을 구성하고 저장소를 만들 수 있다.
3. 작업 내용을 저장소에 반영하고(`add`, `commit`), 상태와 기록을 파악할 수 있다(`status`, `log`, `diff`).
4. 브랜치를 만들어 독립적으로 작업하고 병합하며, 충돌을 해결할 수 있다.
5. 원격 저장소와 연결해 작업을 올리고 받아올 수 있다(`push`, `pull`).

## 목차

- [0부. 실습 환경 준비](#0부-실습-환경-준비)
  - [1. 이 강의를 공부하는 방법](#1-이-강의를-공부하는-방법)
  - [2. Git 설치](#2-git-설치)
  - [3. Git 초기 설정](#3-git-초기-설정)
  - [4. 연습용 폴더와 GitHub 계정](#4-연습용-폴더와-github-계정)
- [1부. Git이란?](#1부-git이란)
  - [1. 버전 관리가 왜 필요한가](#1-버전-관리가-왜-필요한가)
  - [2. 버전 관리 시스템의 세 가지 방식](#2-버전-관리-시스템의-세-가지-방식)
  - [3. Git의 특징](#3-git의-특징)
  - [4. Git과 Git 호스팅 서비스](#4-git과-git-호스팅-서비스)
  - [5. 내 첫 Git 저장소 만들기](#5-내-첫-git-저장소-만들기)
  - [1부 정리](#1부-정리)
- [2부. Git 시작하기](#2부-git-시작하기)
  - [1. 세 가지 영역](#1-세-가지-영역)
  - [2. 파일의 네 가지 상태](#2-파일의-네-가지-상태)
  - [3. 준비 영역에 올리기: git add](#3-준비-영역에-올리기-git-add)
  - [4. 저장소에 기록하기: git commit](#4-저장소에-기록하기-git-commit)
  - [5. 수정하고 다시 기록하기: diff와 두 번째 커밋](#5-수정하고-다시-기록하기-diff와-두-번째-커밋)
  - [6. 기록 살펴보기: git log](#6-기록-살펴보기-git-log)
  - [7. 알아두면 좋은 것들: .gitignore, 삭제와 이동, 되돌리기](#7-알아두면-좋은-것들-gitignore-삭제와-이동-되돌리기)
  - [2부 정리](#2부-정리)
- [3부. Git 가지 치기](#3부-git-가지-치기)
  - [1. 브랜치란](#1-브랜치란)
  - [2. 브랜치 만들기와 전환](#2-브랜치-만들기와-전환)
  - [3. 과거로 이동하기: checkout과 detached HEAD](#3-과거로-이동하기-checkout과-detached-head)
  - [4. Fast-forward 병합](#4-fast-forward-병합)
  - [5. 갈라진 브랜치와 3-way 병합](#5-갈라진-브랜치와-3-way-병합)
  - [6. 병합 충돌 해결](#6-병합-충돌-해결)
  - [7. 브랜치 정리와 실무 습관](#7-브랜치-정리와-실무-습관)
  - [3부 정리](#3부-정리)
- [4부. Git 원격 저장소](#4부-git-원격-저장소)
  - [1. 원격 저장소란](#1-원격-저장소란)
  - [2. 원격 저장소 받아오기: git clone](#2-원격-저장소-받아오기-git-clone)
  - [3. 원격 저장소 연결 관리: git remote](#3-원격-저장소-연결-관리-git-remote)
  - [4. 인증 준비: HTTPS 토큰과 SSH 키](#4-인증-준비-https-토큰과-ssh-키)
  - [5. 내 작업 올리기: git push](#5-내-작업-올리기-git-push)
  - [6. 남의 작업 받아오기: fetch와 pull](#6-남의-작업-받아오기-fetch와-pull)
  - [7. 협업의 하루: 기본 흐름](#7-협업의-하루-기본-흐름)
  - [4부 정리](#4부-정리)
- [부록](#부록)
  - [A. 자주 만나는 오류와 해결법](#a-자주-만나는-오류와-해결법)
  - [B. 용어 사전](#b-용어-사전)
  - [C. 명령어 치트시트 (한 장 요약)](#c-명령어-치트시트-한-장-요약)
  - [D. 다음 단계](#d-다음-단계)
- [참고 자료 및 출처](#참고-자료-및-출처)

---

# 0부. 실습 환경 준비

> Git은 **읽어서 배우는 것이 아니라 직접 커밋을 만들어 보며 배우는 것**입니다.
> 본편에 들어가기 전에 Git을 설치하고, 이름을 등록하고, 연습용 폴더를 만들어 둡시다.

## 1. 이 강의를 공부하는 방법

1. **순서대로 읽되, 모든 명령어는 직접 타이핑합니다.** Git은 손에 익는 도구입니다. 복사·붙여넣기보다 손으로 치는 편이 훨씬 오래 기억됩니다.
2. **예시 출력과 내 화면이 조금 달라도 괜찮습니다.** 커밋 해시(`d78ade4` 같은 글자), 날짜, 사용자 이름은 컴퓨터마다 다릅니다. 명령어의 *형식*과 *동작*에 집중하세요.
3. **연습용 폴더 하나로 1~4부를 이어서 진행합니다.** 1부에서 만든 저장소를 2부에서 채우고, 3부에서 가지를 치고, 4부에서 GitHub에 올립니다.
4. **막히면 [부록 A. 자주 만나는 오류와 해결법](#a-자주-만나는-오류와-해결법)을 먼저 확인**하세요. 입문자가 겪는 문제의 대부분이 정리되어 있습니다.
5. **낯선 단어는 [부록 B. 용어 사전](#b-용어-사전)에서 찾아봅니다.**

> **표기 안내**
> - `$ `로 시작하는 줄은 **여러분이 입력하는 명령어**이고, 그 아래 줄은 **컴퓨터의 출력**입니다. `$ `는 입력하지 않습니다.
> - 코드 블록에서 `#`으로 시작하는 줄은 설명용 주석입니다.
> - `<꺾쇠>`나 `[대괄호]`는 "여기에 알맞은 값을 넣으세요"라는 뜻입니다. 예) `git add <파일>` → `git add comment.js`
> - 이 강의는 기본 브랜치 이름을 **`main`** 으로 씁니다. 오래된 자료나 그림에는 `master`라고 나오는데, 같은 것입니다. (자세한 설명은 0부 3장)

> **터미널이 낯설다면** 같은 저장소의 [리눅스 기초 강의](../../리눅스강의/01-강의/리눅스_기초_강의.md) 1부 5장(Shell과 기초 명령어)을 먼저 보세요. `cd`, `ls`, `pwd`, `mkdir` 네 가지만 알면 이 강의를 따라올 수 있습니다.

## 2. Git 설치

### 2-1. 이미 설치되어 있는지 확인

터미널(Windows는 PowerShell 또는 명령 프롬프트, macOS는 터미널 앱)을 열고 아래를 입력합니다.

```bash
$ git --version
git version 2.50.1
```

버전 번호가 나오면 이미 설치된 것입니다. 정확한 숫자는 달라도 됩니다. `'git'은(는) 내부 또는 외부 명령... 아닙니다` 또는 `command not found`가 나오면 아래 순서로 설치합니다.

### 2-2. 운영체제별 설치

| 내 환경 | 방법 |
|---|---|
| **Windows** | [git-scm.com/downloads](https://git-scm.com/downloads)에서 설치 파일을 받아 실행합니다. 설치 중 옵션은 **모두 기본값**으로 두어도 됩니다. 설치가 끝나면 시작 메뉴에 **Git Bash**가 생깁니다. 이 강의의 명령어는 Git Bash에서 입력하세요 |
| **macOS** | 터미널에서 `git --version`을 치면 설치 안내 창이 뜨거나 자동으로 설치됩니다. [Homebrew](https://brew.sh)가 있다면 `brew install git`으로 최신 버전을 받을 수 있습니다 |
| **Linux (Ubuntu)** | `sudo apt update && sudo apt install git` |

> **Git Bash란?** Windows에서 리눅스식 터미널을 쓸 수 있게 해 주는 프로그램으로, Git 설치 시 함께 들어옵니다. 프롬프트가 `사용자@컴퓨터 MINGW64 ~/git_test (main)` 처럼 보이며, **괄호 안에 현재 브랜치 이름**이 표시되어 Git 공부에 특히 편합니다.

### 2-3. 설치 확인

```bash
$ git --version
git version 2.50.1
```

이제 `git`이라고만 쳐 보세요. 사용법 안내가 길게 나오면 정상입니다.

```bash
$ git
usage: git [-v | --version] [-h | --help] [-C <path>] [-c <name>=<value>]
           ...
These are common Git commands used in various situations:
...
```

## 3. Git 초기 설정

### 3-1. 사용자 정보 설정

Git은 **누가** 기록을 남겼는지를 모든 커밋에 적어 둡니다. 그래서 첫 설정은 이름과 이메일입니다.

```bash
$ git config --global user.name "홍길동"
$ git config --global user.email hong@example.com
```

- `--global`은 "이 컴퓨터의 모든 저장소에 적용"이라는 뜻입니다. 한 번만 하면 됩니다.
- GitHub를 쓸 계획이면 **GitHub에 가입한 이메일**과 같게 맞추세요. 그래야 내 커밋이 내 계정 활동으로 연결됩니다.
- 특정 프로젝트에서만 다른 이름을 쓰고 싶으면, 그 저장소 폴더 안에서 `--global`을 빼고 실행합니다. 저장소별 설정이 전역 설정보다 우선합니다.

```bash
$ git config user.name "회사용 이름"      # 이 저장소에서만 적용
```

### 3-2. 기본 브랜치 이름을 main으로

Git은 저장소를 만들 때 첫 브랜치 이름을 기본으로 `master`라고 짓습니다. GitHub 등 대부분의 서비스는 2020년 이후 **`main`** 을 기본으로 쓰기 때문에, 처음부터 맞춰 두면 혼란이 없습니다.

```bash
$ git config --global init.defaultBranch main
```

> 이 설정을 하지 않아도 강의를 따라올 수 있습니다. 다만 화면에 `master`가 보일 때 `main`으로 읽으면 됩니다. Git 2.28(2020년 7월) 이상에서 동작합니다.

### 3-3. 설정 확인

```bash
$ git config --list
user.name=홍길동
user.email=hong@example.com
init.defaultBranch=main
...
```

특정 값 하나만 보려면 `git config user.name`처럼 키 이름을 붙입니다.

### 3-4. 편집기 설정 (선택)

Git은 커밋 메시지를 길게 쓰거나 병합할 때 텍스트 편집기를 띄웁니다. 기본 편집기는 **vim**인데, 처음 만나면 빠져나오는 법을 몰라 당황하기 쉽습니다. 두 가지 선택이 있습니다.

```bash
# 방법 1: VS Code를 편집기로 지정 (VS Code가 설치되어 있고 code 명령이 동작할 때)
$ git config --global core.editor "code --wait"

# 방법 2: nano를 편집기로 지정 (리눅스·macOS·Git Bash)
$ git config --global core.editor nano
```

> **vim이 갑자기 열렸다면** 당황하지 말고 `Esc`를 누른 뒤 `:q!`를 입력하고 Enter. 저장하지 않고 나옵니다. 저장하고 나오려면 `Esc` → `:wq` → Enter.

## 4. 연습용 폴더와 GitHub 계정

### 4-1. 연습용 폴더

홈 디렉토리 아래에 `git_test` 폴더를 만들고 그 안으로 들어갑니다. 이 폴더 하나로 4부까지 진행합니다.

```bash
$ cd ~
$ mkdir git_test
$ cd git_test
$ pwd
/Users/hong/git_test          # Windows Git Bash에서는 /c/Users/hong/git_test
```

### 4-2. GitHub 계정 (4부에서 필요)

4부에서 원격 저장소로 GitHub를 사용합니다. [github.com](https://github.com)에서 무료 계정을 만들어 두세요. 가입 이메일은 3-1에서 설정한 이메일과 같게 맞추는 것이 좋습니다. 1~3부는 계정 없이 진행할 수 있으니 지금 당장 만들지 않아도 됩니다.

> 회사나 학교에서 GitLab, Bitbucket을 쓴다면 그것도 됩니다. 4부의 명령어는 서비스에 관계없이 같고, 웹 화면의 버튼 위치만 다릅니다.

---
---

# 1부. Git이란?

<img src="images/git_logo.png" alt="Git 로고" width="160">

*Git 로고 (Jason Long, CC BY 3.0)*

## 1. 버전 관리가 왜 필요한가

### 1-1. 장면 하나: 같은 파일을 두 사람이 고쳤다

<table><tr><td>

**철수:** comment.js 오류 수정했어. 서버에 올렸어.
**영희:** 어? 내가 어제 수정한 부분은 다 어디 갔지?

</td></tr></table>

철수와 영희가 같은 `comment.js` 파일을 각자 고친 뒤 철수의 파일로 덮어썼습니다. 영희의 작업은 사라졌습니다. 세 명, 열 명이 함께 일하면 이런 사고는 매일 일어납니다.

**버전 관리 도구가 있으면** 두 사람의 변경을 각각 기록해 두고, 서로 다른 부분은 합치고, 같은 줄을 고쳤을 때만 "여기 충돌났으니 확인해 달라"고 알려 줍니다. 3부에서 정확히 이 상황을 다룹니다.

### 1-2. 장면 둘: 백업 파일의 무덤

```
comment.js
comment.js.bak
comment.js.bak2
comment.js.bak-180201
comment.js_최종
comment.js_최종_진짜최종
```

혼자 일할 때도 문제는 있습니다. "혹시 몰라서" 복사해 둔 파일이 쌓이고, 어느 것이 무엇을 고친 버전인지 아무도 모릅니다. 어제 잘 돌던 코드로 돌아가고 싶은데 어느 파일인지 찾을 수 없습니다.

**버전 관리 도구가 있으면** 파일은 하나만 두고, 도구가 뒤에서 `V1 → V2 → V3 → V4`처럼 변경 기록을 보관합니다. 각 버전에는 "무엇을 왜 바꿨는지" 메모가 붙고, 언제든 원하는 버전으로 돌아갈 수 있습니다.

### 1-3. 버전 관리 시스템(VCS)이란

**버전 관리 시스템(Version Control System)** 은 파일의 변화를 시간에 따라 기록해서, 나중에 특정 시점의 상태를 다시 꺼내 볼 수 있게 해 주는 시스템입니다. 이것으로 할 수 있는 일은 다음과 같습니다.

| 할 수 있는 일 | 예 |
|---|---|
| 되돌리기 | 어제 오후에 잘 돌던 상태로 파일을 되돌린다 |
| 비교하기 | 지난주 버전과 지금 버전에서 어느 줄이 달라졌는지 본다 |
| 추적하기 | 이 줄은 누가 언제 왜 고쳤는지 찾는다 |
| 협업하기 | 여러 사람이 같은 프로젝트를 동시에 고치고 안전하게 합친다 |
| 실험하기 | 새 기능을 별도 가지에서 시도하고, 마음에 안 들면 버린다 |

Git은 오늘날 가장 널리 쓰이는 버전 관리 시스템입니다.

## 2. 버전 관리 시스템의 세 가지 방식

Git이 무엇이 다른지 알려면, 그 전에 어떤 방식들이 있었는지 잠깐 보면 좋습니다.

### 2-1. 로컬 버전 관리

<img src="images/progit_local.png" alt="로컬 버전 관리 시스템" width="360">

*로컬 버전 관리: 내 컴퓨터 안에 버전 데이터베이스를 두고 파일의 변경 이력을 보관한다 (그림: Pro Git)*

앞의 `.bak` 파일 방식을 조금 체계화한 것입니다. 내 컴퓨터 안에 "버전 데이터베이스"를 두고 변경 이력을 보관합니다. 혼자 쓸 때는 괜찮지만 **다른 사람과 함께 일할 수 없고**, 컴퓨터가 고장 나면 이력도 함께 사라집니다.

### 2-2. 중앙집중식 버전 관리 (CVCS)

<img src="images/progit_centralized.png" alt="중앙집중식 버전 관리 시스템" width="400">

*중앙집중식: 서버 한 대가 모든 버전을 가지고 있고, 각 컴퓨터는 필요한 파일만 받아 온다 (그림: Pro Git)*

서버 한 대에 모든 버전을 두고, 각자 필요한 파일을 받아 고친 뒤 서버에 올립니다. CVS, Subversion(SVN)이 이 방식입니다. 협업이 되고 관리자가 권한을 통제하기 쉽지만, **서버가 멈추면 아무도 저장할 수 없고**, 서버 디스크가 망가지면 전체 이력이 사라집니다. 인터넷이 끊긴 곳에서는 기록을 남길 수 없습니다.

### 2-3. 분산 버전 관리 (DVCS): Git의 방식

<img src="images/progit_distributed.png" alt="분산 버전 관리 시스템" width="360">

*분산 버전 관리: 모든 컴퓨터가 전체 이력을 통째로 가진다. 서버도 그중 하나일 뿐이다 (그림: Pro Git)*

Git, Mercurial이 이 방식입니다. 각 컴퓨터가 **프로젝트의 전체 이력을 통째로 복제**해서 가집니다. 그래서:

- 인터넷 없이도 기록(커밋)을 남기고, 이력을 보고, 되돌릴 수 있습니다.
- 서버가 망가져도 누군가의 컴퓨터에서 이력 전체를 복원할 수 있습니다.
- 서버는 "모두가 동기화하는 약속 장소"일 뿐, 특별한 존재가 아닙니다. 4부의 GitHub가 바로 이 역할입니다.

### 2-4. Git의 탄생

<img src="images/linus_torvalds.jpg" alt="리누스 토발즈" width="160">

*리누스 토발즈. 리눅스 커널과 Git을 만들었다 (사진: Krd, CC BY-SA 4.0)*

Git은 2005년 **리누스 토발즈(Linus Torvalds)** 가 만들었습니다. 리눅스 커널 개발팀은 그때까지 BitKeeper라는 상용 도구를 무료로 쓰고 있었는데, 무료 사용이 끝나자 토발즈가 직접 새 도구를 만들기로 했습니다. 목표는 분명했습니다.

- **빠를 것**: 수만 개 파일, 수천 명 개발자의 커널 프로젝트를 감당해야 한다
- **단순한 구조**
- **비선형 개발 지원**: 수천 개의 가지(브랜치)가 동시에 자라도 문제없어야 한다
- **완전한 분산**
- **대규모 프로젝트를 효율적으로**

이 목표는 지금도 Git의 특징 그 자체입니다.

## 3. Git의 특징

원본 교안이 꼽은 여섯 가지 특징을 하나씩 살펴봅니다.

### 3-1. 가지 치기와 병합이 쉽다

Git에서 **브랜치(branch)** 를 만드는 것은 파일 하나에 41바이트를 쓰는 일과 같아서 순식간에 끝납니다. 그래서 "기능 하나마다 가지 하나"가 자연스럽고, 실험하고 버리는 일이 부담 없습니다. 다른 도구에서는 브랜치가 무겁고 느려서 꺼리는 경우가 많았습니다. 3부에서 직접 해 봅니다.

### 3-2. 가볍고 빠르다

거의 모든 작업이 **내 컴퓨터 안에서** 끝납니다. 이력을 보는 것도, 비교하는 것도, 되돌리는 것도 네트워크를 타지 않으니 즉시 반응합니다. 중앙집중식에서는 이력 조회조차 서버에 물어봐야 했습니다.

### 3-3. 분산 작업

2-3에서 본 그대로입니다. 모두가 전체 이력을 가지고 있어 오프라인에서 일하고, 나중에 동기화합니다.

### 3-4. 데이터 보장

Git은 저장하는 모든 것에 **SHA-1 해시**라는 40자리 지문을 붙입니다. 파일 내용이 한 글자라도 바뀌면 지문이 완전히 달라집니다. 그래서 전송 중 손상되거나 누군가 몰래 내용을 바꾸면 Git이 바로 알아챕니다. 2부에서 만나는 `d78ade4...` 같은 글자가 이 지문입니다.

### 3-5. 준비 영역(Staging Area)이 있다

대부분의 도구는 "파일 수정 → 저장소 반영" 두 단계인데, Git은 그 사이에 **준비 영역**이라는 중간 단계를 둡니다. 파일 열 개를 고쳤어도 그중 셋만 골라 "이번 기록"에 담을 수 있습니다. 처음엔 번거로워 보이지만, 깔끔한 기록을 만드는 Git의 핵심 장치입니다. 2부 전체가 이 이야기입니다.

### 3-6. 오픈 소스

Git은 GPL 라이선스의 오픈 소스입니다. 누구나 무료로 쓰고, 소스를 읽고, 고칠 수 있습니다.

### 3-7. 한 걸음 더: 스냅샷으로 저장한다

Git이 빠른 근본적인 이유 하나를 덧붙입니다. 다른 도구와 Git은 데이터를 저장하는 방식이 다릅니다.

<img src="images/progit_deltas.png" alt="델타 방식 저장" width="520">

*다른 도구들: 첫 버전을 저장하고, 이후에는 "무엇이 바뀌었는지(델타)"만 쌓아 간다 (그림: Pro Git)*

<img src="images/progit_snapshots.png" alt="스냅샷 방식 저장" width="520">

*Git: 기록할 때마다 전체 프로젝트의 "사진(스냅샷)"을 찍는다. 바뀌지 않은 파일은 이전 사진을 가리키는 링크만 둔다 (그림: Pro Git)*

Git은 커밋할 때마다 **그 순간 프로젝트 전체가 어떤 모습인지** 스냅샷으로 저장합니다. 바뀌지 않은 파일은 다시 저장하지 않고 이전 것을 가리킵니다. 그래서 "3번째 버전으로 돌아가기"가 변경 사항을 순서대로 다시 적용하는 일이 아니라, 그저 3번째 사진을 꺼내는 일이 됩니다. 앞으로 **커밋 = 스냅샷**이라고 기억하면 많은 것이 쉬워집니다.

## 4. Git과 Git 호스팅 서비스

### 4-1. Git과 GitHub는 다른 것

입문자가 가장 많이 혼동하는 지점입니다.

| | Git | GitHub (GitLab, Bitbucket 등) |
|---|---|---|
| 무엇 | 내 컴퓨터에 설치하는 **버전 관리 프로그램** | Git 저장소를 인터넷에 올려 두고 공유하는 **웹 서비스** |
| 비유 | 카메라 | 사진을 올리는 클라우드 앨범 |
| 없으면 | 버전 관리 자체를 못 함 | Git은 쓸 수 있지만 다른 사람과 공유가 불편함 |
| 만든 곳 | 리누스 토발즈, 오픈 소스 | GitHub는 Microsoft 소유의 회사, GitLab은 GitLab사 |

Git은 GitHub 없이도 완벽하게 동작합니다. 1~3부는 GitHub를 전혀 쓰지 않습니다. 반대로 GitHub는 Git 없이는 의미가 없습니다.

### 4-2. 대표적인 호스팅 서비스

<p>
<img src="images/github_mark.png" alt="GitHub" width="72">&nbsp;&nbsp;&nbsp;&nbsp;
<img src="images/gitlab_logo.png" alt="GitLab" width="200">&nbsp;&nbsp;&nbsp;&nbsp;
<img src="images/bitbucket_logo.png" alt="Bitbucket" width="72">
</p>

*왼쪽부터 GitHub, GitLab, Bitbucket*

| 서비스 | 특징 |
|---|---|
| **GitHub** | 가장 큰 개발자 커뮤니티. 오픈 소스 프로젝트의 사실상 표준 저장 장소. 개인 무료 |
| **GitLab** | GitHub와 비슷하며 회사 서버에 직접 설치해 운영하기 좋음. CI/CD 내장 |
| **Bitbucket** | Atlassian(Jira 만든 회사) 제품. Jira와 연동이 강점 |

이 강의는 GitHub 기준으로 설명하지만, Git 명령어는 어느 서비스든 같습니다.

## 5. 내 첫 Git 저장소 만들기

### 5-1. 저장소(repository)란

**저장소**는 Git이 관리하는 폴더입니다. 겉으로는 보통 폴더와 같고, 안에 `.git`이라는 숨김 폴더가 하나 더 있을 뿐입니다. 그 `.git` 안에 모든 스냅샷과 기록이 들어갑니다.

```
git_test/               ← 저장소 (여러분이 보는 폴더)
├── .git/               ← Git의 기록 창고 (건드리지 않음)
├── comment.js          ← 여러분의 파일들
└── user.js
```

### 5-2. git init: 폴더를 저장소로 만들기

0부에서 만든 `git_test` 폴더 안에서 실행합니다.

```bash
$ cd ~/git_test
$ git init
Initialized empty Git repository in /Users/hong/git_test/.git/
```

이게 전부입니다. 이제 `git_test`는 Git 저장소입니다.

```bash
$ ls -al
total 0
drwxr-xr-x   3 hong  staff   96 Sep  6 10:00 .
drwx------+  5 hong  staff  160 Sep  6 10:00 ..
drwxr-xr-x  10 hong  staff  320 Sep  6 10:00 .git
```

`.git` 폴더가 생겼습니다. 이름이 `.`으로 시작해서 `ls -a`를 써야 보입니다.

> **주의:** `.git` 폴더를 지우면 그 저장소의 **모든 기록이 사라집니다.** 파일은 남지만 이력은 없어집니다. 반대로 "이 폴더를 더 이상 Git으로 관리하고 싶지 않다"면 `.git`만 지우면 됩니다.
>
> **주의 2:** 이미 저장소인 폴더 안에서 또 `git init`을 하거나, 홈 디렉토리(`~`) 전체를 `git init`하지 마세요. 홈 전체가 저장소가 되어 온갖 파일이 "추적되지 않음"으로 잡힙니다. 실수했다면 그 위치의 `.git` 폴더만 지우면 됩니다.

### 5-3. 첫 상태 확인: git status

`git status`는 "지금 저장소가 어떤 상태인가"를 알려 주는, **앞으로 가장 많이 치게 될 명령어**입니다.

```bash
$ git status
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
```

세 줄을 읽어 봅시다.

| 출력 | 뜻 |
|---|---|
| `On branch main` | 지금 `main` 브랜치에 있다 (브랜치는 3부에서. 지금은 "기본 줄기"라고만 알아 두세요) |
| `No commits yet` | 아직 기록(커밋)이 하나도 없다 |
| `nothing to commit (...)` | 기록할 것이 없다. 파일을 만들고 `git add`로 추적을 시작하라 |

Git이 친절하게 **다음에 할 일을 괄호 안에 알려 준다**는 점에 주목하세요. Git의 메시지는 대부분 이렇게 힌트를 담고 있어서, 잘 읽는 것만으로 절반은 해결됩니다.

### 5-4. Git Bash 사용자라면

Git Bash는 저장소 안에 들어가면 프롬프트 끝에 브랜치 이름을 표시합니다.

```
hong@DESKTOP MINGW64 ~/git_test (main)
$
```

`(main)`이 보이면 저장소 안에 있고, 안 보이면 저장소 바깥입니다. 길을 잃었을 때 유용한 표지판입니다.

---

## 1부 정리

| 개념·명령어 | 내용 |
|---|---|
| 버전 관리 시스템 | 파일 변화를 시간순으로 기록해 되돌리기·비교·추적·협업을 가능하게 하는 도구 |
| 로컬 / 중앙집중식 / 분산 | Git은 **분산** 방식. 모두가 전체 이력을 가짐 |
| Git의 특징 | 쉬운 브랜치, 빠름, 분산, 해시로 데이터 보장, 준비 영역, 오픈 소스. 데이터는 **스냅샷**으로 저장 |
| Git vs GitHub | Git은 프로그램, GitHub는 저장소를 올려 두는 웹 서비스 |
| `git --version` | 설치 확인 |
| `git config --global user.name / user.email` | 사용자 정보 설정 (한 번만) |
| `git config --global init.defaultBranch main` | 기본 브랜치 이름을 main으로 |
| `git config --list` | 설정 확인 |
| `git init` | 현재 폴더를 저장소로 만들기 (`.git` 폴더 생성) |
| `git status` | 저장소 상태 확인 |

### 1부 연습 문제

1. `git --version`과 `git config --list`로 설치와 사용자 정보를 확인해 보세요. 이름이나 이메일이 비어 있으면 설정하세요.
2. `~/git_test` 폴더에서 `git init`을 실행하고 `ls -al`로 `.git` 폴더가 생겼는지 확인해 보세요.
3. `git status`를 실행해 세 줄의 출력을 각각 설명해 보세요.
4. 저장소 **바깥**(예: `cd ~`)에서 `git status`를 실행하면 어떤 메시지가 나오는지 확인해 보세요. <sub>(힌트: `fatal: not a git repository`. 부록 A 참고)</sub>
5. Git과 GitHub의 차이를 한 문장으로 설명해 보세요.

---
---

# 2부. Git 시작하기

> 1부에서 만든 `~/git_test` 저장소를 이어서 사용합니다. 이 부의 목표는 **`add` → `commit` → `log`** 흐름이 손에 익는 것입니다.

## 1. 세 가지 영역

Git을 이해하는 열쇠는 "파일이 지금 **어느 영역**에 있는가"를 아는 것입니다. Git 저장소에는 영역이 세 개 있습니다.

<img src="images/progit_areas.png" alt="워킹 디렉토리, 준비 영역, Git 디렉토리" width="520">

*세 가지 영역과 그 사이를 오가는 동작 (그림: Pro Git)*

| 영역 | 다른 이름 | 무엇이 있나 | 비유 |
|---|---|---|---|
| **워킹 디렉토리** (Working Directory) | 작업 트리(working tree) | 여러분이 보고 편집하는 실제 파일들 | **작업대**. 지금 손대고 있는 것 |
| **준비 영역** (Staging Area) | 인덱스(index) | "다음 기록에 담을 것"으로 골라 둔 변경 목록 | **택배 상자**. 보낼 물건을 담는 중 |
| **Git 저장소** (Repository) | `.git` 디렉토리 | 확정된 스냅샷(커밋)들의 창고 | **사진 앨범**. 한번 붙인 사진은 그대로 보존 |

작업 흐름은 항상 왼쪽에서 오른쪽입니다.

```
  워킹 디렉토리  ──  git add  ──▶  준비 영역  ──  git commit  ──▶  저장소(.git)
  (파일을 고친다)     (담는다)        (상자)         (사진을 찍어 붙인다)    (앨범)
```

> **왜 중간에 준비 영역이 있나요?** 파일 다섯 개를 고쳤는데 그중 셋은 "로그인 기능", 둘은 "오타 수정"이라면, 셋만 상자에 담아 한 번 기록하고 둘을 따로 기록할 수 있습니다. 기록 하나가 하나의 의미 있는 변화만 담게 되어, 나중에 이력을 읽거나 되돌릴 때 훨씬 편합니다.

## 2. 파일의 네 가지 상태

워킹 디렉토리의 파일 하나하나는 Git 눈에 네 가지 상태 중 하나입니다.

<img src="images/progit_lifecycle.png" alt="파일 상태의 라이프사이클" width="560">

*파일 상태의 라이프사이클: Untracked → Staged → Unmodified → Modified → Staged … (그림: Pro Git)*

| 상태 | 뜻 | 어떻게 되나 |
|---|---|---|
| **Untracked** (추적 안 됨) | Git이 아직 모르는 새 파일 | `git add`하면 Staged로 |
| **Staged** (준비됨) | 다음 커밋에 담기로 표시된 상태 | `git commit`하면 Unmodified로 |
| **Unmodified** (수정 없음) | 마지막 커밋과 내용이 같음 | 파일을 고치면 Modified로 |
| **Modified** (수정됨) | 마지막 커밋 이후 내용이 바뀌었으나 아직 담지 않음 | `git add`하면 Staged로 |

`git status`는 이 상태를 색과 문구로 보여 줍니다. 앞으로 화면에 나올 때마다 이 표로 돌아와 대조해 보세요.

## 3. 준비 영역에 올리기: git add

### 3-1. 새 파일 만들기

저장소 안에 파일 세 개를 만듭니다. 내용은 아무것이나 괜찮습니다.

```bash
$ cd ~/git_test
$ echo "// 댓글 기능" > comment.js
$ echo "// 사용자 기능" > user.js
$ echo "// 게시글 기능" > article.js
$ ls
article.js  comment.js  user.js
```

```bash
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        article.js
        comment.js
        user.js

nothing added to commit but untracked files present (use "git add" to track)
```

세 파일이 **Untracked**입니다. Git은 "이런 파일이 있는 건 알지만 관리하라는 말은 못 들었다"는 상태입니다. 터미널에서는 보통 **빨간색**으로 표시됩니다.

```
  워킹 디렉토리          준비 영역          저장소
  (Untracked)
  ┌─────────────┐      ┌──────────┐      ┌──────────┐
  │ article.js  │      │          │      │          │
  │ comment.js  │      │          │      │          │
  │ user.js     │      │          │      │          │
  └─────────────┘      └──────────┘      └──────────┘
```

### 3-2. git add로 담기

```bash
$ git add comment.js
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   comment.js

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        article.js
        user.js
```

`comment.js`가 **Changes to be committed**(커밋될 변경) 아래로 올라갔습니다. **Staged** 상태이고 보통 **초록색**입니다. 나머지 둘은 여전히 Untracked입니다.

```
  워킹 디렉토리          준비 영역          저장소
  ┌─────────────┐      ┌────────────┐    ┌──────────┐
  │ article.js  │      │ comment.js │    │          │
  │ user.js     │      │            │    │          │
  └─────────────┘      └────────────┘    └──────────┘
```

여러 파일을 한 번에 담을 수도 있습니다.

```bash
$ git add user.js article.js      # 이름을 여러 개 나열
$ git add .                       # 현재 폴더 아래의 모든 변경을 담기 (가장 자주 씀)
$ git add *.js                    # 패턴으로 담기
```

> **`git add .`은 편하지만 조심하세요.** 비밀번호 파일, 수백 MB짜리 빌드 결과물, 임시 파일까지 전부 담깁니다. 담기 전에 `git status`로 무엇이 들어갈지 한 번 보는 습관을 들이세요. 담고 싶지 않은 파일은 2부 7장의 `.gitignore`로 아예 제외합니다.

### 3-3. 잘못 담았다면: 상자에서 꺼내기

Git이 힌트로 알려 준 대로, 준비 영역에서 빼는(unstage) 방법이 있습니다.

```bash
$ git restore --staged article.js     # 준비 영역에서만 빼기. 파일 내용은 그대로
```

오래된 자료에는 `git reset article.js` 또는 `git rm --cached article.js`로 나옵니다. 셋 다 같은 결과입니다. `git restore`는 Git 2.23(2019년) 이후에 생긴 더 명확한 명령이므로 이 강의는 이것을 씁니다. 연습이 끝났으면 다시 담아 둡니다.

```bash
$ git add .
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   article.js
        new file:   comment.js
        new file:   user.js
```

## 4. 저장소에 기록하기: git commit

### 4-1. 커밋이란

**커밋(commit)** 은 준비 영역에 담긴 내용으로 **스냅샷을 찍어 저장소에 영구 보관**하는 동작이자, 그렇게 만들어진 기록 한 개를 가리키는 말입니다. "커밋한다"(동사), "커밋 세 개"(명사) 둘 다 씁니다.

### 4-2. git commit -m

```bash
$ git commit -m "댓글·사용자·게시글 기능 파일 추가"
[main (root-commit) d78ade4] 댓글·사용자·게시글 기능 파일 추가
 3 files changed, 3 insertions(+)
 create mode 100644 article.js
 create mode 100644 comment.js
 create mode 100644 user.js
```

출력을 읽어 봅시다.

| 출력 | 뜻 |
|---|---|
| `main` | 이 커밋이 붙은 브랜치 |
| `(root-commit)` | 이 저장소의 **첫 커밋**이라는 표시. 두 번째부터는 안 나옵니다 |
| `d78ade4` | 커밋의 **해시** 앞 7자리. 이 커밋의 고유 이름표입니다. 여러분 화면의 값은 다릅니다 |
| `3 files changed, 3 insertions(+)` | 파일 3개 변경, 3줄 추가 |
| `create mode 100644 ...` | 새 파일 생성 (100644는 일반 파일 권한) |

```bash
$ git status
On branch main
nothing to commit, working tree clean
```

**working tree clean.** 워킹 디렉토리·준비 영역·저장소가 모두 같은 상태라는 뜻입니다. 이 문구가 보이면 "지금까지 한 일은 모두 안전하게 기록됐다"고 안심해도 됩니다.

```
  워킹 디렉토리          준비 영역          저장소
  ┌─────────────┐      ┌──────────┐      ┌──────────────────┐
  │ article.js  │      │  (비움)  │      │ d78ade4          │
  │ comment.js  │      │          │      │  article.js      │
  │ user.js     │      │          │      │  comment.js      │
  └─────────────┘      └──────────┘      │  user.js         │
                                         └──────────────────┘
```

### 4-3. 좋은 커밋 메시지

`-m` 뒤의 메시지는 미래의 나와 동료가 읽는 글입니다. 처음부터 좋은 습관을 들이세요.

| 좋은 예 | 나쁜 예 | 이유 |
|---|---|---|
| `로그인 실패 시 오류 메시지 표시` | `수정` | 무엇을 바꿨는지 알 수 있어야 함 |
| `댓글 좋아요 수가 음수가 되는 버그 수정` | `버그 픽스 2` | 어떤 버그인지 |
| `사용자 프로필 페이지 추가` | `ㅁㄴㅇㄹ`, `asdf` | 나중에 검색이 됨 |

- **한 커밋에는 한 가지 변화**만 담습니다. "로그인 고치고 겸사겸사 색상도 바꿈"은 두 커밋으로 나눕니다.
- 첫 줄은 50자 안팎으로 짧게. 자세한 설명이 필요하면 `-m` 없이 `git commit`을 실행해 편집기에서 두 번째 줄부터 적습니다(첫 줄과 본문 사이는 한 줄 비움).
- 팀에 규칙(예: `feat:`, `fix:` 접두어)이 있으면 그것을 따릅니다.

### 4-4. 방금 한 커밋 고치기: --amend

메시지에 오타가 났거나 파일 하나를 빼먹었을 때, 커밋을 새로 만들지 않고 **직전 커밋을 고쳐 쓸** 수 있습니다.

```bash
# 메시지만 고치기
$ git commit --amend -m "댓글·사용자·게시글 기능 초기 파일 추가"

# 빼먹은 파일을 직전 커밋에 합치기
$ git add 빠진파일.js
$ git commit --amend --no-edit        # 메시지는 그대로, 내용만 추가
```

`-m` 없이 `--amend`만 쓰면 편집기가 열리고, 고친 뒤 저장하면 반영됩니다.

> **주의:** `--amend`는 커밋을 "고치는" 것이 아니라 **새 커밋으로 바꿔 치우는** 것입니다(해시가 달라집니다). 그래서 **이미 원격 저장소에 올린(push한) 커밋에는 쓰지 마세요.** 다른 사람이 받아 간 기록과 어긋나 4부에서 배우는 push가 거절됩니다. 아직 내 컴퓨터에만 있는 커밋에만 씁니다.

### 4-5. 커밋 안에는 무엇이 들어 있나

커밋 하나에는 스냅샷과 함께 다음 정보가 들어갑니다.

<img src="images/progit_commit-and-tree.png" alt="커밋과 트리, 블롭" width="560">

*커밋 하나의 내부: 커밋 객체가 트리(폴더 구조)를 가리키고, 트리는 각 파일 내용(blob)을 가리킨다 (그림: Pro Git)*

| 항목 | 내용 |
|---|---|
| **해시** | 40자리 SHA-1 지문. 커밋의 이름. 보통 앞 7자리만 씀 |
| **tree** | 그 순간 프로젝트의 폴더·파일 구조(스냅샷) |
| **parent** | 직전 커밋의 해시. 첫 커밋은 부모가 없음 |
| **author / committer** | 작성자와 커밋한 사람(보통 같음), 이메일, 시각 |
| **message** | 여러분이 적은 메시지 |

<img src="images/progit_commits-and-parents.png" alt="커밋과 부모" width="600">

*커밋들은 각자 부모를 가리켜 사슬처럼 이어진다. 이 사슬이 곧 "이력"이다 (그림: Pro Git)*

커밋마다 **부모(parent)** 를 가리키기 때문에, 최신 커밋에서 부모를 따라 거슬러 가면 처음까지 도달합니다. 3부의 브랜치, 4부의 원격 동기화가 모두 이 "부모 사슬" 위에서 동작합니다.

```bash
$ git show --stat          # 가장 최근 커밋의 정보와 변경 파일 목록
```

## 5. 수정하고 다시 기록하기: diff와 두 번째 커밋

이번엔 이미 커밋된 파일을 고쳐서 두 번째 커밋을 만듭니다. 실제 개발은 이 반복입니다.

### 5-1. 파일 수정 → Modified

```bash
$ echo "// 게시글 목록 표시" >> article.js
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   article.js

no changes added to commit (use "git add" and/or "git commit -a")
```

**Changes not staged for commit** 아래에 `modified: article.js`. 파일은 고쳤지만(Modified) 아직 상자에 담지 않았다는 뜻입니다. Git이 두 가지 힌트를 줍니다. 담으려면 `git add`, 고친 걸 없던 일로 하려면 `git restore`.

```
  워킹 디렉토리            준비 영역          저장소
  ┌─────────────────┐    ┌──────────┐      ┌──────────────────┐
  │ (수정된)article │    │  (비움)  │      │ d78ade4          │
  │ comment.js      │    │          │      │  article.js (원본)│
  │ user.js         │    │          │      │  comment.js      │
  └─────────────────┘    └──────────┘      │  user.js         │
                                           └──────────────────┘
```

### 5-2. 무엇이 달라졌나: git diff

담기 전에 **정확히 어느 줄이 바뀌었는지** 봅니다.

```bash
$ git diff
diff --git a/article.js b/article.js
index e87ce30..a752541 100644
--- a/article.js
+++ b/article.js
@@ -1 +1,2 @@
 // 게시글 기능
+// 게시글 목록 표시
```

| 출력 | 뜻 |
|---|---|
| `a/article.js`, `b/article.js` | a는 이전(마지막 커밋), b는 지금(워킹 디렉토리) |
| `@@ -1 +1,2 @@` | 이전 1번째 줄부터 1줄 ↔ 지금 1번째 줄부터 2줄 |
| 앞에 아무 표시 없는 줄 | 그대로인 줄 (문맥) |
| `+`로 시작하는 줄 | **추가된** 줄 (초록) |
| `-`로 시작하는 줄 | **삭제된** 줄 (빨강). 한 줄을 고치면 `-`(옛 줄)과 `+`(새 줄)이 짝으로 나옴 |

`git diff`는 **워킹 디렉토리 ↔ 준비 영역**의 차이를 보여 줍니다. 그래서 `git add`를 한 뒤에 다시 `git diff`를 치면 아무것도 안 나옵니다(둘이 같아졌으니까). 담은 것과 마지막 커밋의 차이를 보려면 `--staged`를 붙입니다.

```bash
$ git add article.js
$ git diff                 # (아무것도 안 나옴) 워킹 디렉토리 = 준비 영역
$ git diff --staged        # 준비 영역 ↔ 마지막 커밋: 방금 담은 변경이 보임
```

> **긴 diff가 화면을 넘어가면** `less`라는 화면 보기 프로그램 안에 들어간 것입니다. `Space`로 다음 장, `b`로 이전 장, **`q`로 종료**합니다. `git log`도 같습니다.

### 5-3. 두 번째 커밋

```bash
$ git commit -m "게시글 목록 표시 주석 추가"
[main f1a14ec] 게시글 목록 표시 주석 추가
 1 file changed, 1 insertion(+)
```

`(root-commit)` 표시가 없어졌고, 새 해시 `f1a14ec`가 생겼습니다. 이 커밋의 부모는 `d78ade4`입니다.

```
  저장소 (.git)

   d78ade4  ◀──── f1a14ec  ◀── main
   첫 커밋          두 번째     (현재 위치)
   parent: 없음     parent: d78ade4
```

### 5-4. 단축키: 담기와 기록을 한 번에

이미 추적 중인(한 번 이상 커밋된) 파일만 고쳤다면 `add`와 `commit`을 합칠 수 있습니다.

```bash
$ git commit -am "메시지"      # -a: 추적 중인 파일의 변경을 모두 담고 → -m: 커밋
```

**새 파일(Untracked)은 `-a`로 담기지 않습니다.** 새 파일이 있을 때는 `git add`를 따로 해야 합니다. 이것이 입문자가 "커밋했는데 파일이 없다"고 당황하는 흔한 원인입니다.

## 6. 기록 살펴보기: git log

### 6-1. 기본 출력

```bash
$ git log
commit f1a14ec47cf07fcf915e161e30f4a7b7b6752fec (HEAD -> main)
Author: 홍길동 <hong@example.com>
Date:   Sat Sep 6 10:30:12 2026 +0900

    게시글 목록 표시 주석 추가

commit d78ade4c54fbfe333a466c78f4c2ca66d63d6053
Author: 홍길동 <hong@example.com>
Date:   Sat Sep 6 10:12:45 2026 +0900

    댓글·사용자·게시글 기능 초기 파일 추가
```

**최신 커밋이 위**에 옵니다. 각 커밋의 전체 해시(40자), 작성자, 시각, 메시지가 보입니다. `(HEAD -> main)`은 "지금 내가 서 있는 곳(HEAD)이 main 브랜치의 이 커밋"이라는 뜻입니다. 3부에서 자세히 다룹니다.

### 6-2. 자주 쓰는 옵션

| 옵션 | 하는 일 | 언제 |
|---|---|---|
| `--oneline` | 커밋마다 한 줄(짧은 해시 + 메시지) | **가장 자주 씀.** 이력을 빠르게 훑을 때 |
| `-n 5` 또는 `-5` | 최근 5개만 | 이력이 길 때 |
| `-p` | 각 커밋의 실제 변경 내용(diff)까지 | 무엇을 고쳤는지 볼 때 |
| `--stat` | 커밋별 변경 파일 목록과 줄 수 | 어느 파일이 바뀌었는지만 볼 때 |
| `--graph` | 브랜치 갈라짐·합침을 아스키 그래프로 | 3부 이후 필수 |
| `--all` | 현재 브랜치뿐 아니라 모든 브랜치의 커밋 | 3부 이후 |
| `-S "문자열"` | 그 문자열이 추가·삭제된 커밋만 | "이 함수 언제 생겼지?" |
| `--author="홍"` | 특정 작성자의 커밋만 | 협업 시 |
| `--since="2 weeks ago"` | 기간 제한 | 최근 작업 회고 |

```bash
$ git log --oneline
f1a14ec (HEAD -> main) 게시글 목록 표시 주석 추가
d78ade4 댓글·사용자·게시글 기능 초기 파일 추가

$ git log --oneline --graph --all      # 3부부터 이 조합을 입에 붙이세요
```

> 오래된 자료의 `git log --pretty=oneline`은 `--oneline`과 거의 같습니다(전체 해시 vs 짧은 해시 차이). 이 조합이 길다면 별명을 만들어 두세요. `git config --global alias.lg "log --oneline --graph --all"` 이후 `git lg`로 실행됩니다.

### 6-3. 특정 커밋 자세히 보기: git show

```bash
$ git show d78ade4          # 해시 앞 몇 글자만 써도 됨 (겹치지 않으면 4자 이상)
$ git show HEAD             # 최신 커밋
$ git show HEAD~1           # 최신에서 하나 전
```

## 7. 알아두면 좋은 것들: .gitignore, 삭제와 이동, 되돌리기

### 7-1. 추적하지 않을 파일 정하기: .gitignore

빌드 결과물, 로그, 비밀번호가 든 설정 파일, 운영체제가 만드는 `.DS_Store`·`Thumbs.db` 같은 파일은 저장소에 넣으면 안 됩니다. 저장소 최상위에 `.gitignore`라는 파일을 만들어 패턴을 적으면 Git이 그 파일들을 **없는 것처럼** 취급합니다.

```bash
$ nano .gitignore        # 또는 원하는 편집기
```

```gitignore
# 운영체제 파일
.DS_Store
Thumbs.db

# 로그와 임시 파일
*.log
*.tmp

# 비밀 정보 (절대 올리지 않기)
.env
config/secrets.yml

# 의존성·빌드 결과물 (폴더는 끝에 /)
node_modules/
build/
dist/
```

| 패턴 | 뜻 |
|---|---|
| `이름` | 그 이름의 파일·폴더 (모든 하위 폴더에서) |
| `*.log` | 확장자가 log인 모든 파일 |
| `폴더명/` | 그 폴더 전체 |
| `/build` | 최상위의 build만 (하위 폴더의 build는 제외 안 함) |
| `!중요.log` | 앞 규칙의 예외. 이 파일은 추적 |
| `#` | 주석 |

`.gitignore` 자체는 커밋해서 팀과 공유합니다. 언어·프레임워크별 표준 템플릿은 [github.com/github/gitignore](https://github.com/github/gitignore)에 모여 있습니다.

> **이미 커밋한 파일은 `.gitignore`에 적어도 계속 추적됩니다.** 추적을 끊으려면 `git rm --cached 파일`로 저장소에서만 빼고(파일은 남음) 커밋하세요.

### 7-2. 파일 삭제와 이동은 Git 명령으로

파일을 탐색기에서 지우거나 이름을 바꿔도 되지만, Git 명령을 쓰면 **삭제·이동이 자동으로 준비 영역에 담겨** 한 단계가 줍니다.

```bash
$ git rm user.js                  # 파일 삭제 + 삭제를 준비 영역에 담기
$ git mv comment.js comments.js   # 이름 변경(이동) + 준비 영역에 담기
$ git status
Changes to be committed:
        renamed:    comment.js -> comments.js
        deleted:    user.js
$ git commit -m "user.js 제거, comment.js 이름 변경"
```

### 7-3. 실수 되돌리기 한눈에

| 실수 | 되돌리기 | 위험도 |
|---|---|---|
| 파일을 잘못 고쳤다 (아직 add 안 함) | `git restore 파일` → 마지막 커밋 상태로 | ⚠️ **고친 내용이 영구히 사라짐.** 확인 후 실행 |
| 잘못 add 했다 | `git restore --staged 파일` → 준비 영역에서만 빼기 | 안전. 파일 내용은 그대로 |
| 커밋 메시지 오타 / 파일 빼먹음 | `git commit --amend` | push 전이면 안전 |
| 커밋을 통째로 취소하고 싶다 (아직 push 안 함) | `git reset --soft HEAD~1` → 커밋만 취소, 변경은 준비 영역에 남음 | 비교적 안전 |
| 이미 push한 커밋을 되돌리고 싶다 | `git revert 해시` → "되돌리는 커밋"을 새로 만듦 | 안전. 이력이 남음 |

오래된 자료의 `git checkout -- 파일`은 `git restore 파일`과 같습니다. `git reset --hard`는 워킹 디렉토리까지 통째로 되돌리는 강력한 명령이니 무엇을 하는지 정확히 알기 전에는 쓰지 마세요.

---

## 2부 정리

| 명령어 | 기능 |
|---|---|
| `git status` | 세 영역의 현재 상태 (가장 자주) |
| `git add 파일` / `git add .` | 준비 영역에 담기 |
| `git restore --staged 파일` | 준비 영역에서 빼기 (unstage) |
| `git commit -m "메시지"` | 준비 영역을 스냅샷으로 기록 |
| `git commit -am "메시지"` | 추적 중인 파일의 변경을 담고 바로 커밋 (새 파일 제외) |
| `git commit --amend` | 직전 커밋 고치기 (push 전에만) |
| `git diff` / `git diff --staged` | 워킹↔준비 / 준비↔마지막 커밋 비교 |
| `git log` (`--oneline`, `-p`, `--stat`, `--graph`, `--all`, `-S`) | 이력 보기 |
| `git show 해시` | 특정 커밋 자세히 |
| `git restore 파일` | 워킹 디렉토리 변경 버리기 (⚠️ 복구 불가) |
| `git rm` / `git mv` | 삭제 / 이름 변경을 준비 영역에 담으며 수행 |
| `.gitignore` | 추적하지 않을 파일 패턴 |

**파일 상태 네 가지:** Untracked → (add) → Staged → (commit) → Unmodified → (수정) → Modified → (add) → Staged

### 2부 연습 문제

1. `git_test`에 `README.md`를 만들고 `git status`로 상태(Untracked)를 확인한 뒤 add, commit 하세요. 각 단계마다 `git status`를 쳐서 상태가 어떻게 바뀌는지 관찰하세요.
2. `README.md`에 한 줄을 더 쓰고 `git diff`로 바뀐 줄을 확인하세요. add 후 `git diff`와 `git diff --staged`의 차이를 확인하세요.
3. 파일 두 개를 동시에 고친 뒤 **하나만** add 하고 커밋해 보세요. 나머지는 두 번째 커밋으로 기록하세요. `git log --oneline`으로 두 커밋이 따로 남았는지 확인하세요.
4. 마지막 커밋 메시지를 `--amend`로 고쳐 보세요. 고치기 전과 후의 해시가 다른지 `git log --oneline`으로 비교하세요.
5. `.gitignore`를 만들어 `*.log`를 적고, `test.log` 파일을 만든 뒤 `git status`에 나타나지 않는지 확인하세요.
6. 파일을 일부러 망가뜨린 뒤 `git restore 파일`로 되돌려 보세요. 되돌리기 전에 `git diff`로 무엇이 사라질지 확인하는 습관을 함께 연습하세요.
7. `git log -p -1`, `git log --stat`, `git show HEAD~1`을 각각 실행해 출력의 차이를 설명해 보세요.

### 1·2부 종합 퀴즈

1. Git이 데이터를 저장하는 방식은 델타(변경분)일까요, 스냅샷일까요? <sub>(답: 스냅샷)</sub>
2. 세 가지 영역의 이름과 그 사이를 이동시키는 명령어 두 개는? <sub>(답: 워킹 디렉토리 → `git add` → 준비 영역 → `git commit` → 저장소)</sub>
3. `git status`에 `Changes not staged for commit`이 보인다면 파일은 어떤 상태인가요? <sub>(답: Modified. 고쳤지만 add 하지 않음)</sub>
4. `git commit -am`으로 커밋했는데 새로 만든 파일이 빠졌습니다. 왜일까요? <sub>(답: `-a`는 추적 중인 파일만 담음. 새 파일은 `git add`가 필요)</sub>
5. `git diff`와 `git diff --staged`는 각각 무엇과 무엇을 비교하나요? <sub>(답: 워킹 디렉토리↔준비 영역 / 준비 영역↔마지막 커밋)</sub>
6. 이미 push한 커밋에 `--amend`를 쓰면 안 되는 이유는? <sub>(답: 커밋 해시가 바뀌어 다른 사람이 받아 간 이력과 어긋남)</sub>
7. `.gitignore`에 적었는데도 `git status`에 계속 나오는 파일이 있습니다. 가장 흔한 원인은? <sub>(답: 이미 커밋되어 추적 중인 파일. `git rm --cached`로 추적을 끊어야 함)</sub>
8. Git과 GitHub의 관계를 카메라와 무엇으로 비유했나요? <sub>(답: 사진을 올리는 클라우드 앨범)</sub>

---
---

# 3부. Git 가지 치기

> 이 부의 목표는 **브랜치를 만들어 독립적으로 작업하고, 병합하고, 충돌을 스스로 해결**하는 것입니다.
> 1부에서 "Git의 브랜치는 가볍다"고 했던 이유가 여기서 드러납니다.

## 1. 브랜치란

### 1-1. 왜 가지를 치나

지금까지 커밋은 한 줄로 이어졌습니다. 그런데 실제 개발에서는 이런 일이 생깁니다.

- 지금 서비스 중인 코드는 그대로 두고, **새 기능(좋아요 버튼)을 며칠 동안** 만들어야 한다. 만드는 도중의 미완성 코드가 서비스에 섞이면 안 된다.
- 기능을 만드는 중에 **긴급 버그**가 들어왔다. 미완성 기능과 상관없이 버그만 고쳐서 바로 배포해야 한다.
- 두 사람이 **서로 다른 기능**을 동시에 만들고 있다. 서로의 미완성 코드에 영향을 받으면 안 된다.

**브랜치(branch)** 는 이럴 때 쓰는 **독립된 작업 줄기**입니다. 각 브랜치는 다른 브랜치의 영향을 받지 않으므로, 여러 작업을 동시에 안전하게 진행할 수 있습니다.

| 종류 | 역할 | 예 |
|---|---|---|
| **메인 브랜치** | 언제든 배포할 수 있는 안정적인 줄기 | `main` (예전 이름 `master`) |
| **토픽 브랜치** | 기능 추가, 버그 수정 같은 **단위 작업** 하나를 위한 줄기. 끝나면 메인에 합치고 삭제 | `like_feature`, `fix-login-bug` |

### 1-2. 브랜치는 "포인터"다

Git의 브랜치가 가벼운 이유는 구조 때문입니다. 브랜치는 파일들의 복사본이 아니라, **특정 커밋을 가리키는 이름표(포인터)** 하나일 뿐입니다.

<img src="images/progit_branch-and-history.png" alt="브랜치와 커밋 이력" width="520">

*브랜치(그림의 master)는 커밋 사슬의 어느 한 지점을 가리키는 이름표다. 이 강의에서는 main이라고 부른다 (그림: Pro Git)*

2부까지의 우리 저장소를 그려 보면 이렇습니다.

```
   d78ade4 ◀── f1a14ec ◀── main
                            ▲
                           HEAD
```

- **`main`** 은 커밋 `f1a14ec`를 가리키는 이름표입니다.
- **`HEAD`** 는 "내가 지금 서 있는 브랜치"를 가리키는 특별한 포인터입니다. `git log`에서 본 `(HEAD -> main)`이 이것입니다.
- 새 커밋을 만들면, HEAD가 가리키는 브랜치의 이름표가 새 커밋으로 **한 칸 전진**합니다.

이름표 하나 만드는 데는 41바이트(해시 40자 + 줄바꿈)면 충분합니다. 그래서 브랜치 생성은 즉시 끝나고, 100개를 만들어도 부담이 없습니다.

## 2. 브랜치 만들기와 전환

### 2-1. 만들기: git branch

```bash
$ cd ~/git_test
$ git branch like_feature
```

아무 출력이 없으면 성공입니다. 이름표 하나가 추가됐습니다.

```
   d78ade4 ◀── f1a14ec ◀── main  ◀── HEAD
                        ◀── like_feature
```

두 이름표가 **같은 커밋**을 가리킵니다. HEAD는 여전히 `main`에 있습니다. 즉 **만들기만 했고 옮겨 가진 않았습니다.**

### 2-2. 목록 보기

```bash
$ git branch
  like_feature
* main
```

`*`가 붙은 것이 현재 브랜치(HEAD가 가리키는 곳)입니다. `-v`를 붙이면 각 브랜치의 마지막 커밋도 함께 보입니다.

### 2-3. 전환하기: git switch (또는 checkout)

```bash
$ git switch like_feature
Switched to branch 'like_feature'
```

```
   d78ade4 ◀── f1a14ec ◀── main
                        ◀── like_feature  ◀── HEAD
```

HEAD가 `like_feature`로 옮겨 갔습니다. Git Bash 사용자는 프롬프트의 `(main)`이 `(like_feature)`로 바뀐 것을 볼 수 있습니다.

<img src="images/progit_head-to-master.png" alt="HEAD가 master를 가리킴" width="400">
<img src="images/progit_head-to-testing.png" alt="HEAD가 testing을 가리킴" width="400">

*전환 전(왼쪽)과 후(오른쪽): 커밋은 그대로이고 HEAD만 다른 이름표로 옮겨 간다 (그림: Pro Git)*

> **`git switch`와 `git checkout`.** 원본 교안과 대부분의 오래된 자료는 `git checkout like_feature`를 씁니다. `checkout`은 브랜치 전환, 파일 되돌리기, 과거 커밋 이동을 한 명령이 다 하느라 헷갈리기 쉬워서, Git 2.23(2019년)부터 브랜치 전환은 **`git switch`**, 파일 되돌리기는 `git restore`로 나뉘었습니다. 둘 다 동작하니 자료에서 `checkout`을 만나면 그대로 따라 해도 됩니다. 이 강의는 `switch`를 기본으로 쓰고, `checkout`도 함께 적어 둡니다.

만들면서 바로 전환하는 단축도 자주 씁니다.

```bash
$ git switch -c fix-typo          # 만들고 바로 전환 (create)
$ git checkout -b fix-typo        # 같은 일, 옛 표기
```

### 2-4. 브랜치에서 커밋하면

`like_feature`에 서서 파일을 고치고 커밋해 봅시다.

```bash
$ echo "// 좋아요 버튼" >> comment.js
$ git commit -am "댓글 좋아요 버튼 추가"
[like_feature a63hec2] 댓글 좋아요 버튼 추가
 1 file changed, 1 insertion(+)
```

```
   d78ade4 ◀── f1a14ec ◀── main
                   ▲
                   └──── a63hec2 ◀── like_feature ◀── HEAD
```

<img src="images/progit_advance-testing.png" alt="브랜치가 전진" width="520">

*HEAD가 가리키는 브랜치만 새 커밋으로 전진한다. 다른 브랜치는 제자리 (그림: Pro Git)*

`like_feature`만 한 칸 전진했고 `main`은 그대로입니다. 이제 `main`으로 돌아가 보세요.

```bash
$ git switch main
Switched to branch 'main'
$ cat comment.js
// 댓글 기능
```

**"좋아요 버튼" 줄이 사라졌습니다.** 파일이 지워진 것이 아니라, `main`이 가리키는 스냅샷에는 그 줄이 없기 때문에 워킹 디렉토리가 그 모습으로 바뀐 것입니다. 다시 `git switch like_feature` 하면 돌아옵니다. **브랜치를 전환하면 워킹 디렉토리의 파일 내용이 그 브랜치의 스냅샷으로 바뀝니다.** 이것이 "각 브랜치는 서로 영향을 받지 않는다"의 실체입니다.

> **전환이 거절될 때.** 아직 커밋하지 않은 변경이 있는 상태에서 전환하면 `error: Your local changes to the following files would be overwritten by checkout`이 나올 수 있습니다. 전환하면 그 변경이 덮어써질 위험이 있어 Git이 막는 것입니다. 커밋하고 전환하거나, 3부 7장의 `git stash`로 잠시 치워 두세요.

## 3. 과거로 이동하기: checkout과 detached HEAD

브랜치 이름 대신 **커밋 해시**를 주면 그 시점의 스냅샷으로 워킹 디렉토리를 바꿀 수 있습니다. 옛 코드가 어떻게 생겼는지 확인할 때 씁니다.

```bash
$ git log --oneline
a63hec2 (HEAD -> like_feature) 댓글 좋아요 버튼 추가
f1a14ec (main) 게시글 목록 표시 주석 추가
d78ade4 댓글·사용자·게시글 기능 초기 파일 추가

$ git checkout d78ade4
Note: switching to 'd78ade4'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.
...
HEAD is now at d78ade4 댓글·사용자·게시글 기능 초기 파일 추가
```

긴 영어 경고가 나옵니다. **detached HEAD(분리된 HEAD)** 상태라는 뜻입니다.

```
   d78ade4 ◀── f1a14ec ◀── main
      ▲              ▲
     HEAD            └──── a63hec2 ◀── like_feature
  (브랜치가 아닌 커밋을 직접 가리킴)
```

| 상태 | HEAD가 가리키는 것 | 커밋하면 |
|---|---|---|
| 보통 | 브랜치 이름표 → 커밋 | 이름표가 전진해서 기록이 이어짐 |
| detached HEAD | 커밋을 **직접** | 어느 이름표에도 속하지 않는 "떠 있는" 커밋이 됨. 브랜치로 돌아가면 찾기 어려워짐 |

**구경만 하고 돌아오세요.** 파일을 읽고 `cat`으로 확인하는 데는 아무 문제가 없습니다. 돌아올 때는 브랜치 이름으로 전환하면 됩니다.

```bash
$ git switch like_feature          # 또는 git switch -  (직전 브랜치로)
```

만약 과거 시점에서 시작해 진짜로 작업하고 싶다면, 그 자리에서 브랜치를 만들어 이름표를 붙여 두세요.

```bash
$ git switch -c experiment         # 지금 커밋에서 experiment 브랜치를 만들고 전환
```

## 4. Fast-forward 병합

### 4-1. 병합이란

`like_feature`에서 기능을 완성했으면 이제 `main`에 **합쳐야(merge)** 합니다. 병합은 **합쳐서 받을 쪽(main)에 서서** "저 브랜치를 가져와라"고 하는 것입니다. 방향을 헷갈리면 반대로 합쳐지니 두 단계를 기억하세요.

1. 받을 브랜치로 전환: `git switch main`
2. 가져올 브랜치를 지정: `git merge like_feature`

### 4-2. 해 보기

```bash
$ git switch main
Switched to branch 'main'
$ git merge like_feature
Updating f1a14ec..a63hec2
Fast-forward
 comment.js | 1 +
 1 file changed, 1 insertion(+)
```

```
  병합 전:  d78ade4 ◀── f1a14ec ◀── main ◀── HEAD
                            ▲
                            └── a63hec2 ◀── like_feature

  병합 후:  d78ade4 ◀── f1a14ec ◀── a63hec2 ◀── main ◀── HEAD
                                          ◀── like_feature
```

출력에 **Fast-forward** 라고 나왔습니다. `main`이 가리키던 `f1a14ec`가 `like_feature`의 `a63hec2`의 **직계 조상**이었기 때문에, Git은 새 커밋을 만들 필요 없이 `main` 이름표를 `a63hec2`까지 **빨리 감기**만 했습니다. 이것이 fast-forward 병합입니다. 두 브랜치가 갈라지지 않고 한쪽만 앞서 나간 경우에 일어납니다.

```bash
$ cat comment.js
// 댓글 기능
// 좋아요 버튼
```

`main`에 좋아요 버튼이 들어왔습니다.

> **Fast-forward를 막고 병합 커밋을 남기고 싶다면** `git merge --no-ff like_feature`. "이 기능이 여기서 합쳐졌다"는 흔적을 이력에 남기고 싶을 때 팀에서 자주 쓰는 방식입니다.

## 5. 갈라진 브랜치와 3-way 병합

### 5-1. 두 브랜치가 각자 전진하면

이번엔 두 브랜치에서 **각각** 커밋을 만들어 갈라지게 해 봅시다. 실제 협업에서는 이 경우가 훨씬 많습니다.

```bash
# like_feature에서 작업
$ git switch like_feature
$ echo "// 좋아요 취소" >> comment.js
$ git commit -am "좋아요 취소 기능"
[like_feature c3aaa01] 좋아요 취소 기능

# main에서도 다른 파일을 작업
$ git switch main
$ echo "// 사용자 프로필" >> user.js
$ git commit -am "사용자 프로필 기능"
[main c4bbb02] 사용자 프로필 기능
```

```bash
$ git log --oneline --graph --all
* c4bbb02 (HEAD -> main) 사용자 프로필 기능
| * c3aaa01 (like_feature) 좋아요 취소 기능
|/
* a63hec2 댓글 좋아요 버튼 추가
* f1a14ec 게시글 목록 표시 주석 추가
* d78ade4 댓글·사용자·게시글 기능 초기 파일 추가
```

```
                     c3aaa01 ◀── like_feature
                    /
  ... ◀── a63hec2 ◀
                    \
                     c4bbb02 ◀── main ◀── HEAD
```

`a63hec2`에서 두 갈래로 나뉘었습니다. 이제 `main`은 `like_feature`의 조상이 아니므로 fast-forward가 불가능합니다.

<img src="images/progit_basic-branching-6.png" alt="갈라진 두 브랜치" width="520">

*갈라진 두 브랜치. 공통 조상(C2) 이후 각자 다른 커밋을 쌓았다 (그림: Pro Git)*

### 5-2. 3-way 병합

```bash
$ git switch main
$ git merge like_feature
Merge made by the 'ort' strategy.
 comment.js | 1 +
 1 file changed, 1 insertion(+)
```

이번엔 `Fast-forward`가 아니라 **Merge made by the 'ort' strategy** 라고 나옵니다(예전 Git은 `'recursive' strategy`). Git이 세 지점을 비교해 새 커밋을 하나 만들었습니다.

<img src="images/progit_basic-merging-1.png" alt="3-way 병합에 쓰이는 세 스냅샷" width="520">

*3-way 병합: 공통 조상(C2), 내 브랜치 끝(C4), 상대 브랜치 끝(C5) 세 스냅샷을 비교한다 (그림: Pro Git)*

<img src="images/progit_basic-merging-2.png" alt="병합 커밋" width="400">

*결과로 부모가 둘인 병합 커밋(C6)이 생긴다 (그림: Pro Git)*

| 비교 지점 | 우리 예에서 |
|---|---|
| 공통 조상 | `a63hec2` |
| 받는 쪽(main)의 끝 | `c4bbb02` (user.js 수정) |
| 가져오는 쪽(like_feature)의 끝 | `c3aaa01` (comment.js 수정) |

두 쪽이 **서로 다른 파일**을 고쳤으니 Git은 둘을 그냥 합쳐서 **병합 커밋(merge commit)** 을 만듭니다. 병합 커밋은 **부모가 둘**인 특별한 커밋입니다.

```bash
$ git log --oneline --graph --all
*   c5ccc03 (HEAD -> main) Merge branch 'like_feature'
|\
| * c3aaa01 (like_feature) 좋아요 취소 기능
* | c4bbb02 사용자 프로필 기능
|/
* a63hec2 댓글 좋아요 버튼 추가
...
```

그래프에서 `|\`로 갈라졌다가 병합 커밋에서 다시 만나는 모양을 확인하세요. 3부 이후 `git log --oneline --graph --all`은 늘 곁에 두는 명령입니다.

### 5-3. 다 쓴 브랜치 정리

병합이 끝난 토픽 브랜치는 지웁니다. 이름표만 지우는 것이므로 커밋은 그대로 남습니다.

```bash
$ git branch --merged            # 현재 브랜치에 이미 병합된 브랜치 목록
  like_feature
* main

$ git branch -d like_feature
Deleted branch like_feature (was c3aaa01).
```

`-d`는 **병합되지 않은 브랜치는 지우지 않습니다**(작업이 사라질까 봐 거절). 정말 버리는 실험 브랜치라면 `-D`(대문자)로 강제 삭제합니다.

## 6. 병합 충돌 해결

### 6-1. 충돌은 언제 나나

5장에서는 두 브랜치가 **다른 파일**을 고쳐서 Git이 알아서 합쳤습니다. 두 브랜치가 **같은 파일의 같은 부분**을 다르게 고쳤다면, Git은 어느 쪽이 맞는지 판단할 수 없어 **충돌(conflict)** 을 알리고 사람에게 결정을 넘깁니다. 1부의 철수와 영희 상황이 바로 이것입니다.

직접 만들어 봅시다. `comment.js`의 **같은 줄**을 두 브랜치에서 다르게 고칩니다.

```bash
# 브랜치를 새로 만들어 한 줄 수정
$ git switch -c like_feature
$ echo '$(".comment-good").text($(".comment-good").val()-1 < 0 ? 0 : $(".comment-good").val()-1);' >> comment.js
$ git commit -am "좋아요 수가 음수가 되지 않도록 수정"

# main에서 같은 위치에 다른 내용을 추가
$ git switch main
$ echo '$(".comment-good").text($(".comment-good").val()-1);' >> comment.js
$ git commit -am "좋아요 취소 시 수 감소"
```

### 6-2. 충돌 발생

```bash
$ git merge like_feature
Auto-merging comment.js
CONFLICT (content): Merge conflict in comment.js
Automatic merge failed; fix conflicts and then commit the result.
```

당황하지 마세요. **충돌은 오류가 아니라 "여기는 사람이 골라 달라"는 요청**입니다. 순서대로 처리하면 됩니다.

```bash
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   comment.js
```

`both modified`가 붙은 파일이 충돌한 파일입니다. Git이 힌트로 두 갈래 길을 알려 줍니다. 고쳐서 `git add` 후 `git commit`, 또는 `git merge --abort`로 병합 자체를 취소.

### 6-3. 충돌 표시 읽기

충돌한 파일을 열어 보면 Git이 **양쪽 내용을 나란히 넣고 표시**를 해 두었습니다.

```
// 댓글 기능
// 좋아요 버튼
// 좋아요 취소
<<<<<<< HEAD
$(".comment-good").text($(".comment-good").val()-1);
=======
$(".comment-good").text($(".comment-good").val()-1 < 0 ? 0 : $(".comment-good").val()-1);
>>>>>>> like_feature
```

| 표시 | 뜻 |
|---|---|
| `<<<<<<< HEAD` 부터 `=======` 까지 | **내 쪽**(현재 브랜치 main)의 내용 |
| `=======` 부터 `>>>>>>> like_feature` 까지 | **가져오는 쪽**(like_feature)의 내용 |

### 6-4. 해결하기

1. 파일을 편집기로 열어 **어느 쪽을 남길지(또는 둘을 합쳐 새로 쓸지) 결정**합니다.
2. **`<<<<<<<`, `=======`, `>>>>>>>` 세 줄을 반드시 삭제**합니다. 이 줄이 남으면 코드가 깨집니다.
3. 저장 후 `git add`로 "해결했다"고 표시하고 `git commit`으로 병합을 마칩니다.

여기서는 음수를 막는 like_feature 쪽이 더 안전하니 그쪽을 남깁니다.

```
// 댓글 기능
// 좋아요 버튼
// 좋아요 취소
$(".comment-good").text($(".comment-good").val()-1 < 0 ? 0 : $(".comment-good").val()-1);
```

```bash
$ git add comment.js
$ git commit                    # 편집기에 "Merge branch 'like_feature'" 메시지가 미리 채워져 있음. 저장하고 닫기
[main d6ddd04] Merge branch 'like_feature'
```

```bash
$ git status
On branch main
nothing to commit, working tree clean
```

끝났습니다. `git log --oneline --graph`로 병합 커밋이 생긴 것을 확인하세요.

> **VS Code를 쓴다면** 충돌한 파일을 열었을 때 각 충돌 위에 "Accept Current Change / Accept Incoming Change / Accept Both Changes" 버튼이 나타납니다. 클릭 한 번으로 표시까지 정리되어 편합니다. Current = HEAD(내 쪽), Incoming = 가져오는 쪽입니다.

### 6-5. 충돌을 줄이는 습관

충돌 자체를 없앨 수는 없지만 크게 줄일 수 있습니다.

- **토픽 브랜치를 짧게** 유지합니다. 며칠 안에 합칠 만큼 작게 쪼개세요. 오래 살아 있는 브랜치는 그만큼 main과 멀어집니다.
- **main의 변화를 자주 가져옵니다.** 토픽 브랜치에서 작업 중에 주기적으로 `git merge main`을 해서 차이를 조금씩 해소하면, 마지막 병합에서 큰 충돌을 만나지 않습니다.
- **같은 파일을 동시에 고치는 일을 팀에서 미리 조율**합니다.
- 충돌이 났을 때 확신이 없으면 `git merge --abort`로 되돌리고 상대와 이야기한 뒤 다시 시도해도 됩니다.

## 7. 브랜치 정리와 실무 습관

### 7-1. 브랜치 이름 짓기

| 관례 | 예 |
|---|---|
| 무엇을 하는 가지인지 드러나게 | `login-page`, `fix-comment-count` |
| 종류를 접두어로 | `feature/like-button`, `fix/null-pointer`, `docs/readme` |
| 이슈 번호 포함 | `feature/123-like-button` |
| 공백·대문자·특수문자 피하기 | `Like Button` ✗ → `like-button` ✓ |

### 7-2. 잠시 치워 두기: git stash

작업 중인데 급히 다른 브랜치로 가야 할 때, 커밋하기엔 미완성이라면 **stash**로 변경을 임시 보관합니다.

```bash
$ git stash                 # 워킹 디렉토리·준비 영역의 변경을 치워 두고 깨끗하게
$ git switch main           # 다른 일을 처리
$ ...
$ git switch like_feature
$ git stash pop             # 치워 둔 변경을 다시 꺼내 적용
$ git stash list            # 보관 목록
```

### 7-3. 이름 바꾸기와 원격 브랜치 미리 보기

```bash
$ git branch -m old-name new-name     # 브랜치 이름 변경
$ git branch -a                       # 원격 저장소의 브랜치까지 모두 보기 (4부에서)
```

### 7-4. 오늘의 브랜치 루틴

실무에서 하루는 대개 이렇게 흘러갑니다. 4부에서 원격 저장소가 더해지면 여기에 `pull`과 `push`가 끼어듭니다.

```bash
$ git switch main                      # 1. 메인에서 출발
$ git switch -c feature/xxx            # 2. 작업용 토픽 브랜치 생성
# ... 파일 수정, git add, git commit 반복 ...
$ git switch main                      # 3. 메인으로 돌아가
$ git merge feature/xxx                # 4. 병합 (충돌 시 6장 절차)
$ git branch -d feature/xxx            # 5. 다 쓴 브랜치 삭제
```

---

## 3부 정리

| 명령어 | 기능 |
|---|---|
| `git branch` / `git branch -v` | 브랜치 목록 (`*`가 현재) |
| `git branch 이름` | 브랜치 만들기 (전환은 안 함) |
| `git switch 이름` (= `git checkout 이름`) | 브랜치 전환 |
| `git switch -c 이름` (= `git checkout -b 이름`) | 만들고 바로 전환 |
| `git switch -` | 직전 브랜치로 |
| `git checkout 해시` | 과거 커밋으로 이동 (detached HEAD). 구경 후 브랜치로 돌아오기 |
| `git merge 브랜치` | 현재 브랜치에 지정 브랜치를 병합 (fast-forward 또는 3-way) |
| `git merge --no-ff 브랜치` | fast-forward 대신 병합 커밋 남기기 |
| `git merge --abort` | 충돌 중인 병합 취소 |
| `git branch --merged` | 병합 완료된 브랜치 목록 |
| `git branch -d 이름` / `-D` | 브랜치 삭제 / 강제 삭제 |
| `git branch -m 옛이름 새이름` | 이름 변경 |
| `git log --oneline --graph --all` | 브랜치 그래프 보기 |
| `git stash` / `git stash pop` | 변경 임시 보관 / 꺼내기 |

**충돌 해결 4단계:** `git status`로 파일 확인 → 파일 열어 한쪽 선택(또는 합치기) → `<<<<<<<` `=======` `>>>>>>>` 삭제 → `git add` + `git commit`

### 3부 연습 문제

1. `git switch -c practice`로 브랜치를 만들고 파일 하나를 고쳐 커밋하세요. `main`으로 돌아가 파일 내용이 바뀌는 것을 확인한 뒤, 다시 `practice`로 가서 되돌아오는지 확인하세요.
2. `main`에서 `git merge practice`를 실행해 **Fast-forward**가 되는지 확인하고, 그래프(`git log --oneline --graph --all`)를 그려 보세요.
3. 브랜치 두 개에서 **서로 다른 파일**을 각각 커밋한 뒤 병합해 병합 커밋이 생기는 것을 확인하세요. 그래프의 `|\` 모양을 찾아보세요.
4. 브랜치 두 개에서 **같은 파일의 같은 줄**을 다르게 고쳐 충돌을 일부러 만들고, 6장의 4단계로 해결하세요. 해결 전에 `git status`의 `both modified`를 꼭 확인하세요.
5. 4번을 다시 만들되 이번엔 `git merge --abort`로 병합을 취소하고 `git status`가 clean으로 돌아오는지 확인하세요.
6. `git checkout 첫커밋해시`로 첫 커밋 시점으로 이동해 `ls`와 `cat`으로 옛 파일을 구경한 뒤 `git switch main`으로 돌아오세요. `git log --oneline`에 커밋이 하나도 사라지지 않았는지 확인하세요.
7. 파일을 고치고 커밋하지 않은 상태에서 `git stash` → 다른 브랜치 전환 → 복귀 → `git stash pop`을 연습하세요.
8. 병합이 끝난 브랜치를 `git branch --merged`로 확인하고 `-d`로 삭제하세요. 병합 안 된 브랜치를 `-d`로 지우려 하면 어떤 메시지가 나오는지도 확인하세요.

---
---

# 4부. Git 원격 저장소

> 지금까지의 모든 기록은 **내 컴퓨터 안**에만 있습니다. 이 부에서는 저장소를 인터넷의 원격 저장소(GitHub)와 연결해 백업하고, 다른 사람과 협업하는 법을 배웁니다.
> 0부에서 안내한 GitHub 계정이 필요합니다.

## 1. 원격 저장소란

### 1-1. 로컬과 원격

| | 로컬 저장소 (local) | 원격 저장소 (remote) |
|---|---|---|
| 어디에 | 내 컴퓨터의 `.git` 폴더 | 인터넷·네트워크 어딘가의 서버 (GitHub, GitLab, 회사 서버 등) |
| 무엇이 | 지금까지 만든 커밋 전부 | 같은 저장소의 **복제본**. 모두가 여기에 맞춰 동기화 |
| 역할 | 실제 작업이 일어나는 곳 | 백업 + 공유 + 협업의 약속 장소 |

1부에서 본 분산 버전 관리의 그림을 떠올리세요. 원격 저장소도 결국 **똑같은 Git 저장소**이고, 다만 모두가 접근할 수 있는 곳에 놓여 있을 뿐입니다. 로컬에서 만든 커밋을 원격에 **올리고(push)**, 다른 사람이 올린 커밋을 **받아오면서(pull)** 서로의 작업이 합쳐집니다.

```
   내 컴퓨터 (로컬)                 GitHub (원격)                동료 컴퓨터 (로컬)
   ┌──────────────┐    push ──▶   ┌──────────────┐   ◀── push   ┌──────────────┐
   │ git_test/.git│               │ git_test.git │              │ git_test/.git│
   │  커밋들       │   ◀── pull    │  커밋들        │    pull ──▶  │  커밋들       │
   └──────────────┘               └──────────────┘              └──────────────┘
```

### 1-2. GitHub에 빈 원격 저장소 만들기

1. [github.com](https://github.com)에 로그인 → 오른쪽 위 **`+`** → **New repository**.
2. **Repository name**에 `git_test` 입력.
3. **Public**(공개) 또는 **Private**(비공개) 선택. 연습이므로 Private도 좋습니다.
4. **"Add a README file" 등 초기화 옵션은 모두 체크 해제**합니다. 이미 로컬에 커밋이 있으므로 **빈 저장소**여야 합니다. (여기서 README를 만들면 4부 뒷부분에서 `refusing to merge unrelated histories` 오류를 만납니다. 부록 A 참고)
5. **Create repository** 클릭.

만들어진 화면에 `https://github.com/<내아이디>/git_test.git` 같은 주소와 함께, "…or push an existing repository from the command line" 아래에 명령어 세 줄이 안내됩니다. 그 세 줄이 바로 이 부에서 배울 내용입니다.

## 2. 원격 저장소 받아오기: git clone

먼저 **이미 존재하는 원격 저장소를 내 컴퓨터로 통째로 복제**하는 상황부터 봅니다. 회사에 입사해 팀 프로젝트를 받을 때, 오픈 소스를 내려받을 때가 이 경우입니다.

### 2-1. 주소 확인

GitHub 저장소 페이지의 초록색 **Code** 버튼을 누르면 주소가 나옵니다. **HTTPS**와 **SSH** 두 방식이 있는데, 처음에는 HTTPS를 쓰세요.

| 방식 | 주소 형태 | 특징 |
|---|---|---|
| HTTPS | `https://github.com/<계정>/<저장소>.git` | 설정 없이 바로 동작. push 때 토큰으로 인증 (4장) |
| SSH | `git@github.com:<계정>/<저장소>.git` | SSH 키를 등록해 두면 비밀번호 없이 인증 (4장) |

주소는 세 부분으로 읽습니다.

```
https://github.com/elice/myproject.git
        ────┬───── ──┬── ────┬─────
         호스트     계정(또는   저장소 이름
       (서비스)     그룹) 이름
```

### 2-2. 복제하기

연습을 위해 `git_test`가 아닌 **다른 폴더**(예: `~/clone_test`)에서 해 봅니다. 아래 주소는 Git 공식 문서의 예제 저장소입니다. 여러분의 저장소 주소로 바꿔도 됩니다.

```bash
$ cd ~
$ git clone https://github.com/git/git-reference.git
Cloning into 'git-reference'...
remote: Enumerating objects: 1247, done.
remote: Counting objects: 100% (1247/1247), done.
Receiving objects: 100% (1247/1247), 2.31 MiB | 3.20 MiB/s, done.
Resolving deltas: 100% (654/654), done.

$ ls
git-reference  git_test
$ cd git-reference
$ git log --oneline -3
```

| 일어난 일 | 설명 |
|---|---|
| 저장소 이름의 폴더가 생김 | `git clone 주소 다른이름`으로 폴더 이름을 바꿀 수 있음 |
| **전체 이력**이 내려옴 | 최신 파일만이 아니라 첫 커밋부터 전부. 그래서 `git log`가 바로 동작 |
| 원격 연결이 자동 설정됨 | 복제한 주소가 **`origin`** 이라는 이름으로 등록됨 (3장) |
| 기본 브랜치로 체크아웃됨 | 보통 `main` |

## 3. 원격 저장소 연결 관리: git remote

이제 **우리 `git_test`** 로 돌아가, 1-2에서 만든 빈 GitHub 저장소와 연결합니다. clone은 연결이 자동이지만, 로컬에서 먼저 시작한 저장소는 수동으로 연결해야 합니다.

### 3-1. 연결 추가: git remote add

```bash
$ cd ~/git_test
$ git remote add origin https://github.com/<내아이디>/git_test.git
```

`git remote add <별명> <주소>` 형식입니다. **`origin`은 원격 저장소에 붙이는 별명**으로, 앞으로 긴 주소 대신 이 이름을 씁니다.

### 3-2. 확인

```bash
$ git remote
origin

$ git remote -v
origin  https://github.com/<내아이디>/git_test.git (fetch)
origin  https://github.com/<내아이디>/git_test.git (push)

$ git remote show origin
* remote origin
  Fetch URL: https://github.com/<내아이디>/git_test.git
  Push  URL: https://github.com/<내아이디>/git_test.git
  HEAD branch: (unknown)          ← 아직 원격이 비어 있어서
  ...
```

`-v`(verbose)를 붙이면 받아올 때(fetch)와 올릴 때(push) 쓰는 주소가 함께 보입니다. 보통 같습니다.

### 3-3. 이름 변경과 삭제

```bash
$ git remote rename origin github      # 별명 변경
$ git remote rename github origin      # 다시 되돌리기
$ git remote remove backup             # 연결 삭제 (예전 표기: git remote rm)
```

주소가 바뀌었을 때는 지우고 다시 추가하거나, 한 줄로 바꿉니다.

```bash
$ git remote set-url origin https://github.com/<내아이디>/new_name.git
```

### 3-4. origin이라는 이름

- `origin`은 **관례상 기본 별명**일 뿐 특별한 기능은 없습니다. `git clone`이 자동으로 이 이름을 붙이기 때문에 모두가 쓰는 것입니다.
- `git remote add upstream 주소`처럼 **다른 이름으로 여러 원격**을 연결할 수도 있습니다. 오픈 소스에 기여할 때 "내 fork = origin, 원본 = upstream"으로 두는 것이 대표적인 예입니다.
- 6장에서 만나는 `origin/main`은 "origin에 있는 main 브랜치의 (내가 마지막으로 확인한) 위치"라는 뜻입니다.

## 4. 인증 준비: HTTPS 토큰과 SSH 키

원격에 **올리려면(push)** "너 이 저장소 주인 맞아?"를 증명해야 합니다. 받아오기만 하는 공개 저장소는 인증이 필요 없습니다.

### 4-1. HTTPS 방식: 개인 액세스 토큰

GitHub는 **2021년 8월부터 HTTPS push에 계정 비밀번호를 받지 않습니다.** 비밀번호를 넣으면 `Support for password authentication was removed` 오류가 납니다. 대신 **개인 액세스 토큰(Personal Access Token, PAT)** 을 만들어 비밀번호 자리에 넣습니다.

1. GitHub 오른쪽 위 프로필 → **Settings** → 왼쪽 맨 아래 **Developer settings** → **Personal access tokens** → **Tokens (classic)** → **Generate new token**.
2. 이름(Note)을 적고 만료 기간을 정합니다. 권한은 **`repo`** 에 체크.
3. 생성된 토큰(`ghp_...`)을 **바로 복사**합니다. 이 화면을 벗어나면 다시 볼 수 없습니다.
4. `git push` 때 사용자 이름에는 GitHub 아이디, 비밀번호 자리에 **토큰**을 붙여 넣습니다.

매번 넣기 귀찮으니 Git이 기억하게 합니다.

| 환경 | 방법 |
|---|---|
| Windows | Git 설치 시 함께 들어온 **Git Credential Manager**가 자동으로 저장합니다. 첫 push 때 브라우저 로그인 창이 뜨면 그대로 진행하면 됩니다 |
| macOS | `git config --global credential.helper osxkeychain` (보통 기본 설정) |
| Linux | `git config --global credential.helper store` (평문 저장이므로 개인 PC에서만) 또는 Git Credential Manager 설치 |

### 4-2. SSH 방식: 키 등록

한 번 설정하면 비밀번호·토큰 입력이 아예 없어져 장기적으로 편합니다. 리눅스 기초 강의의 SSH 키와 같은 원리입니다.

```bash
# 1) 키 쌍 만들기 (질문에는 Enter로 기본값. 암호구는 비워도 됨)
$ ssh-keygen -t ed25519 -C "hong@example.com"

# 2) 공개키 내용 복사
$ cat ~/.ssh/id_ed25519.pub
ssh-ed25519 AAAAC3Nza... hong@example.com
```

3. GitHub **Settings → SSH and GPG keys → New SSH key**에 위 내용을 붙여 넣고 저장.
4. 연결 확인:

```bash
$ ssh -T git@github.com
Hi hong! You've successfully authenticated, but GitHub does not provide shell access.
```

5. 원격 주소를 SSH 형식으로 등록(또는 변경)합니다.

```bash
$ git remote set-url origin git@github.com:<내아이디>/git_test.git
```

> 처음 접속 시 `The authenticity of host 'github.com' can't be established... Are you sure you want to continue connecting?`가 나오면 `yes`를 입력합니다. GitHub 서버를 처음 만났다는 확인일 뿐입니다.

## 5. 내 작업 올리기: git push

### 5-1. 첫 push

```bash
$ git push -u origin main
Enumerating objects: 15, done.
Counting objects: 100% (15/15), done.
Writing objects: 100% (15/15), 1.42 KiB | 1.42 MiB/s, done.
To https://github.com/<내아이디>/git_test.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

| 부분 | 뜻 |
|---|---|
| `git push <원격별명> <브랜치>` | origin에 main 브랜치를 올려라 |
| `-u` (`--set-upstream`) | **이 로컬 main은 origin/main과 짝이다**라고 기억시킴. **첫 push 때 한 번만** 붙이면 됩니다 |
| `[new branch] main -> main` | 원격에 main 브랜치가 새로 생김 |
| `set up to track 'origin/main'` | 짝(upstream) 설정 완료. 이후엔 `git push`, `git pull`만 쳐도 됨 |

브라우저에서 GitHub 저장소를 새로 고치면 파일과 커밋 이력이 그대로 올라와 있습니다. **이제 컴퓨터가 고장 나도 기록은 안전합니다.**

### 5-2. 이후의 push

```bash
$ echo "# git_test" > README.md
$ git add README.md
$ git commit -m "README 추가"
$ git push                    # -u로 짝을 정해 두었으니 이것만
```

### 5-3. 다른 브랜치 올리기

브랜치마다 처음 올릴 때 `-u`를 붙입니다.

```bash
$ git switch -c feature/login
$ ...
$ git push -u origin feature/login
```

### 5-4. push가 거절될 때

```bash
$ git push
To https://github.com/<내아이디>/git_test.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/<내아이디>/git_test.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
```

**다른 사람이 나보다 먼저 push한 상태**입니다. 내 커밋을 그냥 올리면 그 사람의 커밋이 덮어써질 수 있어 Git이 거절합니다. 해결은 힌트 그대로입니다. **먼저 받아와서(pull) 합친 뒤 다시 push.** 6장에서 이어집니다.

> **절대 `git push --force`로 밀어 넣지 마세요.** 원격의 다른 사람 커밋을 지워 버립니다. 혼자 쓰는 저장소에서 `--amend`한 커밋을 다시 올릴 때 정도가 아니면 쓸 일이 없고, 그때도 `--force-with-lease`가 더 안전합니다.

## 6. 남의 작업 받아오기: fetch와 pull

### 6-1. origin/main: 원격 추적 브랜치

`git push` 이후 `git log --oneline`을 보면 새 이름표가 보입니다.

```bash
$ git log --oneline -2
e5eee05 (HEAD -> main, origin/main) README 추가
d6ddd04 Merge branch 'like_feature'
```

**`origin/main`** 은 "origin 저장소의 main이 **내가 마지막으로 확인했을 때** 어디를 가리키고 있었나"를 기록해 두는 **원격 추적 브랜치**입니다. 내가 직접 옮길 수는 없고, 원격과 통신(fetch/pull/push)할 때마다 Git이 갱신합니다.

<img src="images/progit_remote-branches-1.png" alt="clone 직후의 원격 추적 브랜치" width="520">

*clone(또는 push) 직후: 로컬 main과 origin/main이 같은 커밋을 가리킨다 (그림: Pro Git. 그림의 master는 main)*

### 6-2. 로컬과 원격이 갈라지면

동료가 원격에 커밋을 올리고, 나도 로컬에서 커밋을 만들면 둘은 갈라집니다. 내 컴퓨터의 `origin/main`은 **아직 옛 위치**를 가리킵니다. 원격에서 무슨 일이 있었는지 내 Git은 통신하기 전까지 모릅니다.

<img src="images/progit_remote-branches-2.png" alt="로컬과 원격이 갈라짐" width="560">

*동료의 push로 원격 main은 앞서갔고, 내 로컬 main도 따로 전진했다. 내 origin/main은 옛 위치 그대로 (그림: Pro Git)*

### 6-3. git fetch: 가져오기만

```bash
$ git fetch
remote: Enumerating objects: 5, done.
Unpacking objects: 100% (3/3), done.
From https://github.com/<내아이디>/git_test
   e5eee05..932dd32  main -> origin/main
```

`fetch`는 원격의 새 커밋을 내려받아 **`origin/main`만 갱신**합니다. **내 `main`과 워킹 디렉토리는 건드리지 않습니다.** 그래서 안전하게 "원격에 무슨 변화가 있나" 살펴볼 수 있습니다.

<img src="images/progit_remote-branches-3.png" alt="fetch 후" width="560">

*fetch 후: origin/main이 원격의 최신 위치로 옮겨졌다. 내 main은 그대로 (그림: Pro Git)*

```bash
$ git log --oneline --graph --all          # 갈라진 모양 확인
$ git log main..origin/main                # 원격에만 있는 커밋 목록
$ git diff main origin/main                # 무엇이 다른가
```

확인했으면 내 `main`에 병합합니다. 3부의 병합과 완전히 같은 동작입니다.

```bash
$ git merge origin/main
Updating e5eee05..932dd32
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
```

내 로컬에 새 커밋이 없었다면 fast-forward, 있었다면 병합 커밋(충돌 가능)이 생깁니다.

### 6-4. git pull: 가져오기 + 병합

```bash
$ git pull
```

`pull`은 **`fetch` + `merge origin/<현재 브랜치>`** 를 한 번에 실행합니다. 매일 쓰는 명령은 이것입니다.

| | fetch | pull |
|---|---|---|
| 하는 일 | 원격 커밋 내려받아 origin/main 갱신 | fetch + 내 브랜치에 병합 |
| 내 파일 | 변하지 않음 | 병합 결과로 바뀜 |
| 언제 | 병합 전에 무엇이 바뀌었는지 먼저 보고 싶을 때, 진행 중인 작업을 마무리한 뒤 합치고 싶을 때 | 바로 최신 상태로 맞추고 싶을 때 (대부분) |

> **`git pull`이 "There is no tracking information" 오류를 내면** `-u`로 짝을 정하지 않은 브랜치입니다. `git pull origin main`처럼 원격과 브랜치를 명시하거나, `git branch --set-upstream-to=origin/main`으로 짝을 정하세요.
>
> **`git pull`이 병합 방식을 물어보면**(`hint: You have divergent branches and need to specify how to reconcile them`), 이 강의 범위에서는 `git config --global pull.rebase false`(병합 방식)로 정해 두면 됩니다. `pull.rebase true`는 부록 D의 rebase를 이해한 뒤 선택하세요.

### 6-5. 거절된 push를 해결하는 전체 절차

5-4의 상황을 처음부터 끝까지 이어 보면 이렇습니다.

```bash
$ git push                 # ! [rejected] ... (fetch first)
$ git pull                 # 원격 커밋을 받아 병합. 충돌이 나면 3부 6장 절차로 해결 후 commit
$ git log --oneline --graph --all     # 합쳐진 모양 확인
$ git push                 # 이제 올라감
```

## 7. 협업의 하루: 기본 흐름

### 7-1. 원본 교안의 요약 4단계

1. `git remote add origin <주소>`로 로컬 저장소와 원격 저장소를 연결한다. (clone했다면 이미 되어 있음)
2. `git fetch` 또는 `git pull`로 원격의 내용을 동기화한다.
3. `fetch`를 했다면 `git merge origin/main`으로 병합을 마친다.
4. `git push origin main`으로 변경 사항을 원격에 올린다.

### 7-2. 브랜치까지 포함한 하루의 루틴

3부 7-4의 루틴에 원격이 더해진 실제 모습입니다.

```bash
$ git switch main
$ git pull                              # 1. 출근: 원격의 최신 main 받기
$ git switch -c feature/xxx             # 2. 작업 브랜치 만들기
# ... 수정 → git add → git commit 반복 ...
$ git push -u origin feature/xxx        # 3. 작업 브랜치를 원격에 올려 백업·공유
# ... (GitHub에서 Pull Request 생성, 리뷰) ...
$ git switch main
$ git pull                              # 4. 리뷰가 끝나 main에 합쳐졌으면 다시 최신 main 받기
$ git branch -d feature/xxx             # 5. 다 쓴 로컬 브랜치 삭제
```

### 7-3. Pull Request란

혼자라면 3부처럼 로컬에서 `git merge`하고 `push`하면 됩니다. 팀에서는 **main에 직접 병합하지 않고**, 작업 브랜치를 push한 뒤 GitHub 웹에서 **Pull Request(PR)** 를 열어 "이 브랜치를 main에 합쳐 주세요"라고 요청합니다. 동료가 코드를 읽고 의견을 남기고(리뷰), 승인되면 웹의 **Merge** 버튼으로 병합합니다. GitLab에서는 Merge Request(MR)라고 부릅니다.

PR은 Git의 기능이 아니라 **호스팅 서비스의 기능**입니다. 그래서 Git 명령어에는 `git pull-request`가 없습니다. 만드는 법은 간단합니다. 브랜치를 push하면 GitHub 저장소 페이지 위에 **"Compare & pull request"** 버튼이 나타나고, 제목과 설명을 적고 **Create pull request**를 누르면 끝입니다.

### 7-4. 협업 예절 세 가지

- **push 전에 pull.** 내 작업을 올리기 전에 원격의 변화를 먼저 받아 합칩니다. 거절당하는 일이 줄고, 충돌을 내 컴퓨터에서 해결할 수 있습니다.
- **main에 직접 커밋하지 않기.** 작은 팀이라도 브랜치 + PR로 일하면 이력이 깨끗하고 실수를 되돌리기 쉽습니다.
- **비밀 정보를 올리지 않기.** 비밀번호·API 키가 든 파일은 `.gitignore`에. 한 번 push된 비밀은 이력에 영원히 남으므로 "지우면 되지"가 통하지 않습니다. 실수로 올렸다면 그 키를 즉시 폐기하고 새로 발급하세요.

---

## 4부 정리

| 명령어 | 기능 |
|---|---|
| `git clone 주소` | 원격 저장소를 통째로 복제 (origin 자동 설정) |
| `git remote add origin 주소` | 로컬 저장소에 원격 연결 추가 |
| `git remote -v` / `git remote show origin` | 연결 확인 / 자세히 |
| `git remote rename` / `remove` / `set-url` | 별명 변경 / 삭제 / 주소 변경 |
| `git push -u origin 브랜치` | 첫 push (짝 설정). 이후엔 `git push` |
| `git fetch` | 원격 커밋 받아 origin/브랜치만 갱신 (내 파일 안 바뀜) |
| `git merge origin/main` | fetch한 내용을 내 브랜치에 병합 |
| `git pull` | fetch + merge |
| `git log --oneline --graph --all` | 로컬·원격 추적 브랜치 그래프 |
| `ssh-keygen -t ed25519` / `ssh -T git@github.com` | SSH 키 생성 / 연결 확인 |

**push 거절 시:** `git pull` → (충돌이면 해결 후 commit) → `git push`. `--force`는 쓰지 않는다.

### 4부 연습 문제

1. GitHub에 빈 저장소를 만들고 `git_test`를 `git remote add origin` → `git push -u origin main`으로 올리세요. 웹에서 커밋 이력이 보이는지 확인하세요.
2. GitHub **웹 화면에서** README.md를 직접 수정해 커밋하세요(동료의 push를 흉내 내는 것입니다). 로컬에서 `git fetch` → `git log --oneline --graph --all`로 `origin/main`이 앞서간 것을 확인하고, `git merge origin/main`으로 합치세요.
3. 2번을 다시 하되 이번엔 `git pull` 한 번으로 처리하세요. 두 방법의 차이를 설명해 보세요.
4. 웹에서 README.md의 첫 줄을 고치고, 로컬에서도 **같은 줄**을 다르게 고쳐 커밋한 뒤 `git push`를 시도하세요. 거절 메시지를 읽고 `git pull` → 충돌 해결 → `git push`까지 완료하세요.
5. `git switch -c feature/hello`로 브랜치를 만들어 커밋하고 `git push -u origin feature/hello`로 올린 뒤, GitHub에서 Pull Request를 만들어 스스로 Merge 해 보세요. 로컬에서 `git switch main && git pull`로 결과를 받으세요.
6. `git clone`으로 다른 공개 저장소를 하나 받아 `git remote -v`, `git log --oneline -5`, `git branch -a`를 실행해 보세요.
7. (선택) SSH 키를 만들어 GitHub에 등록하고 `git remote set-url`로 SSH 주소로 바꾼 뒤 push가 토큰 없이 되는지 확인하세요.

### 3·4부 종합 퀴즈

1. 브랜치는 파일들의 복사본일까요, 커밋을 가리키는 포인터일까요? <sub>(답: 포인터. 그래서 만들기가 즉시 끝남)</sub>
2. `HEAD`는 무엇을 가리키나요? <sub>(답: 내가 지금 서 있는 브랜치. detached 상태에서는 커밋을 직접)</sub>
3. Fast-forward 병합이 일어나는 조건은? <sub>(답: 받는 브랜치가 가져오는 브랜치의 직계 조상일 때, 즉 갈라지지 않았을 때)</sub>
4. 충돌 표시 `<<<<<<< HEAD`와 `=======` 사이의 내용은 어느 쪽인가요? <sub>(답: 현재 브랜치(내 쪽)의 내용)</sub>
5. 충돌을 해결한 뒤 실행해야 하는 두 명령은? <sub>(답: `git add 파일` → `git commit`)</sub>
6. `git push -u origin main`의 `-u`는 무엇을 하며 언제 붙이나요? <sub>(답: 로컬 브랜치와 원격 브랜치의 짝(upstream)을 기억시킴. 브랜치별 첫 push 때 한 번)</sub>
7. `git fetch`와 `git pull`의 차이는? <sub>(답: fetch는 origin/브랜치만 갱신하고 내 파일은 안 바뀜. pull은 fetch + merge)</sub>
8. `origin/main`은 무엇인가요? <sub>(답: 원격 추적 브랜치. origin의 main이 마지막 통신 시점에 어디 있었는지의 기록)</sub>
9. push가 `[rejected] (fetch first)`로 거절됐습니다. 해결 절차는? <sub>(답: `git pull`로 받아 병합(충돌이면 해결) → `git push`)</sub>
10. Pull Request는 Git 명령어인가요? <sub>(답: 아니요. GitHub 등 호스팅 서비스의 기능)</sub>

---
---

# 부록

## A. 자주 만나는 오류와 해결법

입문자가 겪는 문제의 대부분은 아래 표 안에 있습니다. Git의 메시지는 대개 **해결 힌트를 함께 담고 있으니** 영어라도 끝까지 읽어 보세요.

| 증상 / 메시지 | 원인 | 해결 |
|---|---|---|
| `fatal: not a git repository (or any of the parent directories)` | 저장소 바깥에서 git 명령 실행 | `cd`로 저장소 폴더에 들어가거나, 새 저장소라면 `git init` |
| `Author identity unknown` / `Please tell me who you are` | 사용자 이름·이메일 미설정 | `git config --global user.name "..."`, `user.email ...` (0부 3장) |
| `nothing to commit, working tree clean` | 오류 아님. 기록할 변경이 없음 | 파일을 고쳤는데 이 메시지면 다른 폴더에서 고쳤는지 확인 |
| `nothing added to commit but untracked files present` | 새 파일을 add 하지 않고 commit | `git add 파일` 후 commit. `-a`는 새 파일을 담지 않음 |
| `error: pathspec 'xxx' did not match any file(s) known to git` | 파일·브랜치 이름 오타, 또는 그 브랜치가 없음 | `ls` / `git branch -a`로 이름 확인 |
| `You are in 'detached HEAD' state` | 브랜치가 아닌 커밋을 checkout | 구경만 했다면 `git switch main`. 작업을 살리려면 `git switch -c 새브랜치` |
| `error: Your local changes to the following files would be overwritten by checkout` | 커밋하지 않은 변경이 있는데 브랜치 전환 | 커밋하거나 `git stash` 후 전환 |
| `CONFLICT (content): Merge conflict in xxx` | 두 브랜치가 같은 부분을 다르게 수정 | 3부 6장 4단계. 포기하려면 `git merge --abort` |
| `error: Cannot delete branch 'xxx' checked out at ...` | 현재 서 있는 브랜치를 삭제 시도 | 다른 브랜치로 전환 후 삭제 |
| `error: The branch 'xxx' is not fully merged` | 병합 안 된 브랜치를 `-d`로 삭제 | 정말 버릴 것이면 `-D`, 아니면 먼저 병합 |
| `! [rejected] main -> main (fetch first)` / `Updates were rejected because the remote contains work...` | 원격에 내가 없는 커밋이 있음 | `git pull` → (충돌 해결) → `git push`. `--force` 금지 |
| `fatal: refusing to merge unrelated histories` | 원격과 로컬이 각자 첫 커밋을 가진 채 합치려 함 (GitHub에서 README 만든 뒤 로컬 push 등) | `git pull origin main --allow-unrelated-histories` 후 push. 다음부터는 원격을 빈 저장소로 만들기 |
| `There is no tracking information for the current branch` | `-u` 없이 push했거나 로컬에서 만든 브랜치 | `git pull origin 브랜치` 또는 `git branch --set-upstream-to=origin/브랜치` |
| `hint: You have divergent branches and need to specify how to reconcile them` | pull 시 병합 방식 미설정 | `git config --global pull.rebase false` |
| `Support for password authentication was removed` / `Authentication failed` | HTTPS push에 계정 비밀번호 사용 | 개인 액세스 토큰(4부 4장) 또는 SSH 키 |
| `Permission denied (publickey)` | SSH 키가 GitHub에 등록되지 않았거나 다른 키 사용 | `ssh -T git@github.com`으로 확인. 공개키를 GitHub에 등록 |
| `remote: Repository not found` | 주소 오타, 비공개 저장소에 권한 없음 | `git remote -v`로 주소 확인. 저장소 접근 권한 확인 |
| `warning: LF will be replaced by CRLF` (Windows) | 줄바꿈 문자 자동 변환 안내 | 경고일 뿐 동작엔 문제 없음. 팀 규칙에 따라 `git config --global core.autocrlf true`(Windows) 또는 `input`(macOS/Linux) |
| 커밋 메시지 입력하려는데 vim이 열려 갇힘 | `-m` 없이 commit, 또는 병합 커밋 | `Esc` → `:wq` Enter(저장) 또는 `:q!` Enter(취소). 0부 3-4에서 편집기 변경 |
| `git log`, `git diff`가 끝나지 않고 `:`만 보임 | `less` 화면 보기 안에 있음 | `q` |
| `.gitignore`에 적었는데 계속 추적됨 | 이미 커밋된 파일 | `git rm --cached 파일` 후 커밋 |
| 실수로 비밀번호·키를 커밋함 | | **즉시 그 키를 폐기·재발급.** 이력에서 지우는 것은 부차적(push했다면 이미 노출된 것으로 간주) |
| 홈 디렉토리 전체가 저장소가 됨 (`~`에서 `git init`) | 잘못된 위치에서 init | `rm -rf ~/.git` (홈의 `.git`만 삭제. 다른 파일은 무사) |

## B. 용어 사전

| 용어 | 뜻 | 본문 |
|---|---|---|
| **버전 관리 시스템 (VCS)** | 파일 변화를 시간순으로 기록해 되돌리기·비교·협업을 가능하게 하는 도구 | 1부 1장 |
| **분산 버전 관리 (DVCS)** | 모든 참여자가 전체 이력을 가지는 방식. Git이 이것 | 1부 2장 |
| **저장소 (repository, repo)** | Git이 관리하는 폴더. `.git` 폴더에 모든 기록이 있음 | 1부 5장 |
| **로컬 / 원격 저장소** | 내 컴퓨터의 저장소 / 서버(GitHub 등)에 있는 복제본 | 4부 1장 |
| **워킹 디렉토리 (working directory / tree)** | 실제 파일이 있는, 여러분이 편집하는 곳 | 2부 1장 |
| **준비 영역 (staging area, index)** | 다음 커밋에 담을 변경을 골라 두는 곳 | 2부 1장 |
| **커밋 (commit)** | 준비 영역의 스냅샷을 저장소에 기록하는 동작, 또는 그 기록 하나 | 2부 4장 |
| **스냅샷 (snapshot)** | 커밋 시점의 프로젝트 전체 모습. Git은 변경분이 아니라 이것을 저장 | 1부 3장 |
| **해시 (hash, SHA-1)** | 커밋·파일 내용의 40자리 지문. 커밋의 이름. 앞 7자리로 줄여 씀 | 1부 3장, 2부 4장 |
| **Untracked / Modified / Staged / Unmodified** | 파일의 네 가지 상태 | 2부 2장 |
| **HEAD** | 내가 지금 서 있는 브랜치(를 가리키는 포인터). `HEAD~1`은 하나 전 커밋 | 3부 1장 |
| **detached HEAD** | HEAD가 브랜치가 아닌 커밋을 직접 가리키는 상태 | 3부 3장 |
| **브랜치 (branch)** | 특정 커밋을 가리키는 이름표. 독립적인 작업 줄기 | 3부 1장 |
| **메인 브랜치 / 토픽 브랜치** | 배포 가능한 안정 줄기(`main`) / 단위 작업용 가지 | 3부 1장 |
| **main / master** | 기본 브랜치의 현재 이름 / 예전 이름. 같은 것 | 0부 3장 |
| **체크아웃 (checkout) / switch** | 브랜치나 커밋으로 이동해 워킹 디렉토리를 그 스냅샷으로 바꾸는 것 | 3부 2장 |
| **병합 (merge)** | 다른 브랜치의 변경을 현재 브랜치에 합치는 것 | 3부 4장 |
| **Fast-forward** | 갈라지지 않은 경우 이름표만 앞으로 옮기는 병합 | 3부 4장 |
| **3-way 병합 / 병합 커밋** | 공통 조상·양쪽 끝 세 지점을 비교해 부모가 둘인 새 커밋을 만드는 병합 | 3부 5장 |
| **충돌 (conflict)** | 두 브랜치가 같은 부분을 다르게 고쳐 Git이 자동으로 합칠 수 없는 상태 | 3부 6장 |
| **stash** | 커밋하지 않은 변경을 임시로 치워 두는 보관함 | 3부 7장 |
| **원격 (remote) / origin** | 연결된 원격 저장소 / 그 기본 별명 | 4부 3장 |
| **원격 추적 브랜치 (origin/main)** | 원격 브랜치의 마지막 확인 위치를 기록하는 로컬의 읽기 전용 이름표 | 4부 6장 |
| **clone / fetch / pull / push** | 복제 / 받아오기만 / 받아와 병합 / 올리기 | 4부 |
| **upstream (짝, 추적 브랜치)** | 로컬 브랜치가 기본으로 push·pull할 원격 브랜치. `-u`로 설정 | 4부 5장 |
| **Pull Request (PR) / Merge Request (MR)** | 브랜치를 합쳐 달라고 요청하고 리뷰하는 호스팅 서비스 기능 | 4부 7장 |
| **개인 액세스 토큰 (PAT)** | HTTPS 인증에 비밀번호 대신 쓰는 문자열 | 4부 4장 |
| **.gitignore** | 추적하지 않을 파일 패턴을 적는 파일 | 2부 7장 |
| **amend** | 직전 커밋을 새 커밋으로 바꿔 쓰기 | 2부 4장 |
| **revert / reset** | 되돌리는 커밋을 새로 만들기 / 브랜치 포인터를 과거로 옮기기 | 2부 7장 |
| **rebase** | 브랜치의 커밋들을 다른 지점 위로 옮겨 다시 쌓기 (다음 단계) | 부록 D |

## C. 명령어 치트시트 (한 장 요약)

인쇄해서 옆에 두고 보는 용도입니다.

| 분류 | 명령어 | 기능 |
|---|---|---|
| **설정** | `git config --global user.name "이름"` / `user.email 주소` | 사용자 정보 (한 번) |
| | `git config --global init.defaultBranch main` | 기본 브랜치 이름 main |
| | `git config --global core.editor "code --wait"` | 편집기 지정 |
| | `git config --list` | 설정 확인 |
| **시작** | `git init` | 현재 폴더를 저장소로 |
| | `git clone 주소` | 원격 저장소 복제 |
| **일상** | `git status` | 상태 확인 (가장 자주) |
| | `git add 파일` / `git add .` | 준비 영역에 담기 |
| | `git commit -m "메시지"` | 기록 |
| | `git commit -am "메시지"` | 추적 중 파일 담고 기록 (새 파일 제외) |
| | `git diff` / `git diff --staged` | 워킹↔준비 / 준비↔커밋 비교 |
| | `git log --oneline --graph --all` | 이력 그래프 |
| | `git show 해시` | 커밋 상세 |
| **되돌리기** | `git restore 파일` | 워킹 디렉토리 변경 버리기 (⚠️) |
| | `git restore --staged 파일` | 준비 영역에서 빼기 |
| | `git commit --amend` | 직전 커밋 고치기 (push 전) |
| | `git reset --soft HEAD~1` | 직전 커밋 취소, 변경은 유지 |
| | `git revert 해시` | 되돌리는 커밋 생성 (push 후에도 안전) |
| | `git stash` / `git stash pop` | 변경 임시 보관 / 복원 |
| **브랜치** | `git branch` / `git branch -a` | 목록 / 원격 포함 |
| | `git switch -c 이름` (`checkout -b`) | 만들고 전환 |
| | `git switch 이름` (`checkout`) | 전환 |
| | `git merge 브랜치` | 병합 |
| | `git merge --abort` | 충돌 중 병합 취소 |
| | `git branch -d 이름` / `-D` | 삭제 / 강제 삭제 |
| **원격** | `git remote add origin 주소` / `git remote -v` | 연결 / 확인 |
| | `git push -u origin 브랜치` | 첫 push (이후 `git push`) |
| | `git fetch` | 받아오기만 |
| | `git pull` | 받아와 병합 |
| | `git merge origin/main` | fetch 후 수동 병합 |
| **파일** | `git rm 파일` / `git rm --cached 파일` | 삭제 / 추적만 해제 |
| | `git mv 옛이름 새이름` | 이름 변경 |
| | `.gitignore` | 추적 제외 패턴 |

**생존 키:** 편집기(vim)에 갇히면 `Esc` → `:wq`(저장) 또는 `:q!`(취소) · 화면 보기(less)에서 `q` · 충돌 중 포기는 `git merge --abort` · 잘못 push할 것 같으면 **멈추고 `git status`**

## D. 다음 단계

이 강의를 마쳤다면 아래 순서로 넓혀 가세요.

| 다음 주제 | 무엇 | 왜 필요한가 |
|---|---|---|
| **rebase** | 브랜치의 커밋을 main 최신 위에 다시 쌓아 이력을 한 줄로 정리. `git rebase main`, `git pull --rebase` | 병합 커밋 없는 깔끔한 이력. 팀에 따라 표준. 단, **push한 커밋은 rebase 금지** 규칙 이해 필수 |
| **interactive rebase** (`git rebase -i`) | 커밋 합치기(squash)·순서 바꾸기·메시지 수정 | PR 올리기 전에 "커밋 5개를 의미 있는 2개로" 정리 |
| **tag** | 특정 커밋에 `v1.0.0` 같은 이름 붙이기 | 배포 버전 표시 |
| **cherry-pick** | 다른 브랜치의 커밋 하나만 가져오기 | 긴급 수정을 여러 브랜치에 적용 |
| **reflog** | HEAD가 움직인 모든 기록. "사라진" 커밋 복구 | `reset --hard` 실수에서 살아나는 법 |
| **blame / bisect** | 이 줄 누가 언제 고쳤나 / 버그가 생긴 커밋 이진 탐색 | 디버깅 |
| **브랜치 전략** | GitHub Flow(간단), Git Flow(release·hotfix 브랜치), trunk-based | 팀 규모와 배포 주기에 맞는 규칙 |
| **PR 리뷰 문화** | 리뷰 요청·코멘트·승인·CI 통과 후 병합 | 실제 팀 협업의 중심 |
| **GitHub Actions** | push·PR 때 자동 테스트·배포 | CI/CD 입문 |
| **GUI 도구** | VS Code Source Control, GitKraken, Sourcetree, GitHub Desktop | 명령어를 이해한 뒤 쓰면 생산성 향상. 이해 전에 쓰면 블랙박스 |

**추천 교재.** Git 공식 무료 책 **Pro Git 2판**은 한국어 번역이 있습니다: [git-scm.com/book/ko/v2](https://git-scm.com/book/ko/v2). 이 강의의 그림 대부분이 이 책에서 왔고, 1~3장과 5~6장이 이 강의 범위와 겹칩니다. 다음 단계는 3장 후반(rebase)과 7장(Git 도구)입니다.

---

## 참고 자료 및 출처

### 공식 문서·교재

- [Pro Git 2nd Edition (한국어)](https://git-scm.com/book/ko/v2) · [(영어)](https://git-scm.com/book/en/v2) — Scott Chacon, Ben Straub. CC BY-NC-SA 3.0
- [Git 공식 레퍼런스 문서](https://git-scm.com/docs) — 각 명령어의 `git help <명령>`과 같은 내용
- [Git 다운로드](https://git-scm.com/downloads)
- [Git 2.23 릴리스 노트](https://github.com/git/git/blob/master/Documentation/RelNotes/2.23.0.txt) — `git switch`, `git restore` 도입
- [Git 2.28 릴리스 노트](https://github.com/git/git/blob/master/Documentation/RelNotes/2.28.0.txt) — `init.defaultBranch` 설정 도입
- [GitHub Docs: 개인 액세스 토큰 관리](https://docs.github.com/ko/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- [GitHub Docs: SSH 키 생성 및 등록](https://docs.github.com/ko/authentication/connecting-to-github-with-ssh)
- [GitHub Blog: Token authentication requirements for Git operations (2020-12)](https://github.blog/2020-12-15-token-authentication-requirements-for-git-operations/) — 2021-08-13부터 HTTPS 비밀번호 인증 중단
- [GitHub: Renaming the default branch from master (2020)](https://github.com/github/renaming) — 기본 브랜치 main 전환
- [github/gitignore](https://github.com/github/gitignore) — 언어·도구별 .gitignore 템플릿

### 이미지 출처

| 이미지 | 원본 | 저작자 | 라이선스 |
|---|---|---|---|
| Git 로고 | [Git-logo.svg](https://commons.wikimedia.org/wiki/File:Git-logo.svg) (Wikimedia Commons) | Jason Long | CC BY 3.0 |
| 리누스 토발즈 사진 | [LinuxCon Europe Linus Torvalds 03 (cropped).jpg](https://commons.wikimedia.org/wiki/File:LinuxCon_Europe_Linus_Torvalds_03_(cropped).jpg) | Krd (사진), Von Sprat (크롭) | CC BY-SA 4.0 |
| GitHub 마크 | [Octicons-mark-github.svg](https://commons.wikimedia.org/wiki/File:Octicons-mark-github.svg) | GitHub | MIT |
| GitLab 로고 | [GitLab logo.svg](https://commons.wikimedia.org/wiki/File:GitLab_logo.svg) | GitLab B.V. | MIT |
| Bitbucket 로고 | [Bitbucket-blue-logomark-only.svg](https://commons.wikimedia.org/wiki/File:Bitbucket-blue-logomark-only.svg) | Atlassian | Public domain |
| 버전 관리 방식(로컬·중앙집중·분산), 델타·스냅샷, 세 영역, 파일 라이프사이클, 커밋 구조, 브랜치·HEAD, 병합, 원격 추적 브랜치 도판 (`progit_*.png` 19장) | [Pro Git 2nd Edition](https://git-scm.com/book/en/v2) 본문 그림 | Scott Chacon, Ben Straub | CC BY-NC-SA 3.0 |

> 본 자료는 「Git을 사용한 버전 관리」 강의교안(『Git이란?』『Git 시작하기』『Git 가지 치기』『Git 원격 저장소』)을 바탕으로 초보자 학습용으로 재구성한 것입니다. 원본 교안의 예시(comment.js, like_feature 브랜치, 좋아요 수 충돌 등)를 유지하면서 설명·그림·연습 문제를 보강했고, 명령어는 2026년 현재의 Git(2.50) 기준으로 `main`, `git switch`, `git restore` 등 최신 표기를 함께 안내했습니다.
