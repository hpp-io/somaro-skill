# somaro free

An agent skill that puts a small web app on the internet with [somaro](https://somaro.ai/?utm_source=claude-directory). Your agent uploads the app's folder and gives you back an address anyone can open, like `https://guestbook.somaro.dev`.

- **One sign-in, no card.** Sign in once with Google or your email before the first deploy. That login is what keeps your apps; there is no password to make.
- **Static sites and apps with a server.** HTML, CSS and images, or Node, Python, Go or a Dockerfile.
- **Your data stays.** An app with a server keeps what it writes under `/workspace`, SQLite included, across updates and sleep. It is backed up off the server every hour.
- **Visitor sign-in.** Visitors can sign in with Google, with nothing for you to register.
- **Sleep and wake.** An app with no visitors sleeps, and wakes on the next visit.

Because you sign in before the first deploy, your apps are not removed after a day, as apps without a sign-in are. You or your agent can remove one at any time. This plugin pays for nothing; plans are at [somaro.ai](https://somaro.ai).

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

## Links

[somaro.ai](https://somaro.ai/?utm_source=claude-directory) · [Guides](https://somaro.ai/guides/) · [Privacy](https://somaro.ai/privacy) · [Terms](https://somaro.ai/terms) · hello@somaro.ai

somaro is run by Blocko Inc. and the HPP team.
