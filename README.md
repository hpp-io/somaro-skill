# somaro skill

[한국어](#한국어)

An agent skill that puts a small web app on the internet with [somaro](https://somaro.ai/?utm_source=github). Your coding agent (Claude Code, Codex and others that read agent skills) uploads the app's folder and gives you back an address anyone can open, like `https://guestbook.somaro.dev`.

- **One sign-in, no card.** Sign in once with Google or your email before the first deploy. That login is what keeps your apps; there is no password to make.
- **Static sites and apps with a server.** HTML, CSS and images, or Node, Python, Go or a Dockerfile.
- **Your data stays.** An app with a server keeps what it writes under `/workspace`, SQLite included, across updates and sleep. It is backed up off the server every hour.
- **Visitor sign-in.** Visitors can sign in with Google, with nothing for you to register.
- **Sleep and wake.** An app with no visitors sleeps, and wakes on the next visit.

Because you sign in before the first deploy, your apps are not removed after a day, as apps without a sign-in are. You or your agent can remove one at any time.

## Install

With the `skills` CLI:

    npx skills add hpp-io/somaro-skill

In Claude Code:

    claude plugin marketplace add hpp-io/somaro-skill
    claude plugin install somaro@somaro

That is **somaro free**, the plugin in Claude's directory: you sign in once before the first deploy, and it pays for nothing. **somaro plus** is the whole guide, with no sign-up, the somaro CLI, links, files and plans:

    claude plugin install somaro-plus@somaro

In the Codex CLI:

    codex plugin marketplace add hpp-io/somaro-skill
    codex plugin add somaro@somaro

Or with nothing installed, paste this line to your agent in the app's folder:

    read https://somaro.ai/skill.md and put this app up

## What this skill does on your machine

The skill is instructions only. It holds no scripts and no programs. Following it, your agent:

- **Runs** `curl` and `tar`, which macOS, Linux and Windows already have.
- **Sends** one archive of the app's folder to `https://somaro.ai`. `.git`, `node_modules` and `.env` are left out, and the server refuses an archive that holds a file named like a secret (`.env.local`, `*.pem`, `*.key`). The archive is sent for a proposal first; nothing is deployed until your agent confirms it.
- **Writes** a key file under `~/.somaro/` in your home folder. That file is your passport: the only key to your apps.
- **Sends** your email address to somaro when you sign in by giving it to your agent. With the sign-in link instead, your agent never sees it.

Your agent talks to `somaro.ai` and to your app's own address, or to the testnet `dev.somaro.ai` if you ask for it. The button in the verification mail opens in your browser, not in your agent.

## Good to know

- Anyone with the address can open your app, and it can show up in search results.
- The operator can see the files you upload, to find and take down apps that harm others.
- somaro adds a small "made with somaro" mark to the pages of a free app. A visitor can close it.
- Removing an app removes its data with it. Ask your agent for a copy of the database first.

## How this copy is kept

`plugins/somaro/skills/somaro/SKILL.md` is made from [somaro.ai/skill.md](https://somaro.ai/skill.md) once a day by a scheduled workflow (`.github/workflows/sync.yml`). The copy differs from it in a few places, and the workflow fails rather than write a copy without them: its opening asks the person to update the skill instead of reading the guide again; its deploy commands publish only once the person has signed in; and it is the free service, with no paying, no CLI and none of the sections that need one. Each change raises the plugin's version in `plugins/somaro/plugin.json` and `plugins/somaro/.claude-plugin/plugin.json`, so an update command or a store picks it up.

## Links

[somaro.ai](https://somaro.ai/?utm_source=github) · [Guides](https://guides.somaro.ai/?utm_source=github) · [skill.md](https://somaro.ai/skill.md) · [Manual](https://somaro.ai/manual) · [Privacy](https://somaro.ai/privacy) · [Terms](https://somaro.ai/terms) · hello@somaro.ai

somaro is run by Blocko Inc. and the HPP team.

## 한국어

Claude Code나 Codex로 만든 작은 웹앱을 [somaro](https://somaro.ai/?lang=ko&utm_source=github)에 올려 주는 에이전트 스킬이에요. 에이전트가 앱 폴더를 올리고, `https://guestbook.somaro.dev`처럼 누구나 열 수 있는 주소를 알려 드려요.

- **로그인 한 번, 카드 없음.** 처음 올리기 전에 Google이나 이메일로 한 번 로그인해요. 이 로그인이 있어야 올린 앱을 계속 둘 수 있고, 새로 만들 비밀번호는 없어요.
- **파일만 있는 사이트와 서버가 있는 앱.** HTML, CSS, 이미지, 또는 Node, Python, Go, Dockerfile을 올릴 수 있어요.
- **데이터가 남아요.** 서버가 있는 앱이 `/workspace`에 저장한 것은 SQLite까지 그대로 남고, 한 시간마다 서버 밖에 백업돼요.
- **방문자 로그인.** 따로 등록할 것 없이 방문자가 Google로 로그인할 수 있어요.
- **절전과 다시 시작.** 방문이 없는 앱은 쉬고 있다가, 누가 주소를 열면 다시 시작해요.

처음 올리기 전에 로그인하니, 로그인하지 않은 앱처럼 하루 뒤에 지워지지 않아요. 앱은 언제든 나나 에이전트가 지울 수 있어요.

### 설치

`skills` CLI로 설치해요.

    npx skills add hpp-io/somaro-skill

Claude Code에서는 이렇게 해요.

    claude plugin marketplace add hpp-io/somaro-skill
    claude plugin install somaro@somaro

이건 Claude 디렉터리에 있는 **somaro free**예요. 처음 올리기 전에 한 번 로그인하고, 결제 기능은 없어요. 가입 없이 쓰고 somaro CLI, 링크, 파일, 플랜까지 다 들어 있는 **somaro plus**는 이렇게 설치해요.

    claude plugin install somaro-plus@somaro

Codex CLI에서는 이렇게 해요.

    codex plugin marketplace add hpp-io/somaro-skill
    codex plugin add somaro@somaro

아무것도 설치하지 않으려면, 앱 폴더에서 에이전트에게 이 한 줄을 붙여 넣으세요.

    https://somaro.ai/skill.md 를 읽고 이 앱을 올려줘

### 이 스킬이 내 컴퓨터에서 하는 일

스킬에는 지시문만 있고, 스크립트나 프로그램은 들어 있지 않아요. 에이전트는 지시문에 따라 이렇게 해요.

- `curl`과 `tar`를 **실행해요**. macOS, Linux, Windows에 이미 있는 도구예요.
- 앱 폴더를 묶은 파일 하나를 `https://somaro.ai`로 **보내요**. `.git`, `node_modules`, `.env`는 빼고 보내요. 묶은 파일은 먼저 제안을 받으려고 전송되고, 에이전트가 확인하기 전에는 앱이 올라가지 않아요.
- 홈 폴더의 `~/.somaro/` 아래에 키 파일을 **만들어요**. 이 파일이 내 패스포트이고, 내 앱을 여는 하나뿐인 열쇠예요.
- 에이전트에게 이메일 주소를 알려 주고 로그인하면 그 주소를 somaro에 **보내요**. 로그인 링크로 하면 에이전트는 주소를 보지 않아요.

에이전트는 `somaro.ai`와 내 앱의 주소와 통신해요. 테스트넷을 쓰겠다고 하면 `dev.somaro.ai`와도 통신해요. 인증 메일의 버튼은 에이전트가 아니라 내 브라우저에서 열려요.

### 알아 두면 좋아요

- 주소를 아는 사람은 누구나 앱을 열 수 있고, 검색 결과에 나올 수도 있어요.
- 올린 파일은 운영자가 볼 수 있어요. 다른 사람에게 해가 되는 앱을 찾아 내리기 위해서예요.
- 무료 앱의 페이지에는 작은 "made with somaro" 표시가 붙어요. 방문자가 닫을 수 있어요.
- 앱을 내리면 데이터도 함께 지워져요. 먼저 에이전트에게 데이터베이스 사본을 받아 두세요.

더 자세한 안내는 [somaro guide](https://guides.somaro.ai/?utm_source=github)에 있어요. 궁금한 점이나 신고할 앱이 있다면 hello@somaro.ai로 알려 주세요.
