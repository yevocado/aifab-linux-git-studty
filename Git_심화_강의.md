# Git 심화 강의: GitLab으로 협업하기

> [Git 기초 강의](Git_기초_강의.md)를 마친 분을 위한 다음 단계입니다. Git 명령어(`add`, `commit`, `branch`, `merge`, `push`, `pull`)는 안다고 가정합니다.
> 이 강의는 **GitLab이라는 서비스 위에서 개발자가 매일 어떻게 일하는지**를 다룹니다. 화면 구조와 프로젝트 만들기부터, 이슈로 일을 계획하고, 머지 리퀘스트로 코드 리뷰와 승인을 받고, CI/CD 파이프라인을 돌리고, 시크릿을 안전하게 다루고, 배포하는 흐름까지 한 줄로 이어집니다.
> 본편 앞에는 **준비(0부)**, 뒤에는 **오류 해결·용어·치트시트·학습 자료(부록)** 를 두었습니다.

**기준 버전과 표기.** 2026년 9월 현재 GitLab.com과 공식 문서는 GitLab 18~19 기준입니다. 화면 이름과 메뉴 위치는 이 기준으로 적었고, 기능이 요금제에 따라 다르면 **[Free]** **[Premium]** **[Ultimate]** 로 표시했습니다. 표시가 없으면 Free에서 됩니다. 이 강의의 모든 실습은 **GitLab.com 무료 계정**으로 할 수 있습니다.

---

## 커리큘럼

| 부 | 주제 | 배우는 내용 |
|---|---|---|
| **0부** | 준비 | GitLab.com 계정, SSH 키 등록, 연습용 프로젝트 준비 |
| **1부** | GitLab 한눈에 보기 | GitLab이 무엇인지, 화면과 메뉴 구조, 그룹·프로젝트·네임스페이스, 멤버와 역할 |
| **2부** | 이슈로 일 계획하기 | 이슈·라벨·마일스톤·보드로 할 일을 관리하고, 이슈에서 브랜치를 만들고, 브랜치를 보호합니다 |
| **3부** | 머지 리퀘스트와 코드 리뷰 | MR 만들기, 리뷰와 제안, 승인(Approval) 규칙, 병합 방식, 충돌 해결, 되돌리기 |
| **4부** | CI/CD 파이프라인 | `.gitlab-ci.yml`, Runner, 파이프라인 화면, 핵심 키워드, 테스트·아티팩트·캐시 |
| **5부** | 변수와 시크릿 관리 | CI/CD 변수, Protected·Masked·Hidden, 토큰 종류, 외부 시크릿 관리자, 유출 탐지와 대응 |
| **6부** | 배포와 실무 워크플로 | Environments, Review apps, 컨테이너 레지스트리, 릴리스, GitLab Flow, 프로젝트 설정 체크리스트 |
| **부록** | 오류·용어·치트시트·학습 자료 | 자주 만나는 문제, 용어 사전, `.gitlab-ci.yml` 치트시트, 추천 영상 강의와 공식 학습 자료, 다음 단계 |

## 수강 대상

- Git 기초(브랜치·병합·원격)를 알고, 팀 프로젝트에서 GitLab을 써야 하는 개발자
- GitHub는 써 봤지만 GitLab의 메뉴와 용어(MR, 파이프라인, Runner)가 낯선 분
- 회사에서 GitLab CI/CD로 빌드·배포를 시작해야 하는 분
- 시크릿(비밀번호, API 키)을 어디에 어떻게 둬야 하는지 확신이 없는 분

## 수강 목표

1. GitLab의 화면과 메뉴에서 원하는 기능을 찾을 수 있고, 그룹·프로젝트·역할 구조를 설명할 수 있다.
2. 이슈·라벨·마일스톤·보드로 일을 계획하고, 이슈에서 브랜치와 MR을 만들어 연결할 수 있다.
3. 머지 리퀘스트를 만들고 리뷰·제안·승인 과정을 거쳐 안전하게 병합할 수 있다.
4. `.gitlab-ci.yml`을 작성해 테스트·빌드 파이프라인을 돌리고, 실패 원인을 화면에서 찾을 수 있다.
5. 시크릿을 코드에 넣지 않고 CI/CD 변수와 토큰으로 관리하며, 유출 시 대응 절차를 안다.
6. Environments로 배포를 추적하고, 팀 프로젝트의 GitLab 설정을 체크리스트대로 갖출 수 있다.

## 목차

- [0부. 준비](#0부-준비)
  - [1. 이 강의를 공부하는 방법](#1-이-강의를-공부하는-방법)
  - [2. GitLab.com 계정과 SSH 키](#2-gitlabcom-계정과-ssh-키)
  - [3. 연습용 프로젝트 준비](#3-연습용-프로젝트-준비)
- [1부. GitLab 한눈에 보기](#1부-gitlab-한눈에-보기)
  - [1. GitLab이란](#1-gitlab이란)
  - [2. 화면과 메뉴 구조](#2-화면과-메뉴-구조)
  - [3. 그룹, 프로젝트, 네임스페이스](#3-그룹-프로젝트-네임스페이스)
  - [4. 프로젝트 만들기와 가시성](#4-프로젝트-만들기와-가시성)
  - [5. 멤버와 역할](#5-멤버와-역할)
  - [1부 정리](#1부-정리)
- [2부. 이슈로 일 계획하기](#2부-이슈로-일-계획하기)
  - [1. 이슈란](#1-이슈란)
  - [2. 라벨과 마일스톤](#2-라벨과-마일스톤)
  - [3. 이슈 보드](#3-이슈-보드)
  - [4. 이슈에서 브랜치와 MR 만들기](#4-이슈에서-브랜치와-mr-만들기)
  - [5. 템플릿으로 통일하기](#5-템플릿으로-통일하기)
  - [6. 브랜치 보호](#6-브랜치-보호)
  - [2부 정리](#2부-정리)
- [3부. 머지 리퀘스트와 코드 리뷰](#3부-머지-리퀘스트와-코드-리뷰)
  - [1. 머지 리퀘스트란](#1-머지-리퀘스트란)
  - [2. MR 만들기](#2-mr-만들기)
  - [3. MR 화면 읽기](#3-mr-화면-읽기)
  - [4. 리뷰하기: 코멘트, 스레드, 제안](#4-리뷰하기-코멘트-스레드-제안)
  - [5. 승인(Approval)](#5-승인approval)
  - [6. 병합하기: 방식, 스쿼시, 자동 병합](#6-병합하기-방식-스쿼시-자동-병합)
  - [7. 충돌 해결과 되돌리기](#7-충돌-해결과-되돌리기)
  - [3부 정리](#3부-정리)
- [4부. CI/CD 파이프라인](#4부-cicd-파이프라인)
  - [1. CI/CD란](#1-cicd란)
  - [2. 첫 파이프라인 만들기](#2-첫-파이프라인-만들기)
  - [3. Runner: 파이프라인을 실행하는 일꾼](#3-runner-파이프라인을-실행하는-일꾼)
  - [4. 파이프라인 화면 읽기](#4-파이프라인-화면-읽기)
  - [5. .gitlab-ci.yml 핵심 키워드](#5-gitlab-ciyml-핵심-키워드)
  - [6. 실전 파이프라인: 테스트, 아티팩트, 캐시, 규칙](#6-실전-파이프라인-테스트-아티팩트-캐시-규칙)
  - [4부 정리](#4부-정리)
- [5부. 변수와 시크릿 관리](#5부-변수와-시크릿-관리)
  - [1. 왜 시크릿을 코드에 넣으면 안 되나](#1-왜-시크릿을-코드에-넣으면-안-되나)
  - [2. CI/CD 변수의 종류와 우선순위](#2-cicd-변수의-종류와-우선순위)
  - [3. Protected, Masked, Hidden](#3-protected-masked-hidden)
  - [4. 토큰의 종류와 고르는 법](#4-토큰의-종류와-고르는-법)
  - [5. 외부 시크릿 관리자와 OIDC](#5-외부-시크릿-관리자와-oidc)
  - [6. 유출 탐지와 대응](#6-유출-탐지와-대응)
  - [5부 정리](#5부-정리)
- [6부. 배포와 실무 워크플로](#6부-배포와-실무-워크플로)
  - [1. Environments와 배포 추적](#1-environments와-배포-추적)
  - [2. 컨테이너 이미지 빌드와 레지스트리](#2-컨테이너-이미지-빌드와-레지스트리)
  - [3. 릴리스와 태그](#3-릴리스와-태그)
  - [4. GitLab Flow: 브랜치 전략](#4-gitlab-flow-브랜치-전략)
  - [5. 개발자의 하루: 이슈에서 배포까지](#5-개발자의-하루-이슈에서-배포까지)
  - [6. 팀 프로젝트 설정 체크리스트](#6-팀-프로젝트-설정-체크리스트)
  - [6부 정리](#6부-정리)
- [부록](#부록)
  - [A. 자주 만나는 문제와 해결법](#a-자주-만나는-문제와-해결법)
  - [B. 용어 사전](#b-용어-사전)
  - [C. 치트시트: 메뉴 경로와 .gitlab-ci.yml](#c-치트시트-메뉴-경로와-gitlab-ciyml)
  - [D. 추천 학습 자료: 영상 강의와 공식 자료](#d-추천-학습-자료-영상-강의와-공식-자료)
  - [E. 다음 단계](#e-다음-단계)
- [참고 자료 및 출처](#참고-자료-및-출처)

---

# 0부. 준비

## 1. 이 강의를 공부하는 방법

1. **화면을 열어 두고 읽으세요.** 이 강의의 절반은 웹 화면입니다. 브라우저에 GitLab.com을, 옆에 이 문서를 두고 메뉴를 직접 눌러 보며 따라가세요.
2. **연습용 프로젝트 하나로 끝까지 갑니다.** 0부에서 만든 프로젝트에 2부에서 이슈를 만들고, 3부에서 MR을 열고, 4부에서 파이프라인을 붙이고, 6부에서 배포 환경을 만듭니다.
3. **메뉴 경로는 `굵게 > 굵게`로 적습니다.** 예) **Settings > Repository > Branch rules**. 왼쪽 사이드바에서 첫 항목을 누르고 펼쳐진 하위 항목을 차례로 누르면 됩니다.
4. **요금제 표시를 확인하세요.** [Premium]·[Ultimate] 기능은 무료 계정에서 메뉴가 안 보이거나 잠금 표시가 됩니다. 개념은 알아 두고, 실습은 [Free] 기능으로 합니다.
5. **막히면 [부록 A](#a-자주-만나는-문제와-해결법)**, 낯선 말은 [부록 B](#b-용어-사전)를 보세요.

> **표기 안내**
> - `$ `로 시작하는 줄은 터미널 입력, 그 아래는 출력입니다.
> - YAML 코드 블록은 `.gitlab-ci.yml` 내용입니다. **들여쓰기는 공백 2칸**이고 탭은 쓰지 않습니다.
> - `<꺾쇠>`는 여러분의 값으로 바꾸는 자리입니다. 예) `<내아이디>`
> - GitLab은 화면과 메뉴 이름을 자주 바꿉니다. 이 문서와 조금 다른 이름이 보이면 상단 검색창(**Search or go to**)에 기능 이름을 쳐 보세요. 대부분 바로 찾아집니다.

## 2. GitLab.com 계정과 SSH 키

### 2-1. 계정

[gitlab.com](https://gitlab.com)에서 무료 계정을 만듭니다. Google·GitHub 계정으로 가입할 수도 있습니다. 가입 이메일은 Git 기초 강의에서 설정한 `git config --global user.email`과 같게 맞추세요. 그래야 커밋이 내 계정의 활동으로 표시됩니다.

무료 계정(Free)의 한도는 알아 두면 좋습니다.

| 항목 | Free 한도 (GitLab.com) |
|---|---|
| 비공개 최상위 그룹의 멤버 수 | 5명 |
| 프로젝트 저장 용량 | 프로젝트당 10 GiB (저장소 + LFS 기준) |
| CI/CD 컴퓨팅 시간 | 네임스페이스당 월 400 compute minutes |
| 파이프라인 예약(schedule) | 프로젝트당 10개 |

이 강의의 실습은 이 한도 안에서 충분합니다.

### 2-2. SSH 키 등록

HTTPS로 push할 때마다 토큰을 입력하는 대신, SSH 키를 등록하면 인증이 자동으로 됩니다. Git 기초 강의 4부에서 GitHub에 했던 것과 같습니다.

```bash
# 키가 없다면 생성 (있다면 건너뜀)
$ ssh-keygen -t ed25519 -C "hong@example.com"

# 공개키 복사
$ cat ~/.ssh/id_ed25519.pub
ssh-ed25519 AAAAC3Nza... hong@example.com
```

1. GitLab 왼쪽 위 **아바타 > Edit profile** (또는 **Preferences**) → 왼쪽 메뉴 **SSH Keys** → **Add new key**.
2. 공개키 내용을 붙여 넣고 Title(예: `내 노트북`)을 적고 **Add key**.
3. 연결 확인:

```bash
$ ssh -T git@gitlab.com
Welcome to GitLab, @hong!
```

### 2-3. 명령줄 도구 glab (선택)

GitLab은 터미널에서 이슈·MR·파이프라인을 다루는 공식 CLI **glab**을 제공합니다. 필수는 아니지만 3부 이후 편리합니다. macOS는 `brew install glab`, 다른 OS는 [gitlab.com/gitlab-org/cli](https://gitlab.com/gitlab-org/cli)의 안내를 따릅니다.

## 3. 연습용 프로젝트 준비

1부 4장에서 GitLab 화면으로 프로젝트를 만드는 절차를 자세히 배웁니다. 여기서는 **미리 만들어 두기만** 합니다.

1. GitLab 왼쪽 사이드바 맨 위 **`+` (Create new) > New project/repository > Create blank project**.
2. Project name: `gitlab-practice`. Visibility: **Private**. **Initialize repository with a README** 체크.
3. **Create project**.

로컬에도 복제해 둡니다.

```bash
$ cd ~
$ git clone git@gitlab.com:<내아이디>/gitlab-practice.git
$ cd gitlab-practice
$ ls
README.md
```

준비 끝입니다. 이제 GitLab이 무엇인지부터 시작합니다.

---
---

# 1부. GitLab 한눈에 보기

<img src="images/gitlab_logo.png" alt="GitLab 로고" width="220">

*GitLab 로고 (GitLab B.V., MIT)*

## 1. GitLab이란

### 1-1. Git 호스팅에서 DevSecOps 플랫폼으로

Git 기초 강의에서 "Git은 카메라, GitHub는 사진을 올리는 앨범"이라고 비유했습니다. **GitLab도 그 앨범**입니다. Git 저장소를 인터넷에 올려 두고 팀이 함께 쓰게 해 주는 서비스라는 점에서 GitHub와 같습니다.

다른 점은 GitLab이 처음부터 **"코드 저장소 + 계획 + 리뷰 + 빌드·테스트 + 보안 검사 + 배포 + 모니터링"을 한 제품에 담는 것**을 목표로 만들어졌다는 것입니다. GitLab은 이것을 DevSecOps 플랫폼이라 부릅니다.

<img src="images/gitlab_ci_lifecycle.png" alt="GitLab DevSecOps 라이프사이클" width="720">

*GitLab이 다루는 개발 라이프사이클. 계획(Plan)에서 코드(Create), 검증(Verify), 패키지, 보안, 배포(Release), 운영까지 한 제품 안에서 이어진다 (그림: GitLab Docs, CC BY-SA 4.0)*

이 강의는 그중 개발자가 매일 쓰는 부분만 다룹니다. **이슈(계획) → 코드와 MR(리뷰) → 파이프라인(검증·빌드) → 변수·시크릿 → 배포**. 왼쪽 사이드바의 메뉴가 정확히 이 순서로 배열되어 있다는 것을 2장에서 확인하게 됩니다.

### 1-2. GitLab.com과 Self-Managed

GitLab은 두 가지 방식으로 씁니다.

| | GitLab.com (SaaS) | Self-Managed (설치형) |
|---|---|---|
| 무엇 | GitLab사가 운영하는 gitlab.com에 가입해서 사용 | 회사 서버에 GitLab을 설치해서 운영 |
| 관리 | GitLab사가 서버·업데이트 관리 | 우리 회사 인프라팀이 관리 (Admin 메뉴가 따로 있음) |
| 이 강의 | 실습은 여기서 | 화면과 기능은 거의 같음. 회사 GitLab이 이것일 가능성이 높음 |

한국 기업은 소스 코드를 외부에 두지 않으려고 Self-Managed를 쓰는 경우가 많습니다. 이 강의로 배운 내용은 회사 GitLab에서도 그대로 통합니다. 다만 Self-Managed는 회사가 설치한 **버전**에 따라 메뉴가 조금 다를 수 있고, Runner 같은 것은 인프라팀이 준비해 줍니다.

### 1-3. 요금제

| 요금제 | 특징 | 이 강의에서 |
|---|---|---|
| **Free** | 무제한 프로젝트, 이슈·MR·CI/CD 기본 기능. 비공개 그룹 5명 | 실습 전부 가능 |
| **Premium** | 승인 규칙, Code Owners, 보호 브랜치 사용자 지정, Merge trains, 외부 시크릿 연동, scoped label 등 **팀 협업 통제 기능** | 개념 설명. 회사 GitLab이 이 요금제인 경우가 많음 |
| **Ultimate** | 보안 대시보드, 취약점 관리, Secret push protection, 컴플라이언스 등 **보안·거버넌스** | 필요한 곳에서만 언급 |

회사 GitLab의 요금제는 **Help > About GitLab** 또는 왼쪽 위 **`?`** 아이콘에서 확인할 수 있습니다.

### 1-4. GitHub와 다른 용어

GitHub를 써 봤다면 용어만 바꿔 읽으면 됩니다.

| GitHub | GitLab | 뜻 |
|---|---|---|
| Pull Request (PR) | **Merge Request (MR)** | 브랜치를 합쳐 달라는 요청 + 코드 리뷰 |
| Organization | **Group** | 프로젝트를 묶는 단위. GitLab은 그룹 안에 서브그룹도 만들 수 있음 |
| Repository | **Project** | 저장소 + 이슈 + 파이프라인 + 위키를 합친 단위 |
| GitHub Actions | **GitLab CI/CD** | 자동화 파이프라인. 설정 파일은 `.gitlab-ci.yml` 하나 |
| Actions runner | **GitLab Runner** | 파이프라인을 실제로 실행하는 프로그램 |
| Issues / Projects(보드) | **Issues / Issue boards** | 거의 같음 |
| CODEOWNERS | **CODEOWNERS** [Premium] | 같은 이름, GitLab은 유료 |

## 2. 화면과 메뉴 구조

### 2-1. 왼쪽 사이드바

GitLab 16.0부터 모든 메뉴가 **왼쪽 사이드바 하나**에 모였습니다. 프로젝트에 들어가면 사이드바가 그 프로젝트의 메뉴로 바뀝니다.

<img src="images/gitlab_ui_sidebar.png" alt="프로젝트 왼쪽 사이드바" width="300">

*프로젝트 안에서 보이는 왼쪽 사이드바. 위에서 아래로 개발 흐름 순서다 (그림: GitLab Docs)*

| 메뉴 | 안에 있는 것 | 언제 들어가나 |
|---|---|---|
| **Manage** | Activity, Members, Labels | 멤버 초대, 라벨 정의, 프로젝트 활동 보기 |
| **Plan** | Issues(최신 버전에서는 Work items), Issue boards, Milestones, Wiki | 할 일 계획. 2부 |
| **Code** | Merge requests, Repository, Branches, Commits, Tags, Snippets | 코드와 MR. 3부 |
| **Build** | Pipelines, Jobs, Pipeline editor, Pipeline schedules | CI/CD. 4부 |
| **Secure** | Security dashboard, Vulnerability report [Ultimate], Security configuration | 보안 스캐너 켜기. 5부 |
| **Deploy** | Releases, Container Registry, Package Registry, Pages | 릴리스와 이미지. 6부 |
| **Operate** | Environments, Terraform states | 배포 환경 추적. 6부 |
| **Monitor** | 인시던트, 알림 등 | 이 강의 범위 밖 |
| **Analyze** | Insights, Repository analytics 등 | 통계 |
| **Settings** | General, Integrations, Access tokens, Repository, Merge requests, CI/CD, … | **모든 규칙은 여기서.** 2·3·5·6부에서 계속 방문 |

> **메뉴가 너무 많다면** 자주 쓰는 항목에 마우스를 올리면 나오는 **핀(📌)** 을 누르세요. 사이드바 위쪽 **Pinned** 구역에 고정됩니다. 프로젝트용·그룹용 핀은 따로 저장됩니다.

<img src="images/gitlab_ui_pin.png" alt="메뉴 핀 고정" width="300">

*자주 쓰는 메뉴를 Pinned에 고정 (그림: GitLab Docs)*

### 2-2. 상단 바: 검색, 만들기, 할 일

<img src="images/gitlab_ui_top_nav.png" alt="상단 바 아이콘" width="520">

*상단 바. 만들기(+), 이슈, 머지 리퀘스트, To-Do 아이콘 (그림: GitLab Docs)*

| 요소 | 하는 일 |
|---|---|
| **Search or go to** | 검색창이자 이동 수단. 프로젝트 이름을 치면 바로 이동. 단축키 `s` 또는 `/` |
| **`+` Create new** | 새 프로젝트, 그룹, 이슈, MR, 스니펫 만들기 |
| **이슈 / MR 아이콘** | 내게 할당된 이슈·MR, 내가 리뷰할 MR 목록 |
| **To-Do List (✓ 아이콘)** | 내가 처리해야 할 일 목록. 이슈에 할당되거나, 리뷰 요청을 받거나, 멘션되거나, 내 MR의 파이프라인이 실패하면 자동으로 항목이 생기고, 내가 반응하면 자동으로 사라짐. 단축키 `Shift + T` |
| **아바타** | 프로필, 설정(Preferences), SSH 키, 액세스 토큰, 알림 설정 |

<img src="images/gitlab_ui_search_projects.png" alt="Search or go to로 프로젝트 이동" width="480">

*"Search or go to"에 프로젝트 이름을 치면 바로 이동한다 (그림: GitLab Docs)*

### 2-3. Your work와 Explore

프로젝트 밖에서 사이드바 맨 위의 컨텍스트를 바꾸면 두 가지 전체 보기가 있습니다.

<img src="images/gitlab_ui_your_work.png" alt="Your work" width="300">

*Your work: 내가 속한 프로젝트·그룹·이슈·MR·To-Do를 모아 보는 개인 대시보드 (그림: GitLab Docs)*

- **Your work**: 내 프로젝트, 내 그룹, 내게 할당된 이슈와 MR, 내 활동. 아침에 출근해서 처음 보는 화면입니다.
- **Explore**: 이 GitLab 인스턴스에서 내가 볼 수 있는 모든 공개 프로젝트·그룹·스니펫. 다른 팀 프로젝트를 찾을 때.

### 2-4. 알림

**아바타 > Preferences > Notifications**에서 이메일 알림 수준을 정합니다. Global(기본) / Watch(모든 활동) / Participate(내가 참여한 것) / On mention(멘션만) / Disabled / Custom. 프로젝트 페이지 오른쪽 위의 **벨 아이콘**으로 프로젝트별로 다르게 둘 수도 있습니다. 처음엔 기본값으로 두고, 메일이 너무 오면 Participate로 낮추세요.

## 3. 그룹, 프로젝트, 네임스페이스

### 3-1. 세 가지 그릇

```
gitlab.com/
├── hong/                         ← 사용자 네임스페이스 (개인 공간)
│   └── gitlab-practice           ← 개인 프로젝트
└── acme-corp/                    ← 그룹 (회사·조직)
    ├── backend/                  ← 서브그룹 (팀)
    │   ├── api-server            ← 프로젝트
    │   └── batch-worker          ← 프로젝트
    └── frontend/                 ← 서브그룹
        └── web-app               ← 프로젝트
```

| 단위 | 뜻 | 비유 |
|---|---|---|
| **프로젝트 (Project)** | Git 저장소 하나 + 그 저장소의 이슈, MR, 파이프라인, 위키, 설정. GitHub의 repository | 서류 한 묶음이 든 **폴더** |
| **그룹 (Group)** | 프로젝트와 서브그룹을 묶는 단위. 멤버·권한·라벨·변수·보드를 그룹에서 정하면 아래 프로젝트가 **상속** | 폴더를 넣는 **캐비닛**. 캐비닛 열쇠를 가진 사람은 안의 모든 폴더를 열 수 있음 |
| **서브그룹 (Subgroup)** | 그룹 안의 그룹. 최대 20단계(5단계 이하 권장). 팀·부서 구조를 반영 | 캐비닛 속 **서랍** |
| **네임스페이스 (Namespace)** | URL의 첫 부분. 사용자 이름 또는 그룹 이름. 프로젝트 주소는 `네임스페이스/프로젝트` | 캐비닛의 **이름표** |

프로젝트 주소는 항상 `https://gitlab.com/<네임스페이스>/<프로젝트>` 형태입니다. 서브그룹이 있으면 `acme-corp/backend/api-server`처럼 길어집니다. 이 경로가 4부 CI/CD 변수 `CI_PROJECT_PATH`이기도 합니다.

### 3-2. 왜 그룹을 쓰나

혼자면 사용자 네임스페이스로 충분합니다. 팀이라면 **그룹을 먼저 만들고 그 안에 프로젝트를 만드는 것**이 표준입니다. 이유는 **상속**입니다.

- 그룹에 멤버를 추가하면 그 아래 **모든 프로젝트와 서브그룹**에 같은 역할로 접근합니다. 신입이 들어올 때 프로젝트 30개에 일일이 초대하지 않습니다.
- 그룹 라벨, 그룹 마일스톤, 그룹 CI/CD 변수, 그룹 이슈 보드를 만들면 아래 프로젝트가 공유합니다.
- 프로젝트 가시성은 부모 그룹보다 넓을 수 없습니다. 그룹을 Private으로 두면 실수로 프로젝트가 공개되는 일을 막습니다.

<img src="images/gitlab_group_members.png" alt="그룹 멤버 목록의 Direct/Inherited" width="640">

*그룹 멤버 화면. Source 열이 직접 추가(Direct)인지 상위 그룹에서 상속(Inherited)인지 보여 준다 (그림: GitLab Docs)*

그룹 만들기: **`+` > New group > Create group** → 이름, Group URL, Visibility 선택. 만든 뒤 **Manage > Members > Invite members**로 팀원을 초대합니다.

### 3-3. 포크(Fork)

다른 사람의 프로젝트를 **내 네임스페이스로 복사**한 것이 포크입니다. 원본에 push 권한이 없을 때(오픈 소스 기여, 다른 팀 프로젝트 수정 제안) 포크에서 작업하고 원본으로 MR을 보냅니다. 프로젝트 페이지 오른쪽 위 **Fork** 버튼. 이슈·MR·위키는 복사되지 않고 코드만 복사됩니다.

<img src="images/gitlab_fork_update.png" alt="포크 업데이트 안내" width="560">

*원본이 앞서가면 포크 화면에 "Update fork" 버튼이 나타난다 (그림: GitLab Docs)*

같은 회사 안에서는 포크보다 **하나의 프로젝트에서 브랜치로** 일하는 것이 일반적입니다. 이 강의도 그 방식을 기준으로 합니다.

## 4. 프로젝트 만들기와 가시성

### 4-1. 세 가지 방법

**`+` > New project/repository**를 누르면 세 갈래가 나옵니다.

| 방법 | 언제 |
|---|---|
| **Create blank project** | 새로 시작. 이름, slug(URL), 가시성, README 초기화, SAST·Secret Detection 켜기 옵션 |
| **Create from template** | GitLab 내장 템플릿(Node Express, Spring, Rails 등)이나 회사 템플릿 [Premium]으로 뼈대 생성 |
| **Import project** | GitHub, Bitbucket, Gitea, 다른 GitLab, "Repository by URL"에서 가져오기 |

0부에서 이미 blank project를 만들었습니다. **Project slug**는 URL에 들어가는 이름이라 영문 소문자·숫자·하이픈이 좋습니다.

> **로컬에 이미 저장소가 있다면** README 초기화를 **끄고** 빈 프로젝트를 만든 뒤, Git 기초 강의 4부처럼 `git remote add origin <주소>` → `git push -u origin main`으로 올립니다. README를 켜고 만들면 `refusing to merge unrelated histories`를 만납니다.

### 4-2. 가시성(Visibility)

| 가시성 | 누가 볼 수 있나 | 주의 |
|---|---|---|
| **Private** | 멤버만. (Guest 역할은 코드 clone 불가) | 회사 프로젝트의 기본 |
| **Internal** | 그 GitLab에 **로그인한 모든 사용자** | **GitLab.com에서는 사용 불가.** Self-Managed 회사 GitLab에서 "사내 공개"용 |
| **Public** | 로그인하지 않은 사람도 | 오픈 소스. 실수로 시크릿이 올라가면 즉시 노출 |

가시성은 **Settings > General > Visibility, project features, permissions**에서 바꿉니다. 같은 곳에서 이슈·위키·파이프라인 같은 기능을 켜고 끌 수도 있습니다.

### 4-3. 프로젝트 첫 화면 읽기

프로젝트에 들어가면 보이는 것들입니다.

- **이름과 설명, 별(Star), 포크 수**
- **파일 목록과 README**: README.md가 프로젝트 소개 페이지 역할
- **브랜치 드롭다운**: 기본 브랜치(`main`)가 선택되어 있고 다른 브랜치·태그로 전환
- **`+` 버튼**: 웹에서 파일 만들기·올리기, 브랜치·태그 만들기
- **Code 버튼**: SSH/HTTPS clone 주소, Web IDE 열기
- **최근 커밋과 파이프라인 상태 아이콘**: 초록 체크(성공), 빨간 X(실패)

**Web IDE**는 브라우저 안의 VS Code입니다. 로컬 환경 없이 파일을 고쳐 커밋하고 MR까지 만들 수 있어, 문서 오타 수정 같은 작은 변경에 편합니다.

## 5. 멤버와 역할

### 5-1. 여섯 가지 역할

GitLab의 권한은 **역할(role)** 로 정해집니다. 프로젝트나 그룹에 멤버를 추가할 때 역할을 하나 고릅니다.

| 역할 | 할 수 있는 대표 작업 | 이런 사람에게 |
|---|---|---|
| **Guest** | 이슈 만들기, 코멘트. (Private 프로젝트에서는 코드 못 봄) | 외부 이해관계자, 버그 신고자 |
| **Planner** | Guest + 이슈 편집·닫기, 라벨·마일스톤·보드 관리 | 기획자, PM (17.7에서 추가) |
| **Reporter** | Planner + 코드 읽기, 파이프라인 보기, 릴리스 보기 | QA, 코드를 읽어야 하는 비개발 직군 |
| **Developer** | Reporter + **보호되지 않은 브랜치에 push, MR 만들기**, 승인(켜져 있으면), 릴리스 만들기 | **일반 개발자** |
| **Maintainer** | Developer + **보호 브랜치 push·병합, 프로젝트 설정, 멤버 관리, CI/CD 변수 관리** | 팀 리드, 시니어 |
| **Owner** | Maintainer + 프로젝트 삭제, 소유권 이전 | 그룹 소유자, 프로젝트 생성자 |

핵심만 기억하면 이렇습니다. **개발자는 Developer, 설정을 만지는 사람은 Maintainer.** 5부에서 배우는 CI/CD 변수(시크릿)는 Maintainer 이상만 만질 수 있으므로, 시크릿을 지키려면 Maintainer를 최소한으로 두어야 합니다.

<img src="images/gitlab_members.png" alt="프로젝트 멤버 목록" width="720">

*Manage > Members. 멤버별 역할과 만료일, 출처(직접/상속)가 보인다 (그림: GitLab Docs)*

### 5-2. 멤버 초대

**Manage > Members > Invite members** → 사용자 이름 또는 이메일 → 역할 선택 → (선택) Access expiration date → **Invite**. 프로젝트에 직접 초대하는 것보다 **그룹에 초대해서 상속**시키는 편이 관리가 쉽습니다. Maintainer는 Maintainer까지, Owner는 Owner까지 부여할 수 있습니다.

### 5-3. 역할과 보호 브랜치의 관계

역할표에서 "보호되지 않은 브랜치"라는 말이 나왔습니다. GitLab은 기본 브랜치(`main`)를 **자동으로 보호**합니다. 그래서 Developer는 `main`에 직접 push할 수 없고, **브랜치를 만들어 MR로 병합 요청**해야 합니다. 이것이 GitLab 협업의 기본 규칙이며, 2부 6장과 3부에서 자세히 다룹니다.

---

## 1부 정리

| 개념 | 내용 |
|---|---|
| GitLab | Git 호스팅 + 계획·리뷰·CI/CD·보안·배포를 한 제품에 담은 DevSecOps 플랫폼. SaaS(gitlab.com)와 Self-Managed |
| 요금제 | Free(기본 협업 전부) / Premium(승인 규칙·Code Owners 등 통제) / Ultimate(보안·거버넌스) |
| 용어 | PR → **MR**, Organization → **Group**, Repository → **Project**, Actions → **CI/CD**, runner → **Runner** |
| 사이드바 | Manage / Plan / Code / Build / Secure / Deploy / Operate / Monitor / Analyze / Settings. 핀으로 고정 |
| 상단 바 | Search or go to(`/`), `+` 만들기, 이슈·MR, To-Do(`Shift+T`) |
| 구조 | 네임스페이스(사용자 또는 그룹) > 서브그룹 > 프로젝트. 그룹 멤버·라벨·변수는 아래로 **상속** |
| 가시성 | Private / Internal(GitLab.com 불가) / Public. 프로젝트는 부모 그룹보다 넓을 수 없음 |
| 역할 | Guest < Planner < Reporter < **Developer**(push·MR) < **Maintainer**(설정·보호 브랜치·변수) < Owner |

### 1부 연습 문제

1. 사이드바에서 **Settings > Repository**, **Build > Pipelines**, **Manage > Members**를 찾아가 보세요. 그다음 **Build > Pipelines**를 핀으로 고정해 Pinned에 나타나는지 확인하세요.
2. **Search or go to**에 `gitlab-practice`를 쳐서 프로젝트로 이동해 보세요. 단축키 `/`로도 검색창이 열리는지 확인하세요.
3. 그룹을 하나 만들고(`+` > New group), 그 안에 빈 프로젝트를 하나 더 만들어 URL이 `그룹/프로젝트` 형태가 되는지 확인하세요.
4. 연습 프로젝트의 **Settings > General**에서 가시성 선택지를 열어 보세요. GitLab.com에서 Internal이 있는지 없는지 확인하세요.
5. 친구나 다른 계정을 연습 프로젝트에 **Developer**로 초대하고, 그 계정으로 `main`에 직접 push하면 어떤 메시지가 나오는지 확인하세요. <sub>(힌트: `remote: You are not allowed to push code to protected branches`)</sub>
6. 자신의 To-Do List(`Shift+T`)를 열어 지금 무엇이 들어 있는지 보세요.

---
---

# 2부. 이슈로 일 계획하기

> GitLab에서 개발은 **이슈에서 시작**합니다. "무엇을 할지"를 이슈로 적고, 이슈에서 브랜치를 만들고, 그 브랜치의 MR이 병합되면 이슈가 닫힙니다. 이 부에서는 그 앞부분, 계획과 추적을 배웁니다.

## 1. 이슈란

### 1-1. 이슈는 "할 일 카드"

**이슈(Issue)** 는 프로젝트에서 해야 할 일 하나를 적는 카드입니다. 버그 신고, 새 기능 요청, 질문, 문서 수정 등 무엇이든 이슈가 될 수 있습니다. 이슈에는 번호가 붙고(`#12`), 담당자·라벨·마일스톤·기한을 달 수 있고, 코멘트로 토론합니다.

> 최신 GitLab에서는 이슈가 **Work items**라는 더 큰 개념에 포함되어 메뉴가 **Plan > Work items**로 보일 수 있습니다. 이슈, 태스크, 에픽 등을 한 목록에서 보되 Type 필터로 Issue만 골라 보는 방식입니다. 예전 화면의 **Plan > Issues**와 하는 일은 같습니다.

### 1-2. 이슈 만들기

**Plan > Issues > New issue** (또는 상단 `+` > New issue).

| 항목 | 무엇을 적나 |
|---|---|
| **Title** | 한 줄 요약. "로그인 버튼이 모바일에서 안 눌림"처럼 구체적으로 |
| **Description** | 재현 방법, 기대 동작, 스크린샷. 마크다운 지원. `- [ ]`로 체크리스트 |
| **Assignee** | 담당자. 여러 명 지정은 [Premium] |
| **Labels** | 분류 태그. 2장 |
| **Milestone** | 어느 릴리스·스프린트에 넣을지. 2장 |
| **Due date** | 기한 |
| **Confidential** | 체크하면 Reporter 이상만 볼 수 있음. 보안 취약점 보고에 사용 |

이슈는 **Guest 역할도 만들 수 있습니다.** 그래서 버그를 발견한 누구나 이슈로 신고할 수 있고, 개발자는 이슈 목록이 곧 백로그가 됩니다.

### 1-3. 이슈에서 할 수 있는 일

- **코멘트와 스레드**: 토론. `@이름`으로 멘션하면 그 사람에게 알림과 To-Do가 생김
- **Quick actions**: 코멘트 입력창에 `/assign @hong`, `/label ~bug`, `/milestone %v1.0`, `/due 2026-09-30`, `/close`처럼 슬래시 명령을 치면 마우스 없이 필드가 바뀜. 입력창에 `/`만 쳐 보면 목록이 뜸
- **연결(Linked items)**: 관련 이슈, 막힌 이슈(blocks/is blocked by [Premium])
- **Move / Promote**: 다른 프로젝트로 이동, 에픽으로 승격 [Premium]

## 2. 라벨과 마일스톤

### 2-1. 라벨: 이슈를 분류하는 색깔 태그

**Manage > Labels > New label**. 이름, 설명, 색을 정합니다. 프로젝트 라벨과 **그룹 라벨**(아래 모든 프로젝트에서 공통 사용)이 있습니다. 팀에서는 그룹 라벨을 쓰는 것이 일관성에 좋습니다.

처음 만들 때 **Generate a default set of labels**를 누르면 `bug`, `confirmed`, `critical`, `discussion`, `documentation`, `enhancement`, `suggestion`, `support` 8개가 생깁니다. 여기서 시작해 팀에 맞게 다듬으세요.

**흔한 라벨 체계 예**

| 축 | 라벨 예 | 용도 |
|---|---|---|
| 종류 | `bug`, `feature`, `docs`, `chore` | 무엇인가 |
| 우선순위 | `priority::high`, `priority::low` | 얼마나 급한가 |
| 상태 | `status::todo`, `status::doing`, `status::review` | 어디까지 왔나 (보드 열과 연결) |
| 영역 | `area::backend`, `area::frontend` | 어느 팀 |

`::`가 들어간 라벨은 **Scoped label** [Premium]입니다. 같은 접두어(`status::`)의 라벨은 **한 이슈에 하나만** 붙습니다. `status::doing`을 붙이면 `status::todo`가 자동으로 떨어져 상태가 항상 하나로 유지됩니다. Free에서는 `::` 없이 `status-doing`처럼 만들고 사람이 관리합니다.

<img src="images/gitlab_scoped_labels.png" alt="Scoped label" width="360">

*Scoped label. `key::value` 형태로 같은 key는 하나만 붙는다 [Premium] (그림: GitLab Docs)*

### 2-2. 마일스톤: 이슈를 시간 축으로 묶기

**Plan > Milestones > New milestone**. 제목(`v1.0`, `Sprint 12`), 시작일, 종료일, 설명.

<img src="images/gitlab_milestone_new.png" alt="마일스톤 생성" width="560">

*마일스톤 생성 폼 (그림: GitLab Docs)*

마일스톤에 이슈를 넣으면 마일스톤 페이지에서 **진행률(닫힌 이슈 / 전체)** 을 봅니다. 릴리스 단위(`v1.0`, `v1.1`)나 스프린트 단위(2주)로 씁니다. 그룹 마일스톤을 만들면 여러 프로젝트의 이슈를 한 릴리스로 묶을 수 있습니다. 번다운 차트는 [Premium]입니다.

> **라벨 vs 마일스톤.** 라벨은 "어떤 종류·상태·영역인가"(여러 개 가능), 마일스톤은 "언제 끝내는가"(하나만). 헷갈리면 이렇게 기억하세요. **라벨은 형용사, 마일스톤은 날짜.**

## 3. 이슈 보드

### 3-1. 칸반 보드

**Plan > Issue boards**. 이슈를 열(list)로 나누어 카드처럼 보는 화면입니다. 기본으로 **Open**과 **Closed** 열이 있고, **라벨 열**을 추가합니다. 예: `status::todo`, `status::doing`, `status::review` 열.

<img src="images/gitlab_issue_board.png" alt="이슈 보드" width="760">

*이슈 보드. 라벨을 기준으로 열을 만들어 칸반처럼 쓴다 (그림: GitLab Docs)*

카드를 **다른 열로 드래그하면 라벨이 자동으로 바뀝니다.** `todo` 열에서 `doing` 열로 옮기면 `status::doing` 라벨이 붙고 `status::todo`가 떨어집니다. 이것이 GitLab 보드의 핵심 동작입니다. 보드는 라벨의 시각화일 뿐이라, 이슈 화면에서 라벨을 바꿔도 보드가 함께 바뀝니다.

<img src="images/gitlab_issue_board_move.png" alt="카드를 다른 열로 이동" width="640">

*카드를 옮기면 라벨이 바뀐다 (그림: GitLab Docs)*

### 3-2. 요금제별 차이

| 기능 | Free | Premium 이상 |
|---|---|---|
| 프로젝트 보드 여러 개 | ✓ | ✓ |
| 그룹 보드 | 1개 | 여러 개 |
| 라벨 열 | ✓ | ✓ |
| Assignee·Milestone·Iteration 열, 열별 WIP 제한, 보드 범위(scope) 고정 | | ✓ |

Free에서도 "라벨 열 + 드래그"만으로 팀 칸반은 충분히 돌아갑니다.

## 4. 이슈에서 브랜치와 MR 만들기

여기가 **이슈와 코드가 연결되는 지점**입니다.

### 4-1. Create merge request 버튼

이슈 화면의 설명 아래에 **Create merge request** 버튼이 있습니다. 드롭다운에서 두 가지 중 하나를 고릅니다.

| 선택 | 하는 일 |
|---|---|
| **Create merge request and branch** | 이슈 번호와 제목으로 브랜치를 만들고(예: `12-login-button-mobile`), 그 브랜치에서 `main`으로 향하는 **Draft MR**을 바로 연다 |
| **Create branch** | 브랜치만 만든다. 커밋을 쌓은 뒤 나중에 MR을 연다 |

브랜치 이름은 프로젝트 설정의 branch name template을 따르며, 기본은 `<이슈번호>-<제목-slug>`입니다. 이렇게 만든 브랜치는 **이슈 번호가 이름에 들어 있어** 나중에 어느 이슈의 작업인지 바로 알 수 있습니다.

### 4-2. 로컬에서 작업하기

브랜치를 만들었으면 로컬로 받아 옵니다.

```bash
$ git fetch
$ git switch 12-login-button-mobile
# ... 수정, add, commit ...
$ git push
```

### 4-3. 이슈 자동 종료: Closes #12

커밋 메시지나 MR 설명에 **`Closes #12`** 라고 적으면, 그 MR이 **기본 브랜치에 병합될 때 이슈 12가 자동으로 닫힙니다.** 인식되는 표현은 `Close`/`Closes`/`Closed`/`Closing`, `Fix`/`Fixes`/`Fixed`/`Fixing`, `Resolve`/`Resolves`/`Resolved`/`Resolving`, `Implement`/`Implements`/`Implemented`/`Implementing` + `#번호`입니다. 다른 프로젝트의 이슈는 `group/project#22`처럼 씁니다.

```bash
$ git commit -m "모바일에서 로그인 버튼 터치 영역 확대

Closes #12"
```

이슈에서 **Create merge request and branch**로 만든 MR에는 이 문구가 **자동으로 들어갑니다.**

<img src="images/gitlab_closing_pattern.png" alt="이슈 자동 종료 표시" width="640">

*MR이 병합되면 이 이슈를 닫는다는 표시가 MR 화면에 나타난다 (그림: GitLab Docs)*

`#12`만 적으면(동사 없이) 닫히지는 않고 **연결(링크)** 만 됩니다. 이슈 화면 오른쪽에 관련 MR이 표시되어 추적이 됩니다.

## 5. 템플릿으로 통일하기

팀원마다 이슈를 제멋대로 쓰면 재현 방법이 빠지고 리뷰어가 매번 되묻습니다. **설명 템플릿**으로 양식을 통일합니다.

저장소 기본 브랜치에 아래 폴더와 파일을 만듭니다.

```
.gitlab/
├── issue_templates/
│   ├── Bug.md
│   └── Feature.md
└── merge_request_templates/
    └── Default.md
```

`.gitlab/issue_templates/Bug.md` 예:

```markdown
## 현상
<!-- 무엇이 잘못됐나 -->

## 재현 방법
1.
2.

## 기대 동작

## 환경
- OS / 브라우저:
- 버전:

/label ~bug
```

`.gitlab/merge_request_templates/Default.md` 예:

```markdown
## 무엇을 바꿨나

## 왜 바꿨나
Closes #

## 확인 방법
- [ ] 로컬 테스트 통과
- [ ] 문서 업데이트
```

이슈나 MR을 만들 때 **Choose a template** 드롭다운에 파일 이름이 나옵니다. `Default.md`라는 이름은 **자동으로 기본 선택**됩니다. 템플릿 안에 `/label ~bug` 같은 quick action을 넣어 두면 만들 때 자동 적용됩니다. 그룹 전체 공용 템플릿은 [Premium]입니다.

<img src="images/gitlab_description_templates.png" alt="템플릿 선택" width="480">

*이슈 생성 시 템플릿 선택 (그림: GitLab Docs)*

## 6. 브랜치 보호

### 6-1. 기본 브랜치는 이미 보호되어 있다

1부에서 Developer가 `main`에 push하면 거절된다고 했습니다. GitLab은 프로젝트를 만들 때 기본 브랜치(`main`)를 **Protected branch**로 자동 설정하기 때문입니다. 기본 설정은 다음과 같습니다.

| 항목 | 기본값 |
|---|---|
| Allowed to merge | Maintainers |
| Allowed to push and merge | Maintainers |
| Allowed to force push | 꺼짐 (누구도 불가) |

즉 Developer는 `main`에 직접 push도, MR 병합도 못 합니다. **브랜치 만들고 → MR 열고 → Maintainer가 병합**이 기본 흐름입니다.

### 6-2. 설정 화면

**Settings > Repository > Branch rules**. 규칙 목록에서 `main`을 누르면 상세 화면이 열립니다.

<img src="images/gitlab_branch_rules.png" alt="브랜치 규칙 상세" width="720">

*브랜치 규칙 상세. 누가 병합·푸시할 수 있는지, force push 허용 여부, 승인 규칙이 한 화면에 (그림: GitLab Docs)*

**Add branch rule > Branch name or pattern**으로 다른 브랜치도 보호합니다. `release/*`, `*-stable`처럼 와일드카드를 씁니다.

| 옵션 | 선택지 | 뜻 |
|---|---|---|
| **Allowed to merge** | No one / Developers + Maintainers / Maintainers | MR을 **병합**할 수 있는 역할 |
| **Allowed to push and merge** | No one / Developers + Maintainers / Maintainers | 직접 **push**할 수 있는 역할. **직접 push를 완전히 막으려면 No one** |
| **Allowed to force push** | 켬/끔 | 이력 덮어쓰기 허용. 보호 브랜치에서는 끄는 것이 정석 |
| **Require approval from code owners** [Premium] | 켬/끔 | CODEOWNERS에 지정된 사람의 승인 필수 (3부 5장) |

특정 **사용자나 그룹**을 지정하는 것은 [Premium]입니다. Free는 역할 단위로만 정합니다.

### 6-3. 팀에서 권장하는 설정

| 브랜치 | Allowed to merge | Allowed to push and merge | 이유 |
|---|---|---|---|
| `main` | Maintainers (또는 Developers + Maintainers) | **No one** | 모든 변경이 MR을 거치게. 리뷰 없는 코드가 main에 들어가지 않음 |
| `release/*` | Maintainers | No one | 릴리스 브랜치는 더 엄격하게 |
| 그 외 (기능 브랜치) | 보호 안 함 | | 개발자가 자유롭게 push·force push |

"Developers + Maintainers"로 병합을 열어 두면 리뷰 문화가 자리 잡은 팀에서 리드의 병목을 줄일 수 있습니다. 대신 3부의 승인 규칙이나 "Pipelines must succeed"로 안전장치를 겁니다.

### 6-4. 태그 보호와 기본 브랜치 변경

- **Settings > Repository > Protected tags**: `v*` 패턴으로 릴리스 태그를 Maintainer만 만들게 합니다. 6부 릴리스와 연결됩니다.
- **Settings > Repository > Branch defaults**: 기본 브랜치를 바꾸거나, 새 브랜치 이름 템플릿, 이슈 자동 종료 켬/끔을 설정합니다.

---

## 2부 정리

| 기능 | 경로 | 요점 |
|---|---|---|
| 이슈 | Plan > Issues (Work items) | 할 일 카드. Guest도 생성. Quick action `/assign`, `/label`, `/close` |
| 라벨 | Manage > Labels | 형용사. 그룹 라벨 권장. `key::value` scoped label은 [Premium] |
| 마일스톤 | Plan > Milestones | 날짜. 릴리스·스프린트 단위. 진행률 표시 |
| 보드 | Plan > Issue boards | 라벨 열 + 드래그 = 라벨 변경 |
| 이슈 → 브랜치/MR | 이슈 화면 Create merge request | `12-제목` 브랜치 + Draft MR. `Closes #12`로 자동 종료 |
| 템플릿 | `.gitlab/issue_templates/*.md`, `.gitlab/merge_request_templates/*.md` | `Default.md`가 기본 |
| 브랜치 보호 | Settings > Repository > Branch rules | `main`은 기본 보호. Allowed to merge / push and merge / force push |

### 2부 연습 문제

1. 연습 프로젝트에 이슈 3개를 만드세요. 하나는 `bug`, 둘은 `feature` 라벨을 붙이고 마일스톤 `v0.1`에 넣으세요. 마일스톤 페이지에서 진행률이 `0/3`인지 확인하세요.
2. 라벨 `status-todo`, `status-doing`, `status-review`를 만들고 이슈 보드에 세 열을 추가하세요. 카드를 드래그해서 이슈 화면의 라벨이 바뀌는지 확인하세요.
3. 이슈 하나에서 **Create merge request and branch**를 눌러 브랜치와 Draft MR을 만드세요. 브랜치 이름에 이슈 번호가 들어갔는지, MR 설명에 `Closes #번호`가 자동으로 들어갔는지 확인하세요.
4. 로컬에서 그 브랜치를 받아 README에 한 줄을 추가하고 push하세요. MR의 Commits 탭에 커밋이 보이는지 확인하세요. (병합은 3부에서)
5. `.gitlab/issue_templates/Bug.md`를 만들어 push하고, 새 이슈 생성 화면에서 템플릿이 선택되는지 확인하세요.
6. **Settings > Repository > Branch rules**에서 `main`의 **Allowed to push and merge**를 **No one**으로 바꾸세요. 로컬에서 `main`에 직접 push를 시도해 거절 메시지를 읽어 보세요.
7. 코멘트 입력창에서 `/`를 쳐서 Quick action 목록을 열고 `/due tomorrow`로 기한을 설정해 보세요.

---
---

# 3부. 머지 리퀘스트와 코드 리뷰

> 2부에서 만든 브랜치와 Draft MR을 이어서 사용합니다. 이 부는 GitLab 협업의 **심장**입니다. 코드가 `main`에 들어가는 유일한 문이 MR이기 때문입니다.

## 1. 머지 리퀘스트란

### 1-1. 정의

**머지 리퀘스트(Merge Request, MR)** 는 "이 브랜치를 저 브랜치(보통 `main`)에 병합해 주세요"라는 요청이자, 그 요청을 놓고 **코드를 읽고, 의견을 나누고, 자동 검사를 돌리고, 승인하고, 병합하는 작업 공간**입니다. GitHub의 Pull Request와 같은 것입니다.

Git 기초 강의에서 `git merge`는 내 컴퓨터에서 조용히 일어났습니다. MR은 그 병합을 **팀 앞에서, 기록을 남기며, 조건을 걸어서** 하는 것입니다.

### 1-2. MR의 생애

```
  브랜치 push ──▶ MR 열기 ──▶ 파이프라인 실행 ──▶ 리뷰·수정 반복 ──▶ 승인 ──▶ 병합 ──▶ 브랜치 삭제
  (Developer)     (Draft →       (4부)            (코멘트, 제안,      (Approve)   (Maintainer   (자동)
                   Ready)                          새 커밋 push)                    또는 자동)
```

MR 하나에 **한 가지 일**만 담으세요. 이슈 하나 = 브랜치 하나 = MR 하나가 기본 단위입니다. 300줄짜리 MR은 리뷰가 되지만 3,000줄짜리는 아무도 제대로 읽지 못합니다.

## 2. MR 만들기

### 2-1. 세 가지 방법

| 방법 | 절차 | 언제 |
|---|---|---|
| **이슈에서** | 이슈 화면 **Create merge request and branch** (2부 4장) | 이슈 기반으로 일할 때. **권장** |
| **push 직후 링크** | 브랜치를 처음 push하면 터미널에 `remote: To create a merge request for <브랜치>, visit: https://...` 링크가 출력됨. 클릭 | 로컬에서 브랜치를 먼저 만들었을 때 |
| **웹에서** | **Code > Merge requests > New merge request** → Source branch와 Target branch 선택 → Compare branches and continue | 어떤 경우든 |

터미널에서 push 옵션으로 만들 수도 있습니다.

```bash
$ git push -u origin 12-login-button-mobile -o merge_request.create
```

### 2-2. MR 작성 폼

| 항목 | 요령 |
|---|---|
| **Title** | 무엇을 하는 변경인지 한 줄. 아직 작업 중이면 앞에 `Draft:` |
| **Description** | 템플릿(2부 5장)이 있으면 자동으로 채워짐. 왜 바꿨는지, 어떻게 확인하는지, `Closes #12` |
| **Assignee** | MR을 책임지는 사람. 보통 작성자 자신 |
| **Reviewers** | 코드를 읽어 줄 사람. 지정하면 그 사람의 To-Do에 들어감 |
| **Milestone / Labels** | 이슈와 같게 |
| **Merge options** | ☑ **Delete source branch when merge request is accepted** (기본 켜기 권장), ☐ **Squash commits** (팀 규칙에 따라) |

### 2-3. Draft: 아직 리뷰하지 마세요

제목 앞에 **`Draft:`** 를 붙이면(또는 Mark as draft 체크) MR은 열려 있지만 **병합 버튼이 비활성화**됩니다. "리뷰는 아직이고, 파이프라인은 돌려 보고 싶다"거나 "진행 상황을 공유하고 싶다"일 때 씁니다. 준비가 되면 **Mark as ready** 버튼 또는 코멘트에 `/ready`.

<img src="images/gitlab_mr_draft_blocked.png" alt="Draft로 병합이 막힌 MR" width="640">

*Draft 상태에서는 다른 조건을 모두 만족해도 병합할 수 없다 (그림: GitLab Docs)*

## 3. MR 화면 읽기

MR 페이지는 네 개의 탭으로 구성됩니다.

| 탭 | 내용 |
|---|---|
| **Overview** | 설명, **병합 위젯**(파이프라인 상태·승인·충돌·병합 버튼), 토론 스레드, 활동 기록. 대부분의 시간을 여기서 보냄 |
| **Commits** | 이 MR에 포함된 커밋 목록 (최신 위) |
| **Pipelines** | 이 MR에서 실행된 파이프라인들. 4부 |
| **Changes** | **diff.** 파일별 변경 내용. 리뷰는 여기서 |

### 3-1. 병합 위젯

Overview 상단의 큼직한 박스가 **병합 위젯**입니다. 여기에 "지금 병합할 수 있는가, 없다면 왜"가 모두 표시됩니다.

- 파이프라인: 실행 중 / 성공 / 실패
- 승인: 몇 명이 승인했나, 필수 승인이 충족됐나 [규칙은 Premium]
- 충돌: `main`과 충돌이 있으면 **Resolve conflicts** 버튼
- 미해결 스레드 개수
- **Merge** 버튼 또는 **Set to auto-merge** 버튼, 아니면 막힌 이유

### 3-2. Changes 탭

<img src="images/gitlab_mr_changes_sidebyside.png" alt="Changes 탭 side-by-side" width="760">

*Changes 탭. 왼쪽 파일 트리, 오른쪽 diff. Side-by-side와 Inline 보기를 전환할 수 있다 (그림: GitLab Docs)*

- **Inline / Side-by-side**: 한 줄에 전후를 보거나 좌우로 나눠 보기
- **파일 트리** (단축키 `F`): 파일이 많을 때 이동
- **Viewed 체크박스**: 다 읽은 파일 표시. 새 커밋이 오면 자동 해제
- **Show whitespace changes**: 공백만 바뀐 줄 숨기기

## 4. 리뷰하기: 코멘트, 스레드, 제안

### 4-1. 줄에 코멘트 달기

Changes 탭에서 줄 번호 옆에 마우스를 올리면 **말풍선 아이콘**이 나옵니다. 누르면 그 줄에 코멘트를 씁니다. 여러 줄을 드래그하면 범위 코멘트가 됩니다.

<img src="images/gitlab_mr_new_comment.png" alt="새 코멘트 작성" width="640">

*diff의 특정 줄에 코멘트 스레드를 시작한다 (그림: GitLab Docs)*

코멘트 하나는 **스레드(thread)** 가 되어 답글을 이어 갈 수 있고, 처리가 끝나면 **Resolve thread** 체크로 닫습니다. 프로젝트 설정에서 **All threads must be resolved**를 켜면 미해결 스레드가 하나라도 있으면 병합이 막힙니다.

### 4-2. Start a review: 코멘트를 모아서 한 번에

코멘트를 하나씩 **Add comment now**로 달면 매번 알림이 가서 작성자가 산만해집니다. 대신 **Start a review**를 누르면 코멘트가 **pending** 상태로 모이고, 다 읽은 뒤 **Submit review**로 한 번에 보냅니다. 알림도 한 통만 갑니다.

<img src="images/gitlab_mr_review_drawer.png" alt="리뷰 제출 드로어" width="520">

*리뷰를 제출할 때 pending 코멘트를 확인하고 Approve / Comment / Request changes 중 하나를 고른다 (그림: GitLab Docs)*

제출할 때 세 가지 중 하나를 고릅니다.

| 선택 | 뜻 |
|---|---|
| **Comment** | 의견만. 승인 여부는 표시하지 않음 |
| **Approve** | 리뷰 통과. 승인으로 기록 |
| **Request changes** [Premium] | 수정 요청. 해결되기 전까지 병합 차단 |

### 4-3. 리뷰어 지정과 상태

MR 오른쪽 사이드바 **Reviewers**에서 리뷰어를 지정합니다(또는 코멘트에 `/assign_reviewer @kim`). 리뷰어 이름 옆 아이콘이 상태를 보여 줍니다. 리뷰 대기, 승인함, 코멘트함 등. 수정 후 다시 봐 달라고 할 때는 이름 옆 **재요청(↻)** 아이콘 또는 `/request_review @kim`.

<img src="images/gitlab_mr_reviewer_list.png" alt="리뷰어 상태" width="320">

*사이드바 리뷰어 목록. 아이콘으로 각 리뷰어의 상태가 보인다 (그림: GitLab Docs)*

### 4-4. Suggestion: 코드를 직접 고쳐서 제안

"이 줄을 이렇게 바꾸세요"를 말로 설명하는 대신 **코드로 제안**할 수 있습니다. 코멘트 툴바의 **Insert suggestion** 아이콘을 누르면 이런 블록이 들어갑니다.

````markdown
```suggestion:-0+0
const timeout = 5000;
```
````

`-0+0`은 "이 줄 하나만". `-2+1`이면 위로 2줄, 아래로 1줄까지 범위입니다. 작성자는 **Apply suggestion** 버튼 한 번으로 그 내용이 **커밋으로 반영**됩니다. 여러 제안을 **Add suggestion to batch**로 모아 한 커밋으로 적용할 수도 있습니다.

<img src="images/gitlab_mr_suggestion.png" alt="여러 줄 Suggestion 미리보기" width="640">

*Suggestion은 diff 형태로 미리 보이고, 작성자가 버튼 한 번으로 적용한다 (그림: GitLab Docs)*

### 4-5. 좋은 리뷰의 습관

- **작성자**: MR 설명에 "왜"를 적고, 300줄 안팎으로 쪼개고, 셀프 리뷰를 먼저 하고, 리뷰어를 지정합니다. 코멘트를 받으면 **새 커밋을 push**로 답합니다(force push는 리뷰어의 컨텍스트를 깨뜨림).
- **리뷰어**: 24시간 안에 첫 반응, Start a review로 모아서, 사실과 의견을 구분("버그입니다" vs "저라면 이렇게 하겠습니다"), 고칠 코드가 명확하면 Suggestion으로.
- **둘 다**: 스레드는 연 사람이 아니라 **해결된 것을 확인한 사람**이 닫습니다. 말로 싸우지 말고 짝 프로그래밍 5분이 빠를 때가 많습니다.

## 5. 승인(Approval)

### 5-1. Free에서의 승인

MR 화면에서 Developer 이상은 **Approve** 버튼을 눌러 승인을 표시할 수 있습니다. 승인한 사람과 시각이 기록되고 위젯에 "Approved by …"가 뜹니다. 다만 **Free에서는 승인이 선택 사항**입니다. 승인이 0이어도 Maintainer가 병합 버튼을 누를 수 있습니다. 즉 Free의 승인은 **"내가 읽었고 동의한다"는 기록**이며, 강제 장치는 아닙니다.

<img src="images/gitlab_mr_approval_widget.png" alt="승인·병합 상태 위젯" width="640">

*병합 위젯의 Approve 버튼과 승인 상태 (그림: GitLab Docs)*

### 5-2. Premium의 승인 규칙

**Settings > Merge requests > Merge request approvals** [Premium]에서 **승인 규칙(Approval rules)** 을 만들면 승인이 **강제**됩니다.

| 설정 | 내용 |
|---|---|
| **Approval rule** | 이름, **Approvals required**(필수 승인 수, 0~100), 승인자(사용자·그룹), 적용 대상 브랜치(모든 보호 브랜치 또는 특정 브랜치) |
| **Code Owner 승인** | CODEOWNERS 파일에 적힌 파일 소유자의 승인을 요구 (보호 브랜치 설정의 Require approval from code owners와 함께) |
| **Prevent approval by merge request creator** | 작성자 셀프 승인 금지 (기본 켬) |
| **Prevent approvals by users who add commits** | 커밋을 추가한 사람은 승인 불가 |
| **When a commit is added** | **Remove all approvals**(기본) / Keep approvals / Code Owner 파일이 바뀌면 그 승인만 제거. 승인 후 코드가 바뀌면 다시 받게 하는 장치 |
| **Require user re-authentication to approve** | 승인 시 비밀번호·SAML 재인증 |

<img src="images/gitlab_mr_approvals_unsatisfied.png" alt="승인 부족" width="640">

*필수 승인이 충족되지 않아 병합이 막힌 상태 [Premium] (그림: GitLab Docs)*

<img src="images/gitlab_mr_approval_rules.png" alt="승인 규칙 위젯" width="640">

*승인 규칙별 진행 상황. 어떤 규칙에 누가 승인했고 몇 명이 더 필요한지 보인다 [Premium] (그림: GitLab Docs)*

### 5-3. CODEOWNERS [Premium]

저장소 루트(또는 `docs/`, `.gitlab/`)에 `CODEOWNERS` 파일을 두면 **파일·폴더별 담당자**를 지정할 수 있습니다.

```
# CODEOWNERS
# 패턴은 .gitignore 문법. 뒤에 소유자(@사용자, @그룹, 이메일, @@역할)

*.md            @docs-team
/backend/       @acme-corp/backend
/frontend/      @kim @lee
/infra/         @@maintainer

[Database][2]   # 이 섹션은 승인 2명 필요
/db/migrations/ @dba-team
```

- 파일 뷰에 소유자가 표시되고, 보호 브랜치에서 **Require approval from code owners**를 켜면 해당 파일이 바뀐 MR은 소유자 승인이 필수가 됩니다.
- `[섹션]`으로 묶고 `[섹션][N]`으로 섹션별 필수 승인 수를 정합니다. `^[섹션]`은 선택 섹션.
- 같은 섹션 안에서는 **마지막에 매칭된 규칙**이 이깁니다.

<img src="images/gitlab_codeowners_ui.png" alt="파일 뷰의 Code Owners" width="640">

*파일을 열면 상단에 Code Owners가 표시된다 [Premium] (그림: GitLab Docs)*

<img src="images/gitlab_codeowners_sections.png" alt="섹션별 Code Owner 승인" width="640">

*MR 위젯에 섹션별 Code Owner 승인 진행이 표시된다 [Premium] (그림: GitLab Docs)*

### 5-4. Free에서 승인을 "사실상 강제"하는 법

승인 규칙이 없어도 팀 규칙과 설정 조합으로 비슷한 효과를 냅니다.

1. `main`의 **Allowed to merge**를 Maintainers로 두고, Maintainer는 **승인이 있는 MR만 병합한다**는 팀 규칙을 세웁니다.
2. **Settings > Merge requests > Merge checks**에서 **Pipelines must succeed**와 **All threads must be resolved**를 켭니다. 자동 검사와 토론 종료는 강제됩니다.
3. MR 템플릿에 리뷰 체크리스트를 넣습니다.

## 6. 병합하기: 방식, 스쿼시, 자동 병합

### 6-1. 병합 방식 (Settings > Merge requests > Merge method)

| 방식 | 결과 | 언제 |
|---|---|---|
| **Merge commit** (기본) | 항상 병합 커밋 생성 (`git merge --no-ff`). 브랜치 흔적이 남음 | 대부분의 팀. Revert·Cherry-pick 버튼이 MR 단위로 동작 |
| **Merge commit with semi-linear history** | 소스 브랜치가 최신 `main` 위에 있을 때만 병합 커밋 생성. 아니면 **Rebase** 요구 | 이력을 한 줄에 가깝게 유지하면서 병합 지점도 남기고 싶을 때 |
| **Fast-forward merge** | 병합 커밋 없음. 이력이 완전히 한 줄. `main`이 앞서 있으면 **Rebase** 버튼 | 깔끔한 이력을 최우선하는 팀 |

Rebase가 필요할 때 MR 위젯에 **Rebase** 버튼이 나오고, 코멘트에 `/rebase`를 쳐도 됩니다. rebase가 무엇인지는 Git 기초 강의 부록 D를 참고하세요.

### 6-2. 스쿼시 (Squash commits when merging)

MR의 커밋 여러 개("오타 수정", "리뷰 반영", "다시 수정")를 **병합 시 하나로 합치는** 옵션입니다.

| 프로젝트 설정 | 뜻 |
|---|---|
| Do not allow | 스쿼시 불가 |
| Allow | 가능, 기본 꺼짐 |
| Encourage | 가능, 기본 켜짐 (권장) |
| Require | 항상 스쿼시 |

스쿼시하면 `main` 이력이 "MR 하나 = 커밋 하나"로 읽기 쉬워집니다. 대신 MR 안의 세세한 커밋 이력은 MR 페이지에만 남습니다.

### 6-3. Set to auto-merge

파이프라인이 아직 돌고 있는데 자리를 떠야 한다면 **Set to auto-merge**(예전 이름 Merge when pipeline succeeds)를 누릅니다. 파이프라인 성공, 승인 충족, 충돌 없음, 스레드 해결, Draft 아님 등 **모든 조건이 충족되는 순간 자동으로 병합**됩니다.

<img src="images/gitlab_mr_auto_merge.png" alt="자동 병합 준비" width="640">

*조건이 충족되면 자동 병합하도록 예약한 상태 (그림: GitLab Docs)*

### 6-4. 병합 조건 만들기 (Settings > Merge requests > Merge checks)

| 옵션 | 효과 |
|---|---|
| **Pipelines must succeed** | 파이프라인이 성공해야 병합 가능. 파이프라인이 없는 MR도 막힘 (Skipped pipelines are considered successful로 완화 가능) |
| **All threads must be resolved** | 미해결 스레드가 있으면 병합 불가 |
| **Status checks** [Ultimate] | 외부 시스템의 확인 필요 |

4부에서 파이프라인을 붙인 뒤에는 **Pipelines must succeed**를 꼭 켜세요. "테스트 실패한 코드는 main에 못 들어간다"가 이 한 체크박스로 보장됩니다.

### 6-5. 병합 후

- **Delete source branch**를 켰다면 브랜치가 자동 삭제됩니다. 로컬 브랜치는 `git switch main && git pull && git branch -d <브랜치>`로 정리합니다.
- `Closes #12`가 있었다면 이슈 12가 닫힙니다.
- 병합 커밋이 `main` 파이프라인을 다시 트리거합니다(4부).

## 7. 충돌 해결과 되돌리기

### 7-1. UI에서 충돌 해결

내 브랜치와 `main`이 같은 줄을 다르게 고쳤다면 위젯에 **Resolve conflicts** 버튼이 나타납니다.

<img src="images/gitlab_mr_conflicts.png" alt="충돌로 막힌 MR" width="640">

*충돌이 있어 병합할 수 없다는 위젯 (그림: GitLab Docs)*

<img src="images/gitlab_mr_conflict_editor.png" alt="충돌 해결 에디터" width="720">

*UI 충돌 해결. 충돌 구간마다 Use ours / Use theirs를 고르거나 직접 편집한다 (그림: GitLab Docs)*

| 모드 | 사용 |
|---|---|
| **Interactive mode** | 충돌마다 **Use ours**(내 브랜치) / **Use theirs**(대상 브랜치) 선택 |
| **Edit inline** | 직접 편집. Git 기초 강의 3부의 `<<<<<<<` 표시를 지우는 것과 같음 |

**Commit to source branch**를 누르면 해결 커밋이 내 브랜치에 추가됩니다. 바이너리 파일, 200KB 초과, 인코딩이 UTF-8이 아닌 파일은 UI로 안 되므로 로컬에서 `git merge main`으로 해결 후 push합니다.

### 7-2. Revert와 Cherry-pick 버튼

병합된 MR 페이지의 **Merged by** 옆에 두 버튼이 있습니다.

| 버튼 | 하는 일 | 언제 |
|---|---|---|
| **Revert** | 이 MR의 변경을 되돌리는 **새 MR**(또는 커밋)을 만듦 | 배포 후 문제가 생겼을 때. 이력을 지우지 않고 안전하게 되돌림 |
| **Cherry-pick** | 이 MR의 커밋을 **다른 브랜치**로 복사하는 MR을 만듦 | `main`의 버그 수정을 `release/1.2`에도 적용할 때 |

<img src="images/gitlab_mr_cherry_pick.png" alt="Cherry-pick 다이얼로그" width="480">

*Cherry-pick 대상 브랜치를 고르고 새 MR로 만들지 선택한다 (그림: GitLab Docs)*

두 버튼은 병합 방식이 **Merge commit**(또는 스쿼시로 커밋이 하나)일 때 MR 단위로 동작합니다. Fast-forward로 여러 커밋이 들어갔다면 개별 커밋 페이지의 **Options > Revert/Cherry-pick**을 씁니다.

---

## 3부 정리

| 기능 | 경로·방법 | 요점 |
|---|---|---|
| MR 만들기 | 이슈의 Create merge request / push 후 링크 / Code > Merge requests > New | `Draft:`로 시작, Reviewers 지정, Delete source branch 켬 |
| MR 탭 | Overview(위젯·토론) / Commits / Pipelines / Changes(diff) | 위젯이 "왜 병합 못 하나"를 알려 줌 |
| 리뷰 | Changes에서 줄 코멘트 → **Start a review** → Submit(Comment/Approve/Request changes[P]) | Suggestion으로 코드 직접 제안, Apply suggestion |
| 승인 | Approve 버튼 | Free: 선택 사항(기록). Premium: 승인 규칙·필수 수·Code Owners·커밋 시 초기화 |
| CODEOWNERS [Premium] | 루트/`docs/`/`.gitlab/` | 패턴 + `@소유자`, `[섹션][N]` |
| 병합 방식 | Settings > Merge requests | Merge commit / Semi-linear / Fast-forward. 스쿼시 Encourage 권장 |
| 조건 | Merge checks | **Pipelines must succeed**, All threads must be resolved |
| 자동 병합 | Set to auto-merge | 조건 충족 시 자동 |
| 충돌 | Resolve conflicts | Use ours/theirs 또는 inline 편집. 큰 파일은 로컬 |
| 되돌리기 | 병합된 MR의 Revert / Cherry-pick | 새 MR 생성. 이력 보존 |

### 3부 연습 문제

1. 2부에서 만든 Draft MR을 **Mark as ready**로 바꾸고, 다른 계정(또는 자기 자신)을 Reviewer로 지정하세요. To-Do List에 항목이 생기는지 확인하세요.
2. Changes 탭에서 줄 하나에 **Start a review**로 코멘트 2개를 pending으로 모은 뒤 Submit review하세요. 알림 메일이 한 통만 오는지 확인하세요.
3. 코멘트에 **Suggestion**을 넣고 작성자 입장에서 **Apply suggestion**을 눌러 커밋이 생기는지 Commits 탭에서 확인하세요.
4. **Approve**를 누른 뒤 새 커밋을 push하세요. Free에서는 승인이 유지되는지, 위젯에 어떻게 표시되는지 관찰하세요.
5. **Settings > Merge requests**에서 Squash를 **Encourage**로, Merge method를 **Merge commit**으로 두고 MR을 병합하세요. `git log --oneline --graph`로 `main` 이력이 어떻게 남았는지 보세요. 이슈가 자동으로 닫혔는지도 확인하세요.
6. 두 브랜치에서 README의 같은 줄을 다르게 고쳐 MR을 열고, **Resolve conflicts**로 UI에서 충돌을 해결해 보세요.
7. 병합된 MR에서 **Revert**를 눌러 되돌리기 MR을 만들고 병합한 뒤, 파일이 이전 상태로 돌아왔는지 확인하세요.
8. **Merge checks**에서 **All threads must be resolved**를 켜고, 미해결 스레드가 있는 MR의 병합 버튼이 어떻게 되는지 확인하세요.

---
---

# 4부. CI/CD 파이프라인

> 3부에서 "Pipelines must succeed"를 켜라고 했습니다. 그 파이프라인을 만드는 부입니다. 목표는 **`.gitlab-ci.yml` 파일 하나로 push마다 테스트가 자동으로 돌게 하는 것**입니다.

## 1. CI/CD란

### 1-1. 개념

| 용어 | 뜻 | GitLab에서 |
|---|---|---|
| **CI (Continuous Integration, 지속적 통합)** | 코드를 push할 때마다 **자동으로 빌드하고 테스트**해서 문제를 즉시 발견 | MR마다 파이프라인이 돌고, 실패하면 병합이 막힘 |
| **CD (Continuous Delivery/Deployment, 지속적 배포)** | 테스트를 통과한 코드를 **자동으로 배포 가능한 상태로 만들거나 실제 배포** | `main` 병합 시 스테이징 배포, 태그 시 프로덕션 배포 |

사람이 "테스트 돌려 봤어?"라고 묻지 않아도 되는 상태가 목표입니다. Git 기초 강의의 `git push` 뒤에 GitLab이 자동으로 일을 이어받습니다.

### 1-2. 파이프라인, 스테이지, 잡

```
  파이프라인 (Pipeline) = 한 번의 실행 전체
  ┌──────────────────────────────────────────────────────────────┐
  │  stage: build        stage: test              stage: deploy  │
  │  ┌────────────┐      ┌─────────────┐          ┌───────────┐  │
  │  │ build-job  │ ───▶ │ test-job1   │  ───▶    │ deploy    │  │
  │  └────────────┘      ├─────────────┤          └───────────┘  │
  │                      │ test-job2   │                          │
  │                      └─────────────┘                          │
  │   순서대로            같은 stage의 job은 병렬     앞 stage가     │
  │                                                 모두 성공해야  │
  └──────────────────────────────────────────────────────────────┘
```

| 단위 | 뜻 |
|---|---|
| **Job(잡)** | 실행할 명령 묶음 하나. "테스트 실행", "이미지 빌드" 등. **Runner** 위에서 돌아감 |
| **Stage(스테이지)** | job을 묶는 단계. 같은 stage의 job은 **병렬** 실행, 다음 stage는 앞 stage가 **모두 성공**해야 시작 |
| **Pipeline(파이프라인)** | push·MR·태그·예약 등 하나의 트리거로 생긴 stage들의 전체 실행 |

`.gitlab-ci.yml`에 `stages`를 안 적으면 기본 5단계 `.pre → build → test → deploy → .post`가 있고, stage를 지정하지 않은 job은 `test`에 들어갑니다.

## 2. 첫 파이프라인 만들기

### 2-1. Runner 확인

GitLab.com은 **인스턴스 Runner**(공유 Runner)를 제공하므로 바로 시작할 수 있습니다. **Settings > CI/CD > Runners**에서 "Instance runners" 아래 초록 원이 켜져 있으면 준비된 것입니다. 회사 Self-Managed GitLab이라면 인프라팀이 Runner를 붙여 두었는지 여기서 확인하세요.

### 2-2. .gitlab-ci.yml 만들기

저장소 **루트**에 `.gitlab-ci.yml`이라는 이름의 파일을 만듭니다. 웹에서 **Code > Repository > `+` > New file**로 만들어도 되고, 로컬에서 만들어 push해도 됩니다. 공식 튜토리얼의 예제를 그대로 씁니다.

<img src="images/gitlab_ci_new_file.png" alt="New file 버튼" width="260">

*저장소 화면의 + 버튼으로 웹에서 바로 파일을 만들 수 있다 (그림: GitLab Docs)*

```yaml
build-job:
  stage: build
  script:
    - echo "Hello, $GITLAB_USER_LOGIN!"

test-job1:
  stage: test
  script:
    - echo "This job tests something"

test-job2:
  stage: test
  script:
    - echo "This job tests something, but takes more time than test-job1."
    - echo "After the echo commands complete, it runs the sleep command for 20 seconds"
    - echo "which simulates a test that runs 20 seconds longer than test-job1"
    - sleep 20

deploy-prod:
  stage: deploy
  script:
    - echo "This job deploys something from the $CI_COMMIT_BRANCH branch."
  environment: production
```

파일을 읽어 봅시다.

- `build-job:`처럼 **최상위 키가 job 이름**입니다. 이름은 자유롭게 짓습니다.
- `stage:`는 어느 단계인지, `script:`는 **실행할 셸 명령 목록**입니다. 리눅스 기초 강의에서 배운 명령이 그대로 들어갑니다.
- `$GITLAB_USER_LOGIN`, `$CI_COMMIT_BRANCH`는 GitLab이 미리 채워 주는 **미리 정의된 변수**입니다(4장).
- `environment: production`은 6부에서 배우는 배포 환경 표시입니다.

커밋하면 **그 즉시 파이프라인이 생성**됩니다.

### 2-3. 결과 보기

**Build > Pipelines**로 가면 방금 생긴 파이프라인이 보입니다.

<img src="images/gitlab_ci_three_stages.png" alt="파이프라인 목록" width="720">

*파이프라인 목록. 상태, 트리거한 커밋, 세 개의 stage 아이콘이 보인다 (그림: GitLab Docs)*

파이프라인 ID를 누르면 **그래프**가 나옵니다.

<img src="images/gitlab_ci_pipeline_graph.png" alt="첫 파이프라인 그래프" width="720">

*build → test(두 job 병렬) → deploy 순서의 그래프 (그림: GitLab Docs)*

job 이름을 누르면 **로그**가 나옵니다. `echo`의 출력, Runner가 어떤 이미지를 받았는지, 저장소를 어떻게 복제했는지가 모두 기록됩니다.

<img src="images/gitlab_ci_job_details.png" alt="job 상세와 로그" width="720">

*job 상세 화면. 오른쪽 위에 재실행 버튼, 아래에 전체 로그 (그림: GitLab Docs)*

첫 파이프라인이 초록색으로 끝났다면 CI/CD를 시작한 것입니다. 이제 `echo`를 실제 테스트 명령으로 바꾸면 됩니다.

## 3. Runner: 파이프라인을 실행하는 일꾼

### 3-1. Runner란

**GitLab Runner**는 GitLab 서버와 별개로 어딘가(GitLab.com의 클라우드, 회사 서버, 내 노트북)에서 실행되는 프로그램입니다. GitLab에 "할 일 있나요?"라고 물어 job을 받아 가서 실행하고 결과를 돌려줍니다. GitLab 서버 자체는 명령을 실행하지 않습니다.

<img src="images/gitlab_runner_architecture.png" alt="GitLab.com hosted runner 아키텍처" width="760">

*GitLab.com의 호스팅 Runner 구조. GitLab이 job을 배정하면 Runner 관리자가 격리된 VM을 만들어 실행한다 (그림: GitLab Docs)*

<img src="images/gitlab_runner_isolation.png" alt="job별 격리 VM" width="560">

*job마다 새 VM에서 실행되고 끝나면 폐기된다. 그래서 job 사이에 파일이 남지 않는다 (그림: GitLab Docs)*

**job마다 깨끗한 환경에서 시작한다**는 점이 중요합니다. 앞 job이 만든 파일은 다음 job에 자동으로 넘어가지 않습니다. 넘기려면 5장의 `artifacts`나 `cache`를 씁니다.

### 3-2. Runner의 범위

| 종류 | 누가 쓰나 | 누가 관리 |
|---|---|---|
| **Instance runner** (공유) | 그 GitLab의 모든 프로젝트 | GitLab.com은 GitLab사, Self-Managed는 회사 관리자 |
| **Group runner** | 그 그룹 아래 모든 프로젝트 | 그룹 Owner |
| **Project runner** | 그 프로젝트만 | 프로젝트 Maintainer |

GitLab.com Free는 인스턴스 Runner를 **월 400 compute minutes**까지 쓸 수 있습니다. 첫 파이프라인처럼 30초짜리 job은 수백 번 돌릴 수 있는 양입니다. 태그 없는 job은 `saas-linux-small-amd64` Runner에 배정됩니다.

### 3-3. Executor: job을 어디서 실행하나

Runner는 job을 **실행하는 방식(executor)** 을 고릅니다. 실무에서 만나는 것은 두 가지입니다.

| Executor | 뜻 | 특징 |
|---|---|---|
| **docker** | job마다 Docker 컨테이너를 만들어 그 안에서 `script` 실행 | **표준.** `image:`로 언어별 환경(Node, Python, Java)을 골라 씀. 깨끗하고 재현 가능 |
| **shell** | Runner가 설치된 컴퓨터의 셸에서 그대로 실행 | 설치가 쉬워 실습·소규모에 쓰이나, 컴퓨터에 뭐가 깔려 있는지에 따라 결과가 달라짐 |

GitLab.com의 인스턴스 Runner는 docker 방식이고, `image:`를 안 적으면 기본 이미지 `ruby:3.1`을 씁니다. Node 프로젝트인데 `node`가 없다는 오류가 나면 `image:`를 안 적은 것입니다.

### 3-4. 내 Runner 등록하기 (Self-Managed나 개인 실습)

회사 GitLab에 Runner가 없거나, 내 서버에서 job을 돌리고 싶을 때의 절차입니다. GitLab.com 실습에서는 건너뛰어도 됩니다.

1. **Settings > CI/CD > Runners > New project runner**. OS, 태그(예: `docker`), 설명 입력 → **Create runner**.
2. 화면에 **runner authentication token**(`glrt-`로 시작)이 잠시 표시됩니다. 복사합니다.
3. Runner를 실행할 컴퓨터에 [GitLab Runner를 설치](https://docs.gitlab.com/runner/install/)하고 등록합니다.

```bash
$ sudo gitlab-runner register \
    --non-interactive \
    --url "https://gitlab.com/" \
    --token "glrt-xxxxxxxxxxxxxxxxxxxx" \
    --executor "docker" \
    --docker-image alpine:latest \
    --description "my-docker-runner"
```

4. **Settings > CI/CD > Runners**에 Runner가 초록 원으로 나타나면 성공입니다. job의 `tags:`에 Runner 태그를 적거나, Runner 설정에서 "Run untagged jobs"를 켜면 job이 배정됩니다.

> 예전 자료에 나오는 **registration token**(`GR13...`) 방식은 폐기 예정(GitLab 20.0 제거 예정)입니다. 위처럼 UI에서 Runner를 먼저 만들고 **authentication token**으로 등록하는 것이 현재 방식입니다.

## 4. 파이프라인 화면 읽기

### 4-1. Build > Pipelines

<img src="images/gitlab_ci_pipeline_list.png" alt="파이프라인 목록 화면" width="760">

*파이프라인 목록. 상태 배지, 파이프라인 ID, 트리거(브랜치·MR·태그), 커밋, stage 미니 그래프, 소요 시간 (그림: GitLab Docs)*

| 열 | 뜻 |
|---|---|
| **Status** | passed / failed / running / pending / canceled / skipped / **blocked**(수동 job 대기) |
| **Pipeline** | ID와 트리거 종류 라벨: `branch`, `merge request`, `tag`, `scheduled` |
| **Stages** | stage별 상태 아이콘. 마우스를 올리면 job 목록 |
| **New pipeline** 버튼 | 원하는 브랜치·태그로 수동 실행. 변수 입력 가능 |

### 4-2. 파이프라인 상세: 두 가지 그래프

<img src="images/gitlab_ci_stage_view.png" alt="stage별 그래프" width="720">

*Stage 보기. 왼쪽에서 오른쪽으로 stage 순서 (그림: GitLab Docs)*

<img src="images/gitlab_ci_dependency_view.png" alt="의존성 그래프" width="720">

*Job dependencies 보기. `needs`로 연결된 job 사이의 실제 의존 관계 (그림: GitLab Docs)*

### 4-3. Job 화면과 실패 읽기

job을 누르면 로그와 함께 오른쪽에 **Run again(재실행)**, **Cancel**, 아티팩트 다운로드가 있습니다. 실패한 job은 목록에서 **실패 사유**가 함께 표시됩니다.

<img src="images/gitlab_ci_job_failure.png" alt="job 실패 사유" width="640">

*실패한 job에는 사유가 표시된다. 예: script failure(명령이 0이 아닌 종료 코드 반환) (그림: GitLab Docs)*

실패 원인을 찾는 순서는 늘 같습니다. **빨간 job 클릭 → 로그 맨 아래로 → `ERROR:` 또는 `exit code` 줄 찾기 → 그 위 몇 줄 읽기.** `script`의 명령 중 하나가 0이 아닌 종료 코드를 내면 job이 실패합니다. 리눅스 기초 강의의 종료 코드 개념이 여기서 쓰입니다.

### 4-4. 수동 job과 blocked 파이프라인

<img src="images/gitlab_ci_manual_job.png" alt="수동 job" width="720">

*deploy stage에 수동(manual) job이 있으면 재생(▶) 버튼이 나타나고, 누를 때까지 파이프라인은 blocked 상태로 기다린다 (그림: GitLab Docs)*

`when: manual`을 붙인 job은 사람이 ▶ 버튼을 눌러야 실행됩니다. 프로덕션 배포처럼 "자동으로 하되 마지막 승인은 사람이"에 씁니다.

### 4-5. Pipeline editor와 CI Lint

**Build > Pipeline editor**는 `.gitlab-ci.yml` 전용 편집기입니다. 네 탭이 있습니다.

| 탭 | 하는 일 |
|---|---|
| **Edit** | 편집. 문법 오류를 실시간으로 표시 |
| **Visualize** | stage와 job을 그래프로 미리 보기 |
| **Validate** | 파이프라인 생성을 시뮬레이션해 `needs`·`rules` 오류까지 검출 |
| **Full configuration** | `include`로 끌어온 파일까지 합친 최종 설정 |

<img src="images/gitlab_ci_pipeline_editor.png" alt="Pipeline editor Visualize" width="720">

*Pipeline editor의 Visualize 탭. 커밋 전에 파이프라인 모양을 확인한다 (그림: GitLab Docs)*

YAML 들여쓰기 하나 때문에 파이프라인이 안 뜨는 일이 잦으니, **`.gitlab-ci.yml`을 고칠 때는 이 편집기에서 Validate까지 보고 커밋**하는 습관을 들이세요.

### 4-6. 미리 정의된 변수

GitLab은 job이 실행될 때 수십 개의 환경 변수를 자동으로 넣어 줍니다. 자주 쓰는 것만 익혀 두세요.

| 변수 | 값 |
|---|---|
| `CI_COMMIT_BRANCH` | 브랜치 이름 (브랜치 파이프라인에서만) |
| `CI_COMMIT_SHA` / `CI_COMMIT_SHORT_SHA` | 커밋 해시 전체 / 앞 8자 |
| `CI_COMMIT_TAG` | 태그 이름 (태그 파이프라인에서만) |
| `CI_DEFAULT_BRANCH` | 기본 브랜치 이름 (`main`) |
| `CI_PIPELINE_SOURCE` | 무엇이 파이프라인을 만들었나: `push`, `merge_request_event`, `schedule`, `web` … |
| `CI_MERGE_REQUEST_IID` | MR 번호 (MR 파이프라인에서만) |
| `CI_PROJECT_DIR` | 저장소가 복제된 경로 |
| `CI_PROJECT_PATH` | `그룹/프로젝트` |
| `CI_REGISTRY`, `CI_REGISTRY_IMAGE`, `CI_REGISTRY_USER`, `CI_REGISTRY_PASSWORD` | 컨테이너 레지스트리 주소·이미지 이름·로그인 정보 (6부) |
| `CI_JOB_TOKEN` | 이 job 동안만 유효한 인증 토큰 (5부) |
| `CI_ENVIRONMENT_NAME` | `environment:`에 적은 이름 |
| `GITLAB_USER_LOGIN` | 파이프라인을 트리거한 사용자 |

전체 목록은 [예약 변수 문서](https://docs.gitlab.com/ci/variables/predefined_variables/)에 있습니다. 디버깅할 때는 job에 `- env | sort`를 넣어 실제 값을 로그로 찍어 보면 됩니다. 단, 5부의 시크릿 변수는 마스킹되어 나옵니다.

## 5. .gitlab-ci.yml 핵심 키워드

실무 파이프라인의 90%는 아래 키워드로 짜여 있습니다. 하나씩 의미와 예를 봅니다.

### 5-1. 구조: stages, default, image

```yaml
stages:          # stage 순서 정의. 여기 없는 stage를 job에 쓰면 오류
  - build
  - test
  - deploy

default:         # 모든 job의 기본값
  image: node:20 # job을 실행할 Docker 이미지 (Docker Hub의 node:20)
  before_script: # 모든 job의 script 앞에 실행
    - npm ci

lint:
  stage: test
  image: node:20-alpine   # job에서 지정하면 default를 덮어씀
  script:
    - npm run lint
```

- **`image`**: job이 돌아갈 컨테이너 이미지. 언어·도구가 설치된 이미지를 고릅니다(`python:3.12`, `maven:3-eclipse-temurin-21`, `golang:1.22`). 안 적으면 GitLab.com 기본 `ruby:3.1`.
- **`default`**: `image`, `before_script`, `after_script`, `cache`, `tags`, `retry` 등의 공통값. 최상위에 `image:`를 바로 쓰는 옛 방식은 폐기 예정이니 `default:` 아래에 둡니다.
- **`before_script` / `after_script`**: 각 job의 `script` 전·후에 실행. `after_script`는 job이 실패해도 실행됩니다(정리 작업용).

### 5-2. 실행 조건: rules

**언제 이 job을 만들 것인가**를 정합니다. 위에서부터 평가해 **첫 번째로 맞는 규칙**을 적용하고, 맞는 규칙이 없으면 job은 생성되지 않습니다.

```yaml
deploy-prod:
  stage: deploy
  script: ./deploy.sh production
  rules:
    - if: $CI_COMMIT_TAG                        # 태그가 붙은 커밋이면
      when: manual                              #   수동 실행으로 생성
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH   # main 브랜치면
      when: on_success                          #   앞 stage 성공 시 자동
    # 그 외(기능 브랜치, MR)에는 이 job이 생기지 않음
```

| `rules` 조건 | 뜻 |
|---|---|
| `if: $변수 == "값"` | 변수 비교. `!=`, `=~ /정규식/`, `&&`, `\|\|` 사용 가능 |
| `changes: [paths]` | 지정한 파일이 바뀐 커밋일 때만 (예: `- "docs/**/*"`) |
| `exists: [paths]` | 저장소에 그 파일이 있을 때만 |
| `when:` | `on_success`(기본), `manual`, `always`, `never`, `delayed` |
| `allow_failure: true` | 실패해도 파이프라인은 계속 |

자주 쓰는 조합 세 가지를 외워 두세요.

```yaml
# MR 파이프라인에서만
rules:
  - if: $CI_PIPELINE_SOURCE == "merge_request_event"

# 기본 브랜치에서만
rules:
  - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

# 태그에서만
rules:
  - if: $CI_COMMIT_TAG
```

> 오래된 자료의 **`only:` / `except:`는 폐기(deprecated)** 되었습니다. 같은 job에서 `rules`와 함께 쓸 수 없습니다. 새로 쓰는 파이프라인은 `rules`만 씁니다.

**`workflow: rules`** 는 job이 아니라 **파이프라인 자체**를 만들지 말지 정합니다. 중복 실행을 막는 표준 패턴은 이것입니다.

```yaml
workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"   # MR이 열려 있으면 MR 파이프라인
    - if: $CI_COMMIT_BRANCH && $CI_OPEN_MERGE_REQUESTS   # 그 브랜치 push 파이프라인은 생략
      when: never
    - if: $CI_COMMIT_BRANCH                              # 나머지 브랜치 push
```

### 5-3. job 사이에 파일 넘기기: artifacts, cache

Runner는 job마다 깨끗한 환경에서 시작합니다. 빌드 결과물을 다음 job에 넘기려면 **artifacts**, 의존성 다운로드를 다음 파이프라인에서 재사용하려면 **cache**입니다.

```yaml
build:
  stage: build
  script:
    - npm ci
    - npm run build
  artifacts:
    paths:
      - dist/            # 이 폴더를 저장해 다음 stage의 job에 자동 전달
    expire_in: 1 week    # 보관 기간
  cache:
    key:
      files: [package-lock.json]   # lock 파일이 같으면 캐시 재사용
    paths:
      - node_modules/

test:
  stage: test
  script:
    - npm test
  artifacts:
    when: always                   # 실패해도 리포트는 올리기
    reports:
      junit: junit.xml             # 테스트 결과를 MR 위젯에 표시
```

| | artifacts | cache |
|---|---|---|
| 목적 | **결과물** 전달 (빌드 산출물, 테스트 리포트) | **속도** (의존성 재다운로드 방지) |
| 범위 | 같은 파이프라인의 다음 stage job에 자동 다운로드 | 파이프라인 사이에 공유. 있으면 쓰고 없어도 동작해야 함 |
| 저장 | GitLab 서버에 업로드. UI에서 다운로드 가능 | Runner 쪽에 저장. 보장되지 않음 |
| 키워드 | `paths`, `expire_in`, `reports`, `when` | `key`, `paths` |

`artifacts: reports: junit:`으로 올린 테스트 결과는 **MR 위젯에 "테스트 3개 실패"처럼 요약**되어 로그를 열지 않고도 무엇이 깨졌는지 보입니다.

### 5-4. 순서 뛰어넘기: needs

stage 순서를 무시하고 특정 job이 끝나면 바로 시작하게 합니다. 파이프라인이 빨라집니다.

```yaml
lint:
  stage: test
  script: npm run lint
  needs: []                # 아무것도 기다리지 않고 즉시 시작

deploy-docs:
  stage: deploy
  script: ./publish-docs.sh
  needs: [build-docs]      # test stage가 끝나길 기다리지 않고 build-docs만 끝나면 시작
```

<img src="images/gitlab_ci_needs_dag.png" alt="needs 의존성 그래프" width="720">

*`needs`로 연결하면 stage 벽을 넘어 job이 바로 이어진다 (그림: GitLab Docs)*

### 5-5. 재사용: include, extends

```yaml
include:
  - local: ci/test.yml                            # 같은 저장소의 다른 파일
  - project: acme-corp/ci-templates               # 다른 프로젝트의 파일
    file: /docker-build.yml
  - template: Jobs/Secret-Detection.gitlab-ci.yml # GitLab 내장 템플릿 (5부)

.test-base:            # 이름이 .으로 시작하면 실행되지 않는 "숨은 job" = 템플릿
  image: python:3.12
  before_script:
    - pip install -r requirements.txt

unit-test:
  extends: .test-base  # 숨은 job의 설정을 상속
  script: pytest tests/unit

integration-test:
  extends: .test-base
  script: pytest tests/integration
```

팀 공용 파이프라인 조각을 한 프로젝트에 모아 두고 `include: project:`로 가져오면, 20개 프로젝트의 빌드 규칙을 한 곳에서 고칠 수 있습니다.

### 5-6. 그 밖의 키워드

| 키워드 | 뜻 | 예 |
|---|---|---|
| `variables` | job 또는 전체의 환경 변수 (비밀이 아닌 값만) | `variables: { NODE_ENV: test }` |
| `services` | job 옆에 띄우는 보조 컨테이너 (DB 등) | `services: [postgres:16]` |
| `environment` | 배포 환경 표시 (6부) | `environment: { name: staging, url: https://staging.example.com }` |
| `tags` | 특정 태그의 Runner에서만 실행 | `tags: [docker, linux]` |
| `retry` | 실패 시 자동 재시도 횟수 (최대 2) | `retry: 2` |
| `timeout` | job 제한 시간 | `timeout: 30m` |
| `allow_failure` | 실패해도 파이프라인 계속 | `allow_failure: true` |
| `parallel` | 같은 job을 N개로 나눠 병렬 실행 | `parallel: 4` |

## 6. 실전 파이프라인: 테스트, 아티팩트, 캐시, 규칙

앞의 키워드를 모아 **작은 Node.js 프로젝트용 실전 파이프라인**을 완성해 봅니다. 다른 언어라면 `image`와 `script`만 바꾸면 됩니다.

```yaml
# .gitlab-ci.yml
stages:
  - test
  - build
  - deploy

default:
  image: node:20
  cache:
    key:
      files: [package-lock.json]
    paths: [node_modules/]

workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH && $CI_OPEN_MERGE_REQUESTS
      when: never
    - if: $CI_COMMIT_BRANCH
    - if: $CI_COMMIT_TAG

lint:
  stage: test
  script:
    - npm ci
    - npm run lint
  needs: []

unit-test:
  stage: test
  script:
    - npm ci
    - npm test -- --reporter=junit --reporter-option output=junit.xml
  artifacts:
    when: always
    reports:
      junit: junit.xml
  needs: []

build:
  stage: build
  script:
    - npm ci
    - npm run build
  artifacts:
    paths: [dist/]
    expire_in: 1 week

deploy-staging:
  stage: deploy
  script:
    - echo "dist/ 를 스테이징 서버로 배포"
  environment:
    name: staging
    url: https://staging.example.com
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

deploy-production:
  stage: deploy
  script:
    - echo "dist/ 를 프로덕션으로 배포"
  environment:
    name: production
    url: https://www.example.com
  rules:
    - if: $CI_COMMIT_TAG
      when: manual
```

이 파이프라인이 동작하는 방식은 다음과 같습니다.

| 상황 | 무엇이 실행되나 |
|---|---|
| 기능 브랜치를 push하고 MR을 열었다 | MR 파이프라인: lint + unit-test(병렬) → build. deploy는 생성되지 않음 |
| MR이 `main`에 병합됐다 | main 파이프라인: lint + unit-test → build → **deploy-staging 자동** |
| `v1.2.0` 태그를 push했다 | 태그 파이프라인: … → build → **deploy-production은 ▶ 버튼 대기(수동)** |
| 테스트가 실패했다 | unit-test 빨강, build는 실행 안 됨, MR 위젯에 실패한 테스트 이름 표시, **Pipelines must succeed**가 켜져 있으면 병합 불가 |

여기까지가 CI입니다. 진짜 배포 명령과 그에 필요한 비밀번호·키를 넣는 순간 **5부의 질문**이 생깁니다. "그 비밀번호를 어디에 두지?"

---

## 4부 정리

| 개념·키워드 | 요점 |
|---|---|
| 파이프라인 / stage / job | job은 명령 묶음, 같은 stage는 병렬, 다음 stage는 앞이 모두 성공해야 |
| `.gitlab-ci.yml` | 저장소 루트. 커밋하면 즉시 파이프라인 생성 |
| Runner | job을 실행하는 프로그램. Instance / Group / Project. GitLab.com Free 월 400분. executor는 docker가 표준 |
| Build > Pipelines / Jobs / Pipeline editor | 목록·그래프·로그 / job 검색 / 편집·Visualize·Validate |
| 실패 읽기 | 빨간 job → 로그 맨 아래 → exit code → 위로 읽기 |
| `stages`, `default`, `image` | 구조와 실행 환경. 최상위 `image`는 `default:` 아래로 |
| `rules` (`if`, `changes`, `when`) | 언제 job을 만들지. `only/except`는 폐기. `workflow:rules`는 파이프라인 단위 |
| `artifacts` / `cache` | 결과물 전달 / 속도. `reports: junit`은 MR 위젯에 표시 |
| `needs` | stage 순서를 넘어 의존 job만 기다림 |
| `include` / `extends` / `.숨은job` | 재사용 |
| `when: manual` | 사람이 ▶를 눌러야 실행. 프로덕션 배포 |
| 미리 정의 변수 | `CI_COMMIT_BRANCH`, `CI_COMMIT_TAG`, `CI_PIPELINE_SOURCE`, `CI_DEFAULT_BRANCH`, `CI_REGISTRY_IMAGE`, `CI_JOB_TOKEN` … |

### 4부 연습 문제

1. 2-2의 공식 예제 `.gitlab-ci.yml`을 연습 프로젝트에 커밋하고 **Build > Pipelines**에서 그래프를 확인하세요. `test-job2`가 20초 더 걸리는 것을 job 소요 시간에서 확인하세요.
2. `test-job1`의 script에 `- exit 1`을 추가해 일부러 실패시키세요. 파이프라인이 어디서 멈추는지, job 실패 사유가 무엇으로 표시되는지 보고 원래대로 되돌리세요.
3. `image: node:20`을 `default:`에 넣고 job에서 `- node --version`을 실행해 로그를 확인하세요. `image`를 지우면 어떤 이미지가 쓰이는지 로그 맨 위에서 찾아보세요.
4. **Build > Pipeline editor**의 Visualize 탭에서 6장의 실전 파이프라인을 붙여 넣어 그래프를 확인하고, 들여쓰기를 하나 망가뜨려 Validate가 어떻게 반응하는지 보세요.
5. `deploy-production`에 `when: manual`이 있는 상태로 태그 `v0.1.0`을 push하세요. 파이프라인이 blocked로 기다리는지, ▶ 버튼으로 실행되는지 확인하세요.
6. job에 `- env | sort`를 넣어 미리 정의 변수를 로그로 출력하고 `CI_PIPELINE_SOURCE` 값이 브랜치 push와 MR에서 어떻게 다른지 비교하세요.
7. **Settings > Merge requests > Merge checks**에서 **Pipelines must succeed**를 켜고, 테스트가 실패하는 MR을 열어 병합 버튼이 막히는지 확인하세요.
8. `artifacts: paths: [dist/]`로 올린 파일을 파이프라인 화면의 아티팩트 다운로드로 받아 보세요.

---
---

# 5부. 변수와 시크릿 관리

> 4부의 파이프라인이 실제 서버에 배포하려면 서버 비밀번호, 클라우드 키, 레지스트리 토큰이 필요합니다. 이 부는 **그 비밀을 어디에 두고 어떻게 다루는가**입니다. 한 번 잘못 다루면 회사 전체가 위험해지는 영역이라, 원칙부터 분명히 합니다.

## 1. 왜 시크릿을 코드에 넣으면 안 되나

### 1-1. 세 가지 이유

1. **Git은 잊지 않습니다.** 비밀번호를 커밋한 뒤 다음 커밋에서 지워도 이력에 영원히 남습니다. 저장소를 clone한 모든 사람, 포크한 모든 사람이 가지고 있습니다.
2. **`.gitlab-ci.yml`은 누구나 고칠 수 있습니다.** Developer가 `- echo $DB_PASSWORD`를 한 줄 넣고 push하면 job 로그에 비밀번호가 찍힙니다. 포크에서 온 MR도 파이프라인을 돌립니다.
3. **로그와 아티팩트는 공유됩니다.** Reporter 이상이 파이프라인 로그를 봅니다. 로그에 찍힌 비밀은 시크릿이 아닙니다.

GitLab 공식 문서의 문장 그대로입니다. "토큰이나 비밀번호 같은 민감한 변수는 `.gitlab-ci.yml` 파일이 아니라 UI의 설정에 저장해야 한다."

### 1-2. 절대 하지 말 것

```yaml
# ✗ 이렇게 하지 마세요
variables:
  DB_PASSWORD: "P@ssw0rd123"          # 파일에 평문
deploy:
  script:
    - ssh -i id_rsa user@server        # 개인키를 저장소에 커밋
    - curl -H "Authorization: token ghp_abc123..." ...   # 토큰 하드코딩
```

```yaml
# ✓ 이렇게 합니다
deploy:
  script:
    - ssh -i "$SSH_PRIVATE_KEY_FILE" user@server      # 값은 5부 2장의 CI/CD 변수(File 타입)에서
    - curl -H "Authorization: token $API_TOKEN" ...  # 값은 CI/CD 변수(Masked)에서
```

`.env`, `config/secrets.yml`, `*.pem`, `id_rsa`는 Git 기초 강의에서 배운 `.gitignore`에 반드시 넣습니다.

### 1-3. 시크릿을 두는 곳: 계층

```
  가장 안전 ▲   외부 시크릿 관리자 (Vault, AWS/GCP/Azure) + OIDC로 키 없는 인증   [Premium]  ← 5장
             │   GitLab CI/CD 변수 (Masked and hidden + Protected)                       ← 2·3장
             │   GitLab CI/CD 변수 (Masked)
             │   .gitlab-ci.yml의 variables (비밀 아닌 설정값만!)
  가장 위험 ▼   소스 코드·저장소 파일에 평문
```

이 강의의 기본 답은 **"GitLab CI/CD 변수에 Masked + Protected로"** 입니다. 회사 규모가 커지면 5장의 외부 관리자로 올라갑니다.

## 2. CI/CD 변수의 종류와 우선순위

### 2-1. 변수를 정의하는 네 곳

| 위치 | 어디서 | 누가 | 용도 |
|---|---|---|---|
| `.gitlab-ci.yml`의 `variables:` | 파일 | Developer | **비밀 아닌 설정값** (`NODE_ENV`, 버전 번호) |
| **프로젝트 변수** | **Settings > CI/CD > Variables** | Maintainer 이상 | 이 프로젝트의 시크릿 |
| **그룹 변수** | 그룹 **Settings > CI/CD > Variables** | 그룹 Owner | 여러 프로젝트가 공유하는 시크릿 (레지스트리 로그인 등) |
| **인스턴스 변수** | Admin > Settings > CI/CD | 관리자 (Self-Managed) | 회사 전체 공통 |

같은 이름이 여러 곳에 있으면 **더 구체적인 쪽이 이깁니다.** 프로젝트 > 그룹 > 인스턴스 > `.gitlab-ci.yml` > 미리 정의 변수 순입니다. 파이프라인을 수동 실행할 때 입력한 변수는 그보다 더 우선합니다.

### 2-2. 변수 추가 화면

**Settings > CI/CD > Variables > Add variable**을 누르면 아래 항목이 나옵니다.

```
  ┌─ Add variable ───────────────────────────────────────────┐
  │ Type            (●) Variable    ( ) File                  │
  │ Environments    All (default)  ▾                          │
  │ Visibility      ( ) Visible  (●) Masked  ( ) Masked and hidden │
  │ Flags           [✓] Protect variable                      │
  │                 [ ] Expand variable reference              │
  │ Description     (선택)                                     │
  │ Key             DB_PASSWORD                                │
  │ Value           ••••••••••••                               │
  │                              [ Cancel ]  [ Add variable ]  │
  └───────────────────────────────────────────────────────────┘
```

| 항목 | 뜻 |
|---|---|
| **Type: Variable** | Key=Value가 환경 변수로 들어감. `$DB_PASSWORD` |
| **Type: File** | 값이 **임시 파일**로 저장되고, 변수에는 그 **파일 경로**가 들어감. SSH 개인키, `kubeconfig`, 서비스 계정 JSON처럼 "파일이어야 하는 것"에 사용. `ssh -i $SSH_KEY`처럼 바로 경로로 쓸 수 있음 |
| **Environments** | 이 변수를 어느 환경(`production`, `staging`, `review/*`)의 job에만 줄지. 기본 All(`*`). 그룹 변수의 환경 범위는 [Premium] |
| **Visibility** | 3장 |
| **Protect variable** | 3장 |
| **Expand variable reference** | 값 안의 `$다른변수`를 치환할지. 기본 꺼짐(18.6+). 값에 `$`가 들어가는 비밀번호라면 꺼 두는 것이 안전 |
| **Key** | 변수 이름. 영문 대문자·숫자·`_` 관례 |

### 2-3. job에서 쓰기

```yaml
deploy:
  script:
    - echo "Deploying as $DEPLOY_USER"          # Variable 타입: 값이 바로
    - scp -i "$SSH_PRIVATE_KEY" dist/* $DEPLOY_USER@$SERVER:/var/www/   # File 타입: 경로
```

`.gitlab-ci.yml`에는 변수 **이름만** 나오고 값은 어디에도 없습니다. 이것이 목표 상태입니다.

## 3. Protected, Masked, Hidden

### 3-1. 세 가지 옵션

| 옵션 | 무엇을 막나 | 켜야 하는 경우 |
|---|---|---|
| **Protect variable** | **보호된 브랜치·태그**의 파이프라인에서만 변수를 줌. 기능 브랜치·MR 파이프라인에는 변수가 존재하지 않음 | **프로덕션 시크릿은 항상.** Developer가 기능 브랜치에서 `echo`로 빼낼 수 없게 됨 |
| **Masked** | job 로그에 값이 나오면 `[MASKED]`로 바꿈 | **모든 시크릿.** 18.3부터 기본값 |
| **Masked and hidden** | Masked + **UI에서도 값을 다시 볼 수 없음.** 만들 때만 입력 가능 | 팀원 누구도(Maintainer조차) 값을 다시 볼 필요가 없는 시크릿. 17.4 도입, 17.6 정식 |

### 3-2. Masked의 조건과 한계

Masked를 켜려면 값이 다음 조건을 만족해야 합니다.

- **한 줄**이고 공백이 없다
- **8자 이상**이다
- 미리 정의 변수나 다른 변수의 이름과 같지 않다

여러 줄인 PEM 개인키는 Masked가 안 되므로 **File 타입**으로 넣습니다. File 타입도 마스킹 조건을 만족하면 마스킹됩니다.

> **Masked는 로그 노출을 줄이는 장치일 뿐, 보안 경계가 아닙니다.** 공식 문서도 "악의적 사용자가 값에 접근하는 것을 보장하여 막는 방법은 아니다"라고 명시합니다. `echo $SECRET | base64`처럼 변형하면 마스킹을 우회할 수 있습니다. 그래서 **Protect variable과 함께** 쓰고, **Maintainer 권한을 최소화**하고, **fork에서 온 MR의 `.gitlab-ci.yml` 변경은 리뷰 후 실행**하는 것이 진짜 방어입니다.

### 3-3. 권장 조합

| 변수 성격 | Type | Visibility | Protect | Environments |
|---|---|---|---|---|
| 프로덕션 DB 비밀번호 | Variable | Masked and hidden | ✓ | `production` |
| 프로덕션 배포용 SSH 개인키 | **File** | Masked | ✓ | `production` |
| 스테이징 API 키 | Variable | Masked | ✓ | `staging` |
| 컨테이너 레지스트리 토큰 (여러 프로젝트 공용) | Variable | Masked | ✓ | All (그룹 변수) |
| 앱 버전, 빌드 옵션 | `.gitlab-ci.yml` `variables:` | | | |

Protected 변수는 **보호된 브랜치에서만** 보이므로, `main`과 `release/*`, 태그 `v*`를 2부 6장처럼 보호해 두었는지 먼저 확인하세요. 안 그러면 "변수가 비어 있다"는 오류를 만납니다(부록 A).

## 4. 토큰의 종류와 고르는 법

파이프라인이 GitLab 자신(다른 프로젝트 clone, 레지스트리 push, API 호출)이나 외부 서비스에 접근할 때 **토큰**을 씁니다. GitLab에는 토큰이 여러 종류라 처음엔 혼란스럽습니다.

| 토큰 | 무엇 | 권한 | 쓰는 곳 | 주의 |
|---|---|---|---|---|
| **`CI_JOB_TOKEN`** | 매 job마다 자동 발급, job 끝나면 만료 | 그 프로젝트(및 허용한 프로젝트) 범위, 제한된 API | 파이프라인에서 레지스트리 push, 다른 프로젝트 clone, 아티팩트 다운로드. **첫 번째 선택** | 대상 프로젝트의 Settings > CI/CD > Job token permissions에서 허용 목록 설정 |
| **Project access token** | 프로젝트 전용 봇 사용자의 토큰 | 프로젝트 범위, 역할·스코프 지정, 만료일 | 외부 시스템(Jenkins, 스크립트)이 이 프로젝트에 접근 | Settings > Access tokens |
| **Group access token** | 그룹 전용 봇 토큰 | 그룹 아래 전체 | 여러 프로젝트에 접근하는 자동화 | 그룹 Settings > Access tokens |
| **Deploy token** | 사용자 없이 clone·pull과 레지스트리 이미지 pull/push만 | 읽기(쓰기) 스코프 선택 | 배포 서버가 이미지를 pull할 때 | Settings > Repository > Deploy tokens. API 불가 |
| **Deploy key** | SSH 공개키를 프로젝트에 등록 | 읽기 또는 읽기·쓰기 | CI 서버·배포 서버가 SSH로 clone | Settings > Repository > Deploy keys |
| **Personal access token (PAT)** | 내 계정의 토큰 | **내 모든 권한** | 내 컴퓨터에서 API·`glab` 사용 | **CI/CD 변수에 넣지 마세요.** 내가 퇴사하면 파이프라인이 멈추고, 유출되면 내 모든 프로젝트가 열림 |

고르는 원칙은 **가장 좁은 권한부터**입니다. `CI_JOB_TOKEN` → Project token → Group token 순으로 넓혀 가고, PAT는 파이프라인에 쓰지 않습니다. 모든 토큰에 **만료일**을 두고, 사람 대신 **봇 사용자**(Project/Group token이 자동으로 만듦)에 귀속시킵니다.

```yaml
# CI_JOB_TOKEN으로 컨테이너 레지스트리에 로그인 (추가 시크릿 불필요)
build-image:
  image: docker:27-cli
  services: [docker:27-dind]
  script:
    - echo "$CI_JOB_TOKEN" | docker login -u gitlab-ci-token --password-stdin $CI_REGISTRY
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA .
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA
```

`CI_REGISTRY_USER`/`CI_REGISTRY_PASSWORD` 미리 정의 변수도 같은 job 토큰을 담고 있어 위와 동일하게 쓸 수 있습니다. **레지스트리 로그인에 별도 시크릿을 만들 필요가 없다**는 점을 기억하세요. 6부에서 이 job을 다시 만납니다.

## 5. 외부 시크릿 관리자와 OIDC

### 5-1. 왜 외부 관리자인가

CI/CD 변수는 편하지만 한계가 있습니다. GitLab에 시크릿이 **저장**되어 있고, Maintainer가 볼 수 있고(hidden이 아니면), 회전(주기적 교체)을 사람이 해야 하고, 누가 언제 읽었는지 감사 로그가 약합니다. 회사가 HashiCorp Vault나 클라우드 시크릿 관리자를 쓰고 있다면 **GitLab에는 시크릿을 저장하지 않고 job 실행 순간에 꺼내 오는** 방식이 가능합니다.

### 5-2. OIDC와 id_tokens: 키 없는 인증

핵심 아이디어는 **"GitLab이 이 job이 진짜 우리 프로젝트의 main 브랜치에서 돌고 있다고 증명해 주면, 외부 서비스가 그 증명을 믿고 단기 자격을 내준다"** 입니다. 장기 비밀 키를 어디에도 저장하지 않습니다.

```
  1. job 시작 ──▶ GitLab이 서명된 JWT(ID 토큰) 발급
                   (안에 project_path, ref, ref_protected, environment 등이 적혀 있음)
  2. job이 그 토큰을 Vault / AWS / GCP / Azure에 제시
  3. 상대는 GitLab의 공개키로 서명을 검증하고, "acme/api-server의 main 브랜치만 허용" 같은 정책과 대조
  4. 통과하면 몇 분짜리 임시 자격(또는 시크릿 값)을 내줌
```

`.gitlab-ci.yml`에서 `id_tokens`로 토큰을 요청합니다 [Free].

```yaml
deploy-aws:
  id_tokens:
    AWS_ID_TOKEN:
      aud: https://gitlab.com          # 토큰의 대상(audience). 상대 서비스와 약속한 값
  script:
    # AWS의 OIDC 신뢰 관계로 임시 자격 받기 (키 저장 없음)
    - >
      aws sts assume-role-with-web-identity
      --role-arn arn:aws:iam::123456789012:role/gitlab-deploy
      --role-session-name gitlab-$CI_PIPELINE_ID
      --web-identity-token $AWS_ID_TOKEN
```

AWS·GCP·Azure 콘솔에서 GitLab을 OIDC 제공자로 등록하고 "이 프로젝트의 이 브랜치만" 조건을 거는 설정이 따로 필요합니다. 그 설정은 클라우드별 문서를 따르되, **원리는 위 네 단계**입니다.

### 5-3. secrets 키워드 [Premium]

Vault, GCP Secret Manager, Azure Key Vault, AWS Secrets Manager(18.3 정식)에서 **시크릿 값을 job 변수로 직접 꺼내 오는** 키워드입니다.

```yaml
# HashiCorp Vault 예 (공식 문서 원문)
job_using_vault:
  id_tokens:
    VAULT_ID_TOKEN:
      aud: https://vault.example.com
  secrets:
    DATABASE_PASSWORD:
      vault: production/db/password@ops    # 경로@엔진
      token: $VAULT_ID_TOKEN
      file: false                          # 기본은 File 타입. 값으로 받으려면 false
```

```yaml
# AWS Secrets Manager 예 (공식 문서 원문 일부)
database-migration:
  secrets:
    DATABASE_PASSWORD:
      aws_secrets_manager:
        secret_id: app-secrets/database
        field: 'password'
      file: false
  script:
    - mysql -h $DB_HOST -u $DB_USER -p$DATABASE_PASSWORD < migration.sql
```

시크릿은 **job이 명시적으로 요청한 것만** 받습니다. 비밀번호는 여전히 마스킹 대상이므로 `echo`하지 않습니다.

## 6. 유출 탐지와 대응

### 6-1. Pipeline Secret Detection [Free]

커밋에 토큰·키 패턴이 들어갔는지 **파이프라인에서 자동으로 검사**합니다. 템플릿 한 줄로 켭니다.

```yaml
include:
  - template: Jobs/Secret-Detection.gitlab-ci.yml
```

`secret_detection`이라는 job이 test stage에 추가되어, AWS 키·GitLab 토큰·개인키 등 수백 가지 패턴을 찾습니다. 결과는 **모든 요금제에서** job 아티팩트 `gl-secret-detection-report.json`으로 받을 수 있습니다. MR 위젯에 결과를 표시하고 취약점 대시보드에서 관리하는 것은 [Ultimate]입니다. 프로젝트를 만들 때 **Enable Secret Detection** 체크박스를 켜면 이 템플릿이 자동으로 들어갑니다.

### 6-2. Secret push protection [Ultimate]

<img src="images/gitlab_spp_workflow.png" alt="Secret push protection 흐름" width="720">

*Secret push protection. push가 서버에 도착하는 순간 시크릿 패턴을 검사해 커밋 자체를 거절한다 [Ultimate] (그림: GitLab Docs)*

**Secure > Security configuration**에서 켭니다. 파이프라인이 도는 것보다 앞서, **push 자체가 거절**되므로 이력에 남지 않습니다. 17.5부터 정식 기능입니다. Ultimate가 아니라면 로컬에서 [gitleaks](https://github.com/gitleaks/gitleaks) 같은 도구를 pre-commit 훅으로 걸어 비슷한 효과를 냅니다.

### 6-3. 이미 유출됐을 때: 순서가 중요하다

1. **즉시 폐기(revoke)하고 새로 발급합니다.** 이력에서 지우는 것은 두 번째입니다. push된 순간 이미 노출됐다고 간주하세요. GitHub·GitLab·AWS 등은 공개 저장소를 봇이 몇 분 안에 긁어 갑니다.
2. 새 값을 CI/CD 변수(Masked + Protected)에 넣고 파이프라인을 다시 돌립니다.
3. 그 시크릿으로 접근 가능했던 시스템의 **접근 로그**를 확인합니다.
4. 이력에서 제거가 필요하면(공개 저장소 등) `git filter-repo`로 재작성하고 force push합니다. 팀원 모두 다시 clone해야 하고, 포크·미러에는 남을 수 있습니다.
5. **재발 방지**: `.gitignore`에 패턴 추가, Secret Detection 템플릿 포함, 필요하면 pre-commit 훅.

### 6-4. 팀의 시크릿 위생 체크리스트

- [ ] 시크릿은 `.gitlab-ci.yml`이 아니라 **Settings > CI/CD > Variables**에 (Masked + Protected, 프로덕션은 hidden)
- [ ] `main`, `release/*`, 태그 `v*`가 **보호**되어 있다 (Protected 변수가 동작하는 전제)
- [ ] 프로젝트 **Maintainer가 최소 인원**이다
- [ ] 파이프라인은 PAT 대신 `CI_JOB_TOKEN` / Project·Group token / Deploy token을 쓴다
- [ ] 모든 토큰에 **만료일**이 있다
- [ ] `.gitignore`에 `.env`, `*.pem`, `id_rsa*`, `*.key` 가 있다
- [ ] `Jobs/Secret-Detection.gitlab-ci.yml`이 포함되어 있다
- [ ] 클라우드 배포는 장기 키 대신 **OIDC(id_tokens)** 로 간다 (가능하다면)

---

## 5부 정리

| 주제 | 요점 |
|---|---|
| 원칙 | 시크릿은 코드·`.gitlab-ci.yml`에 넣지 않는다. Git은 잊지 않고, 로그는 공유되고, YAML은 누구나 고친다 |
| 변수 위치 | `.gitlab-ci.yml`(비밀 아닌 값) < 프로젝트 < 그룹 < 인스턴스. 구체적인 쪽이 우선 |
| Type | Variable(값) / **File**(경로. 개인키·kubeconfig) |
| **Protect** | 보호 브랜치·태그 파이프라인에만. 프로덕션 시크릿 필수 |
| **Masked** | 로그에서 `[MASKED]`. 8자 이상·한 줄. 보안 경계는 아님 |
| **Masked and hidden** | UI에서도 다시 못 봄 (17.6+) |
| 토큰 | `CI_JOB_TOKEN` 먼저 → Project/Group token → Deploy token. **PAT는 파이프라인 금지** |
| 외부 관리자 | `id_tokens`(OIDC, Free)로 키 없는 인증. `secrets:` [Premium]로 Vault·AWS·GCP·Azure에서 직접 |
| 탐지 | `include: template: Jobs/Secret-Detection.gitlab-ci.yml` [Free]. Push protection [Ultimate] |
| 유출 시 | **폐기·재발급 먼저**, 이력 정리는 나중 |

### 5부 연습 문제

1. **Settings > CI/CD > Variables**에 `GREETING`(Visible, 값 `hello`)과 `SECRET_TOKEN`(Masked, 값 `abcdefgh1234`)을 만들고, job에서 둘을 `echo`하세요. 로그에 어느 것이 `[MASKED]`로 나오는지 확인하세요.
2. `SECRET_TOKEN`에 **Protect variable**을 켜고 기능 브랜치에서 파이프라인을 돌리세요. 변수가 비어 있는지 확인하고, `main`에서 돌리면 값이 있는지 비교하세요.
3. 값이 7자인 변수를 Masked로 만들려고 시도해 어떤 오류가 나는지 보세요.
4. **File** 타입 변수 `MY_FILE`을 만들고 job에서 `cat $MY_FILE`과 `echo $MY_FILE`을 실행해 차이를 확인하세요.
5. `Jobs/Secret-Detection.gitlab-ci.yml` 템플릿을 포함시키고, 테스트용 가짜 키(예: `AKIAIOSFODNN7EXAMPLE`)를 파일에 넣어 커밋한 뒤 `secret_detection` job의 아티팩트 리포트를 열어 보세요. 확인 후 그 파일은 삭제하세요.
6. **Settings > Access tokens**에서 읽기 전용 Project access token을 만들고 다른 컴퓨터(또는 새 폴더)에서 `git clone https://oauth2:<토큰>@gitlab.com/...`으로 clone해 보세요. 확인 후 토큰을 **폐기**하세요.
7. 6-4의 체크리스트를 연습 프로젝트에 대조해 채워 보세요.

---
---

# 6부. 배포와 실무 워크플로

> 4부에서 만든 파이프라인의 `deploy` 단계를 GitLab이 **추적**하게 만들고, 컨테이너 이미지와 릴리스를 다루고, 마지막으로 1~5부를 **한 팀의 하루**로 엮습니다.

## 1. Environments와 배포 추적

### 1-1. Environment란

**Environment(환경)** 는 애플리케이션이 배포되는 **목적지**입니다. `staging`, `production`, 브랜치별 `review/<브랜치>`. job에 `environment:`를 적으면 GitLab이 "어느 커밋이 언제 어디에 배포됐나"를 기록하고 **Operate > Environments**에 보여 줍니다.

```yaml
deploy-staging:
  stage: deploy
  script:
    - ./deploy.sh staging
  environment:
    name: staging
    url: https://staging.example.com     # 환경 화면에 "Open" 버튼으로 표시
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```

<img src="images/gitlab_env_list.png" alt="Environments 목록" width="760">

*Operate > Environments. 환경별 마지막 배포, 배포한 커밋, Open 버튼, 재배포·롤백 버튼 (그림: GitLab Docs)*

<img src="images/gitlab_env_deployments.png" alt="환경의 배포 이력" width="720">

*환경 하나를 열면 배포 이력이 시간순으로. 어느 MR·커밋이 언제 배포됐는지, 누가 실행했는지 (그림: GitLab Docs)*

배포 이력이 있으면 **롤백**은 이전 배포 옆의 재실행 버튼입니다. "지난주 화요일에 프로덕션에 뭐가 올라갔지?"에 답하는 화면이 이곳입니다.

### 1-2. Review apps: MR마다 임시 환경

브랜치 이름으로 **동적 환경**을 만들면 MR마다 미리 보기 서버가 생깁니다. 리뷰어가 코드만 읽는 대신 실제 화면을 눌러 볼 수 있습니다.

```yaml
review-app:
  stage: deploy
  script:
    - ./deploy.sh review-$CI_COMMIT_REF_SLUG
  environment:
    name: review/$CI_COMMIT_REF_SLUG          # 브랜치별로 다른 환경
    url: https://$CI_COMMIT_REF_SLUG.review.example.com
    on_stop: stop-review-app                  # 종료 job 연결
  rules:
    - if: $CI_COMMIT_BRANCH && $CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH

stop-review-app:
  stage: deploy
  script:
    - ./teardown.sh review-$CI_COMMIT_REF_SLUG
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop                              # 환경을 "stopped"로 표시
  when: manual
  rules:
    - if: $CI_COMMIT_BRANCH && $CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH
```

<img src="images/gitlab_env_dynamic.png" alt="동적 환경 폴더" width="480">

*`review/*` 환경들은 폴더처럼 묶여 표시된다 (그림: GitLab Docs)*

<img src="images/gitlab_review_app_mr.png" alt="MR의 Review app 링크" width="640">

*MR 위젯에 "View app" 버튼이 나타나 리뷰어가 바로 열어 볼 수 있다 (그림: GitLab Docs)*

브랜치가 삭제되거나 MR이 병합되면 `on_stop` job이 실행되어 임시 환경을 정리합니다. `CI_COMMIT_REF_SLUG`는 브랜치 이름을 URL·호스트명에 안전한 형태(소문자, 하이픈)로 바꾼 값입니다.

### 1-3. 배포 승인과 보호된 환경 [Premium]

**Settings > CI/CD > Protected environments**에서 `production`을 보호하면 **누가 배포할 수 있는지**(Allowed to deploy)와 **몇 명의 승인이 필요한지**를 정합니다. 승인이 채워질 때까지 배포 job은 대기합니다. Free에서는 4부의 `when: manual` + `main` 브랜치 보호(Maintainer만 ▶ 가능)로 비슷한 통제를 만듭니다.

<img src="images/gitlab_env_protected.png" alt="보호된 환경 설정" width="640">

*Protected environments. 배포 허용 역할·그룹과 승인 규칙 [Premium] (그림: GitLab Docs)*

## 2. 컨테이너 이미지 빌드와 레지스트리

### 2-1. 프로젝트마다 딸려 오는 레지스트리

GitLab 프로젝트에는 **Container Registry**가 내장되어 있습니다(**Deploy > Container Registry**). 별도 Docker Hub 계정 없이 이미지를 push하고, 배포 서버가 pull합니다. 이미지 주소는 미리 정의 변수 `CI_REGISTRY_IMAGE`에 들어 있습니다: `registry.gitlab.com/<그룹>/<프로젝트>`.

### 2-2. 이미지 빌드·푸시 job

Docker 안에서 Docker를 쓰는 **Docker-in-Docker(dind)** 방식이 표준입니다. 공식 문서의 예제를 바탕으로 합니다.

```yaml
build-image:
  stage: build
  image: docker:27-cli
  services:
    - docker:27-dind
  variables:
    DOCKER_TLS_CERTDIR: "/certs"
    IMAGE_TAG: $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA
  script:
    - echo "$CI_REGISTRY_PASSWORD" | docker login $CI_REGISTRY -u $CI_REGISTRY_USER --password-stdin
    - docker build -t $IMAGE_TAG .
    - docker push $IMAGE_TAG
    # 기본 브랜치면 latest 태그도
    - |
      if [ "$CI_COMMIT_BRANCH" = "$CI_DEFAULT_BRANCH" ]; then
        docker tag $IMAGE_TAG $CI_REGISTRY_IMAGE:latest
        docker push $CI_REGISTRY_IMAGE:latest
      fi
```

- 로그인에 쓰는 `CI_REGISTRY_USER`/`CI_REGISTRY_PASSWORD`는 **job 토큰**입니다. 5부에서 배운 대로 **추가 시크릿이 필요 없습니다.**
- 이미지 태그에 `CI_COMMIT_SHORT_SHA`를 쓰면 "어느 커밋으로 만든 이미지인지"가 태그에 남습니다. `latest`만 쓰면 롤백이 불가능해집니다.
- dind는 Runner가 **privileged** 모드여야 합니다. GitLab.com의 `saas-linux-*` Runner는 됩니다. 회사 Runner에서 `Cannot connect to the Docker daemon`이 나오면 인프라팀에 privileged 설정을 요청하거나, 데몬이 필요 없는 **Buildah**(`quay.io/buildah/stable`)로 빌드합니다. 예전 자료의 kaniko는 유지보수가 중단되어 공식 문서에서 제거되었습니다.

### 2-3. 배포 서버에서 pull

배포 서버는 사람 계정 대신 **Deploy token**(Settings > Repository > Deploy tokens, `read_registry` 스코프)으로 로그인합니다.

```bash
# 배포 서버에서 (Deploy token 사용자명과 토큰은 5부 4장 원칙대로 서버의 시크릿 저장소에)
$ docker login registry.gitlab.com -u <deploy-token-username> -p <deploy-token>
$ docker pull registry.gitlab.com/acme/api-server:a1b2c3d4
```

## 3. 릴리스와 태그

### 3-1. 태그에서 릴리스로

Git 태그(`v1.2.0`)는 "이 커밋이 1.2.0이다"라는 이름표일 뿐입니다. GitLab **Release**는 그 태그에 **릴리스 노트, 마일스톤, 다운로드 자산(빌드 파일, 이미지 링크)** 을 붙인 페이지입니다. **Deploy > Releases**에서 봅니다.

<img src="images/gitlab_releases.png" alt="릴리스 화면" width="720">

*Deploy > Releases. 버전별 릴리스 노트와 자산 (그림: GitLab Docs)*

만드는 방법은 둘입니다.

| 방법 | 절차 |
|---|---|
| 웹 | **Deploy > Releases > New release** → 태그 선택 또는 새로 만들기 → 제목, 마일스톤, 노트, 자산 링크 |
| 파이프라인 | 태그 파이프라인에서 `release:` 키워드로 자동 생성 |

```yaml
release-job:
  stage: deploy
  image: registry.gitlab.com/gitlab-org/release-cli:latest
  rules:
    - if: $CI_COMMIT_TAG
  script:
    - echo "Creating release for $CI_COMMIT_TAG"
  release:
    tag_name: $CI_COMMIT_TAG
    name: "Release $CI_COMMIT_TAG"
    description: "자세한 변경 내용은 CHANGELOG.md 참고"
```

### 3-2. 버전 번호와 태그 보호

- **시맨틱 버저닝** `MAJOR.MINOR.PATCH`(`v1.2.0`): 호환 안 되는 변경이면 MAJOR, 기능 추가면 MINOR, 버그 수정이면 PATCH.
- 2부 6장의 **Protected tags**로 `v*` 태그는 Maintainer만 만들게 해 두면, 4부의 "태그 = 프로덕션 배포" 규칙이 권한과 연결됩니다.

```bash
$ git tag -a v1.2.0 -m "1.2.0: 로그인 개선, 댓글 버그 수정"
$ git push origin v1.2.0        # → 태그 파이프라인 → 릴리스 생성 → deploy-production 대기(수동)
```

## 4. GitLab Flow: 브랜치 전략

### 4-1. 세 가지 전략 비교

| 전략 | 모양 | 장점 | 단점 |
|---|---|---|---|
| **Git Flow** | `main` + `develop` + `feature/*` + `release/*` + `hotfix/*` | 역할이 분명. 정기 릴리스 제품에 맞음 | 브랜치가 많고 병합이 잦아 복잡. 웹 서비스에는 과함 |
| **GitHub Flow** | `main` + 기능 브랜치. 병합 즉시 배포 | 단순. 지속 배포에 맞음 | "스테이징 거쳐 프로덕션" 같은 단계가 표현되지 않음 |
| **GitLab Flow** | GitHub Flow + **환경 브랜치**(`staging`, `production`) 또는 **릴리스 브랜치**(`1-2-stable`) | 단순함을 유지하면서 배포 단계·버전 유지를 표현 | 환경 브랜치 간 병합 방향 규칙을 지켜야 함 |

### 4-2. GitLab Flow의 두 변형

**환경 브랜치 방식** — 웹 서비스처럼 항상 최신을 배포하되 단계를 거치는 경우.

```
  feature/login ──┐
  feature/search ─┼──▶ main ─────▶ staging ─────▶ production
  fix/typo ───────┘     (MR·리뷰)    (자동 배포)     (승인 후 병합 = 배포)

  규칙: 코드는 항상 왼쪽에서 오른쪽으로만 흐른다. production에 직접 고치지 않는다.
        급한 수정도 main → staging → production 순서.
```

**릴리스 브랜치 방식** — 모바일 앱, 설치형 소프트웨어처럼 여러 버전을 동시에 유지하는 경우.

```
  main ──●──●──●──●──●──●──●──▶  (개발 계속)
          \           \
           1-1-stable  1-2-stable ──●(cherry-pick 버그 수정)──▶ v1.2.1 태그

  규칙: 버그 수정은 main에 먼저 넣고, 필요한 릴리스 브랜치로 cherry-pick(3부 7장 버튼).
```

### 4-3. 이 강의의 권장안

작은 팀의 웹 서비스라면 **가장 단순한 조합**으로 시작하세요.

- `main` 하나만 보호. 모든 작업은 **이슈 → 짧은 기능 브랜치 → MR**.
- `main` 병합 = **스테이징 자동 배포** (4부 `deploy-staging`).
- **태그 `v*`** = 프로덕션 배포 (4부 `deploy-production`, 수동 승인).
- 환경 브랜치는 팀이 커지고 "스테이징에 뭐가 있고 프로덕션에 뭐가 있는지"가 헷갈리기 시작할 때 도입.

## 5. 개발자의 하루: 이슈에서 배포까지

1~5부의 모든 조각을 시간 순서로 이어 봅니다. 이것이 GitLab을 쓰는 팀의 표준 하루입니다.

| 순서 | 무엇을 | 어디서 | 배운 곳 |
|---|---|---|---|
| 1 | 출근. **To-Do List**와 **Your work**에서 내게 할당된 이슈·리뷰 요청 확인 | 상단 바 | 1부 |
| 2 | 보드에서 이슈 `#42`를 `status::doing`으로 드래그 | Plan > Issue boards | 2부 |
| 3 | 이슈에서 **Create merge request and branch** → `42-add-search` 브랜치 + Draft MR | 이슈 화면 | 2부 |
| 4 | 로컬에서 `git fetch && git switch 42-add-search`, 코딩, 커밋, push | 터미널 | Git 기초 |
| 5 | push마다 **MR 파이프라인**(lint, 테스트)이 돌고 위젯에 결과 | MR > Pipelines | 4부 |
| 6 | 테스트 통과 → **Mark as ready**, Reviewers 지정 | MR | 3부 |
| 7 | 리뷰어: **Start a review** → 코멘트·Suggestion → Submit(Approve) | MR > Changes | 3부 |
| 8 | 수정 사항 push → 승인 초기화(Premium) → 재승인 | MR | 3부 |
| 9 | Maintainer가 **Merge** (또는 Set to auto-merge). 소스 브랜치 삭제, 이슈 `#42` 자동 종료 | MR | 3부 |
| 10 | `main` 파이프라인 → 이미지 빌드·push → **스테이징 자동 배포** | Build > Pipelines, Operate > Environments | 4·6부 |
| 11 | QA가 스테이징 확인. 문제 없으면 리드가 `v1.3.0` 태그 push | 터미널 / Code > Tags | 6부 |
| 12 | 태그 파이프라인 → 릴리스 생성 → **deploy-production ▶ 수동 실행** (Protected 변수로 프로덕션 시크릿 주입) | Build > Pipelines | 4·5·6부 |
| 13 | Environments에서 프로덕션 배포 기록 확인. 문제가 생기면 **롤백** 또는 MR **Revert** | Operate > Environments | 3·6부 |

`glab`을 쓰면 4~6단계를 터미널에서 끝낼 수 있습니다.

```bash
$ glab issue view 42                              # 이슈 보기
$ glab mr create --fill --draft                   # 현재 브랜치로 Draft MR 생성
$ glab ci status                                  # 파이프라인 상태
$ glab mr update --ready --reviewer kim           # Ready로 바꾸고 리뷰어 지정
```

## 6. 팀 프로젝트 설정 체크리스트

새 프로젝트를 만들었을 때 Maintainer가 **한 번** 훑어야 하는 설정입니다. 경로와 권장값을 모았습니다.

| 영역 | 경로 | 권장 설정 | 배운 곳 |
|---|---|---|---|
| 가시성 | Settings > General > Visibility | 회사 코드는 **Private**. 불필요한 기능(Wiki, Snippets 등) 끄기 | 1부 |
| 멤버 | Manage > Members | 그룹 상속 활용. **Maintainer 최소화**. 외부 인원은 만료일 | 1부 |
| 기본 브랜치 | Settings > Repository > Branch defaults | `main`. 이슈 자동 종료 켬 | 2부 |
| 브랜치 보호 | Settings > Repository > Branch rules | `main`: Allowed to merge = Maintainers(또는 Dev+Maint), **Allowed to push and merge = No one**, force push 끔 | 2부 |
| 태그 보호 | Settings > Repository > Protected tags | `v*`: Maintainers만 생성 | 2·6부 |
| MR 병합 방식 | Settings > Merge requests | Merge commit(또는 팀 합의), Squash **Encourage**, Delete source branch 기본 켬 | 3부 |
| MR 조건 | Settings > Merge requests > Merge checks | **Pipelines must succeed**, **All threads must be resolved** | 3부 |
| 승인 [Premium] | Settings > Merge requests > Merge request approvals | 필수 승인 1~2, 작성자 셀프 승인 금지, 커밋 추가 시 승인 제거, Code Owners | 3부 |
| 템플릿 | `.gitlab/issue_templates/`, `.gitlab/merge_request_templates/Default.md` | 버그·기능 템플릿, MR 체크리스트 | 2부 |
| CI/CD | `.gitlab-ci.yml` + Settings > CI/CD > General pipelines | `workflow:rules`로 중복 방지, 타임아웃 적정값 | 4부 |
| Runner | Settings > CI/CD > Runners | 인스턴스 Runner 사용 또는 회사 Runner 태그 확인 | 4부 |
| 변수 | Settings > CI/CD > Variables | 시크릿은 **Masked + Protected**(프로덕션은 hidden), 환경 범위 지정. YAML엔 비밀 없음 | 5부 |
| Job token | Settings > CI/CD > Job token permissions | 다른 프로젝트 접근이 필요하면 허용 목록에 추가 | 5부 |
| 시크릿 탐지 | `.gitlab-ci.yml` include | `Jobs/Secret-Detection.gitlab-ci.yml` | 5부 |
| 환경 | `.gitlab-ci.yml` `environment:` | staging 자동, production 수동(+Protected environments [Premium]) | 6부 |
| 알림 | 프로젝트 벨 아이콘, Settings > Integrations | Slack/Teams 연동으로 파이프라인 실패·MR 알림 | 1부 |

---

## 6부 정리

| 주제 | 요점 |
|---|---|
| Environments | `environment: name/url`로 배포를 기록. Operate > Environments에서 이력·롤백. 동적 이름 `review/$CI_COMMIT_REF_SLUG` + `on_stop`으로 Review app |
| 배포 통제 | Free: `when: manual` + 보호 브랜치. Premium: Protected environments + 배포 승인 |
| 컨테이너 레지스트리 | Deploy > Container Registry. `CI_REGISTRY_IMAGE`. dind로 빌드, job 토큰으로 로그인. 태그에 커밋 SHA |
| 릴리스 | 태그 + 노트 + 자산. `release:` 키워드로 자동화. `v*` 태그 보호 |
| GitLab Flow | main + 기능 브랜치 + (환경 브랜치 또는 릴리스 브랜치). 시작은 main + 태그 배포 |
| 하루 | To-Do → 이슈 → 브랜치/MR → 파이프라인 → 리뷰·승인 → 병합 → 스테이징 → 태그 → 프로덕션(수동) → 롤백 준비 |
| 설정 체크리스트 | 보호 브랜치 No one push, Merge checks, Masked+Protected 변수, Secret Detection, Maintainer 최소화 |

### 6부 연습 문제

1. 4부의 `deploy-staging`에 `environment: { name: staging, url: ... }`를 붙여 `main`에 병합하고, **Operate > Environments**에 staging이 생기고 배포 이력이 쌓이는지 확인하세요.
2. `review/$CI_COMMIT_REF_SLUG` 환경과 `on_stop` job을 추가하고 기능 브랜치를 push하세요. Environments에 `review/` 폴더가 생기는지, MR 위젯에 "View app"이 나오는지, 브랜치를 삭제하면 stopped가 되는지 확인하세요. (실제 서버가 없으니 script는 `echo`로 대체)
3. 간단한 `Dockerfile`(예: `FROM alpine` + `CMD echo hi`)을 만들고 2-2의 `build-image` job으로 이미지를 빌드해 **Deploy > Container Registry**에 나타나는지 확인하세요. 태그가 커밋 SHA인지 보세요.
4. `v0.1.0` 태그를 push해 태그 파이프라인이 돌고 `release-job`이 **Deploy > Releases**에 릴리스를 만드는지 확인하세요. **Protected tags**에 `v*`를 걸고 Developer 계정으로 태그 push가 거절되는지도 확인하세요.
5. 5장의 13단계를 연습 프로젝트에서 처음부터 끝까지 한 번 수행하세요. 막히는 단계가 어느 부의 내용인지 기록하세요.
6. 6장 체크리스트를 인쇄해 연습 프로젝트의 설정과 대조하고, 비어 있는 항목을 채우세요.

### 전체 종합 퀴즈

1. GitHub의 Pull Request, Organization, Actions는 GitLab에서 각각 무엇인가요? <sub>(답: Merge Request, Group, CI/CD)</sub>
2. Developer가 `main`에 직접 push하면 거절되는 이유는? <sub>(답: 기본 브랜치는 자동으로 Protected branch이고 기본 설정이 Maintainers만 push 가능)</sub>
3. 이슈를 MR 병합과 함께 자동으로 닫으려면 MR 설명이나 커밋 메시지에 무엇을 적나요? <sub>(답: `Closes #번호` 등 종료 키워드 + 이슈 번호)</sub>
4. Free 요금제에서 MR 승인(Approve)은 병합을 막나요? <sub>(답: 아니요. 선택 사항이며 기록만. 필수 승인 규칙은 Premium)</sub>
5. 파이프라인에서 같은 stage의 job들은 어떻게 실행되나요? 다음 stage는 언제 시작하나요? <sub>(답: 병렬. 앞 stage의 job이 모두 성공한 뒤)</sub>
6. job이 `npm: command not found`로 실패했습니다. 가장 흔한 원인은? <sub>(답: `image:`를 지정하지 않아 기본 이미지 `ruby:3.1`에서 실행됨)</sub>
7. `artifacts`와 `cache`의 목적 차이는? <sub>(답: artifacts는 다음 stage로 결과물 전달, cache는 파이프라인 간 의존성 재사용으로 속도 향상)</sub>
8. Protected 변수를 만들었는데 기능 브랜치 파이프라인에서 값이 비어 있습니다. 왜일까요? <sub>(답: Protected 변수는 보호된 브랜치·태그의 파이프라인에만 주입됨. 정상 동작)</sub>
9. 파이프라인에서 컨테이너 레지스트리에 로그인할 때 별도 시크릿이 필요한가요? <sub>(답: 아니요. `CI_JOB_TOKEN`(= `CI_REGISTRY_USER`/`CI_REGISTRY_PASSWORD`)으로 로그인)</sub>
10. API 키를 실수로 커밋하고 push했습니다. 첫 번째로 할 일은? <sub>(답: 그 키를 즉시 폐기하고 재발급. 이력 정리는 그다음)</sub>
11. `id_tokens`로 클라우드에 인증하는 방식의 장점은? <sub>(답: 장기 비밀 키를 어디에도 저장하지 않음. GitLab이 서명한 JWT로 단기 자격을 받음)</sub>
12. `main` 병합은 스테이징 자동 배포, 프로덕션은 언제 어떻게 배포하는 것이 이 강의의 권장안인가요? <sub>(답: `v*` 태그 push → 태그 파이프라인 → `when: manual` job을 사람이 실행)</sub>

---
---

# 부록

## A. 자주 만나는 문제와 해결법

| 증상 / 메시지 | 원인 | 해결 |
|---|---|---|
| `remote: You are not allowed to push code to protected branches on this project` | 보호 브랜치(`main`)에 직접 push | 브랜치를 만들어 push하고 MR로 병합 (2부 6장) |
| `refusing to merge unrelated histories` | 웹에서 README로 초기화한 프로젝트에 로컬 저장소를 push | 빈 프로젝트로 다시 만들거나 `git pull origin main --allow-unrelated-histories` |
| `Permission denied (publickey)` | SSH 키 미등록 | 0부 2장. `ssh -T git@gitlab.com`으로 확인 |
| `remote: HTTP Basic: Access denied` / `Authentication failed` | HTTPS에 계정 비밀번호 사용(2FA 켜짐) | Personal access token 사용 또는 SSH로 전환 |
| MR 병합 버튼이 회색: "Merge blocked: pipeline must succeed" | Pipelines must succeed가 켜져 있는데 파이프라인 실패 또는 없음 | 실패 원인 수정. 파이프라인이 없는 프로젝트면 설정 해제 또는 "Skipped pipelines are considered successful" |
| "Merge blocked: all threads must be resolved" | 미해결 스레드 | 스레드마다 Resolve thread 체크 |
| MR이 Draft라 병합 불가 | 제목 `Draft:` | Mark as ready 또는 `/ready` |
| 위젯에 "Rebase" 버튼만 보이고 병합 불가 | Semi-linear/Fast-forward 방식에서 `main`이 앞서감 | Rebase 버튼 클릭 (또는 로컬에서 rebase 후 push) |
| "Another open merge request already exists for this source branch" | 브랜치당 열린 MR은 하나 | 기존 MR을 쓰거나 닫기 |
| 파이프라인이 안 생김 (커밋했는데 Pipelines가 비어 있음) | `.gitlab-ci.yml` 이름·위치 오류, YAML 문법 오류, `workflow:rules`가 막음 | 파일명·루트 위치 확인, **Pipeline editor > Validate**, rules 검토 |
| "This job is stuck because you don't have any active runners" / `pending` 무한 대기 | Runner 없음, 태그 불일치, 인스턴스 Runner 꺼짐 | Settings > CI/CD > Runners 확인. `tags:` 제거 또는 Runner에 Run untagged 켬 |
| `yaml invalid` / "Found errors in your .gitlab-ci.yml" | 들여쓰기(탭 사용, 칸 수), `stages`에 없는 stage 사용, `script` 누락 | Pipeline editor에서 빨간 밑줄 확인. 공백 2칸 |
| job 실패: `command not found: npm` (또는 python, java) | `image:` 미지정 → 기본 `ruby:3.1` | `default: image: node:20` 등 지정 |
| 변수가 비어 있음 (`$SECRET`이 빈 문자열) | Protected 변수인데 보호되지 않은 브랜치, Environment scope 불일치, 이름 오타 | 브랜치 보호 확인, scope를 All로 테스트, `env \| sort`로 실제 이름 확인 |
| "This variable value does not meet the masking requirements" | 8자 미만, 여러 줄, 공백 포함 | 값 조건 충족 또는 File 타입 사용 |
| 다음 stage에서 빌드 파일이 없음 | `artifacts: paths` 미설정, 경로 오타, 앞 job 실패, `needs`로 연결되지 않은 job | artifacts 설정 확인. 경로는 `$CI_PROJECT_DIR` 기준 |
| 캐시가 복원되지 않음 | key 불일치, 다른 Runner, 보호/비보호 브랜치 간 캐시 분리 | `cache: key: files:` 사용. 캐시는 "있으면 좋은 것"으로 설계 |
| `Cannot connect to the Docker daemon at unix:///var/run/docker.sock` | dind 서비스 누락 또는 Runner가 privileged 아님 | `services: [docker:27-dind]` + `DOCKER_TLS_CERTDIR` 변수. 회사 Runner면 privileged 요청, 대안 Buildah |
| 다른 프로젝트 clone 시 404 / 인증 실패 (CI_JOB_TOKEN) | 대상 프로젝트가 job 토큰 접근을 허용하지 않음 | 대상 프로젝트 Settings > CI/CD > Job token permissions에 이 프로젝트 추가 |
| "Insufficient compute minutes" / 파이프라인이 실행되지 않고 경고 | 월 400분 소진 (Free) | 다음 달 대기, 컴퓨팅 구매, 또는 내 Runner 등록(4부 3장) |
| push가 거절되며 "Secret detected" 안내 [Ultimate] | Secret push protection이 시크릿 패턴 발견 | 해당 값을 제거하고 **폐기·재발급**. 오탐이 확실할 때만 `-o secret_push_protection.skip_all` |
| fork에서 온 MR의 파이프라인에 변수가 없음 | 보안상 fork MR에는 프로젝트 변수 미주입 | 정상. Maintainer가 `.gitlab-ci.yml` 변경을 리뷰한 뒤 프로젝트 파이프라인으로 실행 |
| 이슈가 병합 후 닫히지 않음 | 종료 키워드 없음, 기본 브랜치가 아닌 곳에 병합, 자동 종료 설정 꺼짐 | `Closes #n` 확인, Settings > Repository > Branch defaults의 Auto-close 확인 |
| 메뉴가 문서와 다름 | GitLab 버전 차이 | 상단 **Search or go to**에 기능 이름 입력. Help > About GitLab에서 버전 확인 |

## B. 용어 사전

| 용어 | 뜻 | 본문 |
|---|---|---|
| **GitLab.com / Self-Managed** | GitLab사가 운영하는 SaaS / 회사 서버에 설치한 GitLab | 1부 1장 |
| **Free / Premium / Ultimate** | 요금제. 협업 기본 / 통제(승인 규칙 등) / 보안·거버넌스 | 1부 1장 |
| **네임스페이스 (Namespace)** | URL 첫 부분. 사용자 또는 그룹 | 1부 3장 |
| **그룹 / 서브그룹** | 프로젝트를 묶는 단위. 멤버·라벨·변수 상속 | 1부 3장 |
| **프로젝트 (Project)** | 저장소 + 이슈 + MR + 파이프라인 + 위키 + 설정 | 1부 3장 |
| **가시성 (Visibility)** | Private / Internal / Public | 1부 4장 |
| **역할 (Role)** | Guest < Planner < Reporter < Developer < Maintainer < Owner | 1부 5장 |
| **Web IDE** | 브라우저 안의 VS Code | 1부 4장 |
| **To-Do List** | 내가 처리할 항목 자동 목록 (`Shift+T`) | 1부 2장 |
| **이슈 (Issue) / Work item** | 할 일 카드. 최신 버전에서는 Work items의 한 종류 | 2부 1장 |
| **라벨 / Scoped label** | 분류 태그 / `key::value` 상호 배타 라벨 [Premium] | 2부 2장 |
| **마일스톤 (Milestone)** | 기한이 있는 이슈 묶음 | 2부 2장 |
| **이슈 보드 (Issue board)** | 라벨 기반 칸반 | 2부 3장 |
| **Quick action** | 코멘트의 `/assign`, `/label`, `/close` 같은 슬래시 명령 | 2부 1장 |
| **종료 키워드 (Closing pattern)** | `Closes #n` 등. 병합 시 이슈 자동 종료 | 2부 4장 |
| **설명 템플릿 (Description template)** | `.gitlab/issue_templates/`, `merge_request_templates/` | 2부 5장 |
| **보호 브랜치 (Protected branch)** | push·병합 권한을 역할로 제한한 브랜치. `main`은 기본 보호 | 2부 6장 |
| **머지 리퀘스트 (MR)** | 병합 요청 + 리뷰 + 검사 + 승인의 작업 공간. GitHub의 PR | 3부 1장 |
| **Draft** | 병합이 막힌 작업 중 MR | 3부 2장 |
| **병합 위젯 (Merge widget)** | MR Overview 상단의 상태·병합 박스 | 3부 3장 |
| **스레드 (Thread) / Resolve** | 코멘트 토론 / 해결 표시 | 3부 4장 |
| **Suggestion** | 코드 변경을 제안하고 버튼으로 적용 | 3부 4장 |
| **승인 (Approval) / 승인 규칙** | Approve 기록 / 필수 승인 수·승인자 규칙 [Premium] | 3부 5장 |
| **CODEOWNERS** | 파일별 담당자 파일 [Premium] | 3부 5장 |
| **병합 방식 (Merge method)** | Merge commit / Semi-linear / Fast-forward | 3부 6장 |
| **스쿼시 (Squash)** | 병합 시 커밋을 하나로 | 3부 6장 |
| **Set to auto-merge** | 조건 충족 시 자동 병합 예약 | 3부 6장 |
| **Merge checks** | Pipelines must succeed, All threads must be resolved | 3부 6장 |
| **CI / CD** | 지속적 통합 / 지속적 배포 | 4부 1장 |
| **파이프라인 / 스테이지 / 잡** | 실행 전체 / 단계 / 명령 묶음 | 4부 1장 |
| **`.gitlab-ci.yml`** | 파이프라인 정의 파일. 저장소 루트 | 4부 2장 |
| **Runner / Executor** | job 실행 프로그램 / 실행 방식(docker, shell) | 4부 3장 |
| **Instance / Group / Project runner** | Runner의 공유 범위 | 4부 3장 |
| **compute minutes** | GitLab.com 공유 Runner 사용량 단위. Free 월 400분 | 4부 3장 |
| **Pipeline editor / CI Lint** | `.gitlab-ci.yml` 편집기 / 문법·시뮬레이션 검사 | 4부 4장 |
| **`rules` / `workflow:rules`** | job 생성 조건 / 파이프라인 생성 조건 | 4부 5장 |
| **artifacts / cache** | 결과물 전달 / 의존성 재사용 | 4부 5장 |
| **`needs`** | stage를 넘는 job 의존 관계(DAG) | 4부 5장 |
| **`include` / `extends` / 숨은 job** | 재사용 도구 | 4부 5장 |
| **미리 정의 변수 (Predefined variable)** | `CI_COMMIT_BRANCH` 등 GitLab이 주입하는 변수 | 4부 4장 |
| **CI/CD 변수** | Settings > CI/CD > Variables의 키·값 | 5부 2장 |
| **Protected / Masked / Hidden** | 보호 브랜치 전용 / 로그 마스킹 / UI에서도 숨김 | 5부 3장 |
| **File 타입 변수** | 값을 파일로 저장하고 경로를 넘김 | 5부 2장 |
| **`CI_JOB_TOKEN`** | job 동안만 유효한 자동 토큰 | 5부 4장 |
| **Access token / Deploy token / Deploy key** | 봇 토큰 / pull·레지스트리 전용 / SSH 키 등록 | 5부 4장 |
| **OIDC / `id_tokens`** | GitLab이 서명한 JWT로 외부 서비스에 키 없이 인증 | 5부 5장 |
| **`secrets:`** | 외부 시크릿 관리자에서 값 가져오기 [Premium] | 5부 5장 |
| **Secret Detection / Secret push protection** | 파이프라인 스캐너 [Free] / push 시 차단 [Ultimate] | 5부 6장 |
| **Environment / Review app** | 배포 목적지 / MR별 임시 환경 | 6부 1장 |
| **Protected environment** | 배포 권한·승인이 필요한 환경 [Premium] | 6부 1장 |
| **Container Registry** | 프로젝트 내장 이미지 저장소 | 6부 2장 |
| **dind (Docker-in-Docker)** | job 컨테이너 안에서 Docker 데몬을 서비스로 띄우는 방식 | 6부 2장 |
| **Release / 태그** | 릴리스 노트·자산이 붙은 태그 / 커밋 이름표 | 6부 3장 |
| **GitLab Flow** | main + 기능 브랜치 + 환경(또는 릴리스) 브랜치 전략 | 6부 4장 |
| **glab** | GitLab 공식 CLI | 0부 2장 |

## C. 치트시트: 메뉴 경로와 .gitlab-ci.yml

### 자주 가는 메뉴

| 하고 싶은 일 | 경로 |
|---|---|
| 프로젝트·그룹 만들기 | 상단 **`+`** |
| 프로젝트로 이동 | **Search or go to** (`/`) |
| 내 할 일 | 상단 **To-Do** (`Shift+T`) |
| 멤버 초대 | **Manage > Members > Invite members** |
| 라벨 만들기 | **Manage > Labels** |
| 이슈 / 보드 / 마일스톤 | **Plan > Issues(Work items) / Issue boards / Milestones** |
| MR 목록·생성 | **Code > Merge requests** |
| 브랜치·태그 | **Code > Branches / Tags** |
| 파이프라인·job | **Build > Pipelines / Jobs** |
| 파이프라인 편집·검증 | **Build > Pipeline editor** |
| 파이프라인 예약 | **Build > Pipeline schedules** |
| 릴리스 / 이미지 | **Deploy > Releases / Container Registry** |
| 배포 환경 | **Operate > Environments** |
| 보안 스캐너 켜기 | **Secure > Security configuration** |
| 가시성·기능 켜기/끄기 | **Settings > General** |
| 브랜치·태그 보호, 기본 브랜치, Deploy tokens/keys | **Settings > Repository** |
| 병합 방식·스쿼시·Merge checks·승인 | **Settings > Merge requests** |
| Runner·변수·Job token 권한 | **Settings > CI/CD** |
| 봇 토큰 | **Settings > Access tokens** |
| SSH 키·PAT·알림 | **아바타 > Edit profile / Preferences** |

### Quick actions (이슈·MR 코멘트)

`/assign @user` · `/assign_reviewer @user` · `/label ~bug` · `/unlabel ~bug` · `/milestone %v1.0` · `/due 2026-09-30` · `/draft` · `/ready` · `/approve` · `/merge` · `/rebase` · `/close` · `/reopen` · `/estimate 2h` · `/spend 1h`

### .gitlab-ci.yml 뼈대

```yaml
stages: [test, build, deploy]

default:
  image: node:20
  cache:
    key: { files: [package-lock.json] }
    paths: [node_modules/]

workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH && $CI_OPEN_MERGE_REQUESTS
      when: never
    - if: $CI_COMMIT_BRANCH
    - if: $CI_COMMIT_TAG

include:
  - template: Jobs/Secret-Detection.gitlab-ci.yml

test:
  stage: test
  script: [npm ci, npm test]
  artifacts: { when: always, reports: { junit: junit.xml } }

build:
  stage: build
  script: [npm ci, npm run build]
  artifacts: { paths: [dist/], expire_in: 1 week }

deploy-staging:
  stage: deploy
  script: ./deploy.sh staging
  environment: { name: staging, url: https://staging.example.com }
  rules: [{ if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH }]

deploy-production:
  stage: deploy
  script: ./deploy.sh production
  environment: { name: production, url: https://www.example.com }
  rules: [{ if: $CI_COMMIT_TAG, when: manual }]
```

### 키워드 요약

| 키워드 | 한 줄 |
|---|---|
| `stages` | stage 순서 |
| `default` | 공통 기본값 (`image`, `before_script`, `cache`, `tags`, `retry`…) |
| `image` / `services` | 실행 컨테이너 / 보조 컨테이너(DB, dind) |
| `script` / `before_script` / `after_script` | 실행 명령 |
| `rules` (`if`, `changes`, `exists`, `when`, `allow_failure`) | job 생성 조건. `only/except`는 폐기 |
| `workflow: rules` | 파이프라인 생성 조건 |
| `needs` | 의존 job만 기다림 |
| `artifacts` (`paths`, `expire_in`, `reports`, `when`) | 결과물 |
| `cache` (`key`, `paths`) | 재사용 |
| `variables` | 비밀 아닌 변수 |
| `environment` (`name`, `url`, `on_stop`, `action`) | 배포 환경 |
| `when: manual` | 수동 실행 |
| `include` (`local`, `project`, `remote`, `template`) / `extends` | 재사용 |
| `id_tokens` / `secrets` [P] | OIDC / 외부 시크릿 |
| `release` | 릴리스 생성 |
| `tags` / `retry` / `timeout` / `parallel` | Runner 선택 / 재시도 / 제한 시간 / 병렬 |

### 자주 쓰는 미리 정의 변수

`CI_COMMIT_BRANCH` · `CI_COMMIT_TAG` · `CI_COMMIT_SHA` · `CI_COMMIT_SHORT_SHA` · `CI_COMMIT_REF_SLUG` · `CI_DEFAULT_BRANCH` · `CI_PIPELINE_SOURCE` · `CI_MERGE_REQUEST_IID` · `CI_PROJECT_DIR` · `CI_PROJECT_PATH` · `CI_REGISTRY` · `CI_REGISTRY_IMAGE` · `CI_REGISTRY_USER` · `CI_REGISTRY_PASSWORD` · `CI_JOB_TOKEN` · `CI_ENVIRONMENT_NAME` · `GITLAB_USER_LOGIN`

## D. 추천 학습 자료: 영상 강의와 공식 자료

이 강의를 만들면서 2026년 9월 기준으로 조사한 자료입니다. 길이·업데이트 시점은 각 페이지에 적힌 값이고, 링크는 모두 접속을 확인했습니다. 유료 강의의 가격은 자주 바뀌어 적지 않았습니다.

### 이 강의 다음에 볼 영상 (추천 순서)

| 순서 | 강의 | 제작자 · 플랫폼 | 길이 | 언어 | 왜 이것부터 |
|---|---|---|---|---|---|
| 1 | [GitLab for Everyone: Your First CI/CD Pipeline Explained](https://www.youtube.com/watch?v=IV5MQUEUx44) | GitLab 공식 · YouTube | 10분 | 영어 | 4부 내용을 최신 화면으로 10분에 복습. 2026-03 제작 |
| 2 | [GitLab CI CD Tutorial for Beginners \[Crash Course\]](https://www.youtube.com/watch?v=qP8kir2GUgo) | TechWorld with Nana · YouTube | 1시간 9분 | 영어 | Docker 이미지 빌드·푸시와 **변수로 자격증명 관리**를 실제 앱으로. 4·5·6부의 실전판 |
| 3 | [DevOps with GitLab CI Course – Build Pipelines and Deploy to AWS](https://www.youtube.com/watch?v=PGyhBwLyK2U) | Valentin Despa · freeCodeCamp | 4시간 57분 | 영어 | 첫 파이프라인부터 AWS 배포까지 한 흐름. 무료 강의 중 가장 체계적 |
| 4 | [Learning GitLab](https://www.linkedin.com/learning/learning-gitlab-14539757) | Josh Samuelson · LinkedIn Learning | 1시간 8분 | 영어 | 1~3부(프로젝트·브랜치·**MR 생성과 리뷰**·이슈·마일스톤)를 화면 중심으로. 2025-05 |
| 5 | [Continuous Integration and Continuous Delivery with GitLab](https://www.linkedin.com/learning/continuous-integration-and-continuous-delivery-with-gitlab-24596289) | Josh Samuelson · LinkedIn Learning | 1시간 33분 | 영어 | Environments와 **환경 변수**, 프로덕션 릴리스. 6부의 영상판. 2025-04 |
| 6 | [GitLab CI/CD: Pipelines, CI/CD and DevOps for Beginners](https://www.udemy.com/course/gitlab-ci-pipelines-ci-cd-and-devops-for-beginners/) | Valentin Despa · Udemy | 13시간 54분 | 영어 | 3번의 확장판. MR 워크플로, JUnit 리포트, environments, AWS·ECS 배포, 성능 최적화까지. 2026-05 업데이트 |

### 그 밖의 영상

| 강의 | 제작자 · 플랫폼 | 길이 | 언어 | 내용 |
|---|---|---|---|---|
| [GitLab Basics in 30 Minutes](https://www.youtube.com/playlist?list=PL05JrBw4t0Kpvgm6W6r7bK_83PmUMegt1) | GitLab Unfiltered · YouTube | 3편 약 20분 | 영어 | 이슈·보드 / 브랜치·MR / CI 입문. 2020년 화면(v13) |
| [GitLab CI/CD Masterclass for Beginners (2026 Edition)](https://www.youtube.com/watch?v=ptjmtckAIno) | TestMu AI · YouTube | 2시간 27분 | 영어 | Git vs GitLab, UI, 브랜칭 전략, YAML, artifacts, 변수 설정 |
| [GitLab Beginner Tutorial](https://www.youtube.com/playlist?list=PLhW3qG5bs-L8YSnCiyQ-jD8XfHC2W1NL_) | Automation Step by Step · YouTube | 8편 | 영어 | 포크, SSH 키, **Runner 설치**(Mac·Windows). 2019 |
| [GitLab — A Complete Hands-On for CI/CD Pipelines & DevOps](https://www.udemy.com/course/gitlab-cicd-course/) | A to Z Mentors · Udemy | 7시간 55분 | 영어 | 첫 파이프라인, artifacts, 로컬 Runner, 변수, Python·Node 프로젝트 CI/CD |
| [CI/CD with GitLab: Automating DevOps Pipelines](https://www.coursera.org/learn/cicd-with-gitlab-automating-devops-pipelines) | Starweaver · Coursera | 4시간 | 영어 | CI/CD 기초, 테스트·빌드 자동화 + SAST, canary·feature flag 배포 전략 |
| [초보자를 위한 GitLab Project Management 필수 강의](https://www.inflearn.com/course/gitlab-project-management) | 투씨드 클라쓰 · 인프런 | 4시간 3분 | **한국어** | GitLab 구조, 프로젝트 관리, 이슈 트래킹, Issue Board. **2부의 심화판.** CI/CD는 다루지 않음. Premium 기준 |
| [빠르고 안전한 어플리케이션 배포 파이프라인(CI/CD) 만들기](https://www.inflearn.com/course/빠르고-안전한-어플리케이션-파이프라인) | 천강민 · 인프런 | 6시간 56분 | **한국어** | `.gitlab-ci.yml` 파이프라인 + 보안(Semgrep, Trivy, **Gitleaks**, Cosign) + GitOps. 5부 시크릿 탐지의 심화 |
| [AWS EKS와 GitLab CI/CD 기초 완벽 정복](https://www.inflearn.com/course/aws-eks-gitlab-ci-cd-j) | Meiko · 인프런 | 4시간 20분 | **한국어** | EKS 구성 후 GitLab CI/CD로 NestJS 배포, 알림 구축 |
| [\[SWTT\] GitLab CI/CD 사용법](https://www.youtube.com/watch?v=bCbBlBHchsk) | Software Tool Time (아주대) · YouTube | 16분 | **한국어** | GitLab CI/CD·Runner 이론과 Docker 실습 소개 |

> 조사하면서 확인한 점 하나. 영어권 강의는 CI/CD에 시간을 많이 쓰고, 한국어 유료 강의는 프로젝트 관리(투씨드) 또는 특정 클라우드 배포(EKS, DevSecOps)에 집중되어 있어 **"계정 → 이슈 → MR·승인 → 첫 파이프라인 → 변수·시크릿"을 한 흐름으로 다루는 한국어 입문 자료는 거의 없었습니다.** 이 강의가 그 빈자리를 채우도록 구성했습니다. 변수·시크릿을 독립 챕터로 둔 것도 다른 강의에서는 Docker 로그인이나 배포 시점에 잠깐 등장하는 데 그치기 때문입니다.

### GitLab 공식 학습 자료 (무료)

| 자료 | 형태 | 내용 |
|---|---|---|
| [GitLab University: GitLab Fundamentals Learning Path](https://university.gitlab.com/learning-paths/gitlab-fundamentals) | 자기주도 학습 경로, 약 3시간 35분 | Introduction to GitLab(내비게이션, DevSecOps 워크플로) → Introduction to CI/CD → GitLab Duo → Plan Stage → Security Scanners |
| [GitLab University: GitLab with Git Essentials](https://university.gitlab.com/courses/gitlab-with-git-essentials-s2) | 자기주도, 6시간 | 그룹·프로젝트·이슈 → 브랜치·병합 → CI/CD → SAST. Certified Git Associate 선수 과정 |
| [GitLab University: GitLab 101](https://university.gitlab.com/courses/gitlab101) | 자기주도, 1시간 | 용어, 이슈, MR 생성 |
| [GitLab University: GitLab CI Fundamentals Learning Path](https://university.gitlab.com/learning-paths/gitlab-ci-fundamentals-e4le) | 자기주도, 약 3시간 | CI/CD 입문 → Runner 이해 → 파이프라인 효율 → 복잡한 파이프라인 → 레지스트리 |
| [GitLab Certified Git Associate](https://university.gitlab.com/courses/gitlab-with-git-essentials-certification-exam) | 인증 시험 (유료, $150) | 조직 구조·Git 명령·CI/CD·SSH·코드 리뷰·보안 스캐닝. 이 강의 범위와 거의 일치 |
| [docs.gitlab.com Tutorials](https://docs.gitlab.com/tutorials/) | 문서 튜토리얼 허브 | Find your way around → Learn Git → Plan and track → Build your application → Secure → Deploy and release |
| [Tutorial: Navigate the GitLab interface](https://docs.gitlab.com/tutorials/left_sidebar/) | 문서 튜토리얼 | 1부 2장의 원본 |
| [Tutorial: Create and run your first GitLab CI/CD pipeline](https://docs.gitlab.com/ci/quick_start/) | 문서 튜토리얼 | 4부 2장의 원본 |
| [Get started with GitLab](https://docs.gitlab.com/user/get_started/) | 개념 가이드 | 전체 그림 |

### 한국어 문서

| 자료 | 제공 | 내용 |
|---|---|---|
| [GitLab 한국어 문서](https://docs.infograb.net/docs/gitlab/) | 인포그랩 (GitLab 파트너) | 공식 문서 번역(v19.3 기준). 튜토리얼 21편, 사용 가이드 |
| [GitLab CI Workshop](https://workshop.infograb.io/gitlab-ci/) | 인포그랩 | CI/CD 개념 → 첫 `.gitlab-ci.yml` → Spring Boot 테스트 stage → Docker 이미지 빌드 |
| [GitLab CI/CD 파이프라인 기능 소개](https://insight.infograb.net/blog/2021/04/08/gitlab-cicd-pipeline/) | 인포그랩 블로그 | 파이프라인 단계(검증·패키지·보안·배포) 개관 |
| [GitLab 기반시스템을 이용한 Workflow 가이드](http://developer.gaeasoft.co.kr/development-guide/workflow/gitlab-workflow-guide/) | 지어소프트 | 그룹 → 멤버 → 프로젝트 → 마일스톤 → 라벨 → 이슈 → 브랜치 규칙. 6부 5장과 같은 흐름 |

## E. 다음 단계

| 다음 주제 | 무엇 | 이 강의와의 연결 |
|---|---|---|
| **Merge request pipelines 심화, Merged results, Merge trains** [Premium] | MR을 `main`과 합친 결과로 테스트, 병합 대기열 | 3·4부. 팀이 커져 병합 충돌·경합이 잦아질 때 |
| **CI/CD Components와 카탈로그** | `include: component:`로 버전 관리되는 재사용 조각 | 4부 5장 `include`의 다음 |
| **GitLab Pages** | 정적 사이트를 파이프라인으로 배포 | 6부. 문서 사이트·포트폴리오 |
| **Kubernetes 배포: GitLab agent for Kubernetes, Flux(GitOps)** | 클러스터에 선언적으로 배포 | 6부 2장 이미지 빌드의 다음. 리눅스 심화 로드맵의 Docker·K8s 단계와 연결 |
| **보안 스캐너 세트** | SAST, DAST, Dependency Scanning, Container Scanning [상당수 Ultimate] | 5부 6장 Secret Detection처럼 템플릿 include |
| **Auto DevOps** | 설정 없이 빌드·테스트·배포하는 자동 파이프라인 | 4부 개념 이해 후 "GitLab이 대신 짜 준 파이프라인" 읽기 |
| **API와 Webhooks** | 자동화·외부 연동 (`glab api`, 프로젝트 Settings > Webhooks) | 이슈·MR 이벤트를 Slack·사내 시스템으로 |
| **Self-Managed 관리 기초** | Admin Area, 인스턴스 Runner, 백업, 업그레이드 | 회사 GitLab을 운영해야 할 때 |
| **GitLab Duo** | AI 코드 제안·MR 요약·취약점 설명 | 공식 학습 경로에 포함된 최신 영역 |

---

## 참고 자료 및 출처

### GitLab 공식 문서 (본문 근거)

- [Tutorial: Navigate the GitLab interface](https://docs.gitlab.com/tutorials/left_sidebar/) · [Search](https://docs.gitlab.com/user/search/) · [To-Do List](https://docs.gitlab.com/user/todos/) · [Notifications](https://docs.gitlab.com/user/profile/notifications/)
- [Namespaces](https://docs.gitlab.com/user/namespace/) · [Groups](https://docs.gitlab.com/user/group/) · [Subgroups](https://docs.gitlab.com/user/group/subgroups/) · [Projects](https://docs.gitlab.com/user/project/) · [Project visibility](https://docs.gitlab.com/user/public_access/) · [Forking workflow](https://docs.gitlab.com/user/project/repository/forking_workflow/)
- [Roles and permissions](https://docs.gitlab.com/user/permissions/) · [Project members](https://docs.gitlab.com/user/project/members/) · [Free user limit](https://docs.gitlab.com/user/free_user_limit/) · [Storage usage quotas](https://docs.gitlab.com/user/storage_usage_quotas/)
- [Issues](https://docs.gitlab.com/user/project/issues/) · [Labels](https://docs.gitlab.com/user/project/labels/) · [Milestones](https://docs.gitlab.com/user/project/milestones/) · [Issue boards](https://docs.gitlab.com/user/project/issue_board/) · [Managing issues (closing patterns)](https://docs.gitlab.com/user/project/issues/managing_issues/) · [Description templates](https://docs.gitlab.com/user/project/description_templates/)
- [Default branch](https://docs.gitlab.com/user/project/repository/branches/default/) · [Protected branches](https://docs.gitlab.com/user/project/repository/branches/protected/) · [Branch rules](https://docs.gitlab.com/user/project/repository/branches/branch_rules/) · [Protected tags](https://docs.gitlab.com/user/project/protected_tags/) · [Releases](https://docs.gitlab.com/user/project/releases/)
- [Merge requests](https://docs.gitlab.com/user/project/merge_requests/) · [Creating merge requests](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests/) · [Drafts](https://docs.gitlab.com/user/project/merge_requests/drafts/) · [Reviews](https://docs.gitlab.com/user/project/merge_requests/reviews/) · [Suggestions](https://docs.gitlab.com/user/project/merge_requests/reviews/suggestions/) · [Approvals](https://docs.gitlab.com/user/project/merge_requests/approvals/) · [Approval rules](https://docs.gitlab.com/user/project/merge_requests/approvals/rules/) · [Approval settings](https://docs.gitlab.com/user/project/merge_requests/approvals/settings/) · [Code Owners](https://docs.gitlab.com/user/project/codeowners/) · [Merge methods](https://docs.gitlab.com/user/project/merge_requests/methods/) · [Squash and merge](https://docs.gitlab.com/user/project/merge_requests/squash_and_merge/) · [Auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/) · [Conflicts](https://docs.gitlab.com/user/project/merge_requests/conflicts/) · [Revert](https://docs.gitlab.com/user/project/merge_requests/revert_changes/) · [Cherry-pick](https://docs.gitlab.com/user/project/merge_requests/cherry_pick_changes/)
- [CI/CD quick start](https://docs.gitlab.com/ci/quick_start/) · [Pipelines](https://docs.gitlab.com/ci/pipelines/) · [Jobs](https://docs.gitlab.com/ci/jobs/) · [Pipeline editor](https://docs.gitlab.com/ci/pipeline_editor/) · [CI/CD YAML syntax reference](https://docs.gitlab.com/ci/yaml/) · [Deprecated keywords](https://docs.gitlab.com/ci/yaml/deprecated_keywords/) · [Predefined variables](https://docs.gitlab.com/ci/variables/predefined_variables/) · [Pipeline types](https://docs.gitlab.com/ci/pipelines/pipeline_types/)
- [Runners](https://docs.gitlab.com/ci/runners/) · [Runner scope](https://docs.gitlab.com/ci/runners/runners_scope/) · [Hosted runners on Linux](https://docs.gitlab.com/ci/runners/hosted_runners/linux/) · [Executors](https://docs.gitlab.com/runner/executors/) · [Registering runners](https://docs.gitlab.com/runner/register/) · [Compute minutes](https://docs.gitlab.com/ci/pipelines/compute_minutes/)
- [CI/CD variables](https://docs.gitlab.com/ci/variables/) · [Using external secrets](https://docs.gitlab.com/ci/secrets/) · [ID token authentication](https://docs.gitlab.com/ci/secrets/id_token_authentication/) · [HashiCorp Vault](https://docs.gitlab.com/ci/secrets/hashicorp_vault/) · [AWS Secrets Manager](https://docs.gitlab.com/ci/secrets/aws_secrets_manager/) · [Token overview](https://docs.gitlab.com/security/tokens/) · [CI/CD job token](https://docs.gitlab.com/ci/jobs/ci_job_token/) · [Deploy tokens](https://docs.gitlab.com/user/project/deploy_tokens/) · [Deploy keys](https://docs.gitlab.com/user/project/deploy_keys/)
- [Secret detection](https://docs.gitlab.com/user/application_security/secret_detection/) · [Pipeline secret detection](https://docs.gitlab.com/user/application_security/secret_detection/pipeline/) · [Secret push protection](https://docs.gitlab.com/user/application_security/secret_detection/secret_push_protection/)
- [Environments](https://docs.gitlab.com/ci/environments/) · [Review apps](https://docs.gitlab.com/ci/review_apps/) · [Protected environments](https://docs.gitlab.com/ci/environments/protected_environments/) · [Deployment approvals](https://docs.gitlab.com/ci/environments/deployment_approvals/) · [Build and push images to the Container Registry](https://docs.gitlab.com/user/packages/container_registry/build_and_push_images/) · [Use Docker to build Docker images](https://docs.gitlab.com/ci/docker/using_docker_build/) · [Auto DevOps](https://docs.gitlab.com/topics/autodevops/)
- [What is GitLab Flow?](https://about.gitlab.com/topics/version-control/what-is-gitlab-flow/) · [glab CLI](https://gitlab.com/gitlab-org/cli)

### 이미지 출처

| 이미지 | 원본 | 저작자 | 라이선스 |
|---|---|---|---|
| GitLab 로고 | [GitLab logo.svg](https://commons.wikimedia.org/wiki/File:GitLab_logo.svg) (Wikimedia Commons) | GitLab B.V. | MIT |
| GitLab 화면·도식 51장 (`gitlab_*.png`: 사이드바·상단 바·멤버·이슈 보드·라벨·마일스톤·템플릿·브랜치 규칙·MR 화면·리뷰·승인·Code Owners·충돌·체리픽·릴리스·파이프라인·Runner·환경·Review app·Secret push protection) | [GitLab Docs](https://docs.gitlab.com) 각 문서 페이지의 스크린샷과 도식 | GitLab B.V. | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (gitlab-org/gitlab 저장소 LICENSE: `doc/` 하위 콘텐츠) |

GitLab 문서의 스크린샷은 문서가 작성된 버전(파일명의 `v16_0`, `v17_9`, `v18_11` 등)의 화면입니다. 여러분의 GitLab 화면과 세부 배치가 조금 다를 수 있습니다.

> 본 자료는 [Git 기초 강의](Git_기초_강의.md)의 후속으로, GitLab 공식 문서(2026-09-06 기준 GitLab 18~19)와 위 학습 자료 조사를 바탕으로 초보자 학습용으로 작성한 것입니다. 요금제·한도·기본값(Masked 기본 18.3, Expand variable reference 기본 해제 18.6, Hidden 변수 17.6, Planner 역할 17.7, Secret push protection 17.5, AWS Secrets Manager 18.3 등)은 작성 시점 문서의 값이며 이후 바뀔 수 있습니다.
