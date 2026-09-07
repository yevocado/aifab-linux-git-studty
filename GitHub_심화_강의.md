# Git 심화 강의: GitHub로 협업하기

> [Git 기초 강의](Git_기초_강의.md)를 마친 분을 위한 다음 단계입니다. Git 명령어(`add`, `commit`, `branch`, `merge`, `push`, `pull`)는 안다고 가정합니다.
> 이 강의는 **GitHub라는 서비스 위에서 개발자가 매일 어떻게 일하는지**를 다룹니다. 화면 구조와 저장소 만들기부터, 이슈로 일을 계획하고, Pull Request로 코드 리뷰와 승인을 받고, GitHub Actions로 자동화하고, 시크릿을 안전하게 다루고, 배포하는 흐름까지 한 줄로 이어집니다.
> [GitLab 심화 강의](Git_심화_강의.md)와 **같은 순서·같은 장 구성**으로 썼습니다. 두 문서를 나란히 놓고 읽으면 "GitLab의 MR = GitHub의 PR"처럼 대응 관계가 그대로 보입니다.

**기준 버전과 표기.** 2026년 9월 현재 github.com과 공식 문서를 기준으로 썼습니다. GitHub는 기능이 **요금제**뿐 아니라 **저장소가 공개(Public)인지 비공개(Private)인지**에 따라 달라집니다. 그래서 다음 표기를 씁니다.

| 표기 | 뜻 |
|---|---|
| (표시 없음) | 모든 요금제, 모든 저장소에서 가능 |
| **[공개 또는 유료]** | Free 요금제에서는 **공개 저장소만**, 비공개 저장소는 Pro(개인)·Team(조직) 이상 |
| **[Team]** / **[Enterprise]** | 해당 요금제 이상 |
| **[GHAS]** | GitHub Advanced Security 계열 유료 부가 기능(Secret Protection, Code Security) |

이 강의의 실습은 **GitHub Free 계정 + 공개 저장소**로 전부 할 수 있습니다. 비공개로 하고 싶다면 [공개 또는 유료] 표시가 있는 기능만 건너뛰면 됩니다.

---

## 커리큘럼

| 부 | 주제 | 배우는 내용 |
|---|---|---|
| **0부** | 준비 | GitHub 계정, SSH 키 등록, GitHub CLI, 연습용 저장소 준비 |
| **1부** | GitHub 한눈에 보기 | GitHub가 무엇인지, 화면과 탭 구조, 개인 계정·조직·팀·저장소, 협업자와 역할 |
| **2부** | 이슈로 일 계획하기 | 이슈·라벨·마일스톤·Projects로 할 일을 관리하고, 이슈에서 브랜치를 만들고, 브랜치를 보호합니다 |
| **3부** | Pull Request와 코드 리뷰 | PR 만들기, 리뷰와 제안, 승인과 필수 리뷰, 병합 방식, 충돌 해결, 되돌리기 |
| **4부** | GitHub Actions | 워크플로 YAML, Runner, Actions 화면, 핵심 키워드, 테스트·아티팩트·캐시 |
| **5부** | 시크릿과 변수 관리 | Secrets와 Variables, GITHUB_TOKEN과 권한, 토큰 종류, OIDC, Secret scanning과 대응 |
| **6부** | 배포와 실무 워크플로 | Environments, GitHub Pages, GHCR 컨테이너 이미지, Releases, GitHub Flow, 저장소 설정 체크리스트 |
| **부록** | 오류·용어·치트시트·학습 자료 | 자주 만나는 문제, 용어 사전, 워크플로 치트시트, 추천 영상 강의와 공식 학습 자료, 다음 단계 |

## 수강 대상

- Git 기초(브랜치·병합·원격)를 알고, 팀 프로젝트나 오픈 소스에서 GitHub를 써야 하는 개발자
- GitLab을 써 봤지만 GitHub의 메뉴와 용어(PR, Actions, workflow)가 낯선 분
- GitHub Actions로 테스트·빌드·배포를 자동화해야 하는 분
- 시크릿(비밀번호, API 키)을 어디에 어떻게 둬야 하는지 확신이 없는 분

## 수강 목표

1. GitHub의 화면과 탭에서 원하는 기능을 찾을 수 있고, 계정·조직·팀·저장소 구조와 역할을 설명할 수 있다.
2. 이슈·라벨·마일스톤·Projects로 일을 계획하고, 이슈에서 브랜치와 PR을 만들어 연결할 수 있다.
3. Pull Request를 만들고 리뷰·제안·승인 과정을 거쳐 안전하게 병합할 수 있다.
4. 워크플로 YAML을 작성해 테스트·빌드를 자동화하고, 실패 원인을 Actions 화면에서 찾을 수 있다.
5. 시크릿을 코드에 넣지 않고 Secrets·`GITHUB_TOKEN`·OIDC로 관리하며, 유출 시 대응 절차를 안다.
6. Environments로 배포를 추적하고, 팀 저장소의 GitHub 설정을 체크리스트대로 갖출 수 있다.

## 목차

- [0부. 준비](#0부-준비)
  - [1. 이 강의를 공부하는 방법](#1-이-강의를-공부하는-방법)
  - [2. GitHub 계정과 SSH 키](#2-github-계정과-ssh-키)
  - [3. 연습용 저장소 준비](#3-연습용-저장소-준비)
- [1부. GitHub 한눈에 보기](#1부-github-한눈에-보기)
  - [1. GitHub란](#1-github란)
  - [2. 화면과 탭 구조](#2-화면과-탭-구조)
  - [3. 개인 계정, 조직, 팀, 저장소](#3-개인-계정-조직-팀-저장소)
  - [4. 저장소 만들기와 가시성](#4-저장소-만들기와-가시성)
  - [5. 협업자와 역할](#5-협업자와-역할)
  - [1부 정리](#1부-정리)
- [2부. 이슈로 일 계획하기](#2부-이슈로-일-계획하기)
  - [1. 이슈란](#1-이슈란)
  - [2. 라벨과 마일스톤](#2-라벨과-마일스톤)
  - [3. Projects 보드](#3-projects-보드)
  - [4. 이슈에서 브랜치와 PR 만들기](#4-이슈에서-브랜치와-pr-만들기)
  - [5. 템플릿과 이슈 폼](#5-템플릿과-이슈-폼)
  - [6. 브랜치 보호와 Rulesets](#6-브랜치-보호와-rulesets)
  - [2부 정리](#2부-정리)
- [3부. Pull Request와 코드 리뷰](#3부-pull-request와-코드-리뷰)
  - [1. Pull Request란](#1-pull-request란)
  - [2. PR 만들기](#2-pr-만들기)
  - [3. PR 화면 읽기](#3-pr-화면-읽기)
  - [4. 리뷰하기: 코멘트, 스레드, 제안](#4-리뷰하기-코멘트-스레드-제안)
  - [5. 승인과 필수 리뷰](#5-승인과-필수-리뷰)
  - [6. 병합하기: 방식, 자동 병합, Merge queue](#6-병합하기-방식-자동-병합-merge-queue)
  - [7. 충돌 해결과 되돌리기](#7-충돌-해결과-되돌리기)
  - [3부 정리](#3부-정리)
- [4부. GitHub Actions](#4부-github-actions)
  - [1. Actions란](#1-actions란)
  - [2. 첫 워크플로 만들기](#2-첫-워크플로-만들기)
  - [3. Runner: 워크플로를 실행하는 일꾼](#3-runner-워크플로를-실행하는-일꾼)
  - [4. Actions 화면 읽기](#4-actions-화면-읽기)
  - [5. 워크플로 YAML 핵심 키워드](#5-워크플로-yaml-핵심-키워드)
  - [6. 실전 워크플로: 테스트, 아티팩트, 캐시, 조건](#6-실전-워크플로-테스트-아티팩트-캐시-조건)
  - [4부 정리](#4부-정리)
- [5부. 시크릿과 변수 관리](#5부-시크릿과-변수-관리)
  - [1. 왜 시크릿을 코드에 넣으면 안 되나](#1-왜-시크릿을-코드에-넣으면-안-되나)
  - [2. Secrets와 Variables](#2-secrets와-variables)
  - [3. GITHUB_TOKEN과 권한 최소화](#3-github_token과-권한-최소화)
  - [4. 토큰의 종류와 고르는 법](#4-토큰의-종류와-고르는-법)
  - [5. OIDC: 키 없는 클라우드 인증](#5-oidc-키-없는-클라우드-인증)
  - [6. 유출 탐지와 대응](#6-유출-탐지와-대응)
  - [5부 정리](#5부-정리)
- [6부. 배포와 실무 워크플로](#6부-배포와-실무-워크플로)
  - [1. Environments와 배포 추적](#1-environments와-배포-추적)
  - [2. GitHub Pages와 컨테이너 이미지(GHCR)](#2-github-pages와-컨테이너-이미지ghcr)
  - [3. Releases와 태그](#3-releases와-태그)
  - [4. GitHub Flow: 브랜치 전략](#4-github-flow-브랜치-전략)
  - [5. 개발자의 하루: 이슈에서 배포까지](#5-개발자의-하루-이슈에서-배포까지)
  - [6. 팀 저장소 설정 체크리스트](#6-팀-저장소-설정-체크리스트)
  - [6부 정리](#6부-정리)
- [부록](#부록)
  - [A. 자주 만나는 문제와 해결법](#a-자주-만나는-문제와-해결법)
  - [B. 용어 사전](#b-용어-사전)
  - [C. 치트시트: 메뉴 경로와 워크플로 YAML](#c-치트시트-메뉴-경로와-워크플로-yaml)
  - [D. 추천 학습 자료: 영상 강의와 공식 자료](#d-추천-학습-자료-영상-강의와-공식-자료)
  - [E. 다음 단계](#e-다음-단계)
- [참고 자료 및 출처](#참고-자료-및-출처)

---

# 0부. 준비

## 1. 이 강의를 공부하는 방법

1. **화면을 열어 두고 읽으세요.** 이 강의의 절반은 웹 화면입니다. 브라우저에 github.com을, 옆에 이 문서를 두고 메뉴를 직접 눌러 보며 따라가세요.
2. **연습용 저장소 하나로 끝까지 갑니다.** 0부에서 만든 저장소에 2부에서 이슈를 만들고, 3부에서 PR을 열고, 4부에서 워크플로를 붙이고, 6부에서 배포 환경을 만듭니다.
3. **메뉴 경로는 `굵게 > 굵게`로 적습니다.** 예) **Settings > Branches**. 저장소 상단의 탭을 누르고, 왼쪽 메뉴에서 항목을 고르면 됩니다.
4. **공개/비공개 표시를 확인하세요.** [공개 또는 유료] 기능은 Free 계정의 비공개 저장소에서는 설정 화면에 잠금 표시가 뜨거나 "Upgrade" 안내가 나옵니다. 연습은 공개 저장소로 하면 전부 됩니다.
5. **막히면 [부록 A](#a-자주-만나는-문제와-해결법)**, 낯선 말은 [부록 B](#b-용어-사전)를 보세요.

> **표기 안내**
> - `$ `로 시작하는 줄은 터미널 입력, 그 아래는 출력입니다.
> - YAML 코드 블록은 `.github/workflows/*.yml` 내용입니다. **들여쓰기는 공백 2칸**, 탭은 쓰지 않습니다.
> - `<꺾쇠>`는 여러분의 값으로 바꾸는 자리입니다. 예) `<내아이디>`
> - GitHub도 화면과 메뉴 이름을 자주 바꿉니다. 이 문서와 조금 다른 이름이 보이면 상단 검색창에 기능 이름을 치거나, 저장소 **Settings** 왼쪽 메뉴를 훑어 보세요.

## 2. GitHub 계정과 SSH 키

### 2-1. 계정

[github.com](https://github.com)에서 무료 계정을 만듭니다. 가입 이메일은 Git 기초 강의에서 설정한 `git config --global user.email`과 같게 맞추세요. 그래야 커밋이 내 계정의 잔디(contribution graph)로 표시됩니다.

무료 계정(Free)에서 알아 둘 한도입니다.

| 항목 | Free 한도 |
|---|---|
| 저장소 수, 협업자 수 | 공개·비공개 모두 무제한 (2020년 4월부터) |
| GitHub Actions | **비공개 저장소** 월 2,000분 + 저장 500MB. **공개 저장소는 표준 Runner 무제한** |
| Packages(GHCR 등) 저장 | 비공개 500MB. 공개 무제한 |
| 비공개 저장소에서 잠기는 기능 | 브랜치 보호·Rulesets, 필수 리뷰, CODEOWNERS, Wiki, Pages, Environments(배포 승인·대기 규칙은 Enterprise), Draft PR(Team 이상) → 공개 저장소에서는 전부 무료 |

이 강의의 실습은 이 한도 안에서 충분합니다.

### 2-2. SSH 키 등록

Git 기초 강의 4부에서 이미 했다면 건너뛰세요. 처음이라면:

```bash
$ ssh-keygen -t ed25519 -C "hong@example.com"
$ cat ~/.ssh/id_ed25519.pub
ssh-ed25519 AAAAC3Nza... hong@example.com
```

1. GitHub 오른쪽 위 **아바타 > Settings** → 왼쪽 **SSH and GPG keys** → **New SSH key**.
2. 공개키 내용을 붙여 넣고 Title(예: `내 노트북`)을 적고 **Add SSH key**.
3. 연결 확인:

```bash
$ ssh -T git@github.com
Hi hong! You've successfully authenticated, but GitHub does not provide shell access.
```

HTTPS로 쓰고 싶다면 Git 기초 강의의 개인 액세스 토큰(5부 4장에서 다시 다룹니다) 또는 Git Credential Manager를 사용합니다.

### 2-3. GitHub CLI: gh

GitHub는 터미널에서 이슈·PR·Actions를 다루는 공식 CLI **gh**를 제공합니다. 필수는 아니지만 3부 이후 자주 등장합니다. macOS는 `brew install gh`, Windows는 `winget install GitHub.cli`, 다른 OS는 [cli.github.com](https://cli.github.com)의 안내를 따릅니다.

```bash
$ gh auth login          # 브라우저로 로그인. 질문에는 GitHub.com → HTTPS 또는 SSH → Login with a web browser
$ gh auth status
```

## 3. 연습용 저장소 준비

1부 4장에서 화면으로 저장소를 만드는 절차를 자세히 배웁니다. 여기서는 **미리 만들어 두기만** 합니다.

1. GitHub 오른쪽 위 **`+` > New repository**.
2. Repository name: `github-practice`. **Public** 선택(모든 기능을 무료로 쓰기 위해). **Add a README file** 체크.
3. **Create repository**.

로컬에도 복제해 둡니다.

```bash
$ cd ~
$ git clone git@github.com:<내아이디>/github-practice.git
$ cd github-practice
$ ls
README.md
```

`gh`가 있다면 `gh repo clone <내아이디>/github-practice`로도 됩니다. 준비 끝입니다.

---
---

# 1부. GitHub 한눈에 보기

<img src="images/github_mark.png" alt="GitHub 마크" width="96">

*GitHub 마크 (GitHub, MIT)*

## 1. GitHub란

### 1-1. Git 호스팅에서 개발 플랫폼으로

Git 기초 강의에서 "Git은 카메라, GitHub는 사진을 올리는 앨범"이라고 했습니다. GitHub는 2008년에 그 앨범으로 시작해, 지금은 **세계에서 가장 큰 개발자 커뮤니티이자 오픈 소스의 사실상 표준 저장 장소**가 되었습니다. 2018년부터 Microsoft 소유입니다.

GitHub도 GitLab처럼 저장소 위에 **이슈 → 코드 리뷰(PR) → 자동화(Actions) → 패키지·배포 → 보안**을 얹은 플랫폼입니다. 다만 출발점과 강점이 조금 다릅니다.

| | GitHub | GitLab |
|---|---|---|
| 강점 | 커뮤니티·오픈 소스·생태계(Marketplace의 수만 개 Actions), Copilot | 한 제품 안의 통합 DevSecOps, 설치형 운영 |
| 자동화 | **GitHub Actions**: 워크플로 파일 여러 개, Marketplace의 재사용 액션 조합 | GitLab CI/CD: `.gitlab-ci.yml` 하나 |
| 설치형 | GitHub Enterprise Server (Enterprise 요금제) | Self-Managed (Free부터) |
| 요금제 축 | **요금제 + 공개/비공개** 두 축 | 요금제 한 축 |

이 강의는 그중 개발자가 매일 쓰는 부분만 다룹니다. **이슈(계획) → 코드와 PR(리뷰) → Actions(검증·빌드) → 시크릿 → 배포**. 저장소 상단 탭이 대략 이 순서로 놓여 있다는 것을 2장에서 확인하게 됩니다.

### 1-2. github.com과 Enterprise

| | github.com (GitHub Cloud) | GitHub Enterprise Server |
|---|---|---|
| 무엇 | GitHub사가 운영하는 서비스에 가입해서 사용. 개인 무료, 조직은 Free/Team/Enterprise Cloud | 회사 서버에 설치해서 운영 |
| 관리 | GitHub가 서버·업데이트 관리 | 회사 인프라팀이 관리. 버전 업그레이드 필요 |
| 이 강의 | 실습은 여기서 | 화면·기능은 거의 같음. 일부 최신 기능은 몇 달 늦게 도착 |

한국 기업은 소스 코드를 외부에 두지 않으려고 Enterprise Server를 쓰거나, GitHub Enterprise Cloud에 **EMU(Enterprise Managed Users)** 나 데이터 상주(data residency) 옵션을 얹어 쓰는 경우가 많습니다. 이 강의로 배운 내용은 어느 쪽에서도 그대로 통합니다.

### 1-3. 요금제

| 요금제 | 대상 | 특징 |
|---|---|---|
| **Free** | 개인, 조직(Free for organizations) | 무제한 저장소·협업자. 비공개 저장소에서는 브랜치 보호·CODEOWNERS·Environments 보호 등이 잠김. Actions 월 2,000분 |
| **Pro** (개인) / **Team** (조직) | 비공개 저장소에서도 협업 통제가 필요한 팀 | 비공개 저장소의 브랜치 보호·필수 리뷰·CODEOWNERS·Pages·Wiki, Actions 월 3,000분. 비공개 저장소의 **Draft PR·팀 리뷰어·자동 배정은 Team 이상**(Pro는 불가) |
| **Enterprise** (Cloud / Server) | 대기업 | SAML SSO, 감사 로그, EMU, Enterprise Server 설치형, Actions 월 50,000분 |
| **부가 기능**: GitHub Secret Protection, GitHub Code Security | 조직 (요금제 무관, 사용자당 과금) | 비공개 저장소의 Secret scanning·Push protection·CodeQL 등. 2025년 4월부터 GHAS 묶음이 둘로 나뉨 |

회사 GitHub의 요금제는 조직 **Settings > Billing and plans**에서 조직 Owner가 볼 수 있습니다. 개발자 입장에서는 "이 기능이 잠겨 있으면 비공개 저장소의 Free"라고 이해하면 대부분 맞습니다.

### 1-4. GitLab 사용자를 위한 용어 대응

| GitLab | GitHub | 뜻 |
|---|---|---|
| Merge Request (MR) | **Pull Request (PR)** | 브랜치를 합쳐 달라는 요청 + 코드 리뷰 |
| Group / Subgroup | **Organization / Team** | 저장소를 묶는 단위. GitHub는 조직 안에 **팀**(사람 묶음)을 두고, 저장소 계층(서브그룹)은 없음 |
| Project | **Repository** | GitHub의 "Projects"는 다른 것(보드)이니 주의 |
| GitLab CI/CD (`.gitlab-ci.yml`) | **GitHub Actions** (`.github/workflows/*.yml`) | 자동화. 파일이 여러 개일 수 있음 |
| GitLab Runner | **Runner** (GitHub-hosted / self-hosted) | 워크플로 실행 프로그램 |
| Pipeline / Stage / Job | **Workflow run / Job / Step** | stage 개념이 없고 `needs`로 순서 |
| Issue boards | **Projects** | 칸반·테이블·로드맵 |
| Protected branches | **Branch protection rules / Rulesets** | 브랜치 보호 |
| Approval rules | **Required reviews** (브랜치 보호 안에서) | 필수 승인 |
| Environments | **Environments** | 같음 |
| Container Registry | **GitHub Container Registry (ghcr.io)** | 이미지 저장소 |
| Releases | **Releases** | 같음 |
| Wiki / Snippets | **Wiki / Gists** | 같음 / 코드 조각 |
| To-Do List | **Notifications (Inbox)** | 할 일·알림 |

## 2. 화면과 탭 구조

### 2-1. 상단 바

GitHub의 상단 바는 어느 페이지에서나 같습니다.

| 요소 | 하는 일 |
|---|---|
| **왼쪽 ≡ 메뉴** | 홈, 이슈, PR, Projects, Discussions, Codespaces, Copilot, Explore, Marketplace로 이동 |
| **저장소 경로** (`owner / repo`) | 지금 어느 저장소에 있는지. 클릭하면 소유자 페이지로 |
| **검색창** | 저장소·코드·이슈·PR·사용자 검색. `/`로 열기. 저장소 안에서 검색하면 그 저장소 범위로 |
| **`+`** | 새 저장소, 새 이슈, 새 조직, 새 Codespace, 저장소 가져오기, Gist |
| **Issues / Pull requests 아이콘** | 내게 할당·생성·리뷰 요청된 이슈·PR 전체 목록 |
| **알림(Inbox) 🔔** | 멘션, 리뷰 요청, 구독한 이슈·PR의 새 활동, 워크플로 실패. GitLab의 To-Do에 해당 |
| **아바타** | 프로필, 내 저장소·조직, Settings(SSH 키, 토큰, 알림) |

**알림 받은편지함(github.com/notifications)** 은 To-Do처럼 씁니다. 항목을 열어 처리하면 "Done"으로 옮기고, `Shift+I`로 저장·`e`로 완료 같은 단축키가 있습니다. **Watch** 설정(저장소 오른쪽 위)으로 어느 저장소의 무엇을 알림 받을지 정합니다: All activity / Participating and @mentions(기본) / Ignore / Custom.

### 2-2. 홈 대시보드

로그인 직후 보이는 화면입니다. 왼쪽에 **Top repositories**(최근 저장소, 필터로 검색), 가운데 피드(내가 팔로우하는 사람·저장소 활동), 오른쪽에 Explore 추천. 실무에서는 왼쪽 저장소 목록과 상단 Issues/Pull requests 아이콘이 시작점입니다.

### 2-3. 저장소 탭

저장소에 들어가면 상단에 **탭**이 나옵니다. GitLab의 왼쪽 사이드바에 해당합니다.

<img src="images/github_repo_tabs.png" alt="저장소 상단 탭" width="720">

| 탭 | 안에 있는 것 | 언제 |
|---|---|---|
| **Code** | 파일·README, 브랜치·태그 드롭다운, 커밋 수, **Code 버튼**(clone 주소·ZIP·Codespaces), 오른쪽 About·Releases·Packages·Deployments·Contributors | 항상 출발점 |
| **Issues** | 이슈 목록·라벨·마일스톤. 2부 | 계획 |
| **Pull requests** | PR 목록. 3부 | 리뷰 |
| **Actions** | 워크플로와 실행 기록. 4부 | 자동화 |
| **Projects** | 이 저장소에 연결된 Projects 보드. 2부 | 계획 |
| **Wiki** [공개 또는 유료] | 문서 | |
| **Security** | Security overview, Dependabot·Secret scanning·Code scanning 알림, Security policy. 5부 | 보안 |
| **Insights** | 커밋·기여자 통계, 네트워크 그래프, 의존성 그래프 | 통계 |
| **Settings** | **모든 규칙은 여기서.** 일반·협업자·브랜치·Rules·Actions·Secrets·Environments·Pages·Security. 2·3·5·6부에서 계속 방문 | 관리 |

탭이 안 보이면 **Settings > General > Features**에서 Issues·Wiki·Projects·Discussions를 켜고 끌 수 있습니다. 조직 저장소에서 Settings 탭이 안 보이면 내 역할이 Admin이 아닌 것입니다(5장).

### 2-4. Code 탭 첫 화면 읽기

<img src="images/github_code_button.png" alt="Code 버튼 메뉴" width="460">

- **브랜치 드롭다운**: 기본 브랜치(`main`)가 선택되어 있고 다른 브랜치·태그로 전환. 옆에 브랜치 수·태그 수
- **`Add file`**: 웹에서 새 파일 만들기·올리기
- **`<> Code` 버튼**: **Local** 탭에 HTTPS / SSH / GitHub CLI 주소, GitHub Desktop으로 열기, ZIP 다운로드. **Codespaces** 탭에서 브라우저 개발 환경 생성
- **최근 커밋 줄**: 마지막 커밋 메시지·작성자·시각, 옆의 ✓ 또는 ✗는 그 커밋의 Actions 결과
- **README**: 저장소 소개. 오른쪽 **About**에 설명·웹사이트·토픽

**github.dev**: 저장소 화면에서 키보드 `.`(마침표)를 누르면 브라우저 안의 VS Code가 열립니다. 로컬 환경 없이 파일을 고쳐 커밋하고 PR까지 만들 수 있습니다. GitLab의 Web IDE에 해당합니다. **Codespaces**는 여기에 터미널과 실행 환경까지 붙인 클라우드 개발 환경입니다(Free 월 120 코어시간).

## 3. 개인 계정, 조직, 팀, 저장소

### 3-1. 세 가지 그릇

```
github.com/
├── hong/                            ← 개인 계정 (Personal account)
│   └── github-practice              ← 개인 저장소
└── acme-corp/                       ← 조직 (Organization)
    ├── api-server                   ← 조직 저장소
    ├── web-app                      ← 조직 저장소
    └── (Teams)                      ← 사람 묶음. 저장소가 아니라 권한 단위
        ├── @acme-corp/backend  →  api-server에 Write
        └── @acme-corp/frontend →  web-app에 Write
```

| 단위 | 뜻 | GitLab과의 차이 |
|---|---|---|
| **저장소 (Repository)** | Git 저장소 + 이슈 + PR + Actions + Wiki + 설정 | GitLab의 Project |
| **개인 계정** | 내 이름 아래의 저장소. `github.com/hong/repo` | 사용자 네임스페이스 |
| **조직 (Organization)** | 회사·프로젝트 단위로 저장소를 묶고 멤버·팀·정책·결제를 관리. `github.com/acme-corp/repo` | GitLab의 최상위 Group. **서브그룹은 없음.** 저장소는 조직 바로 아래에 평평하게 놓임 |
| **팀 (Team)** | 조직 안의 **사람 묶음**. 팀 단위로 저장소 권한 부여, `@acme-corp/backend`로 멘션, CODEOWNERS에 지정. 팀 안에 하위 팀 가능 | GitLab에는 없음(그룹이 그 역할) |
| **Enterprise** | 여러 조직을 묶는 최상위 단위 [Enterprise] | GitLab 인스턴스 |

저장소 주소는 항상 `https://github.com/<소유자>/<저장소>`입니다. 소유자는 개인 또는 조직이고, GitLab처럼 경로가 여러 단계로 깊어지지 않습니다.

### 3-2. 왜 조직을 쓰나

혼자면 개인 계정으로 충분합니다. 팀이라면 **조직을 만들고 그 아래에 저장소를 만드는 것**이 표준입니다.

- 저장소가 **회사 소유**가 됩니다. 만든 사람이 퇴사해도 남습니다.
- **팀**에 사람을 넣고 팀에 저장소 권한을 주면, 신입이 들어올 때 팀에만 추가하면 됩니다.
- 조직 단위 **Secrets·Variables**(5부), **Rulesets**(2부), 보안 정책, 감사 로그를 씁니다.
- **Base permissions**(조직 Settings > Member privileges)로 "조직 멤버는 모든 저장소에 기본 Read"처럼 기본 권한을 정합니다.

조직 만들기: **`+` > New organization** → Free 선택 → 조직 이름, 연락 이메일 → 멤버 초대. 만든 뒤 **조직 페이지 > Teams > New team**으로 팀을 만듭니다.

<img src="images/github_org_teams.png" alt="조직 페이지의 Teams 탭" width="720">

### 3-3. 포크(Fork)

다른 사람의 저장소를 **내 계정(또는 내 조직)으로 복사**한 것이 포크입니다. 원본에 push 권한이 없을 때(오픈 소스 기여) 포크에서 작업하고 원본으로 PR을 보냅니다. 저장소 오른쪽 위 **Fork** 버튼. 이슈·PR·Actions 설정은 복사되지 않습니다.

<img src="images/github_sync_fork.png" alt="포크의 Sync fork 버튼" width="720">

원본이 앞서가면 포크 화면에 **Sync fork** 버튼이 나타나 한 번에 따라잡을 수 있습니다. 같은 회사 안에서는 포크보다 **하나의 저장소에서 브랜치로** 일하는 것이 일반적이며, 이 강의도 그 방식을 기준으로 합니다. 오픈 소스 기여 흐름(포크 → 브랜치 → PR)은 부록 E에서 안내합니다.

## 4. 저장소 만들기와 가시성

### 4-1. New repository 폼

**`+` > New repository**를 누르면 한 화면에 모든 항목이 있습니다.

| 항목 | 요령 |
|---|---|
| **Owner** | 내 계정 또는 내가 속한 조직 |
| **Repository name** | 영문 소문자·숫자·하이픈. URL에 그대로 들어감 |
| **Description** | 한 줄 소개. About에 표시 |
| **Public / Private** | 4-2 |
| **Add a README file** | 켜면 첫 커밋과 함께 README 생성 |
| **Add .gitignore** | 언어 템플릿 선택(Node, Python 등). Git 기초 강의 2부 7장의 `.gitignore`가 자동으로 |
| **Choose a license** | 오픈 소스면 MIT·Apache-2.0 등. 회사 코드는 None |
| **Repository template** | 조직의 템플릿 저장소에서 뼈대 복사 |

다른 방법도 있습니다.

- **Import repository** (`+` 메뉴): 다른 Git 호스팅(GitLab, Bitbucket, 임의 URL)에서 가져오기
- **Use this template**: 어떤 저장소를 **Settings > General > Template repository**로 지정하면, 그 저장소 페이지에 초록 **Use this template** 버튼이 생겨 이력 없이 파일만 복사한 새 저장소를 만들 수 있음. 팀 표준 프로젝트 구조를 배포할 때
- **`gh repo create github-practice --public --clone`**: 터미널에서

> **로컬에 이미 저장소가 있다면** README·.gitignore·license를 **모두 끄고** 빈 저장소를 만든 뒤, Git 기초 강의 4부처럼 `git remote add origin <주소>` → `git push -u origin main`으로 올립니다. 만든 직후 화면에 그 명령어 세 줄이 그대로 안내됩니다.

### 4-2. 가시성(Visibility)

| 가시성 | 누가 볼 수 있나 | 주의 |
|---|---|---|
| **Public** | 로그인하지 않은 사람도. 검색 엔진에도 노출 | 오픈 소스. **모든 기능이 무료.** 실수로 시크릿이 올라가면 즉시 노출 |
| **Private** | 소유자와 초대된 협업자(조직이면 권한을 받은 멤버·팀)만 | 회사 코드의 기본. Free에서는 일부 기능 잠김 |
| **Internal** [Enterprise] | 그 Enterprise의 모든 멤버 | 회사 안에서만 공개. github.com 개인·Free 조직에는 없음 |

가시성은 **Settings > General** 맨 아래 **Danger Zone > Change repository visibility**에서 바꿉니다. 공개로 바꾸는 순간 이력 전체가 공개되므로, 바꾸기 전에 5부 6장의 시크릿 점검을 반드시 하세요.

### 4-3. 저장소 첫 설정: Settings > General

만든 직후 한 번 훑어 두면 좋은 항목입니다.

- **Default branch**: `main`. GitHub는 2020년 10월부터 새 저장소의 기본 브랜치를 `main`으로 만듭니다.
- **Features**: Wikis, Issues, Discussions, Projects 켬/끔
- **Pull Requests**: 병합 방식 3종 허용 여부, **Automatically delete head branches**(켜기 권장), Allow auto-merge. 3부에서 자세히
- **Template repository**, **Archive**(읽기 전용으로 보관), **Transfer**(소유권 이전), **Delete**

## 5. 협업자와 역할

### 5-1. 개인 저장소: Collaborators

개인 계정의 저장소에는 **Settings > Collaborators > Add people**로 협업자를 초대합니다. 협업자는 **Write** 권한(push, 이슈·PR 관리)을 가지며 세밀한 역할 구분은 없습니다. 팀 프로젝트라면 이 단계에서 조직으로 옮기는 것이 낫습니다.

### 5-2. 조직 저장소: 다섯 가지 역할

조직 저장소에서는 사람이나 팀에게 **역할(role)** 을 줍니다. **Settings > Collaborators and teams > Add people / Add teams**.

<img src="images/github_repo_roles.png" alt="Collaborators and teams 설정" width="640">

| 역할 | 할 수 있는 대표 작업 | 이런 사람에게 |
|---|---|---|
| **Read** | 코드 읽기, clone, 이슈·PR 열기와 코멘트 | 외부 이해관계자, 비개발 직군 |
| **Triage** | Read + 이슈·PR에 라벨·담당자·마일스톤 지정, 닫기, 중복 표시. **코드 push는 불가** | 기획자, 커뮤니티 매니저 |
| **Write** | Triage + **push, 브랜치 만들기, PR 병합(보호 규칙이 허용하면)**, 리뷰 승인, Actions 실행·재실행 | **일반 개발자** |
| **Maintain** | Write + 저장소 설정 일부(라벨·토픽·기능 켬/끔·Wiki·Pages), **시크릿·보호 규칙·협업자 관리는 불가** | 프로젝트 관리자 |
| **Admin** | 모든 것: 협업자·팀 권한, 브랜치 보호·Rulesets, Secrets, Actions 설정, 삭제·이전 | 저장소 관리자, 팀 리드 |

핵심만 기억하면 이렇습니다. **개발자는 Write, 설정을 만지는 사람은 Admin.** GitLab의 Developer/Maintainer 구분과 같습니다. 5부에서 배우는 저장소 Secrets는 **Admin만** 만질 수 있으므로, 시크릿을 지키려면 Admin을 최소한으로 두어야 합니다. 조직에서는 **커스텀 역할**도 만들 수 있습니다 [Enterprise].

### 5-3. 조직 수준 역할

| 조직 역할 | 뜻 |
|---|---|
| **Owner** | 조직의 모든 저장소·멤버·결제·보안 설정. 최소 2명 권장 |
| **Member** | 기본 멤버. 저장소 접근은 Base permissions와 팀 권한으로 결정 |
| **Billing manager** | 결제만 |
| **Security manager** | 모든 저장소의 보안 알림 열람·관리 + Read |
| **Outside collaborator** | 조직 멤버가 아닌데 특정 저장소에만 초대된 사람. 외주 인력에 사용 |

### 5-4. 역할과 브랜치 보호의 관계

역할표의 Write에 "PR 병합(보호 규칙이 허용하면)"이라고 적었습니다. GitHub는 GitLab과 달리 **기본 브랜치를 자동으로 보호하지 않습니다.** 새 저장소에서는 Write 권한자가 `main`에 바로 push할 수 있습니다. 그래서 **2부 6장의 브랜치 보호(또는 Rulesets)를 직접 설정하는 것이 팀 저장소의 첫 할 일**입니다. 보호를 켜면 "브랜치를 만들어 PR로, 리뷰 후 병합"이 강제됩니다.

---

## 1부 정리

| 개념 | 내용 |
|---|---|
| GitHub | Git 호스팅 + 이슈·PR·Actions·패키지·보안을 얹은 플랫폼. github.com(Cloud)과 Enterprise Server |
| 요금제 × 가시성 | Free는 **공개 저장소에서 전 기능 무료**, 비공개는 보호·CODEOWNERS·Environments 등 잠김 → Pro/Team. Enterprise는 SSO·EMU·Server |
| 용어 | MR → **PR**, Group → **Organization**(+Team), Project → **Repository**, CI/CD → **Actions**, Issue boards → **Projects** |
| 상단 바 | ≡ 메뉴, 검색(`/`), `+`, Issues·PR 아이콘, **알림 Inbox**, 아바타 |
| 저장소 탭 | Code / Issues / Pull requests / Actions / Projects / Wiki / Security / Insights / **Settings** |
| 구조 | 개인 계정 또는 조직 > 저장소 (평평함). 팀은 사람 묶음. `github.com/<소유자>/<저장소>` |
| 가시성 | Public / Private / Internal(Enterprise). Danger Zone에서 변경 |
| 역할 | 개인 저장소는 Collaborator(Write). 조직은 Read < Triage < **Write** < Maintain < **Admin** |
| 주의 | 기본 브랜치는 **자동 보호되지 않음** → 2부 6장에서 직접 설정 |

### 1부 연습 문제

1. 저장소 탭 Code, Issues, Pull requests, Actions, Settings를 차례로 눌러 보고, **Settings** 왼쪽 메뉴에 무엇이 있는지 훑어 보세요. General, Collaborators, Branches, Rules, Actions, Secrets and variables, Environments, Pages를 찾으세요.
2. 상단 검색창에 `/`로 포커스를 주고 `github-practice`를 검색해 이동해 보세요. 저장소 안에서 `README`를 검색하면 범위가 어떻게 바뀌는지 확인하세요.
3. 저장소 화면에서 `.`(마침표)를 눌러 github.dev를 열고, README에 한 줄을 추가해 커밋해 보세요.
4. 무료 조직을 하나 만들고(`+` > New organization), 그 안에 저장소를 하나, 팀을 하나 만들어 팀에 저장소 **Write** 권한을 주세요. URL이 `조직/저장소` 형태인지 확인하세요.
5. 다른 계정(또는 친구)을 그 저장소에 **Read**로 추가하고, 그 계정으로 push를 시도해 거절 메시지를 확인하세요. 그다음 **Write**로 바꿔 `main`에 직접 push가 **되는지** 확인하세요. 이것이 2부 6장에서 브랜치 보호를 설정해야 하는 이유입니다.
6. **Settings > General**에서 Default branch가 `main`인지, Pull Requests 섹션의 병합 방식 세 개가 모두 켜져 있는지 확인하세요.
7. 자신의 알림 받은편지함(github.com/notifications)을 열어 지금 무엇이 있는지 보고, 연습 저장소의 Watch 설정을 **All activity**로 바꿔 보세요.

---
---

# 2부. 이슈로 일 계획하기

> GitHub에서도 개발은 **이슈에서 시작**합니다. "무엇을 할지"를 이슈로 적고, 이슈에서 브랜치를 만들고, 그 브랜치의 PR이 병합되면 이슈가 닫힙니다. 이 부에서는 그 앞부분, 계획과 추적을 배웁니다. GitLab 심화 강의 2부와 같은 순서이며, 화면과 용어만 GitHub식으로 바뀝니다. 가장 큰 차이 하나만 미리 말해 두면, **GitHub는 기본 브랜치를 자동으로 보호하지 않으므로** 6장을 꼭 직접 해야 합니다.

## 1. 이슈란

### 1-1. 이슈는 "할 일 카드"

**이슈(Issue)** 는 저장소에서 해야 할 일 하나를 적는 카드입니다. 버그 신고, 기능 요청, 질문, 문서 수정 등 무엇이든 이슈가 됩니다. 저장소 상단 **Issues** 탭이 이슈의 집이고, 이슈에는 번호가 붙고(`#12`), 담당자·라벨·마일스톤·Projects를 달 수 있고, 코멘트로 토론합니다. 이 강의에서는 연습용 저장소 `github-practice`에 **`#12` "로그인 버튼이 모바일에서 안 눌림"** 이라는 이슈가 있다고 가정하고 계속 씁니다.

Issues 탭 목록 위의 검색창은 필터 언어를 씁니다. `is:open is:issue label:bug`, `assignee:@me`, `milestone:v1.0`처럼 조건을 이어 붙이고, 자주 쓰는 조건은 URL로 북마크합니다. GitLab의 Work items처럼 GitHub도 이슈를 중심으로 **서브 이슈, 이슈 타입, 이슈 필드**(모두 1-3)를 붙여 계층과 분류를 표현합니다. 에픽이라는 별도 개체는 없고, 큰 이슈 아래 서브 이슈를 두는 방식입니다.

### 1-2. 이슈 만들기

**Issues > New issue**. 5장의 템플릿이 있으면 먼저 "어떤 종류의 이슈인가"를 고르는 화면이 나오고, 없으면 바로 빈 폼입니다.

<img src="images/github_issue_new_form.png" alt="New issue 폼" width="720">

| 항목 | 무엇을 적나 |
|---|---|
| **Title** | 한 줄 요약. "로그인 버튼이 모바일에서 안 눌림"처럼 현상을 구체적으로 |
| **Description** | 재현 방법, 기대 동작, 스크린샷(이미지·파일은 입력창에 드래그 앤 드롭). 마크다운 지원. `- [ ]`로 태스크 리스트 |
| **Assignees** | 담당자. 최대 10명. 2025년 9월부터 Free 비공개 저장소에서도 여러 명 지정 가능 |
| **Labels** | 분류 태그. 2장 |
| **Projects** | 어느 Projects 보드에 올릴지. 3장 |
| **Milestone** | 어느 릴리스·스프린트에 넣을지. 2장 |
| **Type** (조직 저장소) | Bug / Feature / Task 같은 이슈 타입. 1-3 |
| **Development** | 연결된 브랜치·PR. 만들 때는 비어 있고 4장에서 채워짐 |

이슈는 **Read 권한만 있어도 만들 수 있고**, 공개 저장소라면 로그인한 누구나 만들 수 있습니다. 그래서 사용자가 버그를 발견하면 이슈로 신고하고, 개발자에게는 이슈 목록이 곧 백로그가 됩니다. 터미널에서는 `gh issue create --title "..." --label bug`, 목록은 `gh issue list`입니다.

### 1-3. 이슈에서 할 수 있는 일

- **코멘트와 멘션**: `@hong`으로 사람을, `@acme-corp/backend`로 팀을 멘션하면 알림이 갑니다. 코멘트에 👍 같은 **반응(reaction)** 을 남기면 "+1" 댓글이 쌓이지 않습니다. 코멘트 오른쪽 위 **…** 메뉴에 Quote reply, 링크 복사, 숨기기가 있습니다.
- **참조(자동 링크)**: 본문이나 코멘트에 `#12`, 다른 저장소는 `acme-corp/api-server#7`, 커밋 SHA, 이슈·PR URL을 적으면 링크가 되고, 상대 이슈의 타임라인에 "mentioned this issue"가 남습니다. 동사 없는 `#12`는 연결만 되고 닫지는 않습니다(4-3).
- **태스크 리스트**: `- [ ] 항목`을 적으면 체크박스가 되고, 목록에 진행률(`2 of 5`)이 표시됩니다. 항목 오른쪽의 아이콘으로 그 줄을 **서브 이슈로 변환**할 수 있습니다.
- **서브 이슈(Sub-issues)**: 이슈 아래 **Create sub-issue** 또는 드롭다운의 **Add existing issue**로 하위 이슈를 둡니다. 부모 하나에 최대 100개, 8단계까지 중첩되고, 부모 이슈와 Projects에 진행률이 보입니다. GitLab의 이슈–태스크, 에픽–이슈 관계를 이것 하나로 표현합니다. 모든 요금제에서 됩니다.
- **이슈 타입(Issue types)**: 조직 단위의 분류입니다. 조직 **Settings > Planning > Issue types**에 기본으로 Task, Bug, Feature가 있고 최대 25개까지 만듭니다. 조직의 모든 저장소에서 같은 타입을 쓰므로 라벨보다 일관됩니다. 개인 저장소에는 없습니다.
- **이슈 필드(Issue fields)**: 조직 **Settings > Planning > Issue fields**. Priority, Effort, Start date, Target date가 기본으로 있고, 단일·다중 선택과 날짜 필드를 추가합니다. 2026년 7월에 정식 출시된 기능으로, "우선순위를 라벨로 흉내 내던" 일을 대신합니다.
- **사이드바 아래쪽 액션**: **Pin issue**(저장소당 3개까지 목록 맨 위에 고정), **Lock conversation**(코멘트 잠금), **Transfer issue**(같은 소유자의 다른 저장소로 이동), **Convert to discussion**, **Delete issue**.
- **중복 표시**: 코멘트에 `Duplicate of #7`이라고 적으면(Write 이상) 타임라인에 중복으로 표시되고, 잘못 표시했으면 그 타임라인 항목의 **Undo**로 되돌립니다.
- **닫기**: **Close issue** 버튼의 화살표에서 이유를 고릅니다. **Completed**(끝냄) 또는 **Not planned**(하지 않기로 함). 닫힌 이슈는 검색에서 `is:closed reason:"not planned"`로 구분됩니다.
- **키보드 단축키**: 어느 화면에서든 `?`를 누르면 그 화면의 단축키 목록이 뜹니다.

> **GitLab의 Quick actions(`/assign`, `/label`)는 GitHub에 없습니다.** 코멘트 입력창의 `/`는 마크다운 조각을 넣는 슬래시 명령(`/table`, `/details`, `/code`, `/tasklist`)이고 필드를 바꾸지는 않습니다. 필드는 오른쪽 사이드바에서 클릭하거나, 터미널에서 `gh issue edit 12 --add-label bug --milestone v1.0 --add-assignee hong`으로 바꿉니다.

## 2. 라벨과 마일스톤

### 2-1. 라벨: 이슈를 분류하는 색깔 태그

**Issues > Labels > New label**. 이름, 설명, 색(🔄 버튼으로 무작위 색)을 정합니다. 라벨은 **저장소 단위**입니다. GitLab의 그룹 라벨처럼 조직 전체가 공유하는 라벨은 없고, 대신 조직 **Settings > Repository > Repository defaults > Repository labels**에서 **새로 만드는 저장소에 자동으로 들어갈 기본 라벨**을 정합니다(기존 저장소에는 적용되지 않음).

<img src="images/github_labels_default.png" alt="Issues 탭의 Labels 진입 버튼" width="720">

새 저장소에는 기본 라벨 10개가 미리 들어 있습니다.

| 라벨 | 뜻 |
|---|---|
| `bug` | 잘못된 동작 |
| `documentation` | 문서 보강 필요 |
| `duplicate` | 다른 이슈와 중복 |
| `enhancement` | 새 기능·개선 요청 |
| `good first issue` | 처음 기여하는 사람에게 적당한 일. 오픈 소스에서 중요 |
| `help wanted` | 유지관리자가 도움을 구함 |
| `invalid` | 더 이상 유효하지 않음 |
| `question` | 정보가 더 필요함 |
| `wontfix` | 고치지 않기로 함 |
| `accessibility` | 접근성 장벽 |

여기서 시작해 팀에 맞게 다듬습니다. 다른 저장소의 라벨 세트를 통째로 가져오려면 `gh label clone acme-corp/api-server`가 편합니다.

**흔한 라벨 체계 예**

| 축 | 라벨 예 | 용도 |
|---|---|---|
| 종류 | `bug`, `enhancement`, `documentation`, `chore` | 무엇인가 |
| 우선순위 | `priority: high`, `priority: low` | 얼마나 급한가 |
| 상태 | `status: in progress`, `status: needs review` | 어디까지 왔나 |
| 영역 | `area: backend`, `area: frontend` | 어느 팀 |

GitLab의 Scoped label(`status::doing`을 붙이면 `status::todo`가 자동으로 떨어지는 것)에 해당하는 기능은 GitHub에 **없습니다.** `접두어: 값` 형태는 사람이 지키는 관례일 뿐입니다. 그래서 GitHub에서는 **상태·우선순위처럼 "하나만 골라야 하는" 값은 라벨보다 Projects의 Status 필드(3장)나 이슈 필드(1-3)에 두고, 라벨은 종류·영역 같은 "여러 개 붙을 수 있는" 분류에** 쓰는 것이 자연스럽습니다.

### 2-2. 마일스톤: 이슈를 시간 축으로 묶기

**Issues > Milestones > New milestone**. 제목(`v1.0`, `Sprint 12`), 기한(Due date), 설명.

<img src="images/github_milestone_progress.png" alt="마일스톤 진행률" width="640">

마일스톤에 이슈와 PR을 넣으면 마일스톤 페이지에 **진행률(닫힌 항목 / 전체, %)** 이 막대로 표시되고, 기한을 넘기면 빨갛게 "Past due"가 붙습니다. 이슈 하나에 마일스톤은 하나만 달립니다. 이슈 화면의 Milestone 피커에서 새 마일스톤을 바로 만들 수도 있습니다. 마일스톤도 **저장소 단위**라서, 여러 저장소를 한 릴리스로 묶어 보려면 3장의 Projects(Iteration 필드나 Roadmap 뷰)를 씁니다. GitLab의 그룹 마일스톤·번다운 차트에 해당하는 것이 이쪽입니다.

> **라벨 vs 마일스톤.** 라벨은 "어떤 종류·영역인가"(여러 개 가능), 마일스톤은 "언제 끝내는가"(하나만). **라벨은 형용사, 마일스톤은 날짜.** GitLab 강의와 같은 원칙입니다.

## 3. Projects 보드

### 3-1. 새 Projects: 표, 보드, 로드맵

GitLab의 Issue boards는 프로젝트 **안**에 있지만, GitHub의 **Projects**는 저장소 **밖**에 있습니다. 개인 계정 또는 조직이 소유하고, 여러 저장소의 이슈·PR을 한 보드에 담습니다. 만들기는 조직(또는 내 프로필) **Projects > New project**, 저장소에서는 **Projects 탭 > Link a project**로 이미 있는 것을 연결합니다. 만들 때 Team backlog, Kanban, Bug tracker, Feature release 같은 템플릿을 고를 수 있습니다.

<img src="images/github_project_board.png" alt="Projects 보드 뷰" width="720">

한 프로젝트 안에 **뷰(view)** 를 여러 개 저장합니다. 뷰마다 레이아웃·필터·그룹·정렬이 다릅니다.

| 레이아웃 | 언제 |
|---|---|
| **Table** | 스프레드시트처럼 여러 필드를 한눈에. 정렬·그룹·필터 |
| **Board** | 칸반. 어떤 필드(기본 Status)의 값이 열이 됨 |
| **Roadmap** | 날짜·Iteration 필드를 가로축으로 놓은 타임라인 |

항목마다 **필드**가 붙습니다. 기본 필드(Title, Assignees, Status, Labels, Milestone, Repository, Linked pull requests, Reviewers)에 **커스텀 필드**를 최대 50개까지 더합니다. Text, Number, Date, **Single select**(Priority: High/Medium/Low 같은 것), **Iteration**(2주 단위 스프린트를 자동으로 이어 만드는 필드)이 있습니다.

핵심 동작은 이것입니다. **Board에서 카드를 다른 열로 끌면 그 필드(Status) 값이 바뀝니다.** GitLab 보드가 라벨을 바꾸는 것과 달리 라벨은 그대로이고, 프로젝트 안의 필드 값만 바뀝니다. Status는 이슈 자체의 속성이 아니라 "이 프로젝트에서의" 상태라서, 같은 이슈가 두 프로젝트에 들어 있으면 Status도 둘입니다.

### 3-2. 자동화: Workflows

프로젝트 오른쪽 위 **… > Workflows**. 켜고 끄는 내장 자동화입니다.

| 워크플로 | 하는 일 | 기본 |
|---|---|---|
| **Item closed** | 이슈·PR이 닫히면 Status를 **Done**으로 | 켜짐 |
| **Pull request merged** | PR이 병합되면 Status를 **Done**으로 | 켜짐 |
| **Item added to project** | 프로젝트에 추가되면 Status를 Todo로 | 꺼짐 |
| **Item reopened** | 다시 열리면 Status를 Todo로 | 꺼짐 |
| **Code changes requested / Code review approved** | 리뷰 결과에 따라 Status 변경 | 꺼짐 |
| **Auto-close issue** | Status가 Done이 되면 이슈를 닫음 | 꺼짐 |
| **Auto-add to project** | 지정한 저장소에서 필터(`is:issue label:bug`)에 맞는 항목이 생기면 자동으로 추가. 프로젝트당 **Free 1개, Pro·Team 5개, Enterprise 20개** | 꺼짐 |
| **Auto-archive items** | 조건(예: 닫힌 지 2주)에 맞는 항목을 보관 | 꺼짐 |

"이슈를 만들면 보드에 자동으로 올라오고(Auto-add), PR을 병합하면 Done으로 가고(PR merged), 닫으면 보관된다(Auto-archive)"까지 켜 두면 사람이 카드를 옮길 일이 거의 없습니다. 이보다 복잡한 자동화는 4부의 GitHub Actions로 합니다.

**Insights**(프로젝트 오른쪽 위 차트 아이콘)는 현재 상태 차트(열별 개수 등)를 그립니다. 시간에 따른 변화(번다운)를 보는 **이력 차트는 [Team] 이상**입니다.

### 3-3. 저장소 Projects 탭과 권한

저장소 **Projects** 탭에는 이 저장소에 **연결된(linked)** 프로젝트가 나옵니다. 이슈 사이드바의 **Projects**에서 프로젝트를 고르면 그 항목이 보드에 추가되고, 같은 자리에서 Status를 바로 지정합니다. 조직 프로젝트는 **가시성**(Private / Public)과 **권한**(Read / Write / Admin)을 따로 가지며, 저장소 권한과 별개입니다. "이슈는 보이는데 보드가 안 보인다"면 프로젝트 권한 문제입니다.

### 3-4. GitLab Issue boards와의 차이

| | GitLab Issue boards | GitHub Projects |
|---|---|---|
| 위치 | 프로젝트·그룹 안 | 저장소 밖(사용자·조직 소유). 여러 저장소를 한 보드에 |
| 열의 기준 | 라벨(Assignee·Milestone·Iteration 열은 [Premium]) | 아무 단일 선택 필드(기본 Status). Labels·Assignees·Milestone·Repository로 그룹도 가능 |
| 드래그의 효과 | 라벨 변경 | 필드 값 변경 (라벨 불변) |
| 뷰 | 보드 | Table·Board·Roadmap, 뷰 여러 개 저장 |
| 요금제 | 열 타입·WIP 제한 [Premium] | 기능 전부 Free. Auto-add 개수와 이력 차트만 제한 |

Free에서도 "Status 필드 + Board 뷰 + Auto-add 1개"로 팀 칸반은 충분히 돌아갑니다.

## 4. 이슈에서 브랜치와 PR 만들기

여기가 **이슈와 코드가 연결되는 지점**입니다.

### 4-1. Development 섹션의 Create a branch

이슈 화면 오른쪽 사이드바 **Development > Create a branch**를 누릅니다.

<img src="images/github_issue_create_branch.png" alt="Development > Create a branch" width="360">

| 항목 | 기본값 | 요령 |
|---|---|---|
| **Branch name** | `12-로그인-버튼이-모바일에서-안-눌림` (이슈 번호 + 제목) | 한글 제목은 그대로 들어가므로 **영문으로 고쳐 씁니다.** 예: `12-fix-login-button`. 번호는 남겨 두세요 |
| **Repository destination** | 현재 저장소 | 다른 저장소에 브랜치를 만들 수도 있음 |
| **Branch source** | 기본 브랜치(`main`) | 다른 브랜치에서 갈라 낼 때 변경 |
| **What's next?** | Checkout locally | GitHub Desktop으로 열기도 가능 |

**Create branch**를 누르면 원격에 브랜치가 생기고, 로컬에서 받아 오는 명령 두 줄(`git fetch origin`, `git checkout 12-fix-login-button`)이 담긴 모달이 뜹니다. 브랜치는 Development 섹션에 이슈와 **연결된 브랜치**로 표시됩니다.

GitLab의 **Create merge request and branch** 버튼과 대응하지만, 차이가 하나 있습니다. GitHub는 여기서 **브랜치만** 만들고, PR은 커밋을 push한 뒤 따로 엽니다(3부). Draft PR이 자동으로 열리지는 않습니다.

터미널에서는 `gh issue develop`이 같은 일을 합니다.

```bash
$ gh issue develop 12 --checkout --name 12-fix-login-button
github.com/<내아이디>/github-practice/tree/12-fix-login-button
```

### 4-2. 로컬에서 작업하기

```bash
$ git fetch origin
$ git switch 12-fix-login-button      # 원격에 있는 브랜치라 추적 브랜치가 자동으로 생김
# ... 수정, add, commit ...
$ git push
```

push하면 저장소 Code 탭 위에 "**12-fix-login-button** had recent pushes" 배너와 **Compare & pull request** 버튼이 나타납니다. PR을 여는 절차는 3부에서 하고, 여기서는 **연결된 브랜치에서 만든 PR은 Development 섹션에 자동으로 연결되며, 그 PR이 기본 브랜치에 병합되면 이슈가 자동으로 닫힌다**는 것만 기억해 두세요.

### 4-3. 이슈 자동 종료: Closes #12

PR 본문이나 커밋 메시지에 **`Closes #12`** 라고 적으면, 그 PR이 **기본 브랜치에 병합될 때 이슈 12가 자동으로 닫힙니다.** 인식되는 낱말은 아래 아홉 개이고, 대소문자를 가리지 않으며 뒤에 콜론을 붙여도 됩니다.

| 계열 | 낱말 |
|---|---|
| close | `close`, `closes`, `closed` |
| fix | `fix`, `fixes`, `fixed` |
| resolve | `resolve`, `resolves`, `resolved` |

GitLab에서 되던 `Implements #12`는 GitHub에서는 **닫지 않습니다.** 여러 이슈는 낱말을 매번 반복해 `Closes #12, closes #15`, 다른 저장소의 이슈는 `Fixes acme-corp/api-server#7`(그 저장소에 Write 권한이 있어야 닫힘)로 씁니다.

```bash
$ git commit -m "모바일에서 로그인 버튼 터치 영역 확대

Closes #12"
```

<img src="images/github_pr_linked_issue.png" alt="PR 사이드바 Development" width="300">

알아 둘 규칙 세 가지입니다.

- **기본 브랜치로 향하는 PR에서만** 동작합니다. `develop`으로 병합되는 PR의 `Closes`는 무시됩니다.
- 커밋 메시지의 키워드도 그 커밋이 기본 브랜치에 들어갈 때 이슈를 닫지만, PR 화면에는 "연결된 PR"로 표시되지 않습니다. **PR 본문에 적는 것**을 습관으로 삼으세요. 5장의 PR 템플릿에 `Closes #` 줄을 넣어 두면 빠뜨리지 않습니다.
- 키워드 없이 연결하려면 PR 사이드바 **Development**에서 이슈를 고릅니다(PR 하나에 10개까지). 이렇게 수동 연결한 이슈도 병합 시 닫힙니다. 반대로 `#12`만 적은 것은 링크일 뿐이라 닫히지 않습니다.

## 5. 템플릿과 이슈 폼

팀원마다 이슈를 제멋대로 쓰면 재현 방법이 빠지고 리뷰어가 매번 되묻습니다. GitLab의 Description templates에 해당하는 것이 GitHub의 **이슈 템플릿·이슈 폼·PR 템플릿**입니다.

### 5-1. 두 가지 방식과 파일 위치

| | 마크다운 템플릿 | 이슈 폼(Issue forms) |
|---|---|---|
| 파일 | `.github/ISSUE_TEMPLATE/이름.md` | `.github/ISSUE_TEMPLATE/이름.yml` |
| 모양 | 본문이 미리 채워진 자유 입력 | 항목별 입력칸·드롭다운·체크박스 |
| 필수 항목 | 못 강제함 | `validations: required: true`로 강제 |
| 권장 | 간단한 양식 | 버그 신고처럼 빠뜨리면 안 되는 정보가 있을 때 |

두 방식을 섞어 써도 됩니다. 파일은 **기본 브랜치**에 있어야 하고, 파일명 앞에 `01-`, `02-`를 붙이면 선택 화면의 순서가 됩니다. 옛 방식인 저장소 루트의 단일 `ISSUE_TEMPLATE.md`는 2025년 3월에 퇴역했습니다. 마크다운 템플릿은 **Settings > General > Features > Issues > Set up templates** 버튼으로 화면에서 만들 수도 있고, 폼은 파일을 직접 씁니다.

```
.github/
├── ISSUE_TEMPLATE/
│   ├── 01-bug.yml          ← 이슈 폼
│   ├── 02-feature.md       ← 마크다운 템플릿
│   └── config.yml          ← 선택 화면 설정
└── pull_request_template.md
```

### 5-2. 마크다운 템플릿

`.github/ISSUE_TEMPLATE/02-feature.md`:

```markdown
---
name: 기능 요청
about: 새 기능이나 개선을 제안합니다
title: "[기능] "
labels: enhancement
assignees: ''
---

## 무엇이 필요한가

## 왜 필요한가

## 대안으로 생각한 것
```

맨 위 `---` 사이가 front matter입니다. GitLab 템플릿에서 `/label ~bug` quick action으로 하던 일을 여기서는 `labels:`로 합니다. 조직 저장소라면 `type: Feature`로 이슈 타입도 지정할 수 있습니다.

### 5-3. 이슈 폼(YAML)

`.github/ISSUE_TEMPLATE/01-bug.yml`. 버그 신고 폼 완성본입니다.

```yaml
name: 버그 신고
description: 잘못 동작하는 부분을 알려 주세요
title: "[버그] "
labels: ["bug"]
body:
  - type: markdown
    attributes:
      value: "재현 방법이 자세할수록 빨리 고칩니다."
  - type: input
    id: version
    attributes:
      label: 버전
      description: 문제가 난 앱 버전 또는 커밋
      placeholder: "v1.0.3"
    validations:
      required: true
  - type: dropdown
    id: browser
    attributes:
      label: 브라우저
      multiple: true
      options:
        - Chrome
        - Safari
        - Firefox
        - 기타
    validations:
      required: true
  - type: textarea
    id: steps
    attributes:
      label: 재현 방법
      value: |
        1.
        2.
    validations:
      required: true
  - type: textarea
    id: expected
    attributes:
      label: 기대 동작
  - type: textarea
    id: logs
    attributes:
      label: 로그
      description: 붙여 넣으면 자동으로 코드 블록이 됩니다
      render: shell
  - type: checkboxes
    id: checks
    attributes:
      label: 확인
      options:
        - label: 기존 이슈를 검색했습니다
          required: true
```

| `type` | 무엇 | 자주 쓰는 속성 |
|---|---|---|
| `markdown` | 안내 문구(제출되지 않음) | `value` |
| `input` | 한 줄 입력 | `label`, `description`, `placeholder`, `value` |
| `textarea` | 여러 줄 입력 | `render: shell`을 주면 코드 블록으로 감싸짐 |
| `dropdown` | 선택 | `options`, `multiple`, `default` |
| `checkboxes` | 체크박스 | `options[].label`, `options[].required` |

`name`, `description`, `body`는 필수이고, `title`·`labels`·`assignees`·`projects`(`acme-corp/3` 형식)·`type`은 선택입니다. 제출하면 항목들이 `### 라벨` 제목이 달린 마크다운 본문으로 저장되므로, 이후에는 일반 이슈와 똑같이 다룹니다. 이슈 폼은 공개·비공개 저장소 모두에서 되고, 비공개 저장소의 필수 항목 검증은 2025년 2월부터 됩니다(문서상 아직 "public preview" 표기).

### 5-4. config.yml과 PR 템플릿

`.github/ISSUE_TEMPLATE/config.yml`은 템플릿 선택 화면을 조정합니다.

```yaml
blank_issues_enabled: false          # 템플릿 없는 빈 이슈 금지 (Write 이상은 여전히 가능)
contact_links:
  - name: 사용법 질문
    url: https://github.com/<내아이디>/github-practice/discussions
    about: 질문은 Discussions에 올려 주세요
```

<img src="images/github_issue_template_chooser.png" alt="이슈 템플릿 선택 화면" width="640">

템플릿이 하나뿐이고 빈 이슈를 막아 두면 선택 화면을 건너뛰고 바로 그 템플릿이 열립니다. GitLab의 `Default.md` 자동 선택에 해당합니다.

PR 템플릿은 `.github/pull_request_template.md` 한 파일입니다(저장소 루트나 `docs/`에 두어도 인식). PR을 열 때 본문에 자동으로 채워집니다.

```markdown
## 무엇을 바꿨나

## 왜 바꿨나
Closes #

## 확인 방법
- [ ] 로컬 테스트 통과
- [ ] 문서 업데이트
```

여러 PR 템플릿이 필요하면 `.github/PULL_REQUEST_TEMPLATE/` 폴더에 넣고 PR 생성 URL 뒤에 `?template=hotfix.md`를 붙여 고릅니다. 이슈처럼 선택 화면은 없습니다.

## 6. 브랜치 보호와 Rulesets

### 6-1. 기본 브랜치는 보호되어 있지 않다

1부에서 확인했듯 GitLab은 `main`을 자동으로 보호하지만 **GitHub는 하지 않습니다.** 새 저장소에서는 Write 권한자 누구나 `main`에 직접 push하고, force push로 이력을 덮어쓰고, 브랜치를 지울 수도 있습니다. 팀 저장소를 만들었다면 **이 장을 먼저 하고 나서** 팀원을 초대하세요.

### 6-2. 두 가지 방법: Branch protection rules와 Rulesets

| | Branch protection rules (고전) | **Rulesets** (권장) |
|---|---|---|
| 경로 | **Settings > Branches > Add classic branch protection rule** | **Settings > Rules > Rulesets > New ruleset** |
| 대상 | 브랜치 패턴 하나 | 브랜치·태그 패턴 여러 개를 한 규칙에. 기본 브랜치·모든 브랜치 지정 가능 |
| 겹칠 때 | 규칙 하나만 적용(어느 것인지 알기 어려움) | 해당하는 규칙 **전부** 적용, 충돌하면 더 엄격한 쪽 |
| 범위 | 저장소 | 저장소 + **조직 수준** [Team](조직의 모든 저장소에 한 번에) |
| 예외 | 관리자 예외 켬/끔 | **Bypass list**: 역할·팀·앱 단위로, "항상" 또는 "PR에서만" |
| 시험 운행 | 없음 | **Evaluate** 상태로 켜면 막지는 않고 **Rule Insights**에 걸렸을 행동만 기록 |
| 태그·push | 태그는 별도 화면(퇴역) | 태그 규칙, push 규칙(파일 경로·확장자·크기 제한 [Team], 비공개·내부 저장소) |
| 재사용 | 없음 | JSON **Import / Export**. `github/ruleset-recipes`에 예제 모음 |

GitLab의 Branch rules에 해당하는 것이 Rulesets입니다. 2026년 8월부터 고전 규칙 옆에 **Convert to ruleset** 버튼이 있어 기존 규칙을 옮길 수 있습니다. 새로 만드는 저장소는 Rulesets로 시작하세요. 저장소당 75개까지 둘 수 있지만, 보통 `main`용 하나와 `release/*`용 하나면 충분합니다.

<img src="images/github_ruleset_new.png" alt="Rulesets와 New ruleset 메뉴" width="720">

### 6-3. 팀에서 권장하는 설정

**Settings > Rules > Rulesets > New ruleset > New branch ruleset**에서 다음 순서로 채웁니다.

1. **Ruleset Name**: `protect-main`
2. **Enforcement status**: **Active** (처음엔 Evaluate로 며칠 지켜봐도 좋습니다)
3. **Bypass list**: 비워 둡니다. Rulesets는 **관리자에게도 적용**되므로, 비상시 관리자만 건너뛰게 하려면 Repository admin을 "For pull requests only"로 넣습니다.
4. **Target branches > Add target > Include default branch**
5. **Rules**:

| 규칙 | 설정 | 이유 |
|---|---|---|
| **Restrict deletions** | 켬 (기본) | `main`을 지울 수 없게 |
| **Require a pull request before merging** | 켬. **Required approvals: 1**, **Dismiss stale pull request approvals when new commits are pushed** 켬, **Require conversation resolution before merging** 켬, **Require review from Code Owners**는 3부에서 CODEOWNERS 파일을 만든 뒤 켬 | **직접 push 차단.** 모든 변경이 PR과 리뷰를 거침. 승인 후 새 커밋이 오면 승인 무효 |
| **Require status checks to pass** | 켬. 4부에서 워크플로를 만든 뒤 **Add checks**에 잡 이름 `test`를 추가(PR 화면에는 `CI / test`로 표시). **Require branches to be up to date before merging**은 선택 | 테스트 실패한 코드가 `main`에 못 들어가게 |
| **Block force pushes** | 켬 (기본) | 이력 덮어쓰기 금지 |
| **Require linear history** | 선택 | 스쿼시·리베이스 병합만 쓰는 팀 |
| **Require signed commits** | 선택 | 서명 안 된 커밋 거절 |
| **Restrict updates** | **끔** | 켜면 PR 병합까지 bypass 대상만 가능해져 팀 전체가 막힘 |

GitLab 설정과 대응시키면 이렇습니다. GitLab의 "Allowed to push and merge: **No one**"이 GitHub의 **Require a pull request before merging**입니다. GitLab의 "Allowed to merge: **Maintainers**"에 해당하는 "병합할 수 있는 역할 제한"은 GitHub에 **없습니다.** Write 권한자는 조건을 만족한 PR을 누구나 병합할 수 있고, 대신 **승인 수·Code Owners·상태 검사**로 통제합니다. 리뷰 문화가 자리 잡은 팀에는 이쪽이 병목이 적습니다.

두 번째 규칙으로 `release/*`(Target branches > Include by pattern)에 같은 내용에 승인 2명을 요구하고, 기능 브랜치는 보호하지 않아 개발자가 자유롭게 push·force push하게 둡니다. 설정이 잘 걸렸는지는 `gh ruleset check main`으로 확인할 수 있습니다.

### 6-4. 요금제

브랜치 보호와 Rulesets는 **[공개 또는 유료]** 입니다. Free 계정의 **비공개** 저장소에서는 **Settings > Branches**와 **Rules**에 잠금 표시와 Upgrade 안내가 뜨고 규칙을 만들 수 없습니다. 연습용 `github-practice`는 공개이므로 전부 됩니다. 조직 수준 Rulesets와 push 규칙은 **[Team]** 이상, 여러 조직을 아우르는 Enterprise 규칙은 **[Enterprise]** 입니다.

### 6-5. 태그 보호와 기본 브랜치 변경

- **태그 보호**: 옛 Tag protection rules는 2024년 8월에 Rulesets로 통합되어 사라졌습니다. **Settings > Rules > Rulesets > New ruleset > New tag ruleset**, Target tags에 `v*`, 규칙에 **Restrict creations**·**Restrict updates**·**Restrict deletions**를 켜고, 태그를 만들 사람(릴리스 담당 팀)을 Bypass list에 넣습니다. 6부의 릴리스와 연결됩니다.
- **기본 브랜치 변경**: **Settings > General > Default branch**의 ⇄ 아이콘 → 브랜치 선택 → **Update** → 경고 확인. Admin 권한이 필요하고, 열려 있는 PR의 base는 함께 바뀝니다. 로컬 클론은 `git fetch`, `git remote set-head origin -a`로 따라잡습니다.
- GitLab의 브랜치 이름 템플릿에 해당하는 설정은 없습니다. 4-1의 Create a branch가 항상 `번호-제목`을 제안하고, 팀 규칙은 CONTRIBUTING 문서로 정합니다.

---

## 2부 정리

| 기능 | 경로 | 요점 |
|---|---|---|
| 이슈 | Issues > New issue | 할 일 카드. Read도 생성. 담당자 10명. 서브 이슈(100개, 8단계), 조직은 이슈 타입·이슈 필드 |
| 라벨 | Issues > Labels | 형용사. 저장소 단위, 기본 10개. Scoped label 없음 → 상태는 Projects Status 필드로 |
| 마일스톤 | Issues > Milestones | 날짜. 저장소 단위. 진행률 막대 |
| Projects | 조직·프로필 Projects, 저장소 Projects 탭에 Link | 저장소 밖. Table·Board·Roadmap. 드래그 = **필드 값** 변경. Workflows로 자동화(Auto-add Free 1개) |
| 이슈 → 브랜치 | 이슈 사이드바 Development > Create a branch | `12-fix-login-button`. 브랜치만 만들고 PR은 push 후. `gh issue develop 12 --checkout` |
| 자동 종료 | PR 본문 `Closes #12` | close/fix/resolve 계열 9개. 기본 브랜치 병합 시. `Implements`는 안 됨 |
| 템플릿 | `.github/ISSUE_TEMPLATE/*.md`·`*.yml`, `config.yml`, `.github/pull_request_template.md` | 폼은 `validations: required`. Set up templates 버튼 |
| 브랜치 보호 | **Settings > Rules > Rulesets** (고전은 Settings > Branches) | **기본 보호 없음.** Require a pull request + status checks + Block force pushes. [공개 또는 유료] |

### 2부 연습 문제

1. `github-practice`에 이슈 3개를 만드세요. 하나는 `bug`, 둘은 `enhancement` 라벨을 붙이고 마일스톤 `v1.0`에 넣으세요. **Issues > Milestones**에서 진행률이 `0%`인지 확인하세요.
2. 이슈 하나에 `- [ ]` 항목 세 개를 적고, 그중 하나를 **서브 이슈로 변환**하세요. 부모 이슈에 진행률이 표시되는지 확인하세요.
3. 프로필 **Projects > New project**로 Board 템플릿 프로젝트를 만들고, 저장소 **Projects 탭 > Link a project**로 연결한 뒤 이슈 3개를 추가하세요. 카드를 In Progress 열로 끌어 보고, 이슈 화면에서 **라벨은 바뀌지 않고** Projects 필드의 Status만 바뀌었는지 확인하세요.
4. **… > Workflows**에서 **Auto-add to project**를 켜고 필터를 `is:issue is:open`으로 두세요. 새 이슈를 만들어 보드에 자동으로 올라오는지 확인하세요.
5. `bug` 이슈의 **Development > Create a branch**로 브랜치를 만드세요(이름은 `번호-fix-...`로 고쳐서). 로컬에서 받아 README에 한 줄을 추가하고 push한 뒤, 이슈 화면 Development 섹션에 브랜치가 연결되어 있는지 확인하세요. (PR과 병합은 3부에서)
6. `.github/ISSUE_TEMPLATE/01-bug.yml`을 5-3의 내용으로 만들어 `main`에 push하고, **New issue**를 눌러 폼이 뜨는지, 필수 항목을 비우면 제출이 막히는지 확인하세요.
7. **Settings > Rules > Rulesets**에서 `protect-main` 규칙을 6-3대로 만드세요. 로컬에서 `main`에 직접 커밋해 push를 시도하고 거절 메시지를 읽어 보세요. 그다음 **Enforcement status**를 Evaluate로 바꾸고 다시 push한 뒤 **Rule Insights**에 기록이 남는지 보세요. 끝나면 다시 Active로 돌려 두세요.
8. 태그 규칙 `v*`를 만들고, 로컬에서 `git tag v0.0.1 && git push origin v0.0.1`을 시도해 막히는지 확인하세요. 그다음 자신을 Bypass list에 넣고 다시 시도하세요.

---
---

# 3부. Pull Request와 코드 리뷰

> 2부에서 만든 브랜치 `12-fix-login-button`을 이어서 사용합니다. 이 부는 GitHub 협업의 **심장**입니다. 2부 6장의 규칙을 켜 두면 코드가 `main`에 들어가는 유일한 문이 PR이 되기 때문입니다. GitLab의 머지 리퀘스트(MR)와 같은 것이고, 화면 배치와 버튼 이름만 다릅니다.

## 1. Pull Request란

### 1-1. 정의

**Pull Request(PR)** 는 "이 브랜치를 저 브랜치(보통 `main`)에 합쳐 주세요"라는 요청이자, 그 요청을 놓고 **코드를 읽고, 의견을 나누고, 자동 검사를 돌리고, 승인하고, 병합하는 작업 공간**입니다. GitLab의 머지 리퀘스트와 같은 것입니다.

이름이 "merge"가 아니라 "pull"인 것은 오픈 소스 시절의 흔적입니다. 기여자가 자기 포크에 push한 뒤 원본 관리자에게 "내 브랜치를 **끌어와(pull)** 주세요"라고 요청했기 때문입니다. 지금은 같은 저장소의 브랜치 사이에서도 같은 이름을 씁니다.

Git 기초 강의에서 `git merge`는 내 컴퓨터에서 조용히 일어났습니다. PR은 그 병합을 **팀 앞에서, 기록을 남기며, 조건을 걸어서** 하는 것입니다.

### 1-2. PR의 생애

```
  브랜치 push ──▶ PR 열기 ──▶ Actions 실행 ──▶ 리뷰·수정 반복 ──▶ 승인 ──▶ 병합 ──▶ 브랜치 삭제
  (Write)         (Draft →      (4부. 커밋 옆      (코멘트, 제안,      (Approve)   (Merge 버튼      (자동 설정 가능)
                   Ready)        ✓ 또는 ✗)         새 커밋 push)                    또는 auto-merge)  이슈 #12 자동 종료
```

PR 하나에 **한 가지 일**만 담으세요. 이슈 하나 = 브랜치 하나 = PR 하나가 기본 단위입니다. 300줄짜리 PR은 리뷰가 되지만 3,000줄짜리는 아무도 제대로 읽지 못합니다.

## 2. PR 만들기

### 2-1. 세 가지 방법

| 방법 | 절차 | 언제 |
|---|---|---|
| **push 직후 배너** | 브랜치를 push하고 저장소 화면을 열면 상단에 노란 배너 "`12-fix-login-button` had recent pushes"와 **Compare & pull request** 버튼이 나타남 | 가장 흔한 방법. **권장** |
| **Pull requests 탭** | **Pull requests > New pull request** → **base**(합쳐질 곳, `main`) ← **compare**(내 브랜치) 선택 → **Create pull request** | 배너를 놓쳤을 때, 포크에서 원본으로 보낼 때 |
| **gh** | `gh pr create`(대화형), `--fill`, `--web` | 터미널에서 바로 |

터미널의 push 출력에도 링크가 찍힙니다.

```bash
$ git push -u origin 12-fix-login-button
...
remote: Create a pull request for '12-fix-login-button' on GitHub by visiting:
remote:      https://github.com/<내아이디>/github-practice/pull/new/12-fix-login-button

$ gh pr create --fill            # 제목·본문을 커밋 메시지로 채워 바로 생성
$ gh pr create --web             # 브라우저에서 작성 폼 열기
$ gh pr create --draft --base main --reviewer kim --title "로그인 버튼 모바일 터치 영역 수정" --body "Closes #12"
```

GitLab의 "이슈에서 Create merge request" 버튼에 해당하는 것은 2부 4장의 **Create a branch**입니다. GitHub는 이슈에서 브랜치만 만들고, PR은 첫 push 뒤에 엽니다. push 옵션 `-o merge_request.create`에 해당하는 것은 `gh pr create`입니다.

<img src="images/github_pr_compare_banner.png" alt="Compare & pull request 배너" width="720">

### 2-2. PR 작성 폼

| 항목 | 요령 |
|---|---|
| **base ← compare** | 폼 맨 위. base는 `main`, compare는 내 브랜치. 옆에 "Able to merge" 초록이면 충돌 없음 |
| **Title** | 커밋이 하나면 그 커밋 제목이 자동으로 들어감. 무엇을 하는 변경인지 한 줄 |
| **Description** | 2부 5장의 PR 템플릿이 있으면 자동으로 채워짐. 왜 바꿨는지, 어떻게 확인하는지, 그리고 **`Closes #12`** |
| **Reviewers** | 코드를 읽어 줄 사람 또는 팀. 지정하면 그 사람의 알림 Inbox에 리뷰 요청이 들어감 |
| **Assignees** | PR을 책임지는 사람. 보통 작성자 자신("assign yourself") |
| **Labels / Projects / Milestone** | 이슈와 같게 |
| **Development** | 연결된 이슈. 본문의 `Closes #12`로 자동 연결되고, 톱니를 눌러 수동으로 골라 연결할 수도 있음 |
| **Create pull request ▾** | 드롭다운을 열면 **Create draft pull request** 선택 가능 |

폼 아래에는 이 PR에 들어갈 커밋 목록과 diff가 미리 보입니다. 리뷰어보다 먼저 자기가 한 번 읽어 보세요(셀프 리뷰).

### 2-3. Draft: 아직 리뷰하지 마세요

**Create draft pull request**로 열면 PR은 열려 있지만 **병합 버튼이 잠기고**, Code Owners(5장)에게 리뷰가 자동 요청되지 않습니다. "Actions는 돌려 보고 싶지만 리뷰는 아직", "진행 상황을 공유하고 싶다"일 때 씁니다.

GitLab은 제목 앞의 `Draft:` 글자로 판단했지만, GitHub는 **상태**로 구분합니다. 제목에 `WIP`를 써도 병합은 막히지 않으니 꼭 Draft로 만드세요. 준비가 되면 PR 화면 병합 박스의 **Ready for review** 버튼 또는 `gh pr ready 15`. 되돌리려면 사이드바 Reviewers 옆 **Convert to draft** 또는 `gh pr ready 15 --undo`.

<img src="images/github_pr_draft_ready_for_review.png" alt="Draft PR의 Ready for review" width="640">

요금제: Draft PR은 공개 저장소에서는 모든 요금제에서 무료입니다. **비공개 저장소는 [Team] 이상**입니다(Pro도 비공개 저장소에서는 불가).

## 3. PR 화면 읽기

PR 페이지는 네 개의 탭으로 구성됩니다.

| 탭 | 내용 | GitLab 대응 |
|---|---|---|
| **Conversation** | 설명, 타임라인(커밋·리뷰·코멘트·라벨 변경), 맨 아래 **병합 박스**. 대부분의 시간을 여기서 보냄 | Overview |
| **Commits** | 이 PR에 포함된 커밋 목록(오래된 것이 위) | Commits |
| **Checks** | 이 PR에서 실행된 Actions와 외부 검사 결과. 4부 | Pipelines |
| **Files changed** | **diff.** 파일별 변경 내용. 리뷰는 여기서 | Changes |

오른쪽 사이드바에는 Reviewers, Assignees, Labels, Projects, Milestone, Development(연결된 이슈), Notifications, 참여자가 있고, 맨 아래에 이 브랜치를 로컬로 받는 `gh pr checkout 15` 안내가 있습니다.

### 3-1. 병합 박스

Conversation 탭 **맨 아래**의 큼직한 박스가 **병합 박스(merge box)** 입니다. GitLab의 병합 위젯이 상단에 있는 것과 달리 타임라인 아래에 있습니다. 여기에 "지금 병합할 수 있는가, 없다면 왜"가 모두 표시됩니다.

<img src="images/github_pr_merge_box.png" alt="병합 박스" width="720">

| 줄 | 초록 ✓ | 빨강 ✗ / 노랑 ● |
|---|---|---|
| **리뷰** | "Changes approved" — 필수 승인 충족 | "Review required" — 승인 부족. "Changes requested" — 변경 요청이 걸려 있음 |
| **검사** | "All checks have passed" — Actions 등 모든 검사 성공 | "Some checks were not successful" / "Some checks haven't completed yet". 필수 검사(`CI / test`)가 실패면 병합 불가 |
| **충돌** | "This branch has no conflicts with the base branch" | "This branch has conflicts that must be resolved" → **Resolve conflicts** 버튼(7장) |
| **규칙** | 2부 6장의 규칙을 모두 충족 | "Merging is blocked"와 이유 목록. Bypass 권한이 있으면 우회 체크박스가 보임 |
| **버튼** | **Merge pull request ▾**(방식 선택) 또는 **Merge when ready**(merge queue, 6장) | 회색으로 잠김. 대신 **Enable auto-merge** 버튼(6장) |

박스 안에 **Update branch** 버튼이 보이면 `main`이 내 브랜치보다 앞서 간 상태입니다. 규칙에서 "Require branches to be up to date before merging"을 켰다면 이 버튼을 눌러 따라잡아야 병합할 수 있습니다(7장).

### 3-2. Files changed 탭

<img src="images/github_pr_files_changed.png" alt="Files changed 탭" width="640">

- **Unified / Split**: 오른쪽 위 톱니(⚙ Diff view)에서 전환. 한 줄에 전후를 보거나 좌우로 나눠 보기
- **Hide whitespace**: 같은 톱니 메뉴. 공백만 바뀐 줄 숨기기
- **파일 트리**: 왼쪽. 파일이 많을 때 이동, 파일 이름 필터
- **File filter**: 확장자별, Viewed 여부별로 걸러 보기
- **Viewed 체크박스**: 다 읽은 파일 표시. 체크하면 접히고, 새 커밋으로 그 파일이 바뀌면 자동 해제
- **생성 파일 접기**: `.gitattributes`에 `package-lock.json linguist-generated=true`를 적으면 "Some generated files are not rendered by default"로 접혀서 리뷰를 방해하지 않음
- **Rich diff**: 마크다운·이미지·SVG·CSV는 파일 상단 아이콘으로 렌더된 결과를 비교
- **커밋 범위**: 상단 "Changes from all commits ▾"에서 특정 커밋 이후만 보기. 리뷰 뒤 "새로 push된 것만" 볼 때 유용

## 4. 리뷰하기: 코멘트, 스레드, 제안

### 4-1. 줄에 코멘트 달기

Files changed 탭에서 줄 번호 옆에 마우스를 올리면 **파란 `+` 아이콘**이 나옵니다. 누르면 그 줄에 코멘트를 씁니다. `+`를 누른 채 아래로 **드래그**하면 여러 줄 범위 코멘트가 됩니다. 마크다운, `@멘션`, 이모지 반응, 이미지 첨부가 됩니다.

<img src="images/github_pr_line_comment.png" alt="줄 코멘트 입력창" width="640">

코멘트 하나는 **대화(conversation)** 가 되어 답글을 이어 갈 수 있고, 처리가 끝나면 **Resolve conversation** 버튼으로 접습니다. GitLab의 thread와 Resolve thread에 해당합니다. 2부 6장 규칙에 **Require conversation resolution before merging**을 넣으면 미해결 대화가 하나라도 있으면 병합이 막힙니다.

코멘트 창 아래 버튼이 두 개입니다. **Add single comment**는 즉시 게시되어 바로 알림이 갑니다. **Start a review**는 다음 절입니다.

### 4-2. Start a review: 코멘트를 모아서 한 번에

코멘트를 하나씩 Add single comment로 달면 매번 알림이 가서 작성자가 산만해집니다. 대신 **Start a review**를 누르면 코멘트가 **Pending** 상태로 모이고(작성자에게는 아직 보이지 않음), 다 읽은 뒤 오른쪽 위 **Finish your review**(pending 개수 표시)를 눌러 총평을 적고 **Submit review**로 한 번에 보냅니다. 알림도 한 통만 갑니다. 줄 코멘트 없이 총평만 남길 때는 같은 자리의 **Review changes** 버튼입니다.

<img src="images/github_pr_review_submit.png" alt="Files changed 탭의 Review changes 버튼" width="720">

제출할 때 세 가지 중 하나를 고릅니다.

| 선택 | 뜻 | 병합에 미치는 영향 |
|---|---|---|
| **Comment** | 의견만. 승인 여부는 표시하지 않음 | 없음 |
| **Approve** | 리뷰 통과. 승인으로 기록. 병합 박스에 "Changes approved" | 필수 승인 수에 계산됨(Write 이상의 승인만) |
| **Request changes** | 수정 요청. PR 목록과 병합 박스에 빨간 ✗ | 필수 리뷰가 켜져 있으면 **재리뷰로 풀리거나 Dismiss되기 전까지 병합 차단**. GitLab에서는 [Premium]이었지만 GitHub는 무료 |

PR 작성자 자신은 Approve와 Request changes를 고를 수 없습니다(Comment만).

### 4-3. 리뷰어 지정과 상태

사이드바 **Reviewers** 옆 톱니에서 사람 또는 팀을 고릅니다(`gh pr edit 15 --add-reviewer kim`). 리뷰어 이름 옆 아이콘이 상태입니다.

| 아이콘 | 상태 |
|---|---|
| 노란 ● | 리뷰 요청됨, 대기 중 |
| 초록 ✓ | 승인함 |
| 빨간 ✗ | 변경 요청함 |
| 회색 💬 | 코멘트만 남김 |

수정 후 다시 봐 달라고 할 때는 이름 옆 **↻ Re-request review** 아이콘입니다. 다시 요청하면 리뷰어의 이전 상태가 대기 중으로 돌아갑니다.

**팀 리뷰어와 자동 배정**: 조직의 팀(`@acme-corp/backend`)을 리뷰어로 지정하면 팀 전체에 알림이 갑니다. 팀 설정 **Teams > (팀) > Settings > Code review**에서 **Enable auto assignment**를 켜면 팀 대신 N명이 자동으로 뽑혀 배정됩니다. 알고리즘은 두 가지입니다. **Round robin**은 가장 오래 요청을 받지 않은 사람부터 돌아가며, **Load balance**는 각자의 최근 요청 수와 진행 중인 리뷰 수를 고려합니다. 상태를 Busy로 둔 사람은 제외됩니다. 조직 소유 저장소에서 공개는 무료, 비공개는 [Team] 이상입니다. 5장의 CODEOWNERS에 적힌 사람·팀은 지정하지 않아도 자동으로 요청됩니다.

### 4-4. Suggestion: 코드를 직접 고쳐서 제안

"이 줄을 이렇게 바꾸세요"를 말로 설명하는 대신 **코드로 제안**할 수 있습니다. 코멘트 툴바의 **± (Add a suggestion)** 아이콘을 누르면 선택한 줄의 원문이 들어간 블록이 생깁니다. 원문을 원하는 코드로 고치면 됩니다.

````markdown
```suggestion
const timeout = 5000;
```
````

범위는 **코멘트를 단 줄(들) 전체**를 대체합니다. 여러 줄을 바꾸고 싶으면 4-1처럼 여러 줄을 드래그해 코멘트를 열어야 합니다. GitLab의 `-0+0` 같은 범위 표기는 없습니다.

<img src="images/github_pr_suggestion_commit.png" alt="Commit suggestion" width="640">

작성자(또는 Write 권한자)는 **Commit suggestion** 버튼 → 커밋 메시지 확인 → **Commit changes**로 그 내용을 **PR 브랜치에 커밋**합니다. 제안한 사람은 `Co-authored-by`로 커밋에 기록됩니다. 제안이 여럿이면 각각 **Add suggestion to batch**로 모아 상단의 **Commit suggestions (N)** 으로 한 커밋에 적용합니다.

제한: Pending 리뷰 안의 제안은 리뷰가 제출된 뒤에 적용할 수 있고, 삭제된 줄이나 이미 바뀐 줄에는 만들 수 없습니다. 포크에서 온 PR은 작성자가 **Allow edits by maintainers**를 켜 두어야 관리자가 적용할 수 있습니다.

### 4-5. 좋은 리뷰의 습관

- **작성자**: PR 설명에 "왜"를 적고, 300줄 안팎으로 쪼개고, Files changed에서 셀프 리뷰를 먼저 하고, 리뷰어를 지정합니다. 코멘트를 받으면 **새 커밋을 push**로 답합니다. force push는 리뷰어가 보던 diff와 코멘트 위치를 깨뜨립니다.
- **리뷰어**: 24시간 안에 첫 반응, Start a review로 모아서 한 번에, 사실과 의견을 구분합니다("버그입니다" vs "저라면 이렇게 하겠습니다"). 고칠 코드가 명확하면 Suggestion으로. 코멘트 앞에 `nit:`(사소함, 안 고쳐도 됨), `question:`, `suggestion:`, `blocking:`처럼 **성격을 붙이는 관례**(Conventional Comments)를 쓰면 작성자가 우선순위를 바로 압니다.
- **둘 다**: 대화는 연 사람이 아니라 **해결된 것을 확인한 사람**이 Resolve합니다. 코멘트가 다섯 번 오가면 통화나 짝 프로그래밍 5분이 빠릅니다.

## 5. 승인과 필수 리뷰

### 5-1. Free 공개 저장소에서의 승인

Approve를 누르면 승인한 사람과 시각이 기록되고 병합 박스에 초록 ✓가 뜹니다. 그런데 2부 6장의 규칙이 없다면 승인은 **선택 사항**입니다. 승인이 0이어도 Write 권한자가 Merge 버튼을 누를 수 있고, 규칙이 없는 새 저장소에서는 PR 없이 `main`에 직접 push도 됩니다(1부 5장). GitHub에서 승인을 강제하는 수단은 **오직 규칙**입니다.

<img src="images/github_pr_review_required.png" alt="변경 요청으로 병합이 막힌 병합 박스" width="720">

또 하나. 저장소를 볼 수 있는 사람은 **Read 권한이어도 리뷰(Approve 포함)를 남길 수 있습니다.** 하지만 필수 승인 수에 세어지는 것은 **Write 이상**의 승인만입니다. 오픈 소스에서 외부 기여자가 "Approve"를 눌러도 관리자의 승인은 따로 필요한 이유입니다.

### 5-2. Rulesets로 승인 강제하기

2부 6장에서 만든 Ruleset(**Settings > Rules > Rulesets**)에서 **Require a pull request before merging**을 켜면 아래 옵션이 열립니다. 고전 Branch protection rules(**Settings > Branches**)에도 같은 옵션이 있습니다. GitLab에서는 [Premium]이었던 승인 규칙이 GitHub에서는 **공개 저장소라면 무료**입니다. 비공개 저장소는 [공개 또는 유료]입니다.

| 옵션 | 내용 | GitLab 대응 |
|---|---|---|
| **Required approvals** | 필수 승인 수. 보통 1 또는 2 | Approvals required |
| **Dismiss stale pull request approvals when new commits are pushed** | 승인 뒤 코드가 바뀌면 승인을 취소. **켜기 권장** | When a commit is added → Remove all approvals |
| **Require review from Code Owners** | 바뀐 파일의 소유자(5-3) 승인 필수 | Require approval from code owners |
| **Require approval of the most recent reviewable push** | 마지막으로 push한 사람이 아닌 **다른 사람**의 승인이 있어야 함. 리뷰어가 커밋을 추가하고 자기 승인으로 넘어가는 구멍을 막음 | Prevent approvals by users who add commits |
| **Require conversation resolution before merging** | 미해결 대화가 있으면 병합 불가 | All threads must be resolved |
| **Allowed merge methods** | 허용 병합 방식 제한(6장) | Merge method |
| **Require additional approval for unattributed Copilot pull requests** | Copilot이 만든 PR에는 승인 1개 더 | (없음) |

작성자 셀프 승인 금지는 옵션 없이 항상 적용됩니다. 필수 승인을 못 채우면 **Admin도 병합할 수 없습니다.** 우회는 Ruleset의 **Bypass list**에 넣은 역할·팀·앱만 가능하며, 그 사람에게는 병합 박스에 "bypass" 체크박스가 나타납니다. GitLab Free에서는 Maintainer가 승인 없이 병합할 수 있었던 것과 대비됩니다.

### 5-3. CODEOWNERS

`CODEOWNERS` 파일을 두면 **파일·폴더별 담당자**를 지정할 수 있습니다. 위치는 `.github/CODEOWNERS`, 저장소 루트, `docs/` 중 하나이고 이 순서로 먼저 발견된 파일 하나만 씁니다. 크기 한도는 3MB입니다.

```
# CODEOWNERS
# 패턴은 .gitignore 문법. 뒤에 소유자(@사용자, @조직/팀, 이메일). 마지막에 매칭된 줄이 이김

*                @hong                    # 기본 소유자. 아래 규칙에 안 걸리는 모든 파일
*.md             @acme-corp/docs
/backend/        @acme-corp/backend
/frontend/       @kim @lee
/.github/        @acme-corp/platform      # 워크플로·규칙 파일은 플랫폼 팀이 승인
/db/migrations/  dba@example.com
```

- 소유자는 저장소에 **Write 이상** 권한이 있어야 합니다(팀은 저장소에 명시적으로 권한이 부여된 팀). 권한 없는 이름은 무시됩니다.
- PR이 그 파일을 건드리면 소유자에게 **리뷰가 자동 요청**됩니다(Draft는 Ready가 될 때). 5-2의 **Require review from Code Owners**를 켜면 소유자 승인이 **필수**가 됩니다.
- 문법이 틀린 줄은 건너뛰고, 파일을 열면 상단에 오류 위치가 표시됩니다.
- 저장소에서 파일을 열면 헤더에 소유자 표시(방패 아이콘)가 보입니다.
- GitLab의 `[섹션][N]` 문법은 없습니다. 섹션별 승인 수 대신 팀 단위로 소유자를 나눕니다.
- 요금제: 비공개 저장소는 [공개 또는 유료].

<img src="images/github_codeowners_file_view.png" alt="파일의 Code owner 표시" width="640">

### 5-4. 승인에 얽힌 규칙들

- **Dismiss review**: 리뷰어가 Request changes를 남기고 휴가를 갔다면, Write 권한자가 Conversation 탭에서 그 리뷰의 **Dismiss review**를 사유와 함께 눌러 무효화할 수 있습니다. 기록은 남습니다. 남용을 막으려면 Branch protection의 **Restrict who can dismiss pull request reviews**.
- **Dismiss stale approvals를 안 켜면** 승인 뒤 어떤 커밋을 push해도 승인이 유지됩니다. 켜세요.
- **Bypass list**는 최소로. 보통 조직 Admin 역할과 배포 봇 앱만 넣고, 개발자 전원이 속한 팀은 넣지 않습니다.
- **Enforcement status**: Ruleset을 **Evaluate** 모드로 먼저 켜면 막지 않고 위반만 기록해 줍니다(Insights에서 확인). 팀에 새 규칙을 도입할 때 일주일쯤 Evaluate로 두고 Active로 바꾸면 반발이 적습니다. Evaluate 모드와 Rule insights 대시보드는 조직 저장소의 [Team] 이상 기능입니다.

## 6. 병합하기: 방식, 자동 병합, Merge queue

### 6-1. 세 가지 병합 방식

**Settings > General > Pull Requests**에서 허용할 방식을 켜고 끕니다. 셋 다 켜 두면 병합 버튼 ▾에서 매번 고르게 됩니다.

| 방식 | 결과 | 언제 | GitLab 대응 |
|---|---|---|---|
| **Create a merge commit** | 병합 커밋 생성(`--no-ff`). 브랜치 안의 커밋이 그대로 보존됨 | 브랜치 안 커밋 하나하나가 의미 있을 때 | Merge commit |
| **Squash and merge** | PR의 모든 커밋을 **하나로 합쳐** `main` 끝에 붙임. 병합 커밋 없음 | **대부분의 팀 권장.** "PR 하나 = 커밋 하나"로 `main` 이력이 읽기 쉽고 Revert도 한 커밋 | Squash + Fast-forward |
| **Rebase and merge** | PR의 커밋들을 `main` 위로 rebase해 한 줄로 붙임. 커밋 해시가 바뀜 | 커밋 단위 이력을 지키면서 한 줄을 원할 때 | Fast-forward merge |

팀 권장 설정은 **Squash and merge만 허용** + **Automatically delete head branches** 켜기입니다. 2부 6장 Ruleset의 Allowed merge methods로 강제할 수도 있습니다. GitLab의 "semi-linear" 방식에 해당하는 것은 없습니다.

```bash
$ gh pr merge 15 --squash --delete-branch     # 병합 방식과 브랜치 삭제를 한 번에
$ gh pr merge 15 --merge                      # 병합 커밋
$ gh pr merge 15 --rebase
```

### 6-2. Squash 커밋 메시지 기본값

같은 화면의 **Default commit message**(Squash용) 드롭다운에서 합쳐진 커밋의 메시지를 무엇으로 채울지 정합니다.

| 옵션 | 내용 |
|---|---|
| **Default message** | 커밋이 하나면 그 커밋의 제목과 본문. 여러 개면 PR 제목 + 커밋 메시지 목록 |
| **Pull request title** | PR 제목만(뒤에 `(#15)` 번호가 붙음) |
| **Pull request title and commit details** | PR 제목 + 커밋 메시지 목록 |
| **Pull request title and description** | PR 제목 + PR 본문. **권장.** PR 본문을 정성껏 쓰면 그대로 커밋 메시지가 됨 |

어느 쪽이든 병합 버튼을 누른 뒤 메시지 편집 칸이 나오므로 그때 고칠 수 있습니다. 본문에 `Closes #12`가 들어가도 무방합니다.

### 6-3. Auto-merge

검사가 아직 돌고 있거나 승인이 하나 모자란데 자리를 떠야 한다면 **Enable auto-merge**를 누릅니다. 조건(필수 리뷰, 필수 검사, 대화 해결)이 모두 충족되는 순간 자동으로 병합됩니다. GitLab의 Set to auto-merge에 해당합니다.

<img src="images/github_pr_auto_merge.png" alt="Enable auto-merge" width="640">

- 먼저 **Settings > General > Pull Requests > Allow auto-merge**를 켜야 버튼이 보입니다.
- 버튼은 **지금 바로 병합할 수 없는 PR**에만 나타납니다. 병합 방식(squash 등)을 고르고 메시지를 미리 적어 둡니다.
- 권한 없는 사람이 브랜치에 push하거나 base 브랜치가 바뀌면 예약이 해제됩니다.
- `gh pr merge 15 --auto --squash --delete-branch`
- 요금제: 비공개 저장소는 [공개 또는 유료].

### 6-4. Merge queue

**문제.** PR A와 B가 각각 `main` 기준으로 검사를 통과했습니다. A를 병합하면 B의 검사 결과는 **낡은 `main`** 기준입니다. B를 병합하면 둘의 조합이 `main`을 깨뜨릴 수 있습니다. 규칙에 "Require branches to be up to date before merging"을 켜면 막을 수 있지만, 병합할 때마다 Update branch → 재검사 → 그사이 다른 PR이 들어가면 또 Update branch를 반복하는 병목이 생깁니다. PR이 하루 수십 개인 저장소의 고민입니다.

**해법.** Ruleset(또는 Branch protection)에서 **Require merge queue**를 켜면 병합 박스의 버튼이 **Merge when ready**로 바뀝니다. 누르면 PR이 **큐**에 들어가고, GitHub가 `main` + 앞에 선 PR들 + 이 PR을 합친 **임시 브랜치**(`gh-readonly-queue/main/...`)를 만들어 검사를 돌립니다. 통과하면 순서대로 병합하고, 실패한 PR은 큐에서 빠져 작성자에게 알립니다. 모든 PR이 "최신 `main` 위에서 검사된 상태"로 들어가는 것이 보장됩니다.

<img src="images/github_pr_merge_queue.png" alt="Merge queue 화면" width="560">

- 4부의 워크플로 `on:`에 **`merge_group`** 이벤트를 추가해야 큐의 임시 브랜치에서도 `CI / test`가 실행됩니다. 빠뜨리면 큐가 검사를 영원히 기다립니다.
- 큐 설정(Ruleset 안): 한 번에 묶어 검사할 PR 수, 병합 방식, 검사 대기 시간, 최소·최대 그룹 크기.
- 요금제: **조직 소유 공개 저장소**에서는 무료, 비공개 저장소는 **[Enterprise]**(Enterprise Cloud). 개인 계정 저장소에서는 쓸 수 없으므로 연습은 1부에서 만든 조직의 저장소에서 합니다.

### 6-5. 병합 후

- **Automatically delete head branches**(Settings > General > Pull Requests)를 켜 두면 브랜치가 자동 삭제됩니다. 안 켰다면 병합 박스에 **Delete branch** 버튼이 나옵니다. 로컬은 `git switch main && git pull && git branch -d 12-fix-login-button`으로 정리하고, 원격 추적 브랜치는 `git fetch --prune`으로 지웁니다.
- 본문에 `Closes #12`가 있었다면 이슈 12가 닫힙니다(**기본 브랜치에 병합될 때만**).
- `main`에 push 이벤트가 생겨 `CI` 워크플로가 다시 실행되고(4부), 6부의 배포 워크플로가 있으면 그것도 시작됩니다.
- 병합 박스에 **Revert** 버튼이 나타납니다(7장).

## 7. 충돌 해결과 되돌리기

### 7-1. 충돌 해결

내 브랜치와 `main`이 같은 줄을 다르게 고쳤다면 병합 박스에 "This branch has conflicts that must be resolved"와 **Resolve conflicts** 버튼이 나옵니다. GitLab의 Resolve conflicts에 해당합니다.

<img src="images/github_pr_resolve_conflicts.png" alt="웹 충돌 편집기" width="720">

**웹 편집기.** 파일별로 `<<<<<<< 12-fix-login-button` / `=======` / `>>>>>>> main` 표시가 **그대로 보이는 텍스트 편집기**가 열립니다. Git 기초 강의 3부에서 했던 것처럼 표시를 지우고 남길 내용을 정리한 뒤 **Mark as resolved**, 모든 파일이 끝나면 **Commit merge**를 누르면 `main`을 내 브랜치에 병합한 커밋이 추가됩니다. GitLab의 Use ours / Use theirs 버튼은 없습니다. "단순한 경쟁 줄 변경"만 가능하고, 복잡한 충돌이면 버튼이 비활성화되므로 로컬에서 해결합니다.

**로컬.**

```bash
$ git switch 12-fix-login-button
$ git fetch origin
$ git merge origin/main            # 팀 규칙이 rebase면: git rebase origin/main
# 충돌 파일을 열어 <<<<<<< 표시를 정리 (Git 기초 강의 3부)
$ git add .
$ git commit                       # merge는 자동 메시지. rebase면 git rebase --continue
$ git push                         # rebase했다면 git push --force-with-lease
```

**Update branch 버튼.** 충돌은 없지만 `main`이 앞서 갔을 때 병합 박스에 나옵니다. ▾에서 **Update with merge commit** / **Update with rebase**를 고릅니다. 2부 6장 규칙의 상태 검사 옵션 "Require branches to be up to date before merging"을 켰다면 이 버튼을 눌러야 병합할 수 있고, **Settings > General > Pull Requests > Always suggest updating pull request branches**를 켜면 규칙과 무관하게 항상 버튼을 보여 줍니다.

### 7-2. 되돌리기: Revert, Cherry-pick, 닫기

**Revert.** 병합된 PR의 병합 박스에 **Revert** 버튼이 있습니다. 누르면 `revert-15-12-fix-login-button` 같은 브랜치와 **되돌리기 PR**이 자동으로 만들어집니다. 리뷰와 검사를 거쳐 병합하면 이력을 지우지 않고 안전하게 되돌아갑니다. 배포 후 문제가 생겼을 때 첫 선택입니다. Squash로 병합했다면 커밋이 하나여서 되돌리기도 깔끔합니다. GitLab의 Revert 버튼과 같습니다.

**Cherry-pick.** GitLab에는 MR 화면에 Cherry-pick 버튼이 있지만 **GitHub 웹 UI에는 없습니다.** `main`의 버그 수정을 `release/1.2`에도 넣으려면 로컬에서 합니다.

```bash
$ gh pr view 15 --json mergeCommit -q .mergeCommit.oid    # 병합(스쿼시) 커밋 SHA. 병합 박스에도 표시됨
$ git switch release/1.2
$ git cherry-pick <SHA>
$ git push origin release/1.2
```

GitHub Desktop에서는 커밋을 다른 브랜치로 드래그해 cherry-pick할 수 있습니다.

**닫기와 복원.** 병합하지 않고 끝내려면 병합 박스의 **Close pull request**. 다시 열려면 **Reopen**. 병합 또는 닫기 뒤 브랜치를 지웠다면 PR 하단에 **Restore branch** 버튼이 나옵니다. `gh pr close 15`, `gh pr reopen 15`.

---

## 3부 정리

| 기능 | 경로·방법 | 요점 |
|---|---|---|
| PR 만들기 | push 후 **Compare & pull request** / Pull requests > New / `gh pr create` | base ← compare 확인, `Closes #12`, Reviewers 지정, Draft로 시작 |
| Draft | Create draft pull request → **Ready for review** | 상태로 판단(`WIP` 제목은 무효). 비공개는 [Team] |
| PR 탭 | Conversation(타임라인·**병합 박스**) / Commits / Checks / Files changed | 병합 박스는 맨 아래. "왜 병합 못 하나"를 알려 줌 |
| 리뷰 | Files changed에서 `+` → **Start a review** → Finish your review → Comment / Approve / **Request changes** | Request changes는 무료로 병합 차단. Resolve conversation |
| Suggestion | 툴바 ± → ```suggestion 블록 → **Commit suggestion** / batch | 제안자는 Co-authored-by |
| 승인 강제 | Ruleset > **Require a pull request before merging** | Required approvals, **Dismiss stale**, Code Owners, most recent push, conversation resolution. 공개 무료, 비공개 [공개 또는 유료] |
| CODEOWNERS | `.github/CODEOWNERS` / 루트 / `docs/` | 패턴 + `@소유자`, 마지막 매칭 우선, Write 권한 필요. 자동 리뷰 요청 |
| 병합 방식 | Settings > General > Pull Requests | Merge commit / **Squash** / Rebase. Squash + 제목·본문 메시지 + 브랜치 자동 삭제 권장 |
| Auto-merge | Allow auto-merge → **Enable auto-merge** | 조건 충족 시 자동. `gh pr merge --auto` |
| Merge queue | Ruleset > Require merge queue → **Merge when ready** | 최신 `main` 위에서 검사 보장. 워크플로에 `merge_group`. 조직 공개 무료, 비공개 [Enterprise] |
| 충돌 | **Resolve conflicts**(단순한 것만) / 로컬 merge·rebase / **Update branch** | Use ours/theirs 없음. 표시를 직접 정리 |
| 되돌리기 | 병합된 PR의 **Revert** | 새 PR 생성. Cherry-pick 버튼은 없음 → `git cherry-pick` |

### 3부 연습 문제

1. 2부에서 push한 `12-fix-login-button` 브랜치로 **Draft PR**을 만들고 본문에 `Closes #12`를 적으세요. 사이드바 **Development**에 이슈 #12가 연결됐는지, 병합 박스가 잠겨 있는지 확인한 뒤 **Ready for review**로 바꾸세요.
2. 다른 계정(또는 조직의 팀원)을 Reviewer로 지정하세요. 그 계정의 알림 Inbox에 리뷰 요청이 오는지, PR 목록의 아이콘이 노란 ●인지 확인하세요.
3. 리뷰어 계정으로 Files changed에서 **Start a review**로 코멘트 2개를 Pending으로 모은 뒤 **Request changes**로 제출하세요. 병합 박스가 어떻게 바뀌는지 보고, 작성자로 새 커밋을 push한 뒤 **Re-request review**를 눌러 보세요.
4. 코멘트에 **Suggestion**을 넣고 작성자 입장에서 **Commit suggestion**을 누르세요. Commits 탭에서 새 커밋과 `Co-authored-by`를 확인하세요.
5. 2부 6장의 Ruleset에서 **Required approvals**를 1로, **Dismiss stale pull request approvals**를 켜세요. 리뷰어가 **Approve**한 뒤 작성자가 커밋을 하나 더 push하면 승인이 사라지는지 확인하세요. 승인 없이 Merge 버튼이 눌리는지도 확인하세요.
6. **Settings > General > Pull Requests**에서 Squash만 허용하고 Default commit message를 **Pull request title and description**으로, **Automatically delete head branches**를 켠 뒤 PR을 병합하세요. `git log --oneline` 결과와 이슈 #12가 닫혔는지, 브랜치가 삭제됐는지 확인하세요.
7. 두 브랜치에서 README의 같은 줄을 다르게 고쳐 PR을 열고, **Resolve conflicts**로 웹에서 충돌을 해결해 보세요. `<<<<<<<` 표시가 그대로 보이는 것을 확인하세요.
8. 병합된 PR에서 **Revert**를 눌러 되돌리기 PR을 만들고 병합한 뒤, 파일이 이전 상태로 돌아왔는지 확인하세요. 그다음 원본 PR 화면에서 **Restore branch**가 동작하는지 보세요.

---
---

# 4부. GitHub Actions

> 2부 6장과 3부에서 브랜치 보호에 **필수 상태 검사(Require status checks to pass)** 를 켜라고 했습니다. 그 검사를 만드는 부입니다. 목표는 **`.github/workflows/ci.yml` 파일 하나로 push마다 테스트가 자동으로 돌게 하는 것**입니다. GitLab 심화 강의 4부의 `.gitlab-ci.yml`과 같은 자리이고, 하는 일도 같습니다. 다른 것은 파일 위치, 용어, 그리고 "stage 대신 `needs`"입니다.

## 1. Actions란

### 1-1. CI/CD 복습과 Actions의 범위

| 용어 | 뜻 | GitHub에서 |
|---|---|---|
| **CI (Continuous Integration, 지속적 통합)** | 코드를 push할 때마다 **자동으로 빌드하고 테스트**해서 문제를 즉시 발견 | PR마다 워크플로가 돌고, 실패하면 병합이 막힘(필수 상태 검사) |
| **CD (Continuous Delivery/Deployment, 지속적 배포)** | 테스트를 통과한 코드를 **자동으로 배포 가능한 상태로 만들거나 실제 배포** | `main` 병합 시 스테이징 배포, 태그 시 프로덕션 배포(6부) |

**GitHub Actions**는 이 CI/CD를 담당하는 GitHub의 자동화 엔진입니다. 다만 GitLab CI/CD보다 범위가 조금 넓습니다. 저장소에서 일어나는 **거의 모든 이벤트**(push, PR, 이슈 생성, 코멘트, 릴리스, 예약 시간, 버튼 클릭)에 반응해 무엇이든 실행할 수 있어서, 테스트·빌드뿐 아니라 "이슈가 열리면 라벨 붙이기", "오래 방치된 PR 닫기", "릴리스 노트 만들기" 같은 **저장소 살림 자동화**에도 씁니다. 이 부에서는 CI 용도에 집중합니다.

### 1-2. 워크플로, 이벤트, 잡, 스텝, 액션, Runner

```
  워크플로 실행 (Workflow run) = 이벤트 하나로 생긴 실행 전체
  ┌──────────────────────────────────────────────────────────────────┐
  │  job: build           job: test               job: deploy        │
  │  ┌─────────────┐      ┌──────────────┐        ┌─────────────┐    │
  │  │ step 1      │      │ step 1       │        │ step 1      │    │
  │  │ step 2      │ ───▶ │ step 2       │  ───▶  │ step 2      │    │
  │  │ step 3      │      └──────────────┘        └─────────────┘    │
  │  └─────────────┘      ┌──────────────┐                           │
  │                       │ job: lint    │  (needs 없음 → 즉시 시작)  │
  │                       └──────────────┘                           │
  │   job마다 새 Runner      step은 같은 Runner에서       순서는 needs로   │
  │   (깨끗한 VM)            위에서 아래로                 지정            │
  └──────────────────────────────────────────────────────────────────┘
```

| 단위 | 뜻 |
|---|---|
| **Workflow(워크플로)** | `.github/workflows/` 아래 YAML 파일 하나 = 자동화 절차 하나. 저장소에 여러 개 둘 수 있음(`ci.yml`, `deploy.yml`, `label.yml` …) |
| **Event(이벤트)** | 워크플로를 깨우는 계기. `push`, `pull_request`, `schedule`, `workflow_dispatch`(수동) 등. `on:`에 적음 |
| **Job(잡)** | 하나의 Runner에서 실행되는 step 묶음. **기본은 모든 job이 병렬**, `needs:`로 순서를 만듦 |
| **Step(스텝)** | job 안에서 순서대로 실행되는 한 칸. 셸 명령(`run:`) 또는 액션(`uses:`) |
| **Action(액션)** | 재사용 가능한 step 부품. 저장소 체크아웃, Node 설치, 아티팩트 업로드 등을 한 줄로 |
| **Runner** | job을 실제로 실행하는 컴퓨터. GitHub가 제공하는 VM 또는 내 서버(3장) |

GitLab 용어와 맞춰 보면 이렇습니다.

| GitLab CI/CD | GitHub Actions | 비고 |
|---|---|---|
| `.gitlab-ci.yml` 한 파일 | `.github/workflows/*.yml` 여러 파일 | 관심사별로 파일을 나눔 |
| Pipeline | **Workflow run** | 한 번의 실행 |
| Stage | **(없음)** | job 사이 순서는 `needs`만으로. stage 벽이 없어 기본이 전부 병렬 |
| Job | **Job** | 같음. 단, GitHub는 job마다 Runner(VM)가 새로 뜸 |
| `script:` 명령 목록 | **Steps**의 `run:` | 명령 하나하나가 step |
| `image:` | `runs-on:` + (선택) `container:` | VM 종류를 고르고, 필요하면 그 안에서 컨테이너 |
| `rules:` / `only:` | `on:` 필터 + `if:` | 이벤트 필터는 `on:`에, 세부 조건은 `if:`에 |
| `artifacts:` / `cache:` | `actions/upload-artifact` / `actions/cache` | 키워드가 아니라 **액션**으로 |
| `include:` / `extends:` | Reusable workflow / Composite action | 5장 |
| `when: manual` | `workflow_dispatch` 또는 Environment 승인(6부) | 수동 실행의 위치가 다름 |
| `variables:` | `env:` + Variables(5부) | |
| 미리 정의 변수 `$CI_*` | 컨텍스트 `${{ github.* }}` + `$GITHUB_*` | 4장 6절 |

### 1-3. 액션과 Marketplace, 버전 고정

GitLab의 `script:`에는 명령만 적었습니다. GitHub Actions의 step에는 명령(`run:`) 대신 **다른 사람이 만든 부품**을 끼울 수 있습니다. 그것이 `uses:`입니다.

```yaml
steps:
  - uses: actions/checkout@v7          # GitHub가 만든 액션: 저장소를 Runner에 복제
  - uses: actions/setup-node@v7        # GitHub가 만든 액션: Node.js 설치
    with:                              # 액션에 넘기는 입력값
      node-version: 22
  - run: npm test                      # 내가 쓰는 명령
```

`uses: <소유자>/<저장소>@<버전>` 형식입니다. `actions/checkout`은 `github.com/actions/checkout` 저장소를 가리킵니다. 수만 개의 액션이 **[GitHub Marketplace](https://github.com/marketplace?type=actions)** 에 등록되어 있고, `actions/`·`github/` 조직의 것은 GitHub가 직접 관리합니다.

**버전 고정(pinning)** 은 세 방식이 있습니다.

| 표기 | 뜻 | 언제 |
|---|---|---|
| `@v7` | 메이저 버전 태그. 제작자가 v7.0.1, v7.1.0을 내면 자동으로 따라감 | **일반적인 선택.** 호환되는 개선을 자동으로 받음 |
| `@v7.0.1` | 정확한 버전 태그 | 재현성이 중요할 때. 단, 태그는 제작자가 옮길 수 있음 |
| `@8e5e7e5ab8b3…` (40자 커밋 SHA) | 커밋 해시. 절대 바뀌지 않음 | **보안이 중요한 저장소의 권장안.** Dependabot이 업데이트 PR을 만들어 줌 |

2025년에 유명 액션이 탈취되어 태그가 악성 커밋으로 옮겨진 사고가 있었고, 그 뒤로 SHA 고정이 표준으로 자리 잡았습니다. 조직·저장소 **Settings > Actions > General > Actions permissions**에서 **Require actions to be pinned to a full-length commit SHA**를 켜면 강제됩니다. 같은 화면에서 "GitHub가 만든 액션만", "검증된 제작자(verified creators)의 Marketplace 액션만", "지정한 액션만" 허용하도록 범위를 좁힐 수도 있습니다.

이 강의는 읽기 쉽도록 `@v7`처럼 메이저 태그로 적습니다. 2026년 9월 기준 GitHub 공식 액션의 최신 메이저는 `actions/checkout@v7`, `actions/setup-node@v7`, `actions/upload-artifact@v7`, `actions/download-artifact@v8`, `actions/cache@v6`입니다. 메이저가 오르는 주된 이유는 액션이 실행되는 Node.js 런타임 교체(node20 → node24)이며, 오래된 자료의 `@v3` 이하 아티팩트 액션은 github.com에서 더 이상 동작하지 않습니다.

### 1-4. 요금과 한도

GitHub Actions 요금은 **공개/비공개**에 따라 완전히 다릅니다.

| 구분 | 표준 GitHub-hosted Runner | 저장 공간 |
|---|---|---|
| **공개 저장소** | **무제한 무료** | 아티팩트·패키지 무료 |
| 비공개, Free / Free for organizations | 월 **2,000분** | 500 MB |
| 비공개, Pro | 월 3,000분 | 1 GB |
| 비공개, Team | 월 3,000분 | 2 GB |
| 비공개, Enterprise Cloud | 월 50,000분 | 50 GB |

- 무료 분을 넘기면 분당 과금됩니다. 리눅스 2코어 $0.006, 윈도우 2코어 $0.010, macOS $0.062(리눅스의 약 10배). **macOS job은 아껴 쓰세요.**
- **캐시** 저장 공간은 별도로 저장소당 10 GB입니다(5장).
- **Larger runner**(더 큰 VM, GPU, 고정 IP)는 [Team] 이상에서 쓸 수 있고, 공개 저장소에서도 **항상 과금**됩니다.
- **Self-hosted runner**는 무료입니다(내 컴퓨터를 쓰니까).
- 동시 실행 job 수 한도: Free 20개(macOS 5개), Pro 40, Team 60, Enterprise 500. job 하나의 최대 실행 시간은 **6시간**, 워크플로 실행 전체는 35일, matrix로 만들 수 있는 job은 실행당 256개.

이 강의의 연습 저장소는 공개이므로 한도를 신경 쓰지 않아도 됩니다. 회사 비공개 저장소라면 조직 **Settings > Billing and plans**에서 이번 달 사용량을 볼 수 있습니다.

## 2. 첫 워크플로 만들기

### 2-1. Runner 확인

GitLab에서는 Runner가 붙어 있는지 먼저 확인했지만, github.com은 **GitHub-hosted Runner를 기본 제공**하므로 확인할 것이 없습니다. 저장소 **Actions** 탭을 열면 "Get started with GitHub Actions"와 함께 저장소 언어에 맞는 템플릿(starter workflow)을 추천해 줍니다.

<img src="images/github_actions_tab_get_started.png" alt="starter workflow 선택 화면" width="720">

회사 Enterprise Server라면 인프라팀이 Self-hosted runner를 붙여 두었는지 **Settings > Actions > Runners**에서 확인하세요(3장). Actions 탭이 아예 없다면 **Settings > Actions > General**에서 Actions가 꺼져 있는 것입니다.

### 2-2. .github/workflows/ci.yml 만들기

워크플로 파일은 저장소의 **`.github/workflows/` 폴더** 안에 둡니다. 파일 이름은 자유이며 확장자는 `.yml` 또는 `.yaml`입니다. 만드는 방법은 두 가지입니다.

- **웹에서**: **Actions** 탭 > **set up a workflow yourself** (또는 템플릿의 **Configure**). `.github/workflows/main.yml`이 열린 편집기가 나오고, 파일 이름을 `ci.yml`로 고친 뒤 내용을 붙여 넣고 **Commit changes**.
- **로컬에서**: 폴더를 만들고 파일을 저장한 뒤 push.

```bash
$ mkdir -p .github/workflows
$ $EDITOR .github/workflows/ci.yml       # 아래 내용 저장
$ git add .github/workflows/ci.yml
$ git commit -m "ci: 첫 워크플로 추가"
$ git push
```

GitLab 4부의 첫 파이프라인 예제를 그대로 옮긴 워크플로입니다.

```yaml
name: CI                       # Actions 탭에 표시되는 워크플로 이름

on: [push, pull_request]       # 이 두 이벤트에 실행

jobs:
  build:
    runs-on: ubuntu-latest     # GitHub-hosted 리눅스 VM
    steps:
      - uses: actions/checkout@v7            # 저장소 복제 (거의 모든 job의 첫 step)
      - run: echo "Hello, ${{ github.actor }}!"

  test:
    needs: build               # build가 성공한 뒤에
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: echo "This job tests something"

  slow-test:
    needs: build               # test와 동시에(병렬) 시작
    runs-on: ubuntu-latest
    steps:
      - run: echo "This job tests something, but takes more time than test."
      - run: sleep 20

  deploy:
    needs: [test, slow-test]   # 둘 다 성공해야
    runs-on: ubuntu-latest
    steps:
      - run: echo "This job deploys something from the ${{ github.ref_name }} branch."
```

파일을 읽어 봅시다.

- `name:`은 워크플로 이름입니다. 상태 검사 이름 `CI / test`의 앞부분이 이것입니다.
- `on:`은 **언제** 실행할지. `push`와 `pull_request` 두 이벤트를 적었습니다.
- `jobs:` 아래 **키가 job 이름**입니다(`build`, `test` …). 이름은 자유롭게 짓습니다.
- `runs-on:`은 어떤 Runner에서 돌릴지. `ubuntu-latest`는 GitHub가 제공하는 최신 우분투 VM입니다.
- `steps:`는 실행할 것의 목록. `uses:`는 액션, `run:`은 셸 명령입니다. 리눅스 기초 강의의 명령이 그대로 들어갑니다.
- `needs:`가 GitLab의 stage 역할을 합니다. **`needs`가 없는 job은 전부 즉시 병렬로 시작**하므로, 순서가 필요하면 반드시 적어야 합니다.
- `${{ github.actor }}`, `${{ github.ref_name }}`은 GitHub가 채워 주는 **컨텍스트**입니다(4장 6절).

**GitLab과 다른 점 하나.** GitLab은 job이 저장소를 자동으로 복제해 주지만, GitHub Actions는 **`actions/checkout`을 적어야 저장소 파일이 Runner에 생깁니다.** `slow-test`와 `deploy`처럼 파일이 필요 없으면 생략해도 되지만, 테스트·빌드 job에서 빼먹으면 "package.json을 찾을 수 없다"류의 오류가 납니다.

커밋(push)하면 **그 즉시 워크플로 실행이 생성**됩니다.

### 2-3. 결과 보기

결과는 여러 곳에 나타납니다.

<img src="images/github_actions_commit_status_icon.png" alt="PR Checks 탭과 커밋별 검사 결과" width="640">

| 어디 | 무엇이 보이나 |
|---|---|
| **Code 탭의 최근 커밋 줄** | 커밋 메시지 옆 **● (노랑, 진행 중) → ✓ (초록) / ✗ (빨강)**. 클릭하면 워크플로별 상태 |
| **Actions 탭** | 실행 목록. 방금 생긴 `CI` 실행이 맨 위 |
| **PR의 Checks** | PR이 열려 있으면 하단 병합 위젯과 **Checks** 탭에 `CI / test` 같은 항목으로(3부) |
| **이메일·알림** | 실패하면 워크플로를 트리거한 사람에게 알림(기본값). **아바타 > Settings > Notifications > Actions**에서 조절 |
| **터미널** | `gh run list`, `gh run watch`(진행 상황 실시간), `gh run view --log-failed`(실패한 step 로그만) |

**Actions** 탭에서 실행을 누르면 job **그래프**가 나옵니다. `build → test / slow-test(병렬) → deploy` 모양이 GitLab의 stage 그래프와 같은 정보를 보여 줍니다. job을 누르면 **로그**가 나옵니다. `Set up job`(어떤 VM 이미지를 받았는지, 어떤 액션을 내려받았는지), `Run actions/checkout@v7`, 내 `run` 명령들, `Complete job` 순서입니다.

첫 실행이 초록색으로 끝났다면 CI를 시작한 것입니다. 이제 `echo`를 실제 테스트 명령으로 바꾸면 됩니다. README에 상태 배지를 넣으면 저장소 첫 화면에서 CI 상태가 보입니다.

```markdown
![CI](https://github.com/<내아이디>/github-practice/actions/workflows/ci.yml/badge.svg)
```

## 3. Runner: 워크플로를 실행하는 일꾼

### 3-1. Runner란

**Runner**는 GitHub 서버와 별개로 어딘가에서 실행되는 프로그램(`actions/runner`)입니다. GitHub에 "할 일 있나요?"라고 물어 job을 받아 실행하고 로그와 결과를 돌려줍니다. GitLab Runner와 같은 구조입니다.

**GitHub-hosted Runner**는 GitHub가 운영하는 VM입니다. **job마다 새 VM을 만들고, 끝나면 폐기합니다.** 그래서 job 사이에 파일이 남지 않고(넘기려면 5장의 아티팩트·캐시), 매번 같은 깨끗한 환경에서 시작합니다. VM에는 Git, Node.js, Python, Java, Go, Docker, `gh` 등 흔한 도구가 **미리 설치**되어 있습니다. GitLab.com의 기본 이미지가 `ruby:3.1`이라 `image:`를 골라야 했던 것과 달리, GitHub는 `runs-on: ubuntu-latest`만 적으면 대부분의 언어가 바로 동작합니다. 다만 **버전을 고정**하려면 `actions/setup-node`처럼 setup 액션을 씁니다.

| `runs-on` 라벨 | 2026년 9월 현재 OS | 공개 저장소 스펙 | 비공개 저장소 스펙 |
|---|---|---|---|
| `ubuntu-latest` (= `ubuntu-24.04`) | Ubuntu 24.04 | 4코어 · 16 GB · SSD 14 GB | 2코어 · 8 GB · SSD 14 GB |
| `ubuntu-22.04`, `ubuntu-24.04-arm` | 특정 버전 고정, ARM64 | 같음 | 같음 |
| `ubuntu-slim` | Ubuntu, 1코어 · 5 GB | 공유 VM 위 컨테이너 | 가장 저렴(분당 $0.002) |
| `windows-latest` (= `windows-2025`) | Windows Server 2025 | 4코어 · 16 GB | 2코어 · 8 GB |
| `macos-latest` (= `macos-26`) | macOS 26, Apple Silicon | 3코어(M1) · 7 GB | 같음. 분당 $0.062 |

`-latest`는 "GitHub가 정식 제공하는 최신 안정 이미지"를 가리키는 **움직이는 라벨**입니다. 새 OS로 옮길 때는 1~2개월 전에 공지하고 점진적으로 바꿉니다. 빌드가 OS 버전에 민감하면 `ubuntu-24.04`처럼 고정하세요. 이미지에 무엇이 설치되어 있는지는 [actions/runner-images](https://github.com/actions/runner-images) 저장소의 README에 버전별로 적혀 있습니다.

**Larger runner** [Team]: 더 많은 코어(최대 96), 더 큰 메모리, GPU, 고정 IP 대역을 갖는 GitHub-hosted VM입니다. 조직 **Settings > Actions > Runners**에서 만들고 이름을 `runs-on:`에 적습니다. 공개 저장소에서도 과금됩니다.

### 3-2. Runner의 범위

| 종류 | 누가 쓰나 | 누가 관리 |
|---|---|---|
| **GitHub-hosted** | 모든 저장소. 설정 없음 | GitHub |
| **Self-hosted, 저장소 수준** | 그 저장소만 | 저장소 Admin. **Settings > Actions > Runners** |
| **Self-hosted, 조직 수준** | 조직의 저장소들. **Runner group**으로 어느 저장소가 쓸지 제한 [Team] | 조직 Owner. 조직 **Settings > Actions > Runners** |
| **Self-hosted, 엔터프라이즈 수준** [Enterprise] | 여러 조직 | 엔터프라이즈 관리자 |

GitLab의 Instance / Group / Project runner 3단계와 대응합니다. 회사에서는 대개 **조직 수준**에 Self-hosted runner를 두고, 개발자는 `runs-on:`에 라벨만 적습니다.

### 3-3. 실행 환경: VM, container, services

GitLab에서는 Runner의 executor(docker / shell)를 골랐습니다. GitHub-hosted Runner에서는 **항상 VM**이고, 그 위에서 무엇을 어떻게 실행할지를 워크플로가 정합니다.

| 방식 | 뜻 | GitLab 대응 |
|---|---|---|
| **VM에서 그대로** (`runs-on:`만) | 미리 설치된 도구로 `run:` 실행. **표준** | shell executor에 가깝지만, 매 job 새 VM이라 깨끗함 |
| **`container:`** | job 전체를 지정한 Docker 이미지 컨테이너 안에서 실행 | `image:`. 이미지 안의 도구·버전을 그대로 쓰고 싶을 때 |
| **`services:`** | job 옆에 보조 컨테이너(DB, Redis)를 띄움 | `services:`. 같음 |

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    container: node:22-alpine          # 이 이미지 안에서 steps 실행 (리눅스 Runner만)
    services:
      postgres:
        image: postgres:16
        env: { POSTGRES_PASSWORD: test }
        ports: ['5432:5432']
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm test
```

Self-hosted runner는 설치한 컴퓨터의 셸에서 그대로 실행되므로(GitLab의 shell executor), job이 남긴 파일이 다음 job에 남아 있을 수 있습니다. 재현성이 필요하면 `container:`를 쓰거나 Kubernetes 위에 **ARC(Actions Runner Controller)** 로 job마다 새 파드를 띄우는 방식을 씁니다.

### 3-4. 내 Runner 등록하기 (Enterprise Server나 개인 실습)

회사 GitHub에 Runner가 없거나, 내 서버에서 job을 돌리고 싶을 때의 절차입니다. github.com 공개 저장소 실습에서는 **건너뛰세요**(아래 경고 참고).

<img src="images/github_actions_self_hosted_runner_new.png" alt="Runner OS·아키텍처 선택" width="640">

1. 저장소 **Settings > Actions > Runners > New self-hosted runner**. OS(Linux/macOS/Windows)와 아키텍처(x64/ARM64)를 고릅니다.
2. 화면에 **Download**와 **Configure** 명령이 내 저장소 주소와 등록 토큰이 채워진 상태로 나옵니다. Runner를 실행할 컴퓨터에서 그대로 실행합니다.

```bash
# Download (화면에 나온 최신 버전으로)
$ mkdir actions-runner && cd actions-runner
$ curl -o actions-runner-linux-x64.tar.gz -L https://github.com/actions/runner/releases/download/v<버전>/actions-runner-linux-x64-<버전>.tar.gz
$ tar xzf ./actions-runner-linux-x64.tar.gz

# Configure: 저장소 주소와 화면에 표시된 토큰 (1시간 뒤 만료)
$ ./config.sh --url https://github.com/<내아이디>/github-practice --token AXXXXXXXXXXXXXXXXXXXXXXXXXXXX
# 질문: runner group(Default), 이름, 추가 라벨(예: gpu), 작업 폴더(_work)

# 실행 (터미널을 닫으면 멈춤)
$ ./run.sh
√ Connected to GitHub
Listening for Jobs

# 서비스로 상시 실행하려면
$ sudo ./svc.sh install && sudo ./svc.sh start
```

3. **Settings > Actions > Runners**에 Runner가 **Idle**(초록)로 나타나면 성공입니다. 기본 라벨 `self-hosted`, `linux`, `x64`와 내가 적은 라벨이 붙습니다.
4. 워크플로에서 라벨로 고릅니다. 라벨을 여러 개 적으면 **모두 가진** Runner에만 배정됩니다.

```yaml
jobs:
  build:
    runs-on: [self-hosted, linux, gpu]
```

> **경고: 공개 저장소에서는 Self-hosted runner를 쓰지 마세요.** GitHub 공식 문서의 경고입니다. 누구나 공개 저장소를 포크해 워크플로를 고친 PR을 보낼 수 있고, 그 PR의 코드가 **내 컴퓨터에서** 실행될 수 있습니다. Self-hosted runner는 비공개 저장소에서만, 그리고 되도록 조직 수준 + Runner group으로 접근을 제한해서 씁니다.

## 4. Actions 화면 읽기

### 4-1. Actions 탭

<img src="images/github_actions_run_list.png" alt="Actions 탭 실행 목록과 필터" width="720">

| 영역 | 뜻 |
|---|---|
| **왼쪽 목록** | **All workflows**와 워크플로별(`CI`, `Deploy` …) 항목. 워크플로 이름을 누르면 그 워크플로의 실행만. 아래 **Management > Caches, Runners**(관리는 Settings) |
| **실행 목록 각 줄** | 상태 아이콘, 커밋 메시지(실행 제목), 워크플로 이름 `#실행 번호`, 트리거 이벤트(`push`·`pull_request`·`schedule`), 브랜치·PR, 트리거한 사람, 소요 시간 |
| **필터** | **Event**, **Status**(success / failure / in progress / cancelled / skipped …), **Branch**, **Actor**. 검색창에 `branch:main event:push is:failure`처럼 직접 입력 가능 |
| **⋯ 메뉴** (워크플로 이름 옆) | **Disable workflow**(잠시 끄기), **Create status badge**, 워크플로 파일 보기 |
| **Run workflow** 버튼 | `workflow_dispatch`가 있는 워크플로에만(4-4) |

GitLab의 **Build > Pipelines**에 해당합니다. 상태값도 비슷합니다. **skipped**는 `if:` 조건이 거짓이거나 `needs`의 앞 job이 실패해 건너뛴 것, **cancelled**는 사람이 취소했거나 `concurrency`로 자동 취소된 것입니다.

### 4-2. 실행 상세: job 그래프와 Summary

실행을 누르면 **Summary** 화면입니다.

<img src="images/github_actions_run_graph.png" alt="잡 의존 그래프" width="640">

| 영역 | 뜻 |
|---|---|
| **job 그래프** | 왼쪽에서 오른쪽으로 `needs` 의존 관계. GitLab의 Job dependencies 보기와 같음. 각 job의 상태 아이콘과 소요 시간. matrix job은 하나의 상자 안에 여러 줄 |
| **Annotations** | job이 남긴 오류·경고 목록. 실패 원인이 여기에 요약되어 있으면 로그를 열 필요가 없음 |
| **Artifacts** | 이 실행이 올린 아티팩트 파일. 클릭해서 다운로드(ZIP) |
| **Summary 본문** | job이 `$GITHUB_STEP_SUMMARY`에 쓴 마크다운(테스트 결과 표 등, 5장) |
| **Re-run all jobs / Re-run failed jobs** (오른쪽 위) | 재실행. 실패한 job만 다시 돌릴 수 있음. 대화상자의 **Enable debug logging**을 켜면 상세 로그로 재실행 |
| **Cancel workflow** | 진행 중 실행 취소 |
| **Usage** | job별 소요 시간과 과금 분(비공개 저장소) |

<img src="images/github_actions_artifacts_summary.png" alt="Summary의 Artifacts 목록" width="520">

### 4-3. job 로그 읽기

job 상자를 누르면 로그입니다.

<img src="images/github_actions_job_log.png" alt="step 단위 잡 로그" width="620">

- **step 단위로 접혀 있습니다.** `Set up job`(Runner 이미지 버전, 내려받은 액션 목록), 각 `uses`/`run` step, `Post Run actions/checkout`(액션의 정리 단계), `Complete job`. 실패한 step은 빨간 ✗와 함께 자동으로 펼쳐집니다.
- **오른쪽 위 ⚙**: **Show timestamps**(줄마다 시각), **Show full URLs**, **Download log archive**(ZIP), **View raw logs**.
- **검색**(`🔍`)으로 로그 안에서 문자열 찾기. 큰 로그는 브라우저 검색보다 빠릅니다.
- **주석(annotation)**: `run:` 명령이 표준 출력에 `::error file=src/app.js,line=10::메시지` 형식으로 쓰면 GitHub가 그 줄을 **Annotations**와 PR의 **Files changed** 해당 줄에 표시합니다. 린터·테스트 도구의 GitHub 출력 형식(예: ESLint의 `--format`, 많은 setup 액션의 problem matcher)이 이것을 씁니다.
- **디버그 로깅**: 재실행 대화상자의 **Enable debug logging**을 켜거나, 저장소 Variables(5부)에 `ACTIONS_STEP_DEBUG=true`(step 내부 상세), `ACTIONS_RUNNER_DEBUG=true`(Runner 진단)를 두면 회색 `##[debug]` 줄이 추가됩니다.

<img src="images/github_actions_rerun_debug.png" alt="Re-run all jobs와 잡 재실행 아이콘" width="720">

실패 원인을 찾는 순서는 GitLab과 같습니다. **Summary의 Annotations 확인 → 빨간 job 클릭 → 자동으로 펼쳐진 실패 step → 마지막 줄 `Process completed with exit code 1.` → 그 위 몇 줄 읽기.** `run:`의 명령 중 하나가 0이 아닌 종료 코드를 내면 그 step에서 job이 멈춥니다. 여러 줄 `run: |`에서는 기본 셸이 `bash -e`로 실행되어 **첫 실패 명령에서 즉시 중단**됩니다.

### 4-4. 수동 실행: workflow_dispatch

GitLab의 `when: manual` job에는 ▶ 버튼이 있었습니다. GitHub Actions에서 사람이 시작하는 방법은 **`workflow_dispatch` 이벤트**입니다. 워크플로 파일에 넣으면 Actions 탭에 **Run workflow** 버튼이 생기고, 브랜치와 입력값을 골라 실행합니다.

<img src="images/github_actions_workflow_dispatch.png" alt="Run workflow 입력 폼" width="720">

```yaml
on:
  workflow_dispatch:
    inputs:
      environment:
        description: '배포 대상'
        type: choice
        options: [staging, production]
        default: staging
      dry_run:
        description: '실제 배포 없이 계획만'
        type: boolean
        default: true

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - run: echo "대상=${{ inputs.environment }} dry_run=${{ inputs.dry_run }}"
```

- 입력 타입은 `string`, `choice`, `boolean`, `number`, `environment`. 값은 `${{ inputs.<이름> }}`으로 읽습니다.
- **Run workflow 버튼은 기본 브랜치에 그 워크플로 파일이 있을 때만** 나타납니다. 기능 브랜치에서만 파일을 만들었다면 버튼이 없어 당황하기 쉽습니다.
- 터미널: `gh workflow run ci.yml --ref main -f environment=staging -f dry_run=false`, 실행 목록은 `gh run list --workflow=ci.yml`.

"자동으로 하되 마지막 승인은 사람이"(프로덕션 배포)는 `workflow_dispatch`보다 **6부의 Environment 승인(Required reviewers)** 이 GitLab의 `when: manual`에 더 가까운 도구입니다. 여기서는 예고만 합니다.

### 4-5. 편집기와 문법 검사

GitLab의 Pipeline editor처럼 **Visualize·Validate**까지 해 주는 내장 도구는 GitHub에 없습니다. 대신 이렇게 씁니다.

<img src="images/github_actions_marketplace_sidebar.png" alt="웹 편집기 Marketplace 사이드바" width="720">

| 도구 | 하는 일 |
|---|---|
| **웹 편집기** (Actions 탭에서 파일 열기 또는 `.github/workflows/*.yml` 편집) | 키워드 자동 완성, 오른쪽 **Marketplace** 사이드바에서 액션을 검색해 `uses:` 조각을 복사, **Documentation** 탭 |
| **문법 오류 시** | 커밋하면 Actions 탭에 실행이 생기되 **"Invalid workflow file"** 오류와 줄 번호가 Annotations에 표시됨. 파이프라인이 아예 안 뜨는 GitLab과 달리 실패한 실행으로 남아 찾기 쉬움 |
| **VS Code GitHub Actions 확장** (GitHub 공식) | 로컬에서 스키마 검증·자동 완성·컨텍스트 이름 검사, 실행 결과 보기 |
| **actionlint** (외부 오픈 소스) | 터미널에서 `actionlint`를 실행하면 오타·잘못된 컨텍스트·`runs-on` 라벨 오류·셸 스크립트 문제까지 검출. `brew install actionlint`. pre-commit이나 CI에 넣어 두면 좋음 |
| **act** (외부 오픈 소스) | 로컬 Docker에서 워크플로를 흉내 내어 실행. 완전히 같지는 않지만 빠른 확인용 |

YAML 들여쓰기 하나 때문에 워크플로가 깨지는 일은 GitHub에서도 똑같이 잦습니다. **VS Code 확장이나 actionlint를 켜 두고 커밋**하는 습관을 들이세요.

### 4-6. 컨텍스트와 기본 환경 변수

GitLab의 `$CI_*` 미리 정의 변수에 해당하는 것이 GitHub에는 **두 층**으로 있습니다.

1. **컨텍스트**: 워크플로 YAML 안에서 `${{ github.ref }}`처럼 **표현식**으로 읽습니다. `if:`, `with:`, `env:`, `run:` 어디서나 됩니다.
2. **기본 환경 변수**: `run:` 셸 스크립트 안에서 `$GITHUB_REF`처럼 읽습니다. 컨텍스트의 일부가 환경 변수로도 들어옵니다.

| 컨텍스트 | 환경 변수 | 값 | GitLab 대응 |
|---|---|---|---|
| `github.ref` | `GITHUB_REF` | `refs/heads/main`, `refs/tags/v1.0.0`, `refs/pull/15/merge` | — |
| `github.ref_name` | `GITHUB_REF_NAME` | `main`, `v1.0.0`, `15/merge` (짧은 이름) | `CI_COMMIT_BRANCH` / `CI_COMMIT_TAG` |
| `github.ref_type` | `GITHUB_REF_TYPE` | `branch` 또는 `tag` | 태그인지 판별 |
| `github.sha` | `GITHUB_SHA` | 커밋 해시 (PR에서는 병합 시험 커밋) | `CI_COMMIT_SHA` |
| `github.event_name` | `GITHUB_EVENT_NAME` | `push`, `pull_request`, `workflow_dispatch`, `schedule` … | `CI_PIPELINE_SOURCE` |
| `github.event.pull_request.number` | — | PR 번호 (PR 이벤트에서만). `github.event`에는 이벤트 페이로드 전체 | `CI_MERGE_REQUEST_IID` |
| `github.head_ref` / `github.base_ref` | `GITHUB_HEAD_REF` / `GITHUB_BASE_REF` | PR의 원본 브랜치 / 대상 브랜치 (PR 이벤트에서만) | `CI_MERGE_REQUEST_SOURCE_BRANCH_NAME` 등 |
| `github.repository` | `GITHUB_REPOSITORY` | `hong/github-practice` | `CI_PROJECT_PATH` |
| `github.repository_owner` | `GITHUB_REPOSITORY_OWNER` | `hong` | 네임스페이스 |
| `github.actor` | `GITHUB_ACTOR` | 실행을 트리거한 사용자 | `GITLAB_USER_LOGIN` |
| `github.run_id` / `github.run_number` | `GITHUB_RUN_ID` / `GITHUB_RUN_NUMBER` | 실행 고유 ID / 워크플로별 순번 | `CI_PIPELINE_ID` / `CI_PIPELINE_IID` |
| `github.workspace` | `GITHUB_WORKSPACE` | 저장소가 복제된 경로 | `CI_PROJECT_DIR` |
| `github.token` | (환경 변수 아님) | 이 실행 동안만 유효한 토큰 = `secrets.GITHUB_TOKEN` (5부) | `CI_JOB_TOKEN` |
| `runner.os` / `runner.arch` / `runner.temp` | `RUNNER_OS` / `RUNNER_ARCH` / `RUNNER_TEMP` | `Linux`·`Windows`·`macOS` / `X64`·`ARM64` / 임시 폴더 | — |
| `job.status` | — | 현재 job 상태. `if: job.status == 'failure'` 등 | — |
| `steps.<id>.outputs.<이름>` | — | 앞 step이 낸 출력값 (5장) | — |
| `needs.<job>.outputs.<이름>` / `needs.<job>.result` | — | 앞 job의 출력 / 결과(`success`·`failure`·`skipped`) | — |
| `matrix.<키>` | — | matrix의 현재 값 (5장) | `parallel: matrix` |
| `env.<이름>` / `vars.<이름>` / `secrets.<이름>` | `$<이름>` (env만) | 내가 정한 환경 변수 / 저장소 Variables / Secrets (5부) | `variables` / CI/CD variables |
| — | `CI` | 항상 `true`. 많은 도구가 이 값을 보고 대화형 출력을 끔 | `CI` |

전체 목록은 [Contexts 문서](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts)와 [기본 환경 변수 문서](https://docs.github.com/en/actions/reference/workflows-and-actions/variables#default-environment-variables)에 있습니다. 디버깅할 때는 step에 `- run: env | sort`를 넣거나, 컨텍스트 전체를 보려면 `- run: echo '${{ toJSON(github) }}'`을 넣어 로그로 찍어 봅니다. 5부의 Secrets는 로그에서 `***`로 마스킹됩니다.

## 5. 워크플로 YAML 핵심 키워드

실무 워크플로의 90%는 아래 키워드로 짜여 있습니다. 하나씩 의미와 예를 봅니다.

### 5-1. 구조: name, on, jobs, runs-on, steps

```yaml
name: CI                          # 워크플로 이름 (Actions 탭, 상태 검사 이름의 앞부분)
run-name: CI on ${{ github.ref_name }} by @${{ github.actor }}   # 실행 목록에 표시될 제목 (선택)

on: [push, pull_request]          # 이벤트 (5-2)

env:                              # 워크플로 전체 환경 변수 (비밀이 아닌 값만)
  NODE_ENV: test

defaults:
  run:
    shell: bash                   # 모든 run의 셸. 기본은 리눅스·macOS bash, 윈도우 pwsh
    working-directory: ./app      # 모든 run의 시작 폴더

jobs:
  test:                           # job 이름 (키). 상태 검사에는 "CI / test"로 표시
    name: Unit tests              # 화면 표시 이름 (선택). 적으면 상태 검사도 "CI / Unit tests"
    runs-on: ubuntu-latest        # Runner 라벨 (3장)
    timeout-minutes: 15           # 기본 360분(6시간). 짧게 잡아 두는 습관
    env:                          # 이 job만의 환경 변수
      DATABASE_URL: postgres://localhost/test
    steps:
      - name: Checkout            # step 이름 (선택, 로그에 표시)
        uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:                     # 액션의 입력값
          node-version: 22
      - name: Test
        id: test                  # 다른 step에서 이 step의 출력을 참조할 때 (steps.test.outputs.*)
        run: npm test
        env:                      # 이 step만의 환경 변수
          CI_DEBUG: '1'
```

- **`uses` vs `run`**: 한 step은 둘 중 하나만 갖습니다. `uses`에는 `with:`로 입력을, `run`에는 셸 명령을 줍니다.
- **`env`의 세 층**: 워크플로 > job > step. 안쪽이 바깥을 덮어씁니다. 비밀은 여기 적지 않고 5부의 Secrets에서 `${{ secrets.X }}`로 꺼내 옵니다.
- **GitLab에 있고 여기 없는 것**: `stages`, `default: image`, `before_script`. 공통 준비 step은 job마다 반복해서 적거나 5-5의 composite action으로 묶습니다.

### 5-2. 실행 조건: on 필터, if, concurrency

**언제 실행할 것인가**는 두 층으로 정합니다. **`on:`이 워크플로 자체**를(GitLab의 `workflow: rules`), **`if:`가 job·step**을(GitLab의 `rules`) 걸러 냅니다.

```yaml
on:
  push:
    branches: [main, 'release/**']   # 이 브랜치에 push될 때만
    tags: ['v*']                     # v로 시작하는 태그가 push될 때
    paths-ignore: ['docs/**', '*.md']   # 문서만 바뀐 커밋은 무시
  pull_request:
    types: [opened, synchronize, reopened, ready_for_review]   # 기본은 opened·synchronize·reopened
    branches: [main]                 # 대상 브랜치가 main인 PR만
  schedule:
    - cron: '0 18 * * 1-5'           # UTC 기준. 한국 시간 평일 새벽 3시
  workflow_dispatch:                 # 수동 버튼 (4-4)
```

| `on` 필터 | 뜻 |
|---|---|
| `branches` / `branches-ignore` | 브랜치 이름 패턴. `**`는 `/` 포함 임의 문자 |
| `tags` / `tags-ignore` | 태그 이름 패턴 (`push`에서만) |
| `paths` / `paths-ignore` | 바뀐 파일 경로 패턴. GitLab의 `rules: changes` |
| `types` | 이벤트 세부 종류. `pull_request`의 `opened`, `labeled`, `closed` 등 |
| `schedule: cron` | 예약 실행. **UTC**. 공개 저장소에서 60일간 활동이 없으면 자동 정지 |

job과 step의 `if:`는 표현식입니다. `${{ }}`를 생략해도 됩니다.

```yaml
jobs:
  deploy-prod:
    if: github.ref_type == 'tag'                      # 태그 push에서만 이 job 생성 (거짓이면 skipped)
    needs: [build]
    runs-on: ubuntu-latest
    steps:
      - run: ./deploy.sh production
      - if: failure()                                 # 앞 step이 실패했을 때만
        run: ./notify.sh "배포 실패"
      - if: always()                                  # 성공·실패 무관하게 항상 (정리 작업)
        run: ./cleanup.sh
```

| `if` 표현 | 뜻 |
|---|---|
| `github.event_name == 'pull_request'` | 이벤트 비교. `!=`, `&&`, `\|\|`, `!` 사용 |
| `github.ref == 'refs/heads/main'` | 기본 브랜치에서만. `github.ref_name == 'main'`도 같음 |
| `startsWith(github.ref, 'refs/tags/')` | 태그에서만. `github.ref_type == 'tag'`와 같음 |
| `contains(github.event.pull_request.labels.*.name, 'deploy')` | PR에 특정 라벨이 있을 때 |
| `success()`(기본) / `failure()` / `cancelled()` / `always()` | 앞 step·job 결과에 따라 |
| `needs.build.result == 'success'` | 특정 앞 job의 결과 |

자주 쓰는 조합 세 가지를 외워 두세요.

```yaml
# PR에서만 (job 수준)
if: github.event_name == 'pull_request'

# 기본 브랜치 push에서만
if: github.event_name == 'push' && github.ref == 'refs/heads/main'

# 태그에서만
if: github.ref_type == 'tag'
```

**이중 실행 막기.** 2-2의 `on: [push, pull_request]`는 같은 저장소의 브랜치로 PR을 열면 **push와 pull_request 두 실행**이 생깁니다. GitLab에서 `workflow: rules`로 막았던 그 문제입니다. 표준 해법은 `push`를 기본 브랜치·태그로 한정하고, 기능 브랜치는 `pull_request`로만 검사하는 것입니다.

```yaml
on:
  push:
    branches: [main]
    tags: ['v*']
  pull_request:
```

**`concurrency`** 는 같은 그룹의 실행이 동시에 둘 이상 돌지 않게 합니다. PR에 커밋을 연달아 올릴 때 앞 실행을 취소해 분을 아끼는 표준 패턴입니다.

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}   # 워크플로 + 브랜치(PR)별 그룹
  cancel-in-progress: true                          # 새 실행이 오면 진행 중인 것은 취소
```

배포 job에는 `cancel-in-progress: false`로 두어 배포가 중간에 끊기지 않게 하고, 대신 줄을 세웁니다.

### 5-3. job 사이에 파일 넘기기: 아티팩트, 캐시

Runner는 job마다 새 VM입니다. 빌드 결과물을 다음 job에 넘기려면 **아티팩트**, 의존성 다운로드를 다음 실행에서 재사용하려면 **캐시**입니다. GitLab은 키워드였지만 GitHub는 **액션**입니다.

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: 22
          cache: npm                          # ← 캐시 1: setup 액션 내장. package-lock.json 해시로 ~/.npm 재사용
      - run: npm ci
      - run: npm run build
      - uses: actions/upload-artifact@v7      # ← 아티팩트 올리기
        with:
          name: dist                          # 실행 안에서 유일한 이름
          path: dist/                         # 파일·폴더·glob. 여러 줄 가능
          retention-days: 7                   # 기본 90일
          if-no-files-found: error            # 없으면 실패 (warn / ignore)

  e2e:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/download-artifact@v8    # ← 아티팩트 받기
        with:
          name: dist
          path: dist/                         # 받을 위치 (기본은 작업 폴더)
      - uses: actions/cache@v6                # ← 캐시 2: 범용. 어떤 폴더든
        with:
          path: ~/.cache/ms-playwright
          key: playwright-${{ runner.os }}-${{ hashFiles('package-lock.json') }}   # 이 키가 같으면 재사용
          restore-keys: |                     # 정확히 같은 키가 없을 때 앞부분이 맞는 최신 캐시
            playwright-${{ runner.os }}-
      - run: npx playwright install && npm run e2e
```

| | 아티팩트 (`upload-artifact` / `download-artifact`) | 캐시 (`actions/cache`, setup 액션의 `cache:`) |
|---|---|---|
| 목적 | **결과물** 전달·보관 (빌드 산출물, 테스트 리포트, 로그) | **속도** (의존성 재다운로드 방지) |
| 범위 | 같은 실행의 다른 job. 실행이 끝난 뒤에도 Summary에서 다운로드 | 실행 사이에 공유. 브랜치·PR 간에도 기본 브랜치의 캐시는 읽힘 |
| 저장 | GitHub. 저장 공간 한도에 포함(1-4). 기본 보관 **90일**(공개 저장소 최대 90일, 비공개 최대 400일) | GitHub. 저장소당 **10 GB**, 7일간 안 쓰면 삭제. 없어도 job이 동작해야 함 |
| 이름 | 실행 안에서 유일해야 함. matrix면 `name: dist-${{ matrix.os }}` | `key`로 식별. `hashFiles()`로 lock 파일이 바뀌면 새 키 |

GitLab의 `artifacts: reports: junit`처럼 **테스트 결과를 MR 위젯에 표시하는 내장 기능은 없습니다.** 대신 테스트 결과를 `$GITHUB_STEP_SUMMARY`에 마크다운 표로 쓰거나(5-6), Marketplace의 테스트 리포터 액션이 PR에 체크·주석으로 달아 줍니다.

### 5-4. 순서와 병렬: needs, matrix

```yaml
jobs:
  lint:
    runs-on: ubuntu-latest
    steps: [...]                       # needs 없음 → 즉시 시작

  test:
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false                 # 기본 true: 하나 실패하면 나머지 즉시 취소. false면 끝까지
      max-parallel: 4                  # 동시에 도는 조합 수 제한 (선택)
      matrix:
        os: [ubuntu-latest, windows-latest]
        node: [20, 22]                 # 2 × 2 = 4개 job. 이름: "test (ubuntu-latest, 20)" …
        include:                       # 조합 추가 또는 특정 조합에 값 덧붙이기
          - os: macos-latest
            node: 22
        exclude:                       # 조합 제거
          - os: windows-latest
            node: 20
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with: { node-version: "${{ matrix.node }}" }
      - run: npm ci && npm test

  build:
    needs: [lint, test]                # 두 job(test는 모든 matrix 조합)이 성공해야
    runs-on: ubuntu-latest
    steps: [...]

  report:
    needs: [lint, test, build]
    if: always()                       # 앞이 실패해도 실행 (needs 실패 시 기본은 skipped)
    runs-on: ubuntu-latest
    steps:
      - run: echo "build=${{ needs.build.result }} test=${{ needs.test.result }}"
```

- **`needs`**: 적은 job이 **모두 성공**해야 시작합니다. 하나라도 실패하면 이 job은 **skipped**. 실패해도 돌리려면 `if: always()` 또는 `if: ${{ !cancelled() }}`.
- **`strategy.matrix`**: 같은 job을 여러 조합으로 복제해 **병렬** 실행. GitLab의 `parallel: matrix`. 최대 256개.
- **matrix와 필수 상태 검사**: matrix job의 검사 이름은 `test (20)`, `test (22)`처럼 조합마다 따로 생깁니다. 브랜치 보호의 필수 검사에는 각각을 넣거나, `needs: [test]`인 작은 집계 job(예: `ci-ok`)을 두고 그것 하나만 필수로 지정합니다.
- **`timeout-minutes`**(기본 360), **`continue-on-error: true`**(이 job·step이 실패해도 전체는 성공으로. GitLab의 `allow_failure`).

### 5-5. 재사용: reusable workflow, composite action

같은 step 묶음을 20개 저장소에 복사해 두면 고칠 때 20번 고쳐야 합니다. 재사용 수단이 둘 있습니다.

| | Reusable workflow | Composite action |
|---|---|---|
| 단위 | **job들** 전체 (워크플로 파일 하나) | **step들** 묶음 (`action.yml`) |
| 호출 위치 | job 수준 `uses:` | step 수준 `uses:` |
| GitLab 대응 | `include: project:` | `extends:` / `.숨은-job` + `before_script` |
| 시크릿 | `secrets:`로 명시 전달 또는 `secrets: inherit` | 호출한 job의 `env`·`with`로 전달 |
| 어디에 | 어느 저장소든 `.github/workflows/*.yml`에 `on: workflow_call` | 저장소 아무 폴더의 `action.yml` (또는 별도 저장소) |

```yaml
# ── acme-corp/ci-templates/.github/workflows/node-test.yml (재사용되는 쪽) ──
on:
  workflow_call:                         # 다른 워크플로에서 호출될 수 있음
    inputs:
      node-version:
        type: string
        default: '22'
    secrets:
      NPM_TOKEN:
        required: false
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with: { node-version: "${{ inputs.node-version }}", cache: npm }
      - run: npm ci && npm test

# ── 내 저장소 .github/workflows/ci.yml (호출하는 쪽) ──
jobs:
  test:
    uses: acme-corp/ci-templates/.github/workflows/node-test.yml@v1   # job 수준 uses. steps 없음
    with:
      node-version: '20'
    secrets: inherit                     # 내 저장소의 Secrets를 그대로 넘김
```

```yaml
# ── .github/actions/setup/action.yml (composite action: 반복되는 준비 step 묶음) ──
name: Setup project
runs:
  using: composite
  steps:
    - uses: actions/setup-node@v7
      with: { node-version: 22, cache: npm }
    - run: npm ci
      shell: bash                        # composite의 run에는 shell 필수

# ── 사용: 어느 job에서든 ──
steps:
  - uses: actions/checkout@v7
  - uses: ./.github/actions/setup        # 같은 저장소의 로컬 액션은 ./경로
  - run: npm test
```

조직의 **`.github` 저장소**에 `workflow-templates/`를 두면 조직 안 모든 저장소의 Actions 탭 첫 화면에 **우리 팀 표준 워크플로**가 템플릿으로 나타납니다(starter workflow). GitLab CI 파이프라인을 옮겨야 한다면 GitHub가 제공하는 **GitHub Actions Importer**(`gh actions-importer`)가 `.gitlab-ci.yml`을 워크플로 초안으로 변환해 줍니다.

### 5-6. 그 밖의 키워드

| 키워드 / 파일 | 뜻 | 예 |
|---|---|---|
| `permissions` | 이 워크플로·job의 `GITHUB_TOKEN` 권한. **최소 권한 원칙**(5부 3장) | `permissions: { contents: read, pull-requests: write }` |
| `environment` | 배포 환경 표시 + 환경별 Secrets·승인(6부) | `environment: { name: staging, url: https://staging.example.com }` |
| `outputs` (job) + `$GITHUB_OUTPUT` (step) | step이 값을 내고, job이 다른 job에 넘김 | `run: echo "version=1.2.0" >> "$GITHUB_OUTPUT"` → `outputs: { version: ${{ steps.v.outputs.version }} }` → 다른 job에서 `needs.build.outputs.version` |
| `$GITHUB_ENV` | 이후 step에서 쓸 환경 변수 추가 | `run: echo "BUILD_ID=$(date +%s)" >> "$GITHUB_ENV"` |
| `$GITHUB_STEP_SUMMARY` | Summary 화면에 표시될 마크다운 | `run: echo "## 테스트 42개 통과 ✅" >> "$GITHUB_STEP_SUMMARY"` |
| `$GITHUB_PATH` | 이후 step의 `PATH`에 경로 추가 | `run: echo "$HOME/.local/bin" >> "$GITHUB_PATH"` |
| `services` | job 옆 보조 컨테이너 (DB 등) | 3-3 |
| `container` | job을 컨테이너 안에서 실행 | 3-3 |
| `continue-on-error` | 실패해도 전체는 계속 | `continue-on-error: true` |
| `timeout-minutes` | job·step 제한 시간 | `timeout-minutes: 30` |
| `working-directory` (step) | 그 `run`의 시작 폴더 | `working-directory: ./frontend` |
| `shell` (step) | `bash`, `pwsh`, `python` 등 | `shell: python` 이면 `run:`에 파이썬 코드 |

> 오래된 자료의 `::set-output name=x::값`, `::set-env`, `::save-state`는 **제거**되었습니다. 위 표의 `$GITHUB_OUTPUT`, `$GITHUB_ENV` 파일 방식만 동작합니다.

## 6. 실전 워크플로: 테스트, 아티팩트, 캐시, 조건

앞의 키워드를 모아 **작은 Node.js 프로젝트용 실전 워크플로**를 완성해 봅니다. GitLab 4부 6장의 파이프라인과 같은 일을 합니다. 다른 언어라면 setup 액션과 `run` 명령만 바꾸면 됩니다.

```yaml
# .github/workflows/ci.yml
name: CI

on:                                        # ── 5-2: 언제 실행하나
  push:
    branches: [main]                       #   main에 push(= PR 병합)될 때
    tags: ['v*']                           #   v1.2.0 같은 태그를 push할 때
  pull_request:                            #   PR이 열리거나 커밋이 추가될 때 (이중 실행 없음)

permissions:                               # ── 5-6 / 5부 3장: 토큰은 읽기 전용으로
  contents: read

concurrency:                               # ── 5-2: 같은 브랜치·PR의 이전 실행은 취소
  group: ci-${{ github.ref }}
  cancel-in-progress: true

env:                                       # ── 5-1: 워크플로 전체 변수 (비밀 아닌 값만)
  NODE_VERSION: 22

jobs:
  lint:                                    # needs 없음 → test와 동시에 시작
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v7          # ── 저장소 복제 (빼먹기 1순위)
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ env.NODE_VERSION }}
          cache: npm                       # ── 5-3: package-lock.json 기준 ~/.npm 캐시
      - run: npm ci
      - run: npm run lint

  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    strategy:                              # ── 5-4: Node 두 버전에서 병렬
      fail-fast: false                     #   한 버전이 실패해도 나머지는 끝까지
      matrix:
        node: [20, 22]                     #   job 이름: "test (20)", "test (22)"
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node }} # ── 4-6: matrix 컨텍스트
          cache: npm
      - run: npm ci
      - run: npm test
      - uses: actions/upload-artifact@v7   # ── 5-3: 결과 리포트 보관
        if: always()                       #   실패해도 올리기
        with:
          name: test-results-node${{ matrix.node }}   # 실행 안에서 유일한 이름
          path: |
            junit.xml
            coverage/
          if-no-files-found: ignore
          retention-days: 7

  build:
    needs: [lint, test]                    # ── 5-4: 둘 다(모든 matrix 조합) 성공해야
    if: github.event_name == 'push'        # ── 5-2: main·태그 push에서만. PR에서는 skipped
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ env.NODE_VERSION }}
          cache: npm
      - run: npm ci
      - run: npm run build
      - uses: actions/upload-artifact@v7   # ── 5-3: 배포 job이 받아 쓸 산출물
        with:
          name: dist
          path: dist/
          retention-days: 7
      - run: |                             # ── 5-6: Summary 화면에 요약
          {
            echo "### 빌드 완료"
            echo "- ref: \`${{ github.ref_name }}\` (${{ github.ref_type }})"
            echo "- 파일 수: $(find dist -type f | wc -l)"
          } >> "$GITHUB_STEP_SUMMARY"

  # deploy-staging / deploy-production job은 6부에서 여기에 추가합니다.
  # (needs: build, environment: staging|production, 태그 → production은 승인 대기)
```

이 워크플로가 동작하는 방식은 다음과 같습니다.

| 상황 | 무엇이 실행되나 |
|---|---|
| 기능 브랜치 `12-fix-login-button`을 push만 했다 | **아무것도 안 돌음.** `push`는 `main`·태그로 한정했기 때문. 브랜치마다 돌리고 싶으면 `branches` 필터를 빼되 이중 실행을 감수 |
| 그 브랜치로 PR `#15`를 열었다 / 커밋을 추가했다 | `pull_request` 실행: **lint + test (20) + test (22)** 병렬. `build`는 `if`가 거짓이라 **skipped**. 커밋을 또 올리면 앞 실행은 `concurrency`로 취소 |
| PR이 `main`에 병합됐다 | `push` 실행: lint + test → **build**. `dist` 아티팩트가 Summary에 생김 |
| `v1.2.0` 태그를 push했다 | `push` 실행: lint + test → build. 6부에서 여기에 `deploy-production`을 붙임 |
| 테스트가 Node 20에서만 실패했다 | `test (20)` 빨강, `fail-fast: false`라 `test (22)`는 끝까지 실행. `build`는 `needs` 실패로 skipped. PR의 Checks에 빨간 항목, **필수 상태 검사**로 지정되어 있으면 병합 버튼이 막힘(3부) |

**이 워크플로를 읽는 순서**를 익혀 두면 처음 보는 저장소의 워크플로도 빨리 파악됩니다.

1. **`on:`** — 무엇에 반응하나. 필터를 보고 "PR에서 도는가, main에서 도는가, 태그에서 도는가"를 먼저 그린다.
2. **`permissions:`, `concurrency:`** — 토큰 권한과 동시 실행 정책.
3. **`jobs:`의 이름과 `needs:`** — 종이에 그래프를 그린다. `needs`가 없는 job이 시작점.
4. **각 job의 `if:`와 `runs-on:`** — 어느 상황에서 어느 Runner에서 도는가.
5. **`steps:`** — 그제야 명령을 읽는다. `checkout → setup → 설치 → 실행 → 업로드` 순서가 대부분.

처음 워크플로를 쓸 때 겪는 흔한 실수입니다.

| 증상 | 원인과 해결 |
|---|---|
| `npm: command not found`는 아닌데 `package.json`을 못 찾음 | **`actions/checkout` 누락.** job의 첫 step으로 추가 |
| PR 하나에 같은 워크플로가 **두 번** 돎 | `on: [push, pull_request]`. `push`를 `branches: [main]`으로 한정 |
| `Resource not accessible by integration` (403) | **`permissions` 부족.** 그 job이 필요한 권한(예: `pull-requests: write`, `packages: write`)만 추가 (5부 3장) |
| 포크에서 온 PR에서 시크릿이 비어 있음 | 설계상 그렇습니다. 포크 PR에는 Secrets가 전달되지 않고 토큰도 읽기 전용. `pull_request_target`으로 우회하면 **보안 사고**가 나므로 쓰지 않음 |
| 캐시를 넣었는데 매번 `Cache not found` | `key`에 실행마다 바뀌는 값(`github.sha`, `github.run_id`)이 들어감. lock 파일 `hashFiles()`만으로 키를 만들 것. 또 PR 브랜치는 기본 브랜치의 캐시를 **읽을 수만** 있음 |
| `Artifact name ... already exists` | 같은 실행에서 같은 `name`으로 두 번 업로드(matrix). `name: dist-${{ matrix.os }}`처럼 유일하게 |
| matrix를 넣었더니 필수 상태 검사가 "대기 중"에서 멈춤 | 검사 이름이 `test`에서 `test (20)`으로 바뀜. 브랜치 보호의 필수 검사 이름을 갱신하거나 집계 job을 두기 (5-4) |
| macOS matrix를 넣고 무료 분이 순식간에 소진 | macOS는 리눅스의 약 10배 요금. 비공개 저장소에서는 필요한 곳만 |
| `Run workflow` 버튼이 안 보임 | `workflow_dispatch`가 든 파일이 **기본 브랜치**에 아직 없음 (4-4) |
| 워크플로가 실행조차 안 됨 | Actions 탭에 "Invalid workflow file" 실패 실행이 있는지 확인. 없다면 `.github/workflows/` 경로 오타, 또는 `on:` 필터가 이 이벤트를 걸러 냈음 |

여기까지가 CI입니다. 진짜 배포 명령과 그에 필요한 비밀번호·키·클라우드 자격 증명을 넣는 순간 **5부의 질문**이 생깁니다. "그 비밀을 어디에 두지? 이 워크플로의 토큰은 무엇까지 할 수 있지?"

---

## 4부 정리

| 개념·키워드 | 요점 |
|---|---|
| 워크플로 / job / step / 액션 | 워크플로 파일 하나 = 자동화 하나. job은 새 Runner에서, step은 순서대로. 액션은 `uses:`로 끼우는 부품 |
| `.github/workflows/*.yml` | 여러 파일 가능. 커밋하면 즉시 실행 생성. 상태 검사 이름은 `워크플로 이름 / job 이름` |
| stage 없음 | 기본은 전 job 병렬, 순서는 **`needs`** 로만 |
| `actions/checkout` | 저장소 파일이 필요한 job의 첫 step. GitLab과 달리 자동 복제 없음 |
| 버전 고정 | `@v7`(메이저) 또는 40자 SHA(권장). 2026-09 최신: checkout v7, setup-node v7, upload-artifact v7, download-artifact v8, cache v6 |
| 요금 | **공개 저장소 표준 Runner 무제한 무료.** 비공개 Free 월 2,000분·500 MB. macOS는 리눅스의 약 10배 |
| Runner | GitHub-hosted(job마다 새 VM, 도구 사전 설치, `ubuntu-latest` = 24.04) / Self-hosted(저장소·조직·엔터프라이즈, 라벨로 선택, **공개 저장소 금지**) / Larger [Team] |
| Actions 탭 / Summary / 로그 | 목록·필터 / job 그래프·Annotations·Artifacts·Re-run / step 접기·검색·타임스탬프·`::error::` 주석·디버그 로깅 |
| 실패 읽기 | Annotations → 빨간 job → 펼쳐진 step → `exit code` → 위로 읽기 |
| `workflow_dispatch` | 수동 실행 버튼 + `inputs`. 기본 브랜치에 파일이 있어야 버튼이 보임 |
| 컨텍스트 / 환경 변수 | `${{ github.ref_name }}`, `github.sha`, `github.event_name`, `github.actor` / `$GITHUB_REF_NAME`, `$GITHUB_SHA`, `$GITHUB_WORKSPACE` |
| `on` 필터 / `if` / `concurrency` | 워크플로 단위 조건 / job·step 단위 조건 / 중복 실행 취소. `push`는 `main`·태그로 한정해 이중 실행 방지 |
| 아티팩트 / 캐시 | `upload-artifact`·`download-artifact`(결과물, 기본 90일) / `actions/cache`·setup 액션 `cache:`(속도, 저장소당 10 GB) |
| `needs` / `strategy.matrix` | 의존 순서 / 조합 병렬(최대 256). matrix는 검사 이름이 `test (20)`처럼 바뀜 |
| Reusable workflow / Composite action | job 단위 재사용(`workflow_call`) / step 단위 재사용(`action.yml`) |
| `permissions` / `environment` | 토큰 최소 권한(5부) / 배포 환경·승인(6부) |
| `$GITHUB_OUTPUT` / `$GITHUB_ENV` / `$GITHUB_STEP_SUMMARY` | step 출력 / 다음 step 환경 변수 / Summary 마크다운. `::set-output`은 제거됨 |

### 4부 연습 문제

1. 2-2의 첫 워크플로를 연습 저장소에 커밋하고 **Actions** 탭에서 job 그래프를 확인하세요. `slow-test`가 `test`보다 20초 더 걸리는 것을 job 소요 시간에서, `build → (test, slow-test) → deploy` 순서를 그래프에서 확인하세요.
2. `test` job의 마지막에 `- run: exit 1`을 추가해 일부러 실패시키세요. `deploy`가 **skipped**로 표시되는지, 로그의 마지막 줄이 `Process completed with exit code 1.`인지 확인하고 원래대로 되돌리세요. 그다음 **Re-run failed jobs**로 실패한 job만 다시 돌려 보세요.
3. job에 `- run: env | sort`와 `- run: echo '${{ toJSON(github) }}'`를 넣어 실행하고, 브랜치 push와 PR에서 `GITHUB_REF`, `GITHUB_EVENT_NAME`, `github.event.pull_request.number` 값이 어떻게 다른지 비교하세요.
4. `actions/checkout` step을 지운 뒤 `- run: ls -la`를 실행해 작업 폴더가 비어 있는 것을 확인하고, 다시 넣어 저장소 파일이 나타나는지 보세요.
5. `runs-on: ubuntu-latest`를 `runs-on: ${{ matrix.os }}`와 `matrix: { os: [ubuntu-latest, windows-latest] }`로 바꾸고, 각 job의 로그 `Set up job`에서 이미지 이름과 OS 버전을 찾으세요. 검사 이름이 `test (ubuntu-latest)`처럼 바뀐 것도 확인하세요.
6. `workflow_dispatch`에 `choice` 입력을 하나 추가하고 **Run workflow** 버튼으로 실행해 로그에 입력값이 찍히는지 확인하세요. 파일이 기능 브랜치에만 있을 때 버튼이 보이지 않는 것도 확인하세요.
7. 6장의 실전 워크플로를 붙여 넣고(`package.json`이 없다면 `npm init -y`와 `"lint"`·`"test"`·`"build"` 스크립트에 `echo`를 넣어 흉내), PR을 열어 `build`가 skipped인지, `main`에 병합한 뒤 `dist` 아티팩트가 Summary에 생기는지 확인하세요.
8. 2부 6장의 브랜치 보호(또는 Rulesets)에서 **Require status checks to pass**에 `test (20)`, `test (22)`(또는 첫 워크플로라면 `test`)를 넣고, 테스트가 실패하는 PR을 열어 병합 버튼이 막히는지 확인하세요.

---
---

# 5부. 시크릿과 변수 관리

> 4부의 워크플로가 실제 서버나 클라우드에 배포하려면 API 키, 클라우드 자격 증명, 레지스트리 토큰이 필요합니다. 이 부는 **그 비밀을 어디에 두고 어떻게 다루는가**입니다. GitHub는 공개 저장소가 많은 곳이라 유출 사고가 특히 잦습니다. 한 번 잘못 다루면 회사 전체가 위험해지는 영역이므로 원칙부터 분명히 합니다. GitLab 5부의 CI/CD 변수·Masked·Protected·`CI_JOB_TOKEN`·`id_tokens`가 GitHub에서는 **Secrets·Variables·`GITHUB_TOKEN`·`permissions`·OIDC**로 대응됩니다.

## 1. 왜 시크릿을 코드에 넣으면 안 되나

### 1-1. 세 가지 이유

1. **Git은 잊지 않습니다.** 토큰을 커밋한 뒤 다음 커밋에서 지워도 이력에 영원히 남습니다. clone한 모든 사람, 포크한 모든 저장소가 그 커밋을 가지고 있습니다. 공개 저장소라면 **push 직후 몇 분 안에 봇이 수집**합니다. GitHub 공식 문서도 "push된 시크릿은 이미 노출된 것으로 간주하고 폐기·재발급하라"고 말합니다.
2. **워크플로 YAML은 Write 권한자 누구나 고칠 수 있습니다.** 어떤 개발자가 `run: echo $API_KEY`를 한 줄 넣고 push하면 로그에 찍힙니다. 포크에서 온 PR도 워크플로를 돌립니다(다만 시크릿은 전달되지 않습니다. 2장).
3. **로그와 아티팩트는 공유됩니다.** 공개 저장소의 Actions 로그는 **누구나** 볼 수 있고, 비공개라도 Read 권한자가 봅니다. 로그에 찍힌 비밀은 시크릿이 아닙니다.

### 1-2. 절대 하지 말 것

```yaml
# ✗ 이렇게 하지 마세요
env:
  API_KEY: "hardcoded-secret-value"          # YAML에 평문
jobs:
  deploy:
    steps:
      - run: echo "key is $API_KEY"           # 로그에 출력
      - run: curl -H "Authorization: Bearer <토큰을-여기-직접>" https://api.example.com   # 하드코딩
      - uses: actions/upload-artifact@v7
        with:
          path: .env                          # 시크릿 파일을 아티팩트로 업로드
```

```yaml
# ✓ 이렇게 합니다
jobs:
  deploy:
    steps:
      - run: curl -H "Authorization: Bearer $API_KEY" https://api.example.com
        env:
          API_KEY: ${{ secrets.API_KEY }}     # 값은 Settings > Secrets and variables에서
```

`.env`, `*.pem`, `id_rsa*`, `*.key`, `credentials.json`은 Git 기초 강의에서 배운 `.gitignore`에 반드시 넣습니다. GitHub의 [gitignore 템플릿](https://github.com/github/gitignore)에도 대부분 들어 있습니다.

### 1-3. 시크릿을 두는 곳: 계층

```
  가장 안전 ▲   OIDC로 키 없는 인증 (AWS/GCP/Azure/Vault). 저장할 시크릿 자체가 없음      ← 5장
             │   Environment secrets + 보호 규칙 (승인자, 특정 브랜치만)              ← 2장, 6부
             │   Repository / Organization secrets                                  ← 2장
             │   Variables (비밀 아닌 설정값만!)                                       ← 2장
  가장 위험 ▼   소스 코드·워크플로 YAML에 평문
```

GitHub의 Secrets는 세 수준에 둘 수 있습니다. **조직 Secrets**(조직 **Settings > Secrets and variables > Actions**, 어느 저장소에 줄지 접근 정책 지정), **저장소 Secrets**, **Environment secrets**(6부의 `staging`·`production` 환경에 딸린 시크릿). 같은 이름이 있으면 **환경 > 저장소 > 조직** 순으로 구체적인 쪽이 이깁니다. GitLab의 인스턴스·그룹·프로젝트 변수와 같은 구조입니다.

Dependabot과 Codespaces는 **별도의 보관함**(같은 화면의 Dependabot / Codespaces 탭)을 씁니다. Actions 시크릿을 만들었는데 Dependabot이 못 읽는다면 그 때문입니다.

이 강의의 기본 답은 **"저장소 Secrets에 두고, 프로덕션용은 Environment secrets + 보호 규칙으로"** 입니다. 클라우드 배포는 5장의 OIDC로 올라갑니다.

## 2. Secrets와 Variables

### 2-1. 무엇이 다른가

| | **Secrets** | **Variables** |
|---|---|---|
| 저장 | 암호화. 저장 후 **UI에서 값을 다시 볼 수 없음**(덮어쓰기만 가능) | 평문. 언제든 값을 보고 고칠 수 있음 |
| 로그 | 값이 로그에 나오면 자동으로 `***` 마스킹 | 마스킹 없음 |
| 참조 | `${{ secrets.API_KEY }}` | `${{ vars.APP_ENV }}` |
| 용도 | 토큰, 비밀번호, 개인키, 웹훅 URL | 배포 대상 이름, 버전, 기능 플래그, 빌드 옵션 |
| GitLab 대응 | Masked 변수 | Visible 변수 |

"비밀인가?"만 판단하면 됩니다. **비밀이면 Secret, 아니면 Variable.** 애매하면 Secret으로 두세요.

### 2-2. 추가 화면

**Settings > Secrets and variables > Actions**. Secrets 탭과 Variables 탭이 있고, 각 탭 안에 **Environment**·**Repository**·**Organization** 세 묶음이 보입니다.

<img src="images/github_secrets_settings.png" alt="Actions secrets and variables" width="720">

**New repository secret**을 누르면 Name과 Secret(값) 두 칸뿐입니다. GitLab처럼 Type·Protect·Masked를 고르는 체크박스는 없습니다. 마스킹은 항상 켜져 있고, "보호"는 Environment secrets로 대신합니다.

| 규칙 | 내용 |
|---|---|
| 이름 | 영문 대소문자·숫자·`_`만. **숫자로 시작 불가**, **`GITHUB_` 접두 불가**. 참조할 때 대소문자 구분 없음 |
| 크기 | 시크릿 하나 **48 KB**. 더 크면(예: 큰 인증서) 파일을 암호화해 저장소에 넣고 암호만 Secret으로 |
| 개수 | 저장소 100개, 환경 100개, 조직 1,000개 |
| Variables | 개수는 저장소 500·환경 100·조직 1,000. 하나 48 KB, 워크플로 한 번에 읽는 조직+저장소 변수 합계 256 KB |
| 권한 | 저장소 Secrets 관리는 **Admin**만. Write 권한자는 이름조차 볼 수 없음(워크플로에서 쓰기만 가능) |

터미널에서는 `gh`로 합니다. 값이 셸 히스토리에 남지 않도록 **표준 입력**으로 넣는 습관을 들이세요.

```bash
$ gh secret set API_KEY                     # 값을 물어보는 프롬프트에 붙여 넣기 (히스토리에 안 남음)
$ gh secret set API_KEY < api_key.txt       # 파일에서 읽기
$ gh secret set DEPLOY_KEY --env production # Environment secret
$ gh secret list
$ gh variable set APP_ENV --body "staging"
$ gh variable list
```

### 2-3. 워크플로에서 쓰기

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: 배포 API 호출
        env:                                    # ① 시크릿은 env:로 받아서
          API_KEY: ${{ secrets.API_KEY }}
          APP_ENV: ${{ vars.APP_ENV }}
        run: |                                  # ② 스크립트에서는 셸 변수로만 쓴다
          ./deploy.sh --env "$APP_ENV"
```

이 두 단계 패턴이 GitHub의 **권장 방식**입니다. `run: ./deploy.sh --key ${{ secrets.API_KEY }}`처럼 `${{ }}`를 스크립트 본문에 직접 끼워 넣으면, GitHub가 값을 **문자열로 치환한 뒤** 셸에 넘기기 때문에 값에 따옴표나 `;`가 들어 있으면 스크립트가 깨지거나 **스크립트 주입** 공격의 통로가 됩니다. 시크릿뿐 아니라 이슈 제목·PR 본문 같은 사용자 입력도 같은 이유로 반드시 `env:`를 거칩니다.

**자동 마스킹과 한계.** 로그에 시크릿 값이 그대로 나오면 `***`로 바뀝니다.

하지만 마스킹은 **정확히 일치하는 문자열**을 찾아 지우는 장치입니다.

- JSON 같은 **구조화된 값**을 하나의 시크릿으로 넣으면 그 안의 필드는 마스킹되지 않습니다. 공식 문서: "구조화된 데이터를 시크릿으로 쓰지 마세요." 필드마다 따로 시크릿을 만듭니다.
- `echo $API_KEY | base64`처럼 **변형**하면 마스킹을 우회합니다. 시크릿에서 **파생된 값**(예: 시크릿으로 만든 서명·토큰)은 `echo "::add-mask::$값"`으로 직접 등록해야 로그에서 지워집니다.
- 마스킹은 로그 노출을 줄이는 장치일 뿐 **보안 경계가 아닙니다.** 진짜 방어는 Admin 최소화, `permissions` 최소화(3장), 포크 PR에 시크릿을 주지 않는 기본 동작입니다.

**포크에서 온 PR.** `pull_request` 이벤트로 실행되는 워크플로에는 `GITHUB_TOKEN`(읽기 전용)을 제외한 **시크릿이 전달되지 않습니다.** 그래서 오픈 소스 저장소에서 외부 기여자의 PR이 시크릿을 훔쳐 갈 수 없습니다. 이 제한을 피하려고 `pull_request_target` 이벤트를 쓰면 시크릿과 쓰기 권한을 가진 채 포크의 코드를 다루게 되므로, 그 워크플로에서 **포크의 코드를 checkout해 실행하면 안 됩니다.** 처음이라면 `pull_request_target`은 쓰지 않는다고 기억해 두세요.

**스텝·잡 사이에 시크릿을 넘기지 마세요.** `$GITHUB_OUTPUT`이나 아티팩트로 시크릿을 전달하면 마스킹이 보장되지 않고 아티팩트는 다운로드할 수 있습니다. 필요한 잡에서 `${{ secrets.X }}`를 다시 참조하면 됩니다.

## 3. GITHUB_TOKEN과 권한 최소화

### 3-1. GITHUB_TOKEN이란

워크플로의 **잡마다 자동으로 발급되는 토큰**입니다. 정확히는 저장소에 설치된 GitHub Actions 앱의 **설치 토큰(installation access token)** 이고, 잡이 끝나면 만료됩니다(잡이 아무리 길어도 GitHub-hosted runner에서 최대 6시간). `${{ secrets.GITHUB_TOKEN }}` 또는 `${{ github.token }}`으로 참조하며, 직접 만들거나 저장할 필요가 없습니다. GitLab의 `CI_JOB_TOKEN`에 해당합니다.

`actions/checkout`이 비공개 저장소를 clone할 수 있는 것, 워크플로가 이슈에 코멘트를 달거나 릴리스를 만들 수 있는 것이 모두 이 토큰 덕분입니다.

```yaml
      - name: PR에 코멘트 달기
        env:
          GH_TOKEN: ${{ github.token }}                 # gh CLI는 GH_TOKEN 환경 변수를 읽음
        run: gh pr comment ${{ github.event.pull_request.number }} --body "빌드 통과 ✅"
```

### 3-2. 기본 권한: Settings에서

**Settings > Actions > General > Workflow permissions**에 두 가지 선택지가 있습니다.

| 선택지 | 뜻 |
|---|---|
| **Read repository contents and packages permissions** (권장, 기본) | `contents`·`packages`만 읽기. 나머지는 없음 |
| **Read and write permissions** | 모든 범위에 읽기·쓰기. 워크플로 하나가 뚫리면 저장소 전체를 고칠 수 있음 |
| ☐ **Allow GitHub Actions to create and approve pull requests** | 워크플로가 PR을 만들거나 승인할 수 있게 할지. 기본 꺼짐. 자동 승인 봇이 필요할 때만 |

2023년 2월부터 **새 저장소의 기본값은 읽기 전용**입니다. 그 전에 만든 저장소는 읽기·쓰기가 기본일 수 있으니 회사의 오래된 저장소는 이 화면을 한 번 확인하세요. 조직 저장소는 조직 **Settings > Actions > General**의 정책을 물려받습니다.

### 3-3. permissions 키로 잡마다 최소 권한

기본값을 읽기 전용으로 두고, **쓰기가 필요한 잡에만** YAML에서 필요한 범위를 켭니다.

```yaml
name: CI
on: [push, pull_request]

permissions:                 # 워크플로 전체 기본: 코드 읽기만
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm test

  comment:
    needs: test
    if: github.event_name == 'pull_request'
    runs-on: ubuntu-latest
    permissions:             # 이 잡만 PR 쓰기 추가
      contents: read
      pull-requests: write
    steps:
      - env:
          GH_TOKEN: ${{ github.token }}
        run: gh pr comment ${{ github.event.pull_request.number }} --body "테스트 통과"
```

`permissions:`에 **하나라도 적으면 적지 않은 범위는 전부 `none`** 이 됩니다. 그래서 잡 수준에서 `pull-requests: write`만 적으면 `contents`가 사라져 checkout이 실패합니다. 위처럼 필요한 것을 함께 적으세요.

| 범위 | 무엇을 | 자주 쓰는 경우 |
|---|---|---|
| `contents` | 코드·릴리스·태그 | `read`: checkout. `write`: 릴리스 만들기, 커밋 push |
| `pull-requests` | PR 코멘트·라벨·리뷰 | 결과 코멘트, 자동 라벨 |
| `issues` | 이슈 코멘트·라벨 | 자동 분류 봇 |
| `packages` | GHCR·Packages | `write`: 이미지 push (6부) |
| `id-token` | OIDC 토큰 발급 | `write`: 클라우드 인증 (5장). `read`는 없음 |
| `pages` / `deployments` | Pages 배포, 배포 상태 | 6부 |
| `checks` / `statuses` | 검사 결과·커밋 상태 | 테스트 리포터 액션 |
| `security-events` | Code scanning 결과 업로드 | CodeQL |
| `actions` | 워크플로 실행·아티팩트·캐시 관리 | 캐시 삭제 등 |
| `attestations` | 빌드 증명(attestation) 발행 | 공급망 서명 |

그 밖에 `discussions`, `artifact-metadata`, `code-quality`, `vulnerability-alerts` 등이 있습니다. `permissions: read-all` / `write-all`은 전부 읽기·쓰기, `permissions: {}`는 **전부 끔**입니다. checkout조차 필요 없는 잡(예: 알림 전송)에는 `{}`가 정답입니다.

### 3-4. GITHUB_TOKEN의 한계

- **이 저장소 안에서만** 동작합니다. 다른 저장소를 clone하거나 다른 저장소에 이슈를 만들 수 없습니다.
- `GITHUB_TOKEN`으로 push한 커밋이나 만든 PR은 **새 워크플로를 트리거하지 않습니다**(`workflow_dispatch`·`repository_dispatch` 제외). 무한 루프를 막기 위한 설계입니다. "봇이 push했는데 CI가 안 돌아요"의 원인이 대부분 이것입니다.
- 이 둘이 필요하면 4장의 **GitHub App 토큰**(권장) 또는 fine-grained PAT를 Secret으로 넣어 씁니다.

## 4. 토큰의 종류와 고르는 법

워크플로나 외부 시스템이 GitHub에 접근할 때 쓰는 토큰은 여러 종류입니다. GitLab보다 종류가 조금 적지만 "무엇을 언제"는 똑같이 헷갈립니다.

| 토큰 | 무엇 | 범위·수명 | 쓰는 곳 | 권장도 | GitLab 대응 |
|---|---|---|---|---|---|
| **`GITHUB_TOKEN`** | 잡마다 자동 발급 | 이 저장소, 잡 종료 시 만료 | 워크플로 안의 거의 모든 일. **첫 번째 선택** | ★★★ | `CI_JOB_TOKEN` |
| **GitHub App 설치 토큰** | 조직에 설치한 앱이 발급 | 앱에 허용한 저장소·권한, 1시간 | 다른 저장소 접근, 봇이 만든 PR로 CI 트리거, 사람과 무관한 자동화 | ★★★ | Project/Group access token |
| **Fine-grained PAT** | 내 계정의 토큰. 저장소·권한을 좁게 지정 | 지정한 저장소·권한, 만료 1~366일 또는 없음(조직 정책으로 상한 가능) | 내 컴퓨터에서 HTTPS·API·`gh`. 조직은 사용 승인 정책 가능 | ★★ | PAT(범위 축소판) |
| **PAT (classic)** | 내 계정의 토큰. `repo`, `workflow` 같은 넓은 스코프 | 내가 접근 가능한 **모든** 저장소 | 옛 도구 호환. fine-grained가 못 하는 일(소유하지 않은 공개 저장소에 쓰기 등) | ★ | PAT |
| **Deploy key** | 저장소에 등록한 SSH 공개키 | **저장소 1개**, 읽기(쓰기 선택), **만료 없음** | 배포 서버가 SSH로 clone/pull | ★★ | Deploy key |
| **OIDC 토큰** | 잡마다 GitHub가 발급하는 JWT | 몇 분, 클라우드가 검증 | AWS·GCP·Azure·Vault 인증 (5장) | ★★★ | `id_tokens` |

고르는 원칙은 GitLab과 같습니다. **가장 좁은 권한부터.** `GITHUB_TOKEN` → GitHub App → fine-grained PAT 순으로 넓혀 가고, **classic PAT는 워크플로에 넣지 않습니다.** 사람 계정의 PAT를 Secret에 넣으면 그 사람이 퇴사할 때 파이프라인이 멈추고, 유출되면 그 사람의 모든 저장소가 열립니다. GitHub도 "가능하면 fine-grained를, 자동화에는 GitHub App을" 권장합니다.

<img src="images/github_pat_fine_grained.png" alt="저장소 권한 선택기(Read-only)" width="600">

**GitHub App 토큰 발급 예.** 조직 Settings > Developer settings에서 앱을 만들고 저장소에 설치한 뒤, App ID와 개인키를 Secret으로 넣습니다.

```yaml
      - uses: actions/create-github-app-token@v3
        id: app-token
        with:
          app-id: ${{ vars.APP_ID }}                    # 비밀 아님 → Variable
          private-key: ${{ secrets.APP_PRIVATE_KEY }}   # 비밀 → Secret
      - uses: actions/checkout@v7
        with:
          repository: <조직>/<다른-저장소>
          token: ${{ steps.app-token.outputs.token }}
```

**다른 저장소 checkout**만 필요하다면 Deploy key도 됩니다. 그 저장소 **Settings > Deploy keys**에 공개키를 등록하고, 개인키를 Secret에 넣어 `actions/checkout@v7`의 `ssh-key:` 입력으로 넘깁니다.

**GHCR 로그인에는 추가 시크릿이 필요 없습니다.** `GITHUB_TOKEN`에 `packages: write`만 주면 됩니다.

```yaml
    permissions:
      contents: read
      packages: write
    steps:
      - uses: docker/login-action@v4
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
```

6부에서 이 잡을 이미지 빌드·push까지 완성합니다.

## 5. OIDC: 키 없는 클라우드 인증

### 5-1. 왜 필요한가

AWS 액세스 키를 Secret에 넣어 두는 것은 2장까지의 방법으로는 최선이지만, **장기 키가 GitHub에 저장되어 있다는 사실 자체**가 위험입니다. Admin이 워크플로를 고쳐 빼낼 수 있고, 주기적 교체를 사람이 해야 하고, 유출되면 만료될 때까지 유효합니다. OIDC(OpenID Connect)는 **저장할 키를 없애는** 방법입니다.

### 5-2. 흐름

핵심 아이디어는 **"GitHub가 '이 잡은 정말 `<내아이디>/github-practice`의 `main` 브랜치에서 돌고 있다'고 서명해 주면, 클라우드가 그 서명을 믿고 몇 분짜리 임시 자격을 내준다"** 입니다.

<img src="images/github_oidc_flow.png" alt="OIDC 인증 흐름" width="620">

```
  1. 잡 시작 ──▶ GitHub OIDC 공급자(token.actions.githubusercontent.com)가 서명된 JWT 발급
                 (sub: "repo:<내아이디>/github-practice:ref:refs/heads/main", aud, 저장소·브랜치·환경 정보)
  2. 잡이 그 JWT를 AWS / GCP / Azure / Vault에 제시
  3. 클라우드는 GitHub의 공개키로 서명을 검증하고, "이 저장소의 main만 허용" 같은 신뢰 정책과 대조
  4. 통과하면 몇 분~몇 시간짜리 임시 자격 증명을 내줌. 저장된 키는 어디에도 없음
```

워크플로 쪽 준비는 두 줄입니다. `permissions`에 `id-token: write`를 켜고, 클라우드별 인증 액션을 부릅니다.

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: production                   # 6부. sub 클레임에 environment가 들어감
    permissions:
      id-token: write                         # OIDC 토큰 발급 허용
      contents: read
    steps:
      - uses: actions/checkout@v7
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::<계정번호>:role/github-actions-deploy
          aws-region: ap-northeast-2
      - run: aws s3 sync ./dist s3://<버킷이름>/    # 임시 자격으로 실행. Secret 없음
```

클라우드 쪽에서는 GitHub를 **OIDC 신뢰 공급자**로 등록하고 IAM 역할의 신뢰 정책에 조건을 겁니다. AWS라면 요지는 이렇습니다.

```json
{
  "Effect": "Allow",
  "Principal": { "Federated": "arn:aws:iam::<계정번호>:oidc-provider/token.actions.githubusercontent.com" },
  "Action": "sts:AssumeRoleWithWebIdentity",
  "Condition": {
    "StringEquals": {
      "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
      "token.actions.githubusercontent.com:sub": "repo:<내아이디>/github-practice:environment:production"
    }
  }
}
```

GCP는 Workload Identity Federation + `google-github-actions/auth`, Azure는 Federated credentials + `azure/login`으로 같은 원리입니다. 설정은 클라우드별 문서를 따르되 **원리는 위 네 단계**로 같습니다.

### 5-3. sub 클레임을 좁히기

신뢰 정책의 `sub` 조건이 곧 **"누가 이 역할을 쓸 수 있나"** 입니다. 넓게 열면 OIDC의 의미가 없습니다.

| `sub` 값 | 허용 범위 |
|---|---|
| `repo:<소유자>/<저장소>:ref:refs/heads/main` | `main` 브랜치에서 실행된 잡만 |
| `repo:<소유자>/<저장소>:environment:production` | `production` 환경을 쓰는 잡만. **6부의 환경 보호 규칙(승인자·브랜치 제한)과 결합되어 가장 권장** |
| `repo:<소유자>/<저장소>:pull_request` | PR 이벤트의 잡. 프로덕션 역할에는 절대 열지 않기 |
| `repo:<소유자>/*` (StringLike) | 저장소 전부. 너무 넓음 |

> **2026년 7월 15일 이후 만든 저장소**는 기본 `sub` 형식에 소유자·저장소 **ID**가 들어갑니다: `repo:<소유자>@<소유자ID>/<저장소>@<저장소ID>:ref:refs/heads/main`. 저장소 이름을 바꿔도 신뢰 관계가 깨지지 않게 하려는 변경입니다. 그 이전 저장소는 위 표의 형식 그대로입니다. 신뢰 정책을 쓸 때는 문서의 예시 형식을 따르거나, 첫 인증 시도 뒤 클라우드 쪽 로그에 기록된 `sub` 값을 보고 맞추세요(JWT 전체를 Actions 로그에 출력하지는 마세요). 조직·저장소 수준에서 REST API로 `sub`에 들어갈 클레임을 커스터마이즈(`include_claim_keys`)할 수도 있습니다.

`aud`(대상)의 기본값은 저장소 소유자의 URL이며, AWS 액션은 `sts.amazonaws.com`으로 바꿔 요청합니다. 신뢰 정책의 `aud` 조건과 맞아야 합니다.

## 6. 유출 탐지와 대응

### 6-1. Secret scanning

GitHub는 저장소의 **모든 커밋, 이슈, PR 본문, 위키**에서 수백 가지 토큰 패턴을 찾습니다. **공개 저장소에서는 무료로 자동 실행**되며 두 갈래로 동작합니다.

- **파트너 알림**: AWS·Google·Slack·Stripe 등 파트너 서비스의 토큰이 공개 저장소에 노출되면 GitHub가 **그 서비스에 직접 통보**하고, 서비스가 토큰을 자동 폐기하는 경우가 많습니다. 공개 저장소는 소유자가 아무 설정을 하지 않아도 동작합니다.
- **사용자 알림**: 저장소 **Security > Secret scanning alerts**에 항목이 생기고 관리자에게 이메일이 갑니다. 2024년 3월부터 새 공개 저장소는 기본으로 켜져 있습니다. **Settings > Advanced Security**에서 확인합니다.

<img src="images/github_secret_scanning_alerts.png" alt="Secret scanning alerts 목록" width="720">

**비공개·내부 저장소**에서는 **GitHub Secret Protection** [GHAS]이 필요합니다. 2025년 4월부터 GHAS 묶음에서 분리되어 **Team 요금제 이상**에서 따로 살 수 있고(활성 커미터당 월 과금, 작성 시점 미화 19달러), Secret scanning·Push protection·AI 기반 일반 비밀번호 탐지·커스텀 패턴·유효성 검사·위임 우회(delegated bypass)가 들어 있습니다. GitLab의 Pipeline Secret Detection(Free)과 달리 GitHub는 비공개 저장소의 탐지가 유료라는 점이 큰 차이입니다. 유료가 아니라면 [gitleaks](https://github.com/gitleaks/gitleaks)나 [trufflehog](https://github.com/trufflesecurity/trufflehog)를 4부의 워크플로 잡으로 돌려 비슷한 효과를 냅니다.

### 6-2. Push protection

탐지보다 한 단계 앞에서, **push가 서버에 도착하는 순간 시크릿 패턴을 검사해 push 자체를 거절**합니다. 이력에 남지 않으니 6-3의 사후 처리를 할 필요가 없어집니다. GitLab의 Secret push protection [Ultimate]에 해당하지만, GitHub는 **공개 저장소에서 무료**입니다.

<img src="images/github_push_protection_blocked.png" alt="Push protection 우회 사유 선택" width="440">

두 층으로 켜집니다.

| 층 | 어디서 | 범위 |
|---|---|---|
| **사용자 수준** (Push protection for yourself) | 내 **Settings > Code security > Push protection for yourself** | 2024년 2월부터 모든 계정에 **기본 켜짐**. 내가 **어느 공개 저장소**에 push하든 차단 |
| **저장소 수준** | 저장소 **Settings > Advanced Security > Push protection** | 새 공개 저장소는 기본 켜짐. 비공개는 [GHAS] |

차단되면 터미널에 어떤 파일 어느 줄에 어떤 종류의 시크릿이 있는지와 함께 우회용 URL이 나옵니다. 정말 시크릿이 아니라면(예: 문서의 예시 문자열) 화면에서 **It's used in tests / It's a false positive / I'll fix it later** 중 사유를 골라 우회할 수 있습니다. 우회는 기록되고 저장소 수준 보호가 켜져 있으면 알림이 생깁니다. 조직은 [GHAS]의 **위임 우회**로 "우회는 보안팀 승인 후에만"으로 잠글 수 있습니다.

> **"I'll fix it later"는 거의 항상 잘못된 선택**입니다. 이 사유로 우회한 시크릿은 이미 이력에 들어갔으므로 6-3의 절차를 밟아야 합니다. 차단 메시지가 나오면 그 커밋을 `git commit --amend`(마지막 커밋) 또는 `git rebase -i`로 고쳐서 다시 push하세요.

### 6-3. 이미 유출됐을 때: 순서가 중요하다

1. **즉시 폐기(revoke)하고 새로 발급합니다.** 이력에서 지우는 것은 두 번째입니다. GitHub 공식 문서도 "push된 시크릿은 노출된 것으로 간주하고 폐기·교체하라"고 못 박습니다. 공개 저장소라면 이미 봇이 가져갔다고 보면 됩니다.
2. 새 값을 Secrets에 넣고 워크플로를 다시 돌립니다.
3. 그 시크릿으로 접근 가능했던 시스템의 **접근 로그**(클라우드 CloudTrail, 서비스 감사 로그, GitHub 조직 Audit log)를 확인합니다. 누가 언제 썼는지 보고 피해 범위를 정합니다.
4. 이력에서 제거가 필요하면(공개 저장소, 규정) [git filter-repo](https://github.com/newren/git-filter-repo) 2.47 이상의 `--sensitive-data-removal`로 재작성하고 `git push --force --mirror`합니다. 그다음 **GitHub Support에 요청**해 PR에 남은 참조와 서버 캐시를 정리(가비지 컬렉션)받아야 합니다. 팀원은 옛 이력 위의 브랜치를 **merge가 아니라 rebase**해야 하고, **포크에는 그대로 남으므로** 포크 소유자에게 따로 연락해야 합니다. 이만큼 번거롭기 때문에 1번이 먼저입니다.
5. **재발 방지**: `.gitignore` 보강, Push protection 확인, 로컬 pre-commit 훅(gitleaks), 그리고 6-4의 체크리스트.

### 6-4. 팀의 시크릿 위생 체크리스트

- [ ] 시크릿은 YAML이 아니라 **Settings > Secrets and variables**에. 프로덕션용은 **Environment secrets**(6부) + 보호 규칙
- [ ] **Settings > Actions > General > Workflow permissions**가 **Read repository contents and packages**다
- [ ] 모든 워크플로에 `permissions:`를 명시하고, 쓰기는 필요한 잡에만 준다
- [ ] 저장소 **Admin이 최소 인원**이다 (Secrets를 만질 수 있는 사람)
- [ ] 워크플로에 classic PAT가 없다. `GITHUB_TOKEN` → GitHub App → fine-grained PAT 순으로 골랐다
- [ ] 모든 PAT에 **만료일**이 있고, Deploy key는 읽기 전용이다
- [ ] 액션은 메이저 태그(`@v4`) 대신 **커밋 SHA로 고정**하고, Dependabot(`package-ecosystem: github-actions`)이 업데이트 PR을 올린다
- [ ] `.gitignore`에 `.env`, `*.pem`, `id_rsa*`, `*.key`가 있다
- [ ] **Push protection**과 **Secret scanning**이 켜져 있고(공개는 기본, 비공개는 [GHAS] 또는 gitleaks 잡), 알림을 받는 **담당자**가 정해져 있다
- [ ] 클라우드 배포는 장기 키 대신 **OIDC**로 가고, `sub` 조건이 `environment:production`처럼 좁다
- [ ] `pull_request_target`을 쓰는 워크플로가 없거나, 있다면 포크 코드를 checkout하지 않는다

---

## 5부 정리

| 주제 | 요점 |
|---|---|
| 원칙 | 시크릿은 코드·YAML에 넣지 않는다. Git은 잊지 않고, 공개 저장소 로그는 누구나 보고, 봇은 몇 분 안에 긁는다 |
| Secrets vs Variables | 비밀이면 `${{ secrets.X }}`(암호화·`***`·다시 못 봄), 아니면 `${{ vars.X }}`. 환경 > 저장소 > 조직 |
| 쓰는 법 | `env:`로 받아 `$X`로. `run:`에 `${{ }}` 직접 보간 금지(스크립트 주입). 구조화된 값·파생 값은 마스킹 안 됨 → `::add-mask::` |
| 포크 PR | `pull_request`에는 시크릿 미전달. `pull_request_target`은 포크 코드 실행 금지 |
| **`GITHUB_TOKEN`** | 잡마다 자동 발급, 잡 끝나면 만료. 기본 읽기 전용(2023.2~). `permissions:`로 잡마다 최소 권한. 하나라도 적으면 나머지는 `none` |
| 한계 | 다른 저장소 불가, 자기가 만든 push·PR은 워크플로 미트리거 → GitHub App |
| 토큰 | `GITHUB_TOKEN` → GitHub App → fine-grained PAT. **classic PAT는 워크플로 금지**. Deploy key는 저장소 1개·SSH |
| OIDC | `id-token: write` + 클라우드 신뢰 정책의 `sub` 조건. 저장할 키 없음. `environment:production`으로 좁히기 |
| 탐지 | Secret scanning·Push protection은 **공개 무료·기본 켜짐**, 비공개는 [GHAS] Secret Protection(Team+) |
| 유출 시 | **폐기·재발급 먼저**, 로그 확인, 이력 정리(filter-repo + Support)는 마지막 |

### 5부 연습 문제

1. **Settings > Secrets and variables > Actions**에 Secret `API_KEY`(값은 아무 문자열 12자 이상)와 Variable `APP_ENV`(값 `staging`)를 만드세요. 워크플로에서 둘을 `env:`로 받아 `echo`하고, 로그에서 어느 것이 `***`로 나오는지 확인하세요.
2. 같은 잡에서 `echo "$API_KEY" | base64`를 실행해 마스킹이 우회되는 것을 확인하고, 그 출력값을 `::add-mask::`로 등록하는 스텝을 앞에 추가해 다시 확인하세요. 확인 후 그 스텝들은 삭제하세요.
3. **Settings > Actions > General > Workflow permissions**가 무엇으로 되어 있는지 확인하세요. 그다음 4부의 `CI` 워크플로에 `permissions: contents: read`를 넣고, `gh pr comment`로 코멘트를 남기는 스텝을 추가해 **권한 부족으로 실패**하는 로그를 읽어 보세요. 잡에 `pull-requests: write`를 추가해 통과시키세요.
4. 위 3번의 잡에서 `permissions:`에 `pull-requests: write`만 남기고 `contents: read`를 지웠을 때 어느 스텝이 왜 실패하는지 확인하세요.
5. **아바타 > Settings > Developer settings > Personal access tokens > Fine-grained tokens**에서 연습 저장소 하나에 `Contents: Read-only`만 준 토큰을 7일 만료로 만들고, 새 폴더에서 `git clone https://<토큰>@github.com/<내아이디>/github-practice.git`이 되는지, push는 거절되는지 확인하세요. 확인 후 토큰을 **삭제**하세요.
6. 워크플로 잡에 `permissions: id-token: write`를 주고, [GitHub 문서의 OIDC 디버그 예시](https://docs.github.com/en/actions/reference/security/oidc)를 참고해 JWT의 `sub`·`aud` 클레임 값만 출력해 보세요(토큰 전체를 출력하지 마세요). 여러분의 저장소가 2026년 7월 15일 전후 어느 형식인지 확인하세요.
7. 내 **Settings > Code security**에서 Push protection for yourself가 켜져 있는지, 연습 저장소 **Settings > Advanced Security**에서 Secret scanning과 Push protection이 켜져 있는지 확인하세요. **실제 토큰이나 실제 형식을 흉내 낸 값으로 차단을 시험하지 마세요.** 차단이 어떻게 보이는지는 6-2의 화면과 [공식 문서](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)로 확인합니다.
8. 6-4의 체크리스트를 연습 저장소(그리고 가능하면 회사 저장소 하나)에 대조해 채워 보세요.

---
---

# 6부. 배포와 실무 워크플로

> 4부에서 만든 `CI` 워크플로 옆에 **배포 워크플로**를 하나 더 두고, GitHub가 "어느 커밋이 어디에 배포됐나"를 **추적**하게 만듭니다. 정적 사이트(Pages)와 컨테이너 이미지(GHCR), 릴리스를 다루고, 마지막으로 1~5부를 **한 팀의 하루**로 엮습니다. GitLab 6부와 장 구성이 같습니다.

## 1. Environments와 배포 추적

### 1-1. Environment란

**Environment(환경)** 는 애플리케이션이 배포되는 **목적지**입니다. `staging`, `production`, `github-pages`처럼 이름을 붙입니다. 잡에 `environment:`를 적으면 GitHub가 그 잡을 **배포(deployment)** 로 기록하고, 환경마다 **시크릿·변수·보호 규칙**을 따로 둘 수 있습니다. GitLab의 `environment:` 키워드와 이름도 역할도 같습니다.

환경은 **Settings > Environments > New environment**에서 미리 만들어도 되고, 워크플로에 처음 등장하면 자동으로 만들어집니다(단, 보호 규칙은 화면에서 직접 설정). 잡에서는 두 가지 형태로 씁니다.

```yaml
# 이름만
environment: staging

# 이름 + 배포된 주소(Deployments 화면에 "View deployment" 버튼으로 표시)
environment:
  name: staging
  url: https://staging.example.com
```

4부의 `ci.yml`은 테스트·빌드까지였습니다. 배포는 **별도 파일** `.github/workflows/deploy.yml`로 둡니다. 먼저 `main` 병합 → `staging` 자동 배포만 넣은 첫 버전입니다.

```yaml
# .github/workflows/deploy.yml (1차: staging만)
name: Deploy

on:
  push:
    branches: [main]            # main에 병합될 때마다

permissions:
  contents: read                # 5부 원칙: 필요한 권한만

jobs:
  deploy-staging:
    runs-on: ubuntu-latest
    environment:
      name: staging
      url: https://staging.example.com
    steps:
      - uses: actions/checkout@v7
      - run: ./deploy.sh staging  # 실제 배포 명령. 연습에서는 echo로 대체
```

이렇게 배포한 기록은 두 곳에서 봅니다.

- **Code 탭 오른쪽 Deployments 카드**(또는 `github.com/<소유자>/<저장소>/deployments`): 환경별로 **Active**(지금 살아 있는 배포)와 이력. 각 배포를 누르면 어느 커밋·어느 워크플로 실행이 배포했는지, `url`을 적었다면 **View deployment** 버튼.
- **Settings > Environments**: 환경 목록과 각 환경의 보호 규칙·시크릿·변수.

<img src="images/github_env_deployments_page.png" alt="Code 탭 Environments 카드" width="720">

"지난주 화요일에 프로덕션에 뭐가 올라갔지?"에 답하는 화면이 Deployments입니다. GitLab의 **Operate > Environments**에 해당합니다. 다만 GitLab의 "재배포(롤백)" 버튼은 없습니다. GitHub에서 롤백은 **이전 커밋의 워크플로 실행을 찾아 Re-run all jobs**(그 커밋 그대로 다시 배포됨) 또는 `workflow_dispatch`에 배포할 태그를 입력받는 방식으로 만듭니다.

### 1-2. PR 미리보기: Review apps 대응

GitLab의 **Review apps**(MR마다 임시 환경)에 딱 맞는 내장 기능은 GitHub에 **없습니다.** 실무에서는 두 가지로 해결합니다.

| 방법 | 어떻게 | 언제 |
|---|---|---|
| **외부 호스팅의 PR 프리뷰** | Vercel, Netlify, Cloudflare Pages 같은 서비스의 GitHub App을 설치하면 PR마다 미리 보기 URL을 **Checks와 코멘트**로 달아 줌 | 프런트엔드·정적 사이트. 가장 흔한 방식 |
| **직접 구성** | `pull_request` 이벤트 워크플로에서 `environment: name: preview-${{ github.event.number }}`로 배포하고, PR이 닫히면(`types: [closed]`) 정리 잡 실행 | 자체 인프라(k8s 네임스페이스 등)가 있을 때 |

GitHub Pages는 저장소당 사이트가 하나라서 PR별 프리뷰에는 맞지 않습니다. 이 강의에서는 프리뷰를 만들지 않고, `staging`과 `production` 두 환경만 씁니다.

### 1-3. 배포 승인과 보호 규칙

**Settings > Environments > production**을 열면 **Deployment protection rules**가 있습니다. GitLab의 **Protected environments**(Premium)에 해당합니다.

| 규칙 | 뜻 | 요금제 |
|---|---|---|
| **Required reviewers** | 지정한 사람·팀(**최대 6**) 중 **한 명**이 승인해야 잡이 진행. **Prevent self-review**를 켜면 배포를 트리거한 사람은 자기 배포를 승인 못 함 | 공개 저장소 무료. 비공개 저장소는 **[Enterprise]** |
| **Wait timer** | 잡 시작 전 대기 시간(분). 최대 43,200분(30일). "스테이징 올리고 10분 뒤 프로덕션" 같은 규칙 | 공개 무료. 비공개 **[Enterprise]** |
| **Allow administrators to bypass configured protection rules** | Admin은 규칙을 건너뛸 수 있게 (기본 켬). 프로덕션은 끄기 권장 | |
| **Custom deployment protection rules** | GitHub App이 외부 조건(모니터링 정상, 티켓 승인 등)을 확인해 허용 | |
| **Deployment branches and tags** | 이 환경에 배포할 수 있는 ref 제한: **No restriction** / **Protected branches only** / **Selected branches and tags**(패턴 `main`, `v*`) | 공개 무료. 비공개는 **[공개 또는 유료]** |
| **Environment secrets / variables** | 이 환경의 잡에만 주입되는 값. 저장소 시크릿과 이름이 같으면 환경 값이 이김(5부 1장 계층) | 공개 무료. 비공개는 **[공개 또는 유료]** |

Free 계정의 **공개 저장소에서는 이 표의 전부**가 됩니다. 비공개 저장소라면 Environments 자체와 환경 시크릿·Deployment branches는 Pro/Team부터, 승인(Required reviewers)과 대기 시간은 Enterprise부터입니다. Free 비공개 저장소에서 "승인 후 배포"가 필요하면 `workflow_dispatch`(사람이 버튼을 눌러 시작) + `main`·`v*` 보호(2부 6장)로 비슷한 통제를 만듭니다.

**승인은 이렇게 흘러갑니다.** `production` 환경에 Required reviewers를 걸어 두면, 그 잡은 **Waiting** 상태로 멈추고 리뷰어에게 알림이 갑니다. 리뷰어는 워크플로 실행 요약 페이지의 **Review deployments** 버튼 → 환경 체크 → 코멘트 → **Approve and deploy** 또는 **Reject**. 승인 전에는 잡이 **환경 시크릿에 접근할 수 없습니다.** 즉 검토되지 않은 코드가 프로덕션 시크릿을 읽는 일이 원리적으로 막힙니다.

이제 `deploy.yml`을 완성합니다. `main` 병합은 `staging` 자동, `v*` 태그는 `production`(승인 필요). 같은 이름의 시크릿 `API_KEY`를 두 환경에 **다른 값**으로 넣어 두면 잡의 `environment:`에 따라 알맞은 값이 주입됩니다.

```yaml
# .github/workflows/deploy.yml (완성)
name: Deploy

on:
  push:
    branches: [main]            # main 병합 → staging 자동 배포
    tags: ['v*']                # v1.0.0 같은 태그 → production 배포(승인 필요)
  workflow_dispatch:            # 수동 실행(재배포용)

permissions:
  contents: read

concurrency:
  group: deploy-${{ github.ref }}
  cancel-in-progress: false     # 배포는 중간에 끊지 않는다

jobs:
  deploy-staging:
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment:
      name: staging
      url: https://staging.example.com
    env:
      API_KEY: ${{ secrets.API_KEY }}   # staging 환경 시크릿의 값
    steps:
      - uses: actions/checkout@v7
      - run: ./deploy.sh staging

  deploy-production:
    if: startsWith(github.ref, 'refs/tags/v')
    runs-on: ubuntu-latest
    environment:
      name: production                  # Required reviewers 승인 후에야 실행
      url: https://example.com
    env:
      API_KEY: ${{ secrets.API_KEY }}   # production 환경 시크릿의 값(다른 값)
    steps:
      - uses: actions/checkout@v7
      - run: ./deploy.sh production
```

`production` 환경의 **Deployment branches and tags**를 `Selected branches and tags: v*`로 제한해 두면, 누가 워크플로를 고쳐 기능 브랜치에서 `deploy-production`을 실행하려 해도 환경 규칙이 거절합니다. 워크플로 파일이 아니라 **환경 설정**이 마지막 방어선이라는 점이 중요합니다.

## 2. GitHub Pages와 컨테이너 이미지(GHCR)

### 2-1. GitHub Pages

**GitHub Pages**는 저장소의 정적 파일(HTML·CSS·JS, 문서 사이트)을 무료로 호스팅하는 기능입니다. 사이트는 두 종류입니다.

| 종류 | 저장소 이름 | 주소 |
|---|---|---|
| **사용자·조직 사이트** | 반드시 `<소유자>.github.io` | `https://<소유자>.github.io` |
| **프로젝트 사이트** | 아무 저장소 | `https://<소유자>.github.io/<저장소>/` |

비공개 저장소의 Pages는 [공개 또는 유료]이고, 사이트 자체는 저장소가 비공개여도 **항상 인터넷에 공개**됩니다. 비밀 문서를 Pages로 올리면 안 됩니다.

**Settings > Pages > Build and deployment > Source**에서 배포 방식을 고릅니다.

| Source | 어떻게 | 언제 |
|---|---|---|
| **Deploy from a branch** | 지정한 브랜치의 `/`(루트) 또는 `/docs` 폴더를 그대로(또는 Jekyll로 빌드해) 공개 | 빌드 과정이 없는 단순 HTML·마크다운 |
| **GitHub Actions** | 워크플로가 빌드해 `upload-pages-artifact`로 올리고 `deploy-pages`로 배포 | 프레임워크 빌드(Vite, Next.js, Docusaurus 등)가 필요할 때. 배포 과정이 4~5부의 규칙 안에 들어옴 |

GitHub Actions 방식의 워크플로는 GitHub가 제안하는 **starter workflow**를 거의 그대로 씁니다. 파일 하나로 빌드와 배포를 한 잡에 담은 최소형입니다.

```yaml
# .github/workflows/pages.yml
name: Deploy Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write                  # Pages 배포
  id-token: write               # deploy-pages가 OIDC 토큰으로 배포 출처를 증명(5부 5장)

concurrency:
  group: pages
  cancel-in-progress: false     # 진행 중인 배포는 끊지 않고, 대기 중인 것만 최신으로 교체

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment:
      name: github-pages                              # 자동 생성되는 환경
      url: ${{ steps.deployment.outputs.page_url }}   # 배포된 사이트 주소
    steps:
      - uses: actions/checkout@v7
      # (프레임워크라면 여기서 setup-node → npm ci → npm run build)
      - uses: actions/configure-pages@v6
      - uses: actions/upload-pages-artifact@v5
        with:
          path: ./site                                # 공개할 폴더(빌드 결과물)
      - id: deployment
        uses: actions/deploy-pages@v5
```

- `github-pages` 환경은 Source를 GitHub Actions로 바꾸면 **자동으로 만들어지며**, 기본 브랜치에서만 배포되도록 Deployment branches 규칙이 걸립니다. 다른 브랜치에서 이 워크플로를 돌리면 "not allowed to deploy to github-pages due to environment protection rules"로 실패하는 것이 정상입니다.
- 배포가 끝나면 **Settings > Pages** 상단과 Deployments 카드에 사이트 주소가 표시됩니다. 커스텀 도메인은 같은 화면의 **Custom domain**(DNS의 CNAME 설정 필요, **Enforce HTTPS** 켜기).

### 2-2. GitHub Container Registry(GHCR)

저장소(정확히는 소유자)마다 **Packages** 레지스트리가 딸려 옵니다. 컨테이너 이미지의 주소는 `ghcr.io/<소유자>/<이미지이름>`입니다. GitLab의 **Deploy > Container Registry**(`registry.gitlab.com/<그룹>/<프로젝트>`)에 해당합니다. Docker Hub 계정 없이, 저장소 권한 그대로 이미지를 push·pull합니다.

이미지를 빌드해 push하는 잡입니다. GitLab과 달리 **Docker-in-Docker가 필요 없습니다.** GitHub-hosted Ubuntu Runner에는 Docker가 이미 설치되어 있고, 공식 `docker/*` 액션을 조합합니다.

```yaml
# .github/workflows/image.yml
name: Build image

on:
  push:
    branches: [main]
    tags: ['v*']
  pull_request:

env:
  IMAGE: ghcr.io/${{ github.repository }}     # ghcr.io/<소유자>/<저장소> (소문자여야 함)

jobs:
  build-image:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write                          # GITHUB_TOKEN으로 GHCR에 push할 권한(5부 3장)
    steps:
      - uses: actions/checkout@v7

      - uses: docker/login-action@v4           # 5부 원칙: 추가 시크릿 없이 GITHUB_TOKEN으로 로그인
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - id: meta                               # 태그·라벨 자동 생성
        uses: docker/metadata-action@v6
        with:
          images: ${{ env.IMAGE }}
          tags: |
            type=ref,event=branch                    # main → :main
            type=sha                                 # 커밋 → :sha-a1b2c3d  (롤백의 근거)
            type=semver,pattern={{version}}          # v1.2.0 태그 → :1.2.0
            type=semver,pattern={{major}}.{{minor}}  #             → :1.2

      - uses: docker/build-push-action@v7
        with:
          context: .
          push: ${{ github.event_name != 'pull_request' }}   # PR에서는 빌드만(검증), push 안 함
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
```

- 로그인에 쓴 것은 **`GITHUB_TOKEN`** 입니다. 5부에서 배운 대로 **추가 시크릿이 필요 없고**, 잡이 끝나면 만료됩니다. GitLab의 `CI_JOB_TOKEN`으로 레지스트리에 로그인하는 것과 같습니다.
- 워크플로에서 `GITHUB_TOKEN`으로 push한 패키지는 **그 저장소에 자동으로 연결**되고 저장소의 권한을 상속합니다. 수동으로 연결하려면 Dockerfile에 `LABEL org.opencontainers.image.source=https://github.com/<소유자>/<저장소>`를 넣습니다.
- 태그에 **커밋 SHA**가 들어가야 "어느 커밋으로 만든 이미지인지"가 남고 롤백이 가능합니다. `latest`만 쓰지 마세요.
- 처음 push된 패키지의 가시성은 **Private**이 기본입니다. 저장소 첫 화면 오른쪽 **Packages** 카드 → 패키지 → **Package settings**에서 가시성 변경(공개 패키지는 누구나 익명 pull), 접근 권한(Manage Actions access), 오래된 버전 삭제 정책을 관리합니다. 조직 패키지는 조직 페이지의 **Packages** 탭에서도 보입니다.

<img src="images/github_ghcr_package_page.png" alt="패키지 페이지와 Package settings" width="720">

### 2-3. 배포 서버에서 pull

- **공개 패키지**: 로그인 없이 `docker pull ghcr.io/<소유자>/<저장소>:sha-a1b2c3d`.
- **비공개 패키지**: GitHub Packages는 현재 **Personal access token (classic)** 만 지원합니다(fine-grained PAT는 패키지 권한이 없음. 공식 문서 기준). 배포 전용 계정(또는 GitHub App)으로 `read:packages` 스코프만 가진 **만료일 있는** classic 토큰을 만들어 서버의 시크릿 저장소에 둡니다(5부 4장 원칙).

```bash
# 배포 서버에서 (토큰은 파일·환경변수로 주입, 명령줄에 직접 쓰지 않기)
$ echo "$CR_PAT" | docker login ghcr.io -u <배포계정> --password-stdin
$ docker pull ghcr.io/<소유자>/<저장소>:sha-a1b2c3d
```

토큰을 서버에 두고 싶지 않다면, **배포 잡 안에서** 서버에 SSH로 들어가 `GITHUB_TOKEN`으로 로그인·pull하게 만드는 방법도 있습니다. 토큰은 잡이 끝나면 만료되므로 서버에 장기 비밀이 남지 않습니다.

## 3. Releases와 태그

### 3-1. 태그에서 릴리스로

Git 태그(`v1.0.0`)는 "이 커밋이 1.0.0이다"라는 이름표일 뿐입니다. GitHub **Release**는 그 태그에 **릴리스 노트, 다운로드 자산(빌드 파일), 소스 코드 zip/tar.gz**를 붙인 페이지입니다. 저장소 첫 화면 오른쪽 **Releases** 카드 또는 `github.com/<소유자>/<저장소>/releases`. GitLab의 **Deploy > Releases**와 같습니다.

<img src="images/github_release_new_form.png" alt="Draft a new release 폼" width="720">

**Releases > Draft a new release** 폼의 항목입니다.

| 항목 | 요령 |
|---|---|
| **Choose a tag** | 기존 태그 선택, 또는 새 이름(`v1.0.0`)을 입력하면 **Create new tag on publish**로 발행 시 태그 생성. Target은 태그를 찍을 브랜치(`main`) |
| **Previous tag** | 노트 자동 생성의 비교 기준. 보통 Auto |
| **Release title** | `v1.0.0` 또는 `1.0.0: 로그인 개선` |
| **Generate release notes** | 버튼 하나로 **이전 릴리스 이후 병합된 PR 목록·새 기여자·Full Changelog 링크**를 채워 줌 |
| **Attach binaries** | 빌드 결과물 드래그. 소스 zip/tar.gz는 자동 첨부 |
| **Set as a pre-release** / **Set as the latest release** | 베타 표시 / 이 릴리스를 "Latest"로(README 옆 배지·API의 latest) |

자동 생성 노트의 **분류**는 `.github/release.yml`로 정합니다. PR의 **라벨**(2부 2장)이 카테고리를 결정하므로, 라벨을 성실히 달면 릴리스 노트가 공짜로 나옵니다.

```yaml
# .github/release.yml
changelog:
  exclude:
    labels: [skip-changelog]
    authors: [dependabot]              # 봇 PR은 노트에서 제외
  categories:
    - title: 🛠 Breaking Changes
      labels: [breaking-change]
    - title: 🎉 New Features
      labels: [enhancement]
    - title: 🐛 Bug Fixes
      labels: [bug]
    - title: Other Changes
      labels: ["*"]                    # 나머지 전부
```

만드는 방법은 셋입니다.

| 방법 | 절차 |
|---|---|
| 웹 | 위 폼에서 **Publish release** |
| `gh` | `gh release create v1.0.0 --generate-notes` (자산은 뒤에 파일 경로 나열: `gh release create v1.0.0 dist/*.zip --generate-notes`) |
| 워크플로 | 태그 push를 트리거로 자동 생성. GitLab의 `release:` 키워드에 해당 |

```yaml
# .github/workflows/release.yml
name: Release

on:
  push:
    tags: ['v*']

jobs:
  release:
    runs-on: ubuntu-latest
    permissions:
      contents: write                  # 릴리스 생성에 필요(GITHUB_TOKEN)
    steps:
      - uses: actions/checkout@v7
      # (빌드해서 dist/ 만들기)
      - uses: softprops/action-gh-release@v3
        with:
          files: dist/*
          generate_release_notes: true
```

`gh`를 쓰고 싶다면 액션 대신 `run: gh release create "$GITHUB_REF_NAME" dist/* --generate-notes`에 `env: GH_TOKEN: ${{ github.token }}`을 붙여도 같습니다.

### 3-2. 버전 번호와 태그 보호

- **시맨틱 버저닝** `MAJOR.MINOR.PATCH`(`v1.2.0`): 호환 안 되는 변경이면 MAJOR, 기능 추가면 MINOR, 버그 수정이면 PATCH. 마일스톤 `v1.0`(2부)이 닫히면 태그 `v1.0.0`을 찍는 식으로 맞춥니다.
- **태그 보호**는 2부 6장의 Rulesets에서 **New tag ruleset**으로 만듭니다. Target에 패턴 `v*`, 규칙은 **Restrict creations**(bypass 목록만 생성 가능), **Restrict updates**, **Restrict deletions**. Bypass list에 Repository admin 또는 릴리스 담당 팀만 넣습니다.

<img src="images/github_ruleset_tag_target.png" alt="New tag ruleset 메뉴" width="600">

이렇게 하면 1장의 "태그 `v*` = 프로덕션 배포" 규칙이 **권한**과 연결됩니다. 릴리스 담당자만 태그를 만들 수 있고, 태그가 만들어지면 `Deploy`가 `production` 승인을 기다리고, `Release`가 릴리스 페이지를 만듭니다.

```bash
$ git tag -a v1.0.0 -m "1.0.0: 로그인 버그 수정, 검색 추가"
$ git push origin v1.0.0      # → Release 워크플로(릴리스 생성) + Deploy 워크플로(production 승인 대기)
```

## 4. GitHub Flow: 브랜치 전략

### 4-1. 세 가지 전략 비교

| 전략 | 모양 | 장점 | 단점 |
|---|---|---|---|
| **Git Flow** | `main` + `develop` + `feature/*` + `release/*` + `hotfix/*` | 역할이 분명. 정기 릴리스 제품, 여러 버전 동시 유지에 맞음 | 브랜치가 많고 병합이 잦아 복잡. 웹 서비스에는 과함 |
| **GitHub Flow** | `main` + 짧은 기능 브랜치. PR로 리뷰·검사 후 병합 | 단순. 지속 배포와 코드 리뷰에 맞음. GitHub의 모든 기능이 이 흐름을 전제로 설계됨 | "스테이징 거쳐 프로덕션" 같은 단계는 브랜치가 아니라 **Environments·태그**로 표현해야 함 |
| **Trunk-based** | `main` 하나에 하루에도 여러 번 작은 커밋/PR. 미완성 기능은 feature flag로 숨김 | 통합이 가장 빠름 | 테스트 자동화·feature flag 체계가 먼저 갖춰져야 함 |

GitLab 6부의 **GitLab Flow**(환경 브랜치 `staging`·`production`)는 GitHub에서도 쓸 수 있지만, GitHub 생태계의 기본은 **GitHub Flow + Environments**입니다.

### 4-2. GitHub Flow 여섯 단계

GitHub 공식 문서가 정리한 순서입니다. 짧고, 이 강의 2~3부에서 이미 한 번씩 해 본 일들입니다.

```
  main ──●──────────────●──────────────●──▶  (항상 배포 가능한 상태)
          \            ↗ \            ↗
           12-fix-login   30-add-search       ← 이슈에서 만든 짧은 브랜치
           (커밋, push)   (커밋, push)
              PR #15         PR #31          ← 리뷰 · CI · 승인 → Squash and merge → 브랜치 삭제
```

| 단계 | 하는 일 | 배운 곳 |
|---|---|---|
| 1. **Create a branch** | `main`에서 짧고 뜻이 드러나는 이름의 브랜치. 이슈의 **Create a branch**가 `12-fix-login-button`처럼 만들어 줌. 관련 없는 변경은 별도 브랜치로 | 2부 4장 |
| 2. **Make changes** | 커밋 하나가 완결된 변경 하나. push해 두면 백업 겸 CI 실행 | Git 기초, 4부 |
| 3. **Create a pull request** | 무엇을 왜 바꿨는지 설명. `Closes #12`. 미완성이면 Draft | 3부 2장 |
| 4. **Address review comments** | 코멘트·Suggestion에 응답, 커밋 추가. CI가 다시 돎 | 3부 4장 |
| 5. **Merge your pull request** | 승인·검사 통과 → 병합. 충돌이면 해결 | 3부 6·7장 |
| 6. **Delete your branch** | 병합된 브랜치 삭제(Automatically delete head branches로 자동) | 3부 6장 |

원형 GitHub Flow(2011년 Scott Chacon의 글)에는 "**병합 전에 브랜치를 배포해 검증한다**"는 단계가 있었습니다. 지금은 PR 프리뷰(1-2)나 스테이징(1-3)이 그 역할을 합니다.

### 4-3. 이 강의의 권장안

작은 팀의 웹 서비스라면 **가장 단순한 조합**으로 시작하세요. GitLab 6부의 권장안과 대칭입니다.

- `main` 하나만 Rulesets로 보호(2부 6장). 모든 작업은 **이슈 → 짧은 브랜치 → PR → Squash and merge**.
- `main` 병합 = **`staging` 자동 배포** (`deploy.yml`의 `deploy-staging`).
- **태그 `v*`** = `production` 배포. `production` 환경에 **Required reviewers**(공개 저장소·Enterprise) 또는 `workflow_dispatch`(그 외)로 사람이 한 번 확인.
- 릴리스는 태그 push로 자동 생성, 노트는 라벨로 자동 분류.
- 환경 브랜치(`staging`·`production` 브랜치)는 팀이 커지고 "여러 버전을 동시에 유지"해야 할 때 도입. 그때도 Deployment branches 규칙과 함께.

## 5. 개발자의 하루: 이슈에서 배포까지

1~5부의 모든 조각을 시간 순서로 이어 봅니다. 이것이 GitHub를 쓰는 팀의 표준 하루입니다. GitLab 6부의 표와 줄이 하나씩 대응합니다.

| 순서 | 무엇을 | 어디서 | 배운 곳 |
|---|---|---|---|
| 1 | 출근. **알림 Inbox**와 상단 **Issues / Pull requests** 아이콘에서 내게 할당된 이슈·리뷰 요청 확인 | 상단 바 | 1부 |
| 2 | Projects 보드에서 이슈 `#12`를 **In progress**로 드래그(또는 Status 필드 변경) | Projects 탭 | 2부 3장 |
| 3 | 이슈 화면 **Development > Create a branch** → `12-fix-login-button` | 이슈 화면 | 2부 4장 |
| 4 | 로컬에서 `git fetch && git switch 12-fix-login-button`, 코딩, 커밋, push | 터미널 | Git 기초 |
| 5 | push 직후 **Compare & pull request** → 본문에 `Closes #12` → **Create draft pull request** (PR `#15`) | PR 화면 | 3부 2장 |
| 6 | push마다 `CI` 워크플로(lint·test)가 돌고 PR 하단 **Checks**에 `CI / test` 결과 | PR > Checks, Actions 탭 | 4부 |
| 7 | 테스트 통과 → **Ready for review**, Reviewers 지정(CODEOWNERS면 자동) | PR | 3부 2·5장 |
| 8 | 리뷰어: **Files changed > Start a review** → 코멘트·Suggestion → **Finish your review > Approve** | PR > Files changed | 3부 4장 |
| 9 | 수정 push → **Dismiss stale approvals**로 승인 초기화 → 재승인. 스레드 **Resolve** | PR | 3부 5장 |
| 10 | **Squash and merge**(또는 **Enable auto-merge**). 브랜치 자동 삭제, 이슈 `#12` 자동 종료, Projects의 카드가 **Done**으로 | PR | 3부 6장, 2부 3장 |
| 11 | `main` push → `Build image`(GHCR push) + `Deploy`의 `deploy-staging` → Deployments에 `staging` Active | Actions, Deployments | 4·6부 |
| 12 | QA가 스테이징 확인. 문제 없으면 릴리스 담당이 `v1.0.0` 태그 push → `Release`가 릴리스 생성, `Deploy`의 `deploy-production`이 **Waiting** | 터미널, Releases | 6부 3장 |
| 13 | 리드가 **Review deployments > Approve and deploy** → `production` 환경 시크릿 주입 → 배포. Deployments에서 기록 확인. 문제가 생기면 PR **Revert** 또는 이전 실행 **Re-run** | Actions, Deployments | 6부 1장, 3부 7장 |

`gh`를 쓰면 3~10단계의 상당 부분을 터미널에서 끝낼 수 있습니다.

```bash
$ gh issue view 12                                   # 이슈 보기
$ gh issue develop 12 --checkout                     # 이슈에 연결된 브랜치 생성 + 체크아웃
$ git add . && git commit -m "fix: 모바일 로그인 버튼 터치 영역 수정" && git push -u origin HEAD
$ gh pr create --fill --draft                        # 현재 브랜치로 Draft PR
$ gh pr checks --watch                               # CI 결과 기다리기
$ gh pr ready                                        # Draft 해제
$ gh pr review 15 --approve                          # (리뷰어) 승인
$ gh pr merge 15 --squash --delete-branch            # 병합 + 브랜치 삭제
$ gh release create v1.0.0 --generate-notes          # 태그 + 릴리스
$ gh run watch                                       # Deploy 워크플로 진행 보기
```

## 6. 팀 저장소 설정 체크리스트

새 저장소를 만들었을 때 Admin이 **한 번** 훑어야 하는 설정입니다. 경로와 권장값을 모았습니다. 비공개 저장소에서 잠긴 항목은 요금제를 확인하세요.

| 영역 | 경로 | 권장 설정 | 배운 곳 |
|---|---|---|---|
| 가시성·기능 | **Settings > General** | 회사 코드는 **Private**. 안 쓰는 Wiki·Projects·Discussions 끄기 | 1부 |
| 기본 브랜치 | **Settings > General > Default branch** | `main` | 1부 |
| PR 병합 | **Settings > General > Pull Requests** | **Squash merging만** 허용(기본 메시지 = PR 제목·본문), **Automatically delete head branches** 켬, **Allow auto-merge** 켬 | 3부 |
| 협업자 | **Settings > Collaborators and teams** | 개인이 아니라 **팀** 단위로 Write. **Admin 최소화**(2~3명) | 1부 |
| 브랜치 보호 | **Settings > Rules > Rulesets** (New branch ruleset, target `main`) | **Require a pull request**(승인 1, Dismiss stale approvals, Require review from Code Owners, Require conversation resolution), **Require status checks**(`CI / test`), **Block force pushes**, **Restrict deletions**. Bypass list는 비워 두거나 Admin만 | 2·3부 |
| 태그 보호 | **Settings > Rules > Rulesets** (New tag ruleset, target `v*`) | Restrict creations·updates·deletions. Bypass에 릴리스 담당 팀 | 6부 |
| CODEOWNERS | `.github/CODEOWNERS` | 디렉터리별 팀 지정 → 자동 리뷰어 | 3부 |
| 템플릿 | `.github/ISSUE_TEMPLATE/*.yml`, `.github/pull_request_template.md` | 버그·기능 이슈 폼, PR 체크리스트 | 2부 |
| Actions 권한 | **Settings > Actions > General** | **Workflow permissions: Read repository contents and packages**(읽기 전용), "Allow GitHub Actions to create and approve pull requests" 필요할 때만. Fork PR은 **Require approval for first-time contributors**(기본) 이상. 허용 액션 범위는 조직 정책에 맞게 | 5부 |
| 시크릿 | **Settings > Secrets and variables > Actions** | 저장소 시크릿보다 **Environment secrets** 우선. 이름은 목적이 드러나게. 값은 정기 교체 | 5부 |
| 환경 | **Settings > Environments** | `staging`(규칙 없음), `production`(**Required reviewers** + Prevent self-review, **Deployment branches and tags: `v*`**, Admin bypass 끔) | 6부 |
| 보안 | **Settings > Advanced Security**(예전 이름 Code security and analysis) | **Dependabot alerts·security updates** 켬, **Secret scanning·Push protection** 켬(공개 무료, 비공개 [GHAS]), **Private vulnerability reporting** 켬 | 5부 |
| 액션 버전 관리 | `.github/dependabot.yml` | `package-ecosystem: github-actions`로 액션 버전 PR 자동 생성 | 5부 |
| 릴리스 노트 | `.github/release.yml` | 라벨 → 카테고리 매핑 | 6부 |
| Pages | **Settings > Pages** | 문서 사이트가 필요하면 Source: GitHub Actions | 6부 |
| 알림 | 저장소 **Watch**, 조직 **Settings > Integrations**(Slack·Teams 앱) | PR·워크플로 실패 알림을 채널로 | 1부 |

`.github/dependabot.yml`은 짧으니 여기 적어 둡니다. 4~6부에서 `@v4`, `@v7`처럼 고정한 액션 버전을 Dependabot이 PR로 올려 줍니다.

```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"                 # .github/workflows/ 를 검사
    schedule:
      interval: "weekly"
  - package-ecosystem: "npm"       # 프로젝트 의존성도 함께
    directory: "/"
    schedule:
      interval: "weekly"
```

---

## 6부 정리

| 주제 | 요점 |
|---|---|
| Environments | 잡의 `environment: name/url`로 배포를 기록. Code 탭 **Deployments**에서 Active·이력. 환경마다 시크릿·변수·보호 규칙. 롤백은 이전 실행 Re-run 또는 `workflow_dispatch` |
| 배포 통제 | **Required reviewers**(최대 6, 1명 승인, Prevent self-review) + **Deployment branches and tags** + Wait timer. 승인 전엔 환경 시크릿 접근 불가. 비공개 저장소: 환경·시크릿·브랜치 제한은 Pro/Team, 승인·대기는 Enterprise |
| PR 프리뷰 | 내장 Review apps 없음 → Vercel/Netlify 등 외부 앱 또는 `preview-<PR번호>` 환경 직접 구성 |
| Pages | 정적 사이트 무료 호스팅(사이트는 항상 공개). Source: 브랜치 또는 **GitHub Actions**(`configure-pages` → `upload-pages-artifact` → `deploy-pages`, `github-pages` 환경) |
| GHCR | `ghcr.io/<소유자>/<이미지>`. `GITHUB_TOKEN` + `packages: write`로 로그인·push(추가 시크릿 없음). `metadata-action`으로 `sha-`·semver 태그. 서버 pull은 read:packages classic PAT 또는 잡 안에서 |
| 릴리스 | 태그 + 노트 + 자산. **Generate release notes**는 PR 라벨 기준(`.github/release.yml`). `gh release create --generate-notes` 또는 태그 워크플로. `v*` 태그는 Tag ruleset으로 보호 |
| GitHub Flow | `main` + 짧은 브랜치 + PR. 여섯 단계. 배포 단계는 브랜치 대신 Environments·태그로 |
| 하루 | Inbox → 이슈·보드 → Create a branch → PR(Draft) → CI → Ready → 리뷰·승인 → Squash → 이슈 종료 → staging 자동 → 태그 → Release + production 승인 → Deployments 확인 |
| 설정 체크리스트 | Squash만·브랜치 자동 삭제, Rulesets(main·`v*`), Workflow permissions 읽기 전용, Environment secrets, production 승인, Advanced Security, dependabot.yml |

### 6부 연습 문제

1. `deploy.yml` 1차 버전(스크립트는 `echo`)을 `main`에 병합하고, **Settings > Environments**에 `staging`이 생기는지, Code 탭 **Deployments**에 Active 배포와 View deployment 버튼이 나오는지 확인하세요.
2. `production` 환경을 만들고 **Required reviewers**에 자신(또는 동료)을, **Deployment branches and tags**에 `v*`를 걸어 두세요. `v0.1.0` 태그를 push해 `deploy-production`이 **Waiting**이 되는지, **Review deployments > Approve and deploy** 후 실행되는지 확인하세요. 그다음 `main`에서 `workflow_dispatch`로 같은 잡을 억지로 돌려 환경 규칙에 거절되는지도 보세요.
3. `API_KEY` 시크릿을 `staging`과 `production` 환경에 **다른 값**으로 넣고, 각 잡에서 `echo "${#API_KEY}"`(길이만 출력)로 서로 다른 값이 주입되는지 확인하세요. 값 자체를 `echo`하면 `***`로 마스킹되는 것도 보세요.
4. `site/index.html` 한 장을 만들고 2-1의 `pages.yml`로 배포해 `https://<내아이디>.github.io/github-practice/`가 열리는지 확인하세요. 기능 브랜치에서 같은 워크플로를 실행해 `github-pages` 환경 규칙에 막히는 메시지를 읽어 보세요.
5. `Dockerfile`(예: `FROM alpine` + `CMD echo hi`)을 만들고 2-2의 `image.yml`로 빌드해 저장소 **Packages** 카드에 이미지가 나타나는지, 태그에 `sha-`와 `main`이 붙었는지 보세요. Package settings에서 **Public**으로 바꾸고 로컬에서 로그인 없이 `docker pull`이 되는지 확인하세요.
6. `.github/release.yml`을 만들고 `bug`·`enhancement` 라벨이 달린 PR을 두 개 병합한 뒤 `gh release create v0.2.0 --generate-notes`로 릴리스를 만들어 노트가 카테고리별로 분류되는지 확인하세요.
7. `v*` **Tag ruleset**을 만든 뒤 Write 권한만 있는 계정으로 `git push origin v0.3.0`이 거절되는지 확인하세요.
8. 5장의 13단계를 연습 저장소에서 처음부터 끝까지 한 번 수행하고, 막힌 단계가 어느 부의 내용인지 기록하세요. 6장 체크리스트를 인쇄해 연습 저장소 설정과 대조하고 빈 항목을 채우세요.

### 전체 종합 퀴즈

1. GitLab의 Merge Request, Group, CI/CD는 GitHub에서 각각 무엇인가요? <sub>(답: Pull Request, Organization(+Team), Actions — 1부 1장)</sub>
2. 새로 만든 GitHub 저장소에서 Write 권한자가 `main`에 직접 push하면 어떻게 되나요? <sub>(답: 됩니다. GitHub는 기본 브랜치를 자동 보호하지 않으므로 2부 6장의 Rulesets를 직접 설정해야 함 — 1부 5장)</sub>
3. 이슈를 PR 병합과 함께 자동으로 닫으려면 어디에 무엇을 적나요? <sub>(답: PR 본문(또는 커밋 메시지)에 `Closes #12` 같은 종료 키워드. 기본 브랜치에 병합될 때 닫힘 — 2부 4장)</sub>
4. Free 요금제 비공개 저장소에서 "승인 1개 필수"를 강제할 수 있나요? <sub>(답: 아니요. 필수 리뷰는 [공개 또는 유료]. 공개 저장소는 무료 — 3부 5장)</sub>
5. 워크플로의 잡들은 기본적으로 어떤 순서로 실행되고, 순서를 정하려면 무엇을 쓰나요? <sub>(답: 전부 병렬. `needs:`로 의존 관계. stage 개념 없음 — 4부 5장)</sub>
6. 잡이 `npm: command not found`로 실패했습니다. GitHub Actions에서 가장 흔한 원인은? <sub>(답: `actions/setup-node`를 빠뜨렸거나 `runs-on`이 Node 없는 컨테이너. Ubuntu Runner엔 Node가 있으니 보통 `container:`나 self-hosted 문제 — 4부 6장)</sub>
7. `upload-artifact`와 `actions/cache`의 목적 차이는? <sub>(답: 아티팩트는 잡 사이·실행 후 결과물 전달, 캐시는 실행 간 의존성 재사용으로 속도 향상 — 4부 5장)</sub>
8. `production` 환경 시크릿을 만들었는데 기능 브랜치의 PR 워크플로에서 값이 비어 있습니다. 왜일까요? <sub>(답: 환경 시크릿은 `environment: production`을 선언한 잡에만, 보호 규칙(승인·브랜치 제한)을 통과한 뒤에만 주입됨. fork PR엔 시크릿 자체가 안 감 — 5부 2장, 6부 1장)</sub>
9. 워크플로에서 GHCR에 이미지를 push할 때 별도 시크릿이 필요한가요? <sub>(답: 아니요. `permissions: packages: write` + `GITHUB_TOKEN`으로 로그인 — 5부 3장, 6부 2장)</sub>
10. API 키를 실수로 커밋하고 push했습니다. 첫 번째로 할 일은? <sub>(답: 그 키를 즉시 폐기·재발급. 이력 정리는 그다음 — 5부 6장)</sub>
11. `permissions: id-token: write`로 클라우드에 인증하는 방식의 장점은? <sub>(답: 장기 키를 Secrets에 저장하지 않음. GitHub가 서명한 OIDC 토큰으로 단기 자격을 받음 — 5부 5장)</sub>
12. `main` 병합은 스테이징 자동 배포, 프로덕션은 언제 어떻게 배포하는 것이 이 강의의 권장안인가요? <sub>(답: `v*` 태그 push → `Deploy`의 `deploy-production` → `production` 환경 Required reviewers 승인(Approve and deploy) 후 실행 — 6부 1·4장)</sub>

---
---

# 부록

## A. 자주 만나는 문제와 해결법

| 증상 / 메시지 | 원인 | 해결 |
|---|---|---|
| `remote: error: GH006: Protected branch update failed for refs/heads/main` | 보호 브랜치(`main`)에 직접 push | 브랜치를 만들어 push하고 PR로 병합 (2부 6장) |
| `remote: error: GH013: Repository rule violations found for refs/heads/main` | Rulesets 위반(PR 필수, 서명 커밋, 선형 이력, 커밋 메시지 패턴 등) | 메시지에 적힌 규칙 이름을 확인. **Settings > Rules > Rulesets**에서 규칙과 bypass 대상 검토 (2부 6장) |
| `Permission denied (publickey)` | SSH 키 미등록 또는 다른 키 사용 | 0부 2장. `ssh -T git@github.com`으로 확인. 여러 키가 있으면 `~/.ssh/config`에 `IdentityFile` 지정 |
| `remote: Support for password authentication was removed` / `Authentication failed` | HTTPS에 계정 비밀번호 사용 | Personal access token(5부 4장) 또는 SSH로 전환. Git Credential Manager 권장 |
| PR의 Merge 버튼이 회색: "Review required" | 필수 승인 수 미달, 또는 새 커밋으로 승인이 무효화(Dismiss stale approvals) | 리뷰어에게 승인(재)요청. 자기 PR은 자기가 승인 못 함 (3부 5장) |
| "Merging is blocked: Required statuses must pass before merging" / 검사가 "Expected — Waiting for status to be reported" | 필수 상태 검사 실패, 또는 **검사 이름 불일치**(예: `CI / test`인데 규칙에 `test`만 적음) | 실패 원인 수정. 규칙의 검사 이름은 Checks 탭에 표시된 `워크플로 / 잡` 이름과 정확히 같게 (2부 6장, 4부 2장) |
| "Merging is blocked: unresolved conversations" | 미해결 리뷰 스레드 | 스레드마다 **Resolve conversation** (3부 4장) |
| Draft PR이라 병합 불가 | Draft 상태 | **Ready for review** 클릭 또는 `gh pr ready 15` (3부 2장) |
| "This branch is out-of-date with the base branch" | Require branches to be up to date 규칙이 켜져 있고 `main`이 앞서감 | **Update branch**(merge 또는 rebase) 버튼, 또는 로컬에서 `git fetch` 후 rebase/merge하고 push (3부 7장) |
| "This branch has conflicts that must be resolved" | 같은 줄을 `main`과 PR 브랜치가 모두 수정 | 웹 충돌 편집기(간단한 경우) 또는 로컬 해결 후 push (3부 7장) |
| 이슈가 병합 후 닫히지 않음 | 종료 키워드 없음, PR 본문이 아닌 뒤쪽 코멘트에 적음, 기본 브랜치가 아닌 곳에 병합, 다른 저장소 이슈를 `#n`으로만 적음 | PR 첫 본문(또는 커밋 메시지)에 `Closes #12`. 다른 저장소는 `owner/repo#12`. Development 섹션에서 수동 연결도 가능 (2부 4장) |
| 워크플로가 전혀 실행되지 않음 | 파일이 `.github/workflows/`가 아님, 확장자가 `.yml`/`.yaml`이 아님, YAML 문법 오류(Actions 탭에 "Invalid workflow file"), `on:` 필터(`branches`, `paths`) 불일치, **Settings > Actions > General**에서 Actions 비활성 | 위치·이름 확인 → Actions 탭의 오류 메시지 읽기 → `on:` 필터 검토 → Actions 설정 확인 (4부 2장, 5장) |
| `workflow_dispatch`를 넣었는데 "Run workflow" 버튼이 없음 | 워크플로 파일이 **기본 브랜치**에 없으면 목록에 나타나지 않음 | 파일을 `main`에 먼저 병합. 그 뒤 다른 브랜치를 골라 실행 가능 (4부 4장) |
| `Resource not accessible by integration` (HTTP 403) | `GITHUB_TOKEN` 권한 부족. fork에서 온 PR의 토큰은 항상 read-only | `permissions:`에 필요한 범위 추가(`pull-requests: write` 등). **Settings > Actions > General > Workflow permissions** 확인 (5부 3장) |
| `refusing to allow a GitHub App to create or update workflow ... without workflows permission` | 워크플로 파일을 push하는 토큰에 `workflow` 권한이 없음 | Classic PAT는 `workflow` 스코프, Fine-grained PAT는 Workflows: Read and write, GitHub App은 Workflows 권한 추가 (5부 4장) |
| fork에서 온 PR의 워크플로에서 `${{ secrets.API_KEY }}`가 빈 값 | 보안상 fork PR에는 시크릿을 넘기지 않음. 정상 동작 | 시크릿이 필요한 잡은 `if: github.event.pull_request.head.repo.full_name == github.repository`로 건너뛰기. `pull_request_target`로 우회하지 말 것 (5부 2장) |
| 시크릿이 로그에 `***`로 가려지지 않음 | 값의 일부·인코딩(base64, URL 인코딩)·JSON 필드처럼 **변형된 값**은 자동 마스킹 대상이 아님 | 변형된 값은 `echo "::add-mask::$값"`으로 직접 마스킹. 구조화된 시크릿은 필드별로 저장 (5부 2장) |
| `actions/checkout` 뒤에 다른 브랜치·태그가 안 보임, `git describe` 실패 | 기본이 `fetch-depth: 1`(얕은 clone) | `with: fetch-depth: 0`. 태그만 필요하면 `fetch-tags: true` (4부 5장) |
| "Cache not found for input keys" / 캐시가 매번 새로 만들어짐 | key 불일치(lock 파일 변경), 다른 브랜치의 캐시는 **기본 브랜치와 부모 브랜치**의 것만 접근 가능, 7일 미사용 캐시 삭제, 저장소 캐시 총량 10GB 초과 시 오래된 것부터 삭제 | `restore-keys`로 부분 일치 허용. `setup-node` 등의 `cache:` 옵션이 가장 간단 (4부 5장) |
| 어제까지 되던 잡이 오늘 깨짐 (`command not found`, 버전 달라짐) | `ubuntu-latest` 등 `-latest` 라벨이 새 OS 이미지로 넘어감 | `runs-on: ubuntu-24.04`처럼 버전 고정. [actions/runner-images](https://github.com/actions/runner-images) 공지 확인 (4부 3장) |
| Self-hosted runner 잡이 `Queued`에서 멈춤 | Runner 오프라인, `runs-on` 라벨 불일치, runner group이 이 저장소를 허용하지 않음 | **Settings > Actions > Runners**에서 상태·라벨 확인. 조직 runner group의 저장소 접근 확인 (4부 3장) |
| GHCR push: `denied: permission_denied` / `unauthorized` | `permissions: packages: write` 누락, `docker/login-action` 미실행, 이미지 이름에 대문자, 기존 패키지가 이 저장소에 연결되지 않아 토큰에 권한 없음 | 권한·로그인 확인. 이름은 소문자 `ghcr.io/<owner>/<name>`. 패키지 **Package settings > Manage Actions access**에 저장소 추가 (6부 2장) |
| Pages가 404 | **Settings > Pages**의 Source 미설정(Deploy from a branch vs GitHub Actions), `index.html` 없음, Jekyll이 `_`로 시작하는 폴더를 무시 | Source 선택. 정적 사이트 도구 결과물이면 루트에 `.nojekyll` 파일 추가. 비공개 저장소 Pages는 [공개 또는 유료] (6부 2장) |
| 배포 잡이 "Waiting for review"에서 멈춤 | Environment의 Required reviewers 규칙 | 승인자가 Actions 실행 화면에서 **Review deployments** → Approve (6부 1장) |
| "Branch 'feature' is not allowed to deploy to production due to environment protection rules" | Environment의 Deployment branches 규칙 | `main`(또는 허용된 태그)에서만 배포. 규칙은 **Settings > Environments > production** (6부 1장) |
| `remote: error: File big.zip is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB` | 100MB 초과 파일 push (50MB부터 경고) | 파일을 기록에서 제거(`git filter-repo`)하고 [Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage) 사용 |
| `The 'sk' organization has enabled or enforced SAML SSO` | 회사 조직이 SSO를 강제하는데 PAT·SSH 키가 조직에 승인되지 않음 | **아바타 > Settings > Developer settings > Personal access tokens**(또는 SSH and GPG keys)에서 **Configure SSO > Authorize** |
| 메뉴 이름·위치가 이 문서와 다름 | GitHub UI 변경, Feature preview 참여 여부 | 상단 검색창에 기능 이름 입력. **아바타 > Feature preview**에서 미리보기 기능 확인. 저장소 **Settings** 왼쪽 메뉴를 훑어 보기 |

## B. 용어 사전

| 용어 | 뜻 | GitLab 대응 | 본문 |
|---|---|---|---|
| **github.com / Enterprise Server** | GitHub가 운영하는 클라우드 / 회사 서버에 설치 | GitLab.com / Self-Managed | 1부 1장 |
| **Free / Pro·Team / Enterprise** | 요금제. Free는 공개 저장소 전 기능, 비공개는 일부 잠김 | Free / Premium / Ultimate | 1부 1장 |
| **GHAS (Secret Protection, Code Security)** | 유료 보안 부가 기능. 2025년 4월부터 둘로 분리 | Ultimate의 보안 기능 | 1부 1장, 5부 6장 |
| **저장소 (Repository)** | 코드 + 이슈 + PR + Actions + Wiki + 설정. `owner/repo` | Project | 1부 3장 |
| **개인 계정 / 조직 (Organization) / 팀 (Team)** | 저장소 소유자 / 저장소·멤버를 묶는 단위 / 조직 안의 사람 묶음 | 사용자 / 그룹 / (서브그룹 없음) | 1부 3장 |
| **가시성 (Visibility)** | Public / Private / Internal(Enterprise) | Public / Private / Internal | 1부 4장 |
| **협업자 (Collaborator) / 역할 (Role)** | 개인 저장소 초대자 / 조직 저장소의 Read < Triage < Write < Maintain < Admin | Guest~Owner 역할 | 1부 5장 |
| **Outside collaborator** | 조직 멤버가 아닌데 특정 저장소에만 초대된 사람 | 프로젝트 직접 멤버 | 1부 5장 |
| **포크 (Fork)** | 다른 소유자 아래로 저장소 복사. PR로 원본에 기여 | Fork | 1부 3장 |
| **알림 받은편지함 (Inbox) / Watch** | 멘션·리뷰 요청·구독 활동 모음 / 저장소 알림 수준 | To-Do List / Notifications | 1부 2장 |
| **github.dev / Codespaces** | 브라우저 VS Code(`.` 키) / 터미널까지 있는 클라우드 개발 환경 | Web IDE / Workspaces | 1부 2장 |
| **Gist** | 코드 조각 저장소 | Snippets | 1부 1장 |
| **이슈 (Issue) / 서브 이슈** | 할 일 카드 / 이슈 아래에 붙는 하위 이슈 | Issue / Task | 2부 1장 |
| **라벨 (Label)** | 색깔 분류 태그. 기본 9개 | Label | 2부 2장 |
| **마일스톤 (Milestone)** | 기한이 있는 이슈·PR 묶음 | Milestone | 2부 2장 |
| **Projects** | 테이블·보드·로드맵 뷰와 커스텀 필드를 가진 계획 도구 | Issue boards (+ Epics 일부) | 2부 3장 |
| **종료 키워드 (Closing keyword)** | `Closes #12`, `Fixes #12`, `Resolves #12`. 기본 브랜치 병합 시 이슈 자동 종료 | Closing pattern | 2부 4장 |
| **이슈 템플릿 / 이슈 폼 (Issue form)** | `.github/ISSUE_TEMPLATE/`의 마크다운 / YAML 폼 | Description templates | 2부 5장 |
| **PR 템플릿** | `.github/pull_request_template.md` | MR 템플릿 | 2부 5장 |
| **브랜치 보호 규칙 (Branch protection rule)** | 브랜치 하나에 대한 고전 방식 보호 설정 | Protected branches | 2부 6장 |
| **Rulesets** | 여러 브랜치·태그·push에 적용하는 규칙 묶음. 조직 수준, bypass 목록, Evaluate 모드 | Protected branches + Push rules | 2부 6장 |
| **Pull Request (PR)** | 브랜치 병합 요청 + 리뷰 + 검사 + 승인의 작업 공간 | Merge Request (MR) | 3부 1장 |
| **Draft PR** | 아직 리뷰하지 말라는 표시. 병합 버튼 잠김 | Draft MR | 3부 2장 |
| **병합 박스 (Merge box)** | PR Conversation 탭 하단의 상태·병합 영역 | 병합 위젯 | 3부 3장 |
| **Files changed / Viewed** | 변경 파일 탭 / 파일별 "봤음" 체크 | Changes 탭 | 3부 3장 |
| **리뷰 (Review): Comment / Approve / Request changes** | 코멘트를 모아 제출하는 세 가지 결론 | 코멘트 / Approve / (변경 요청은 코멘트) | 3부 4장 |
| **Suggestion** | 리뷰 코멘트에 코드를 제안하고 버튼으로 커밋 | Suggestion | 3부 4장 |
| **Resolve conversation** | 리뷰 스레드 해결 표시 | Resolve thread | 3부 4장 |
| **필수 리뷰 (Required reviews) / CODEOWNERS** | 승인 수·Code Owner 승인 강제 / 파일 패턴별 소유자 파일 | Approval rules / Code Owners | 3부 5장 |
| **병합 방식 (Merge method)** | Create a merge commit / Squash and merge / Rebase and merge | Merge commit / Semi-linear / Fast-forward + Squash | 3부 6장 |
| **Auto-merge** | 조건 충족 시 자동 병합 예약 | Set to auto-merge | 3부 6장 |
| **Merge queue** | PR을 대기열에 넣어 `main`과 합친 상태로 검사 후 순서대로 병합 | Merge trains | 3부 6장 |
| **Required status check** | 병합 전에 통과해야 하는 검사(`CI / test`) | Pipelines must succeed | 2부 6장, 3부 6장 |
| **GitHub Actions** | 워크플로 기반 CI/CD·자동화 플랫폼 | GitLab CI/CD | 4부 1장 |
| **워크플로 (Workflow) / 실행 (Run)** | `.github/workflows/*.yml` 파일 하나 / 그 파일의 실행 한 번 | `.gitlab-ci.yml` / Pipeline | 4부 1장 |
| **이벤트 (Event)** | 워크플로를 깨우는 계기. `push`, `pull_request`, `workflow_dispatch`, `schedule` | Pipeline source, `rules: if` | 4부 1장, 5장 |
| **잡 (Job) / 스텝 (Step)** | Runner 하나에서 실행되는 단위 / 잡 안의 명령 또는 액션 | Job / `script` 한 줄 | 4부 1장 |
| **액션 (Action) / Marketplace** | 재사용 가능한 스텝 조각(`uses:`) / 액션 장터 | CI/CD Components·템플릿 | 4부 1장 |
| **Runner (GitHub-hosted / Self-hosted)** | 잡을 실행하는 컴퓨터. GitHub 제공 / 내가 등록 | Instance runner / 내 Runner | 4부 3장 |
| **Larger runner** | 코어·메모리·GPU를 키운 GitHub-hosted runner [Team] | Hosted runners 상위 스펙 | 4부 3장 |
| **아티팩트 (Artifact) / 캐시 (Cache)** | 잡 결과물 전달·보관 / 의존성 재사용 | artifacts / cache | 4부 5장 |
| **`needs` / `strategy.matrix`** | 잡 의존 순서 / 조합별 병렬 실행 | `needs` / `parallel:matrix` | 4부 5장 |
| **재사용 워크플로 / Composite action** | `workflow_call`로 호출하는 워크플로 / 스텝 묶음 액션 | `include` / `extends` | 4부 5장 |
| **컨텍스트 (Context) / 표현식 (Expression)** | `${{ github.ref }}` 같은 실행 정보 / `if:`의 조건식 | 미리 정의 변수 / `rules: if` | 4부 4장 |
| **`GITHUB_TOKEN`** | 잡마다 자동 발급되는 단기 토큰. `permissions:`로 범위 조절 | `CI_JOB_TOKEN` | 5부 3장 |
| **Secrets / Variables** | 암호화·마스킹되는 값 / 평문 설정값 | CI/CD 변수 (Masked / 일반) | 5부 2장 |
| **Environment secret** | 특정 Environment에서만 쓰이는 시크릿 | Protected 변수 + Environment scope | 5부 2장, 6부 1장 |
| **Fine-grained PAT / Classic PAT** | 저장소·권한 범위를 좁힌 개인 토큰 / 스코프 기반 옛 토큰 | Personal access token | 5부 4장 |
| **GitHub App** | 봇·자동화용 설치형 앱. 단기 설치 토큰 발급 | Group/Project access token | 5부 4장 |
| **Deploy key** | 저장소 하나에 등록하는 SSH 키 | Deploy key | 5부 4장 |
| **OIDC** | `id-token: write`로 발급된 JWT를 클라우드가 검증해 단기 자격 증명 발급 | `id_tokens` | 5부 5장 |
| **Secret scanning / Push protection** | 커밋된 시크릿 탐지·파트너 통보 / push 시 차단 | Secret Detection / Secret push protection | 5부 6장 |
| **Dependabot** | 의존성·액션 버전 업데이트와 보안 경고 PR 자동 생성 | Dependency Scanning + Renovate | 5부 6장, 부록 E |
| **Environment / Deployment** | 배포 목적지(`staging`, `production`) / 그 환경에 대한 배포 기록 | Environment / Deployment | 6부 1장 |
| **Protection rule (Environment)** | Required reviewers, Wait timer, Deployment branches | Protected environment, 배포 승인 | 6부 1장 |
| **GitHub Pages** | 저장소에서 정적 사이트 호스팅 | GitLab Pages | 6부 2장 |
| **GHCR (ghcr.io)** | GitHub Container Registry. Packages의 한 종류 | Container Registry | 6부 2장 |
| **Release / 태그** | 릴리스 노트·자산이 붙은 태그 / 커밋 이름표 | Release / Tag | 6부 3장 |
| **GitHub Flow** | `main` + 짧은 기능 브랜치 + PR + 배포 | GitLab Flow | 6부 4장 |
| **gh** | GitHub 공식 CLI | glab | 0부 2장 |
| **Discussions / Wiki / Insights** | 게시판형 토론 / 문서 / 통계 | (Discussions 없음) / Wiki / Analyze | 1부 2장 |

## C. 치트시트: 메뉴 경로와 워크플로 YAML

### 자주 가는 메뉴

| 하고 싶은 일 | 경로 |
|---|---|
| 저장소·조직·이슈 만들기 | 상단 **`+`** |
| 저장소·코드·이슈 검색 | 상단 검색창 (`/` 또는 `s`) |
| 내 알림 | 상단 **🔔 Inbox** (`g n`) · github.com/notifications |
| 내게 온 이슈·PR | 상단 **Issues** / **Pull requests** 아이콘 |
| 협업자·팀 권한 | **Settings > Collaborators (and teams)** |
| 라벨 / 마일스톤 | **Issues > Labels** / **Issues > Milestones** |
| Projects 보드 | **Projects** 탭 (또는 조직·프로필의 Projects) |
| 이슈에서 브랜치 만들기 | 이슈 오른쪽 **Development > Create a branch** |
| PR 만들기 | **Pull requests > New pull request** 또는 push 직후 배너 |
| 브랜치 보호 / Rulesets | **Settings > Branches** / **Settings > Rules > Rulesets** |
| 기본 브랜치 변경 | **Settings > General > Default branch** |
| 병합 방식·자동 병합·브랜치 자동 삭제 | **Settings > General > Pull Requests** |
| Issues·Wiki·Projects·Discussions 켬/끔 | **Settings > General > Features** |
| 워크플로·실행 기록 | **Actions** 탭 |
| Actions 권한, Workflow permissions, Runner | **Settings > Actions > General / Runners** |
| Secrets·Variables | **Settings > Secrets and variables > Actions** |
| Environments | **Settings > Environments** |
| Pages | **Settings > Pages** |
| 보안 알림·Dependabot·Secret scanning 설정 | **Security** 탭 / **Settings > Advanced Security** |
| 패키지·컨테이너 이미지 | Code 탭 오른쪽 **Packages** · 소유자 프로필 **Packages** 탭 |
| 릴리스 | Code 탭 오른쪽 **Releases > Draft a new release** |
| 가시성 변경·이전·삭제 | **Settings > General > Danger Zone** |
| SSH 키·PAT·알림 설정 | **아바타 > Settings > SSH and GPG keys / Developer settings / Notifications** |

### 키보드 단축키와 편의 기능

어느 페이지에서나 `?`를 누르면 그 화면의 단축키 목록이 뜹니다.

| 키 | 하는 일 |
|---|---|
| `/` 또는 `s` | 검색창 포커스 |
| `g n` | 알림으로 이동 |
| `g c` / `g i` / `g p` / `g a` / `g w` / `g g` / `g s` | 저장소의 Code / Issues / Pull requests / Actions / Wiki / Discussions / Security 탭으로 |
| `t` | 파일 찾기(파일 이름 검색) |
| `l` | 코드 보기에서 줄 번호로 이동 |
| `y` | 현재 URL을 커밋 해시가 박힌 **퍼머링크**로 바꾸기. 코드 링크를 공유할 때 필수 |
| `b` | Blame 보기 |
| `.` / `>` | 저장소·PR을 github.dev로 열기 (같은 탭 / 새 탭) |
| `c` | 이슈 목록에서 새 이슈 |
| `r` | 이슈·PR 코멘트에서 선택한 텍스트를 인용해 답글 |
| `q` | PR에서 리뷰어 요청 |
| `Cmd/Ctrl + G` | 리뷰 코멘트에 Suggestion 블록 삽입 |
| `Cmd/Ctrl + Enter` | 코멘트 제출 |

### gh 명령 요약

| 하고 싶은 일 | 명령 |
|---|---|
| 로그인·상태 | `gh auth login` · `gh auth status` |
| 저장소 복제·생성·열기 | `gh repo clone <owner>/<repo>` · `gh repo create <name> --public --clone` · `gh repo view --web` |
| 이슈 목록·생성·닫기 | `gh issue list` · `gh issue create --title "..." --label bug` · `gh issue close 12` |
| 이슈에서 브랜치 만들고 체크아웃 | `gh issue develop 12 --checkout` |
| PR 만들기 | `gh pr create --fill` · `--draft` · `--web` |
| PR 체크아웃·보기·상태 | `gh pr checkout 15` · `gh pr view 15 --web` · `gh pr status` · `gh pr checks 15` |
| 리뷰·승인 | `gh pr review 15 --approve` · `gh pr review 15 --request-changes -b "..."` |
| Draft 해제·병합 | `gh pr ready 15` · `gh pr merge 15 --squash --delete-branch` |
| 워크플로 실행 목록·관찰·로그 | `gh run list` · `gh run watch` · `gh run view <run-id> --log` |
| 실패한 잡만 재실행 | `gh run rerun <run-id> --failed` |
| 수동 실행 | `gh workflow run ci.yml -f <input>=<value>` · `gh workflow list` |
| 시크릿·변수 | `gh secret set API_KEY` · `gh secret set API_KEY --env production` · `gh variable set APP_ENV --body staging` |
| 캐시 목록·삭제 | `gh cache list` · `gh cache delete <key>` |
| 릴리스 | `gh release create v1.0.0 --generate-notes` · `gh release create v1.0.0 dist/*.zip` |
| REST API 직접 호출 | `gh api repos/{owner}/{repo}/pulls` |
| 브라우저로 열기 | `gh browse` · `gh browse 12` |

### 워크플로 YAML 뼈대

4부 6장의 CI 완성본과 짝이 되는 **배포 쪽 뼈대**입니다. `.github/workflows/deploy.yml`로 두고 프로젝트에 맞게 채웁니다.

```yaml
name: Deploy

on:
  push:
    branches: [main]          # main에 병합되면 staging 배포
    tags: ['v*']              # v1.0.0 같은 태그면 production 배포
  workflow_dispatch:          # 수동 실행 버튼

permissions:
  contents: read              # 기본은 읽기만. 필요한 잡에서만 넓힘

concurrency:
  group: deploy-${{ github.ref }}
  cancel-in-progress: false   # 배포는 중간에 끊지 않음

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with: { node-version: 22, cache: npm }
      - run: npm ci && npm run build
      - uses: actions/upload-artifact@v7
        with: { name: dist, path: dist/ }

  deploy-staging:
    needs: build
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment:
      name: staging
      url: https://staging.example.com
    steps:
      - uses: actions/download-artifact@v8
        with: { name: dist, path: dist/ }
      - run: ./deploy.sh staging
        env:
          API_KEY: ${{ secrets.API_KEY }}      # Environment secret
          APP_ENV: ${{ vars.APP_ENV }}         # Variable

  deploy-production:
    needs: build
    if: startsWith(github.ref, 'refs/tags/v')
    runs-on: ubuntu-latest
    environment:
      name: production            # Required reviewers가 걸려 있으면 여기서 승인 대기
      url: https://www.example.com
    permissions:
      contents: write             # 릴리스 생성에 필요
      id-token: write             # OIDC로 클라우드 인증할 때
    steps:
      - uses: actions/download-artifact@v8
        with: { name: dist, path: dist/ }
      - run: ./deploy.sh production
      - run: gh release create "$GITHUB_REF_NAME" dist/* --generate-notes
        env:
          GH_TOKEN: ${{ github.token }}
```

### 키워드 요약

| 키워드 | 한 줄 |
|---|---|
| `name` | 워크플로 이름. Actions 탭과 상태 검사 이름(`CI / test`)의 앞부분 |
| `on` (`push`, `pull_request`, `workflow_dispatch`, `schedule`, `workflow_call`, `release`…) | 언제 실행하나. `branches`, `tags`, `paths`, `types`로 필터 |
| `permissions` | `GITHUB_TOKEN` 권한. 워크플로·잡 단위. `contents: read`가 안전한 기본 |
| `concurrency` | 같은 그룹의 실행을 하나로. `cancel-in-progress`로 이전 실행 취소 |
| `env` / `defaults` | 워크플로·잡·스텝 공통 환경 변수 / 기본 셸·작업 디렉터리 |
| `jobs.<id>.runs-on` | Runner 선택. `ubuntu-latest`, `[self-hosted, linux]` |
| `needs` | 앞 잡을 기다림. 없으면 모두 병렬 |
| `if` | 잡·스텝 실행 조건. 표현식 `${{ }}` 생략 가능 |
| `strategy.matrix` (`fail-fast`, `include`, `exclude`) | 조합별 병렬 실행 |
| `environment` (`name`, `url`) | 배포 환경. Environment secrets·보호 규칙 적용 |
| `container` / `services` | 잡을 컨테이너 안에서 / 보조 컨테이너(DB 등) |
| `steps[].uses` / `run` / `with` / `env` / `id` | 액션 호출 / 셸 명령 / 액션 입력 / 스텝 변수 / 출력 참조용 id |
| `outputs` | 잡 출력. 스텝에서 `echo "key=value" >> "$GITHUB_OUTPUT"` |
| `timeout-minutes` / `continue-on-error` | 제한 시간(기본 360분) / 실패해도 진행 |
| `secrets` / `vars` 컨텍스트 | `${{ secrets.API_KEY }}` / `${{ vars.APP_ENV }}` |
| `workflow_call` + `inputs` / `secrets: inherit` | 재사용 워크플로 정의·호출 |

### 자주 쓰는 컨텍스트와 환경 변수

| 컨텍스트 | 뜻 | 셸에서 |
|---|---|---|
| `github.ref` / `github.ref_name` | `refs/heads/main` / `main` (태그면 `v1.0.0`) | `$GITHUB_REF` / `$GITHUB_REF_NAME` |
| `github.sha` | 실행 대상 커밋 해시 | `$GITHUB_SHA` |
| `github.event_name` | `push`, `pull_request`, `workflow_dispatch`… | `$GITHUB_EVENT_NAME` |
| `github.actor` / `github.repository` / `github.repository_owner` | 실행한 사람 / `owner/repo` / `owner` | `$GITHUB_ACTOR` / `$GITHUB_REPOSITORY` / `$GITHUB_REPOSITORY_OWNER` |
| `github.run_id` / `github.run_number` | 실행 고유 번호 / 워크플로별 순번 | `$GITHUB_RUN_ID` / `$GITHUB_RUN_NUMBER` |
| `github.head_ref` / `github.base_ref` | PR 이벤트에서 소스 / 대상 브랜치 | `$GITHUB_HEAD_REF` / `$GITHUB_BASE_REF` |
| `github.event.pull_request.number` | PR 번호 | (컨텍스트로만) |
| `github.token` | `GITHUB_TOKEN` | `${{ github.token }}`을 `env`로 넘김 |
| `runner.os` / `runner.temp` | `Linux`, `Windows`, `macOS` / 임시 디렉터리 | `$RUNNER_OS` / `$RUNNER_TEMP` |
| — | 작업 디렉터리(checkout 위치) | `$GITHUB_WORKSPACE` |
| — | 스텝 출력 / 다음 스텝 환경 변수 / PATH 추가 / 실행 요약 | `$GITHUB_OUTPUT` / `$GITHUB_ENV` / `$GITHUB_PATH` / `$GITHUB_STEP_SUMMARY` |
| — | Actions 안에서는 항상 `true` | `$CI`, `$GITHUB_ACTIONS` |

## D. 추천 학습 자료: 영상 강의와 공식 자료

이 강의를 만들면서 2026년 9월 기준으로 조사한 자료입니다. 길이·업데이트 시점은 각 페이지에 적힌 값이고, 링크는 모두 접속을 확인했습니다. 유료 강의의 가격은 자주 바뀌어 적지 않았습니다.

### 이 강의 다음에 볼 영상 (추천 순서)

| 순서 | 강의 | 제작자 · 플랫폼 | 길이 | 언어 | 왜 이것부터 |
|---|---|---|---|---|---|
| 1 | [How to use GitHub Actions \| GitHub for Beginners](https://www.youtube.com/watch?v=BQrohJ3PT7I) | GitHub 공식 · YouTube | 8분 | 영어 | 4부 내용을 최신 화면으로 8분에 복습. 2026-03 제작. 같은 내용의 [블로그 글](https://github.blog/developer-skills/github/github-for-beginners-getting-started-with-github-actions/)도 있음 |
| 2 | [GitHub Actions Tutorial - Basic Concepts and CI/CD Pipeline with Docker](https://www.youtube.com/watch?v=R8_veQiYBjI) | TechWorld with Nana · YouTube | 33분 | 영어 | Docker 이미지 빌드·푸시와 **시크릿으로 레지스트리 로그인**을 실제 앱으로. 4·5·6부의 실전판. 2020년 화면이지만 개념은 그대로 |
| 3 | [Complete GitHub Actions Course - From BEGINNER to PRO](https://www.youtube.com/watch?v=Xwpi0ITkL3U) | DevOps Directive · YouTube | 3시간 43분 | 영어 | 트리거·컨텍스트·matrix·재사용 워크플로·보안까지 4·5부 전체를 체계적으로. 2025-09 |
| 4 | [GitHub Actions Certification – Full Course to PASS the Exam](https://www.youtube.com/watch?v=Tz7FsunBbfQ) | Andrew Brown (ExamPro) · freeCodeCamp | 3시간 10분 | 영어 | GitHub Actions 인증 시험 범위 = 4·5·6부. Runner, 시크릿, Environments를 시험 관점으로 정리. 2024-05 |
| 5 | [GitHub Foundations Certification Course – Pass the exam in 10 hours!](https://www.youtube.com/watch?v=Jdc0i7RcBv8) | Andrew Brown (ExamPro) · freeCodeCamp | 9시간 54분 | 영어 | 1~3부(계정·조직·이슈·PR·Projects·보호 규칙)의 확장판. Foundations 인증 준비 |
| 6 | [실전! GitHub Actions으로 CI/CD 시작하기](https://www.inflearn.com/course/실전-github-actions-ci-cd-시작하기) | 이상원 · 인프런 | 8시간 35분 | **한국어** | 트리거·모듈화(재사용 워크플로)·버전 관리·AWS EKS 배포까지 실무 시나리오. 4·6부의 심화판. 2025-08 업데이트 |

### 그 밖의 영상

| 강의 | 제작자 · 플랫폼 | 길이 | 언어 | 내용 |
|---|---|---|---|---|
| [Introduction To GitHub Actions - Full Course](https://www.youtube.com/watch?v=n4u27KJhEB4) | Scott Westover · YouTube | 1시간 25분 | 영어 | 워크플로 문법, 이벤트, 액션 작성 입문. 2022 |
| [GitHub Actions Tutorials](https://www.youtube.com/playlist?list=PLEPZdzLLJH96mor509VLtht2ziP2HUv1t) | goobar · YouTube | 재생목록 | 영어 | 주제별 짧은 영상 모음(matrix, 캐시, 재사용 워크플로 등) |
| [GitHub Actions: The Full Course - Learn by Doing!](https://www.youtube.com/playlist?list=PLArH6NjfKsUhvGHrpag7SuPumMzQRhUKY) | glich.stream · YouTube | 재생목록 | 영어 | 따라 하며 배우는 시리즈 |
| [제대로 파는 Git & GitHub - by 얄코](https://www.inflearn.com/course/제대로-파는-깃) | 얄팍한 코딩사전 · 인프런 | 5시간 53분 | **한국어** | Git 기초부터. 13섹션 PR·협업, 14섹션 GitHub Actions·GitHub CLI. Git 기초 강의를 복습하며 1~4부를 훑고 싶을 때. 2026-06 업데이트 |
| [Github Action을 활용한 크롤러 웹 페이지 만들기](https://www.inflearn.com/course/github-action-크롤러) | 제주코딩베이스캠프 · 인프런 | 6시간 49분 | **한국어** | **무료.** `schedule` 트리거로 주기적 크롤링·시각화. 대부분 GitHub 웹 화면에서 진행하므로 4부 4장(Actions 화면 읽기) 연습에 좋음 |
| [인프런 GitHub Actions 태그](https://www.inflearn.com/tag-curation/skill/github-actions) | 인프런 | — | 한국어 | GitHub Actions 관련 한국어 강의 모음. 새 강의가 여기에 추가됨 |

> 조사하면서 확인한 점 하나. 영어권은 GitHub Actions 강의가 매우 많고 인증 시험 대비 자료까지 있지만, 한국어 자료는 **Actions로 특정 클라우드에 배포하는 실습**(EKS, EC2)이나 **Git 기초의 부록**으로 GitHub를 다루는 경우가 대부분이었습니다. "계정 → 이슈·Projects → PR·필수 리뷰·Rulesets → Actions → 시크릿·GITHUB_TOKEN·OIDC → Environments 배포"를 한 흐름으로 다루는 한국어 입문 자료는 거의 없어, 이 강의가 그 빈자리를 채우도록 구성했습니다. 시크릿을 독립된 5부로 둔 것도 다른 강의에서는 배포 시점에 `secrets.X` 한 줄로 지나가기 때문입니다.

### GitHub 공식 학습 자료 (무료)

| 자료 | 형태 | 내용 |
|---|---|---|
| [GitHub Skills](https://learn.github.com/skills) ([저장소 목록](https://github.com/skills)) | 인터랙티브 코스. 템플릿 저장소를 내 계정에 복사하면 봇이 이슈·PR로 다음 단계를 안내 | 이 강의 순서로 추천: [Introduction to GitHub](https://github.com/skills/introduction-to-github) → [Communicate using Markdown](https://github.com/skills/communicate-using-markdown) → [Review pull requests](https://github.com/skills/review-pull-requests) → [Resolve merge conflicts](https://github.com/skills/resolve-merge-conflicts) → [Release-based workflow](https://github.com/skills/release-based-workflow) → [Hello GitHub Actions](https://github.com/skills/hello-github-actions) → [Test with Actions](https://github.com/skills/test-with-actions) → [Workflow artifacts](https://github.com/skills/workflow-artifacts) → [Reusable workflows](https://github.com/skills/reusable-workflows) → [Publish Docker images](https://github.com/skills/publish-docker-images) → [GitHub Pages](https://github.com/skills/github-pages) → [Introduction to secret scanning](https://github.com/skills/introduction-to-secret-scanning) → [Secure your repository supply chain](https://github.com/skills/secure-repository-supply-chain) → [Introduction to CodeQL](https://github.com/skills/introduction-to-codeql) → [Introduction to repository management](https://github.com/skills/introduction-to-repository-management) |
| [GitHub Learning Pathways](https://learn.github.com/learning-pathways) | 주제별 학습 경로(글 + 영상) | GitHub Actions 자동화 경로 등. 4부를 마친 뒤 실무 패턴 정리에 적합 |
| [GitHub Certifications](https://learn.github.com/certifications) · [소개 문서](https://docs.github.com/en/get-started/showcase-your-expertise-with-github-certifications/about-github-certifications) | 인증 시험 (유료) | **GitHub Foundations**(1~3부 범위), **GitHub Actions**(4~6부 범위), GitHub Advanced Security, GitHub Administration, GitHub Copilot. 학생·교육자는 [GitHub Education](https://education.github.com/experiences/foundations_certificate)의 Foundations 안내 참고 |
| [GitHub Docs: Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) | 문서 튜토리얼 | 저장소·브랜치·커밋·PR을 웹에서 한 번에. 0~3부 축약판 |
| [GitHub Docs: Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart) · [Actions Tutorials](https://docs.github.com/en/actions/tutorials) | 문서 튜토리얼 | 4부 2장의 원본 / 언어별 빌드·테스트, 패키지 게시, 배포 튜토리얼 모음 |
| [GitHub Docs: Git and GitHub learning resources](https://docs.github.com/en/get-started/start-your-journey/git-and-github-learning-resources) | 링크 모음 | 공식이 추천하는 학습 자료 목록 |
| [GitHub 공식 YouTube 채널](https://www.youtube.com/@GitHub) | 영상 | GitHub for Beginners 시리즈, 신기능 소개, GitHub Universe 발표 |

### 한국어 문서

| 자료 | 제공 | 내용 |
|---|---|---|
| [GitHub Docs 한국어](https://docs.github.com/ko) | GitHub | 공식 문서 한국어판. 예: [Actions](https://docs.github.com/ko/actions). 메뉴·기능 이름은 영어 화면과 대조하며 읽으세요. 이 강의의 근거 문서(아래 참고 자료)는 URL의 `en`을 `ko`로 바꾸면 대부분 한국어로 열립니다 |
| [GitHub Actions의 소개와 핵심 개념](https://www.daleseo.com/github-actions-basics/) | Dale Seo 블로그 | 워크플로·이벤트·잡·스텝·액션 개념을 입문자 눈높이로 정리. 4부 1장의 복습용 |
| [제대로 파는 Git & GitHub - by 얄코](https://www.inflearn.com/course/제대로-파는-깃) · [실전! GitHub Actions으로 CI/CD 시작하기](https://www.inflearn.com/course/실전-github-actions-ci-cd-시작하기) | 인프런 | 위 영상 표 참고 |

## E. 다음 단계

| 다음 주제 | 무엇 | 이 강의와의 연결 |
|---|---|---|
| **Dependabot** | `.github/dependabot.yml`로 의존성·**액션 버전** 자동 업데이트 PR, 보안 취약점 경고와 자동 수정 PR | 5부 6장 위생 체크리스트의 "액션 버전 관리"를 자동화. 공개·비공개 모두 무료 |
| **Code scanning(CodeQL)과 Security overview** | 코드 취약점 정적 분석을 PR마다 실행, 조직 전체 보안 현황 | 5부 6장 Secret scanning의 다음. 공개 저장소 무료, 비공개는 [GHAS] Code Security |
| **재사용 워크플로·Composite action 표준화, Required workflows** | 조직 `.github` 저장소에 공통 워크플로를 두고 Rulesets로 모든 저장소에 강제 | 4부 5장 재사용의 다음. 팀이 여러 저장소를 운영할 때 |
| **Merge queue 운영** | 병합 경합이 잦은 큰 팀의 대기열 운영 | 3부 6장. 공개 저장소 또는 Enterprise Cloud |
| **GitHub Apps, Webhooks, REST/GraphQL API** | 봇 만들기, 이슈·PR 이벤트를 Slack·사내 시스템으로, `gh api`로 자동화 | 5부 4장 GitHub App 토큰의 다음 |
| **Codespaces와 devcontainer** | `.devcontainer/devcontainer.json`으로 팀 개발 환경을 코드로 정의 | 1부 2장 github.dev의 다음. 새 팀원 온보딩 시간을 줄임 |
| **GitHub Copilot code review·coding agent** | PR의 Reviewers에서 Copilot을 리뷰어로 지정해 1차 리뷰, 이슈를 Copilot에 할당해 PR 초안 생성 | 3부 4장 리뷰의 다음. Copilot Pro/Business 이상(Free 미포함) |
| **오픈 소스 기여** | `good first issue` 라벨 찾기, fork → 브랜치 → PR, `CONTRIBUTING.md`·Code of Conduct 읽기, Discussions | 1부 3장 포크와 3부 PR을 실제 프로젝트에서. [Finding ways to contribute](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github) |
| **GitHub Enterprise 관리** | SAML SSO, EMU, 감사 로그, IP 허용 목록, Enterprise Server 운영 | 1부 1장. 회사 GitHub 관리자가 되었을 때 |
| **인증** | GitHub Foundations → GitHub Actions → Advanced Security / Administration / Copilot | 이 강의 1~3부가 Foundations, 4~6부가 Actions 시험 범위와 거의 일치 |
| **GitLab 심화 강의와 교차 학습** | [Git 심화 강의: GitLab으로 협업하기](Git_심화_강의.md)를 같은 장 순서로 읽기 | 두 플랫폼을 오가는 회사·프로젝트에서 용어와 화면을 빨리 옮겨 타기 |

---

## 참고 자료 및 출처

### GitHub 공식 문서 (본문 근거)

- [Connecting to GitHub with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh) · [Generating a new SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent) · [GitHub CLI manual](https://cli.github.com/manual/) · [Using GitHub CLI in workflows](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/using-github-cli-in-workflows)
- [GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans) · [Types of GitHub accounts](https://docs.github.com/en/get-started/learning-about-github/types-of-github-accounts) · [About organizations](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations) · [About teams](https://docs.github.com/en/organizations/organizing-members-into-teams/about-teams) · [About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories) · [Creating a new repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository) · [Setting repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility) · [About forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks) · [About notifications](https://docs.github.com/en/account-and-profile/managing-subscriptions-and-notifications-on-github/setting-up-notifications/about-notifications) · [The github.dev web-based editor](https://docs.github.com/en/codespaces/the-githubdev-web-based-editor)
- [Repository roles for an organization](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization) · [Roles in an organization](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/roles-in-an-organization) · [Inviting collaborators to a personal repository](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/inviting-collaborators-to-a-personal-repository) · [Access permissions on GitHub](https://docs.github.com/en/get-started/learning-about-github/access-permissions-on-github)
- [About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/about-issues) · [Adding sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) · [Managing issue types](https://docs.github.com/en/issues/tracking-your-work-with-issues/configuring-issues/managing-issue-types-in-an-organization) · [Managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels) · [About milestones](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones) · [About Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) · [Quickstart for Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/quickstart-for-projects) · [Using the built-in automations](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations)
- [Creating a branch for an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-a-branch-for-an-issue) · [Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) · [Using keywords in issues and pull requests](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/using-keywords-in-issues-and-pull-requests) · [Configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) · [Syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms) · [Creating a pull request template](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)
- [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) · [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) · [Creating rulesets for a repository](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository) · [Changing the default branch](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/changing-the-default-branch)
- [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) · [Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request) · [Changing the stage of a pull request (Draft)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/changing-the-stage-of-a-pull-request) · [Requesting a pull request review](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/requesting-a-pull-request-review) · [Managing code review settings for your team](https://docs.github.com/en/organizations/organizing-members-into-teams/managing-code-review-settings-for-your-team)
- [About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews) · [Reviewing proposed changes](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request) · [Commenting on a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/commenting-on-a-pull-request) · [Incorporating feedback (Suggestions)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/incorporating-feedback-in-your-pull-request) · [Approving a pull request with required reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews) · [Dismissing a pull request review](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/dismissing-a-pull-request-review) · [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- [About merge methods](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github) · [About pull request merges](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) · [Merging a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/merging-a-pull-request) · [Managing auto-merge](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository) · [Automatically merging a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request) · [Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) · [Managing the automatic deletion of branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-the-automatic-deletion-of-branches)
- [Resolving a merge conflict on GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github) · [Keeping your pull request in sync with the base branch](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/keeping-your-pull-request-in-sync-with-the-base-branch) · [Reverting a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/reverting-a-pull-request)
- [Understanding GitHub Actions](https://docs.github.com/en/actions/get-started/understanding-github-actions) · [Quickstart](https://docs.github.com/en/actions/get-started/quickstart) · [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) · [Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) · [Triggering a workflow](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow) · [Using conditions to control job execution](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/using-conditions-to-control-job-execution) · [Contexts](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts) · [Expressions](https://docs.github.com/en/actions/reference/workflows-and-actions/expressions) · [Variables reference](https://docs.github.com/en/actions/reference/workflows-and-actions/variables) · [Workflow commands](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands) · [Metadata syntax for actions](https://docs.github.com/en/actions/reference/workflows-and-actions/metadata-syntax)
- [Storing and sharing data (artifacts)](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow) · [Caching dependencies](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/caching-dependencies-to-speed-up-workflows) · [Running variations of jobs (matrix)](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/running-variations-of-jobs-in-a-workflow) · [Using jobs in a workflow](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/using-jobs-in-a-workflow) · [Passing information between jobs](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/passing-information-between-jobs) · [Control workflow concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency) · [Reusing workflows](https://docs.github.com/en/actions/how-tos/sharing-automations/reusing-workflows) · [Creating a composite action](https://docs.github.com/en/actions/tutorials/creating-a-composite-action) · [Building and testing Node.js](https://docs.github.com/en/actions/tutorials/build-and-test-code/nodejs) · [Starter workflows](https://github.com/actions/starter-workflows)
- [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners) · [GitHub-hosted runners reference](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) · [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners) · [Adding self-hosted runners](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/add-runners) · [Actions Runner Controller](https://github.com/actions/actions-runner-controller) · [runner-images](https://github.com/actions/runner-images) · [Actions limits](https://docs.github.com/en/actions/reference/limits) · [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [Monitoring and troubleshooting workflows](https://docs.github.com/en/actions/how-tos/monitoring-and-troubleshooting-workflows) · [Viewing workflow run history](https://docs.github.com/en/actions/how-tos/monitor-workflows/view-workflow-run-history) · [Re-running workflows and jobs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) · [Manually running a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) · [Managing GitHub Actions settings for a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) · [actionlint](https://github.com/rhysd/actionlint)
- [Using secrets in GitHub Actions](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/using-secrets-in-github-actions) · [Secrets reference](https://docs.github.com/en/actions/reference/security/secrets) · [Store information in variables](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/store-information-in-variables) · [Automatic token authentication (GITHUB_TOKEN)](https://docs.github.com/en/actions/how-tos/security-for-github-actions/security-guides/automatic-token-authentication) · [Controlling permissions for GITHUB_TOKEN](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-what-your-workflow-does/controlling-permissions-for-github_token) · [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)
- [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect) · [Configuring OIDC in AWS](https://docs.github.com/en/actions/how-tos/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) · [Google Cloud](https://docs.github.com/en/actions/how-tos/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-google-cloud-platform) · [Azure](https://docs.github.com/en/actions/how-tos/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-azure)
- [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) · [About creating GitHub Apps](https://docs.github.com/en/apps/creating-github-apps/about-creating-github-apps/about-creating-github-apps) · [Managing deploy keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys) · [Authorizing a PAT for use with SAML SSO](https://docs.github.com/en/authentication/authenticating-with-single-sign-on/authorizing-a-personal-access-token-for-use-with-single-sign-on)
- [About secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) · [About push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) · [Working with push protection from the command line](https://docs.github.com/en/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/working-with-push-protection-from-the-command-line) · [Resolving secret scanning alerts](https://docs.github.com/en/code-security/secret-scanning/managing-alerts-from-secret-scanning/resolving-alerts) · [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) · [About GitHub Advanced Security](https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security) · [GitHub security features](https://docs.github.com/en/code-security/getting-started/github-security-features) · [About Dependabot version updates](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/about-dependabot-version-updates) · [About code scanning](https://docs.github.com/en/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning) · [About security overview](https://docs.github.com/en/code-security/security-overview/about-security-overview)
- [Deployment environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments) · [Manage environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) · [Review deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments) · [What is GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [Configuring a publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) · [Using custom workflows with GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
- [Introduction to GitHub Packages](https://docs.github.com/en/packages/learn-github-packages/introduction-to-github-packages) · [Working with the Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry) · [Publish Docker images](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images) · [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) · [Managing releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) · [Automatically generated release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes) · [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow) · [About collaborative development models](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/getting-started/about-collaborative-development-models)
- [Keyboard shortcuts](https://docs.github.com/en/get-started/accessibility/keyboard-shortcuts) · [About Git Large File Storage](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage) · [Copilot code review](https://docs.github.com/en/copilot/concepts/agents/code-review) · [Introduction to dev containers](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers) · [About GitHub Certifications](https://docs.github.com/en/get-started/showcase-your-expertise-with-github-certifications/about-github-certifications)

### 이미지 출처

| 이미지 | 원본 | 저작자 | 라이선스 |
|---|---|---|---|
| GitHub 마크 | [Octicons-mark-github.svg](https://commons.wikimedia.org/wiki/File:Octicons-mark-github.svg) (Wikimedia Commons) | GitHub | MIT |
| GitHub 화면·도식 44장 (`github_*.png`: 저장소 탭·Code 버튼·조직과 팀·포크 동기화·역할·이슈·라벨·마일스톤·Projects·이슈 폼·Rulesets·PR 화면·리뷰·Suggestion·CODEOWNERS·병합 박스·Auto-merge·Merge queue·충돌·Actions 실행·잡 로그·Runner·Secrets·PAT 권한·OIDC·Secret scanning·Push protection·Environments·GHCR·Releases) | [GitHub Docs](https://docs.github.com) 각 문서 페이지의 스크린샷과 도식 | GitHub, Inc. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([github/docs](https://github.com/github/docs) 저장소 LICENSE: `assets/`, `content/`, `data/` 하위 문서 콘텐츠. 코드 예시는 MIT, LICENSE-CODE) |

GitHub 문서의 스크린샷은 문서가 작성된 시점의 화면입니다. GitHub는 UI를 자주 바꾸므로 여러분의 화면과 세부 배치·메뉴 이름이 조금 다를 수 있습니다.

> 본 자료는 [Git 기초 강의](Git_기초_강의.md)의 후속으로, GitHub 공식 문서(2026-09-07 기준 github.com)와 위 학습 자료 조사를 바탕으로 초보자 학습용으로 작성한 것입니다. [GitLab 심화 강의](Git_심화_강의.md)와 같은 장 구성으로 써서 두 문서를 나란히 읽을 수 있게 했습니다. 요금제·한도·기본값(Actions Free 비공개 저장소 월 2,000분·저장 500MB, 시크릿 48KB·저장소 100개·환경 100개·조직 1,000개, 새 저장소의 Workflow permissions 기본 read-only, GHAS의 Secret Protection·Code Security 분리 2025-04 등)은 작성 시점 문서의 값이며 이후 바뀔 수 있습니다.
