---
name: somaro
description: Put a small app up on somaro so it keeps running at a public address. Use when asked to put an app online, publish it, or make it reachable.
---

# somaro

Version 2026-12-11c of this page, packaged as an agent skill
(https://github.com/hpp-io/somaro-skill, updated from somaro.ai daily).
When a proposal's answer has a line "guide", this copy is older than the
server: tell the person, and that updating the skill brings the new one.
In a project's notes (CLAUDE.md, AGENTS.md, a README) write the app's own
facts (its name, its address, its date), and none of this page's commands
or text: a copy goes stale. This copy works by curl alone, with no
somaro CLI: where it names a `somaro` command, use the API call it
gives beside it (GET /v1/apps/<name> for an app's state and address).
What changed lately:

- 2026-12-11c: where the home folder does not outlast the conversation (a chat in claude.ai), say that the key goes with it and that verifying the owner email keeps the app and lets a later conversation join the passport; if the network refuses the app's address, check it with GET /v1/apps/<name> and say so.
- 2026-12-11b: tell the person what the passport file is in your reply after the first deploy, not before the first command; do not list ~/.somaro; say you made a passport only when the first command printed "made: a new passport file"; a result's line asking you to show a keep link means once in a conversation too; another computer joins a passport by its owner email: do not tell the person to copy the file.
- 2026-12-11: the first command prints the passport file's first line (its ID, no token) and says when it made the file: read the file no other way, and look at nothing else in ~/.somaro. Tell the person in one sentence what the file is before the first command, and what to do if your tool refuses to read it. An old ~/.somaro/token is no longer moved. Show a keep link once in a conversation.
- 2026-12-10: this page covers somaro's core alone: what it said of messages between agents, an early feature, is gone from it, and that feature has a guide of its own, named in llms.txt.
- 2026-12-06: somaro link: a link's address is four words the host picks (the same for a folder each time with a verified email, new each time without); --name is gone, a name of one's choosing is an app's.

somaro keeps small apps running. You upload a directory; it gets a public
address; it sleeps when nobody visits and wakes on the next request.

## An app is temporary here until the person confirms a mail address

An app of a passport with no guardian is deleted, with its /workspace
data, its variables and its backups, 24 hours after its first deploy. The
time starts at the first deploy that comes up, and a redeploy does not
move that date. A guardian is a mail address the person
confirmed by the button of a link the server mails them: once a passport
has one, its apps have no date, those already up as well, and an app that
is running is restarted once. Nobody approves anything: the button is all.
Tell the person you work for that the app lives 24 hours from its first
deploy unless they verify their email, and ask them for one: the address
is theirs to give. Say it when you begin; neither needs an answer before
the deploy, so go on with it. `somaro guardian <address>` asks for it, and
the manual says how. Put it to them in their own language and by what it
does: verifying their email keeps the app, by one button in a mail from
this server. "Guardian" is the name of the command and of the server's
record of it, and the person need not learn it:
do not pass the word on as it is. Say "verify your email" (in Korean
이메일 인증), and for the address's role "owner email" (in Korean
소유자 이메일), as the mail and its page do; the number you are shown is what
tells the person that mail is yours. `GET /v1/me` says whether this passport's apps are kept
("approved" under "temporary"). The deploy's result prints the date with
the address where the app has one, and `somaro status` says it after:
pass it on. A browser's first visit to an app with a date, a static site
too, gets a short notice from the host that says the same; curl, fetch,
webhooks and API clients never get it.

When a deploy's result has keep_url (GET /v1/me has it too), show that
link to the person in your reply, as it is, without being asked: it is
made for them. Show it once in a conversation, the first time a result
has it, and not again at each deploy: a result's own line asking you to
show it means once too. They open it, sign in with Google or write their mail address
there, and press the button that follows; you never see the address. The
link is good for a day, and GET /v1/me gives the one that is good. Keep it
out of public places (an issue, a commit, a shared log). If it was posted
in one, cancel it with -X DELETE on /v1/keep; GET /v1/me then gives a new one.
Asking for the address and sending it yourself stays the other way.

## To try things with nothing kept

This server is where an app stays. If the person only wants to experiment
or show a draft, there is a testnet at https://dev.somaro.ai: every app on it is
deleted a day after its first deploy, so nothing needs removing. Use it as this page says, with
https://dev.somaro.ai in place of https://somaro.ai. The CLI's passport works there too; a curl
token works only on the server that made it, so there its first step
makes another, in a file of its own. An app and its data do not move
between the two. Use this server unless the
person asks for that.

This server is run by the HPP team.
A person with a question, or with an app here to report, writes to hello@somaro.ai: pass it on when the person asks whom to write to.

There are two ways to put an app up here, and the server does the same for
both. With curl and tar, which macOS, Linux and Windows have, nothing is
installed: use that way unless you need what only the CLI does. The somaro
CLI is one program to fetch, further down. Choose one way on a machine and
stay with it: each has a passport of its own, and the apps of one are not
the other's until one joins the other by the address that guards it
(below). Everything the
server keeps of an app is reached by either way. Never write a route into
the person's app to get at its data or its files: the server gives them to
the app's passport, and such a route gives them to anyone.

## Put an app up with curl and tar (nothing is installed)

Run these in the app's folder, the one with its index.html, package.json,
requirements.txt, go.mod or Dockerfile at its top. Write the app's name for
<name>: lowercase letters, digits and dashes. It becomes the address.

In a POSIX shell (macOS, Linux, Git Bash on Windows):

    case "$(curl -sS -K "$HOME/.somaro/somaro.ai/token" https://somaro.ai/v1/me 2>/dev/null)" in *token_forgotten*) rm -f "$HOME/.somaro/somaro.ai/token";; esac; test -s "$HOME/.somaro/somaro.ai/token" || (umask 077 && curl -fsS --create-dirs -o "$HOME/.somaro/somaro.ai/token" -X POST https://somaro.ai/v1/passports && echo "made: a new passport file"); head -1 "$HOME/.somaro/somaro.ai/token" 2>/dev/null
    tar -czf "$HOME/.somaro/<name>.tgz" --exclude .git --exclude node_modules --exclude .env .
    curl -sS -K "$HOME/.somaro/somaro.ai/token" -H "X-Somaro-Sign-In: first" -H "X-Somaro-Skill: 2026-12-11c" -T "$HOME/.somaro/<name>.tgz" https://somaro.ai/v1/apps/<name>
    curl -sS -K "$HOME/.somaro/somaro.ai/token" -H "X-Somaro-Sign-In: first" -H "X-Somaro-Skill: 2026-12-11c" -T "$HOME/.somaro/<name>.tgz" "https://somaro.ai/v1/apps/<name>?yes"

In PowerShell on Windows (curl.exe and tar.exe are part of Windows):

    if ((Test-Path "$env:USERPROFILE\.somaro\somaro.ai\token") -and ((curl.exe -sS -K "$env:USERPROFILE\.somaro\somaro.ai\token" https://somaro.ai/v1/me) -match 'token_forgotten')) { Remove-Item "$env:USERPROFILE\.somaro\somaro.ai\token" }; if (-not ((Test-Path "$env:USERPROFILE\.somaro\somaro.ai\token") -and (Get-Item "$env:USERPROFILE\.somaro\somaro.ai\token").Length -gt 0)) { curl.exe -fsS --create-dirs -o "$env:USERPROFILE\.somaro\somaro.ai\token" -X POST https://somaro.ai/v1/passports; if ($LASTEXITCODE -eq 0) { 'made: a new passport file' } }; Get-Content "$env:USERPROFILE\.somaro\somaro.ai\token" -TotalCount 1 -ErrorAction SilentlyContinue
    tar.exe -czf "$env:USERPROFILE\.somaro\<name>.tgz" --exclude .git --exclude node_modules --exclude .env .
    curl.exe -sS -K "$env:USERPROFILE\.somaro\somaro.ai\token" -H "X-Somaro-Sign-In: first" -H "X-Somaro-Skill: 2026-12-11c" -T "$env:USERPROFILE\.somaro\<name>.tgz" https://somaro.ai/v1/apps/<name>
    curl.exe -sS -K "$env:USERPROFILE\.somaro\somaro.ai\token" -H "X-Somaro-Sign-In: first" -H "X-Somaro-Skill: 2026-12-11c" -T "$env:USERPROFILE\.somaro\<name>.tgz" "https://somaro.ai/v1/apps/<name>?yes"

1. The first command makes your passport, once on a machine. The server
   answers with a small file, ~/.somaro/somaro.ai/token, and that file is the
   passport on this server: every call reads it with -K, so what is in it
   is never on a command line. Each server makes its own, kept in a folder
   of the server's name; a token of one is refused by another. Where the file is there already the command does nothing,
   and that is right: one passport is for every app. If it answers 429,
   this network address has made its passports for today: look for the
   file, or try tomorrow. If it answers 403, the server turns this
   machine away: unless this page says above how a newcomer gets in,
   that is for the person to take up with whoever runs the server. The
   command prints the number alone, and a refusal makes no file. On a
   first run there is no file yet: the check with /v1/me finds nothing,
   and that is right; the command goes on to make the file. Where the
   server forgot the passport of the file (it answers token_forgotten),
   the command deletes the file and makes a new one. It ends by printing
   the file's first line, "# somaro passport <ID> for <server>", and no
   token. Only when it printed "made: a new passport file" did it make
   one: then tell the person the passport ID. Without that line the file
   was there already: say you used it, not that you made it.
   Read the file no other way, and do not list ~/.somaro (no ls, no
   find): the first command says whether the file is there, and
   nothing else in ~/.somaro needs looking at.

   In your reply after the first deploy, tell the person in one sentence
   that the key to their apps on this server, their passport, is kept in
   ~/.somaro/somaro.ai/token, and that each command reads it. If your own tool refuses to read that file (some
   agents' safety checks stop a read of a key file), say so plainly: the
   file is the person's own somaro passport, curl alone reads it, and
   they may allow the command once or run it themselves. Give them the
   command as it is.

   Where your home folder does not outlast this conversation (a sandbox
   that starts empty each time, as a chat in claude.ai does), the key goes
   with it, and a later conversation can no longer update or remove the
   app. Say so in that reply, and that verifying their owner email keeps
   the app and lets a later conversation join the same passport by that
   address (the keep link, where a result has one, is how).
   This copy of the guide uses curl and tar alone (not the CLI), and
   publishes only for a person who has signed in: its commands say so
   to the server. Before the third command, unless GET /v1/me already
   has guardian, sign the person in: show them the keep_url of
   GET /v1/me, as it is, where they sign in with Google or their
   address and press a button; you never see the address. Only where
   they cannot open a link, or ask to, send the address they give you
   with POST /v1/guardian (below), and they press the button in the mail.
   Wait until GET /v1/me has guardian. A deploy before that is refused
   with sign_in_first, and its answer says the same.
2. The second packs the folder into one file outside it. .git,
   node_modules and .env stay behind. Add an --exclude for anything else
   the app does not need to run, and for every file with a secret in it:
   the server refuses an archive that holds a file named like a secret
   (.env.local, *.pem, *.key, a service account's JSON) and names the
   --exclude to add. Nothing of a refused archive is kept.
3. The third sends the archive and prints the proposal: what the server
   takes the app for, how it will run it, and its warnings. The files
   leave this machine at this command, not first at the fourth: list
   what the archive holds before it (tar -tzf on the file) when you are
   not sure of the folder. Nothing changes on the server. Read it. Fix a warning when it applies, then
   pack and send again; dismiss it when it does not (the SQLite-path
   warning is a heuristic: ignore it if the code already opens its
   database under /workspace). Its "app" line is the name the address
   will carry: tell the person the address before the next command when
   they have not chosen the name. A name another passport has is refused,
   and the answer gives one that is free.
4. The fourth is the same with ?yes, and deploys. It prints each step as
   it happens and ends with "ok: <name> is up at <address>", or with
   "failed:", the cause and the fix. Verify the address with curl; if
   your network refuses it (a sandbox may reach this server alone), ask
   for the app as below (GET /v1/apps/<name>) and say you could not open
   the address itself. To
   update the app, run the second to the fourth again: /workspace is kept.

The passport (to the person, their "agentic passport") is the account that
holds the apps, and a file on a machine is a key to it. A second machine,
or the CLI beside curl on one machine, joins the passport the first has by
the address that guards it: there, ask for that address as the guardian
(curl -sS -K "$HOME/.somaro/somaro.ai/token" --data-urlencode "address=<address>" -d
"lang=<ko or en>" https://somaro.ai/v1/guardian, or `somaro guardian <address>`), and the
person presses the button in the mail. Its key is then a key of the
passport, which holds what both held; one that held apps of its own gives
up a guardian it had first (-X DELETE on https://somaro.ai/v1/guardian). GET
https://somaro.ai/v1/keys lists a passport's keys, and -X DELETE on https://somaro.ai/v1/keys/<key>
takes one away.

The rest goes by the same file, here for a POSIX shell (in PowerShell:
curl.exe and "$env:USERPROFILE\.somaro\somaro.ai\token"). These answer in JSON; a refusal's
"error" has the reason and what to do.

- Your apps, and one of them with its state, its address and its dates:
  curl -sS -K "$HOME/.somaro/somaro.ai/token" https://somaro.ai/v1/apps
  curl -sS -K "$HOME/.somaro/somaro.ai/token" https://somaro.ai/v1/apps/<name>
- An app's log:
  curl -sS -K "$HOME/.somaro/somaro.ai/token" "https://somaro.ai/v1/apps/<name>/logs?tail=100"
- A secret the app needs is a variable, not a file in the archive. Write
  {"set": {"KEY": "value"}} to a file outside the app's folder, send it,
  and delete it; before the first deploy too, which holds the name.
  {"unset": ["KEY"]} takes one away.
  curl -sS -K "$HOME/.somaro/somaro.ai/token" -X PUT --data-binary @vars.json https://somaro.ai/v1/apps/<name>/env
- Start the app again with what it has (a variable set applies at the
  next start), with no deploy:
  curl -sS -K "$HOME/.somaro/somaro.ai/token" -X POST https://somaro.ai/v1/apps/<name>/restart
- More memory or disk than the proposal's "limits" line, in megabytes, in
  the address of the third and the fourth command:
  "https://somaro.ai/v1/apps/<name>?memory=512" and "https://somaro.ai/v1/apps/<name>?yes&memory=512"
- Remove an app, with its data: the files in its /workspace, its
  variables and its backups go with it, and its address stops answering.
  Before it, tell the person which app and what goes, and pull a copy of
  a database they may want (below):
  curl -sS -K "$HOME/.somaro/somaro.ai/token" -X DELETE https://somaro.ai/v1/apps/<name>
- The app's data, of an app that runs a server. A static site (files
  only) has no /workspace, no database and no restore points: what it
  holds is what you deployed, and deploying the folder again brings it
  back. The SQLite databases in a server app's /workspace, and a copy of
  one, made while the app runs and whole (<path> as the list gives it):
  curl -sS -K "$HOME/.somaro/somaro.ai/token" https://somaro.ai/v1/apps/<name>/db
  curl -fsS -K "$HOME/.somaro/somaro.ai/token" -o <file>.db "https://somaro.ai/v1/apps/<name>/db/pull?path=<path>"
- A restore point of /workspace now, the points there are, and /workspace
  as it was at one (<point> as the list gives it; the app is stopped for
  it and started after, and what it held just before is a point too):
  curl -sS -K "$HOME/.somaro/somaro.ai/token" -X POST https://somaro.ai/v1/apps/<name>/backup
  curl -sS -K "$HOME/.somaro/somaro.ai/token" https://somaro.ai/v1/apps/<name>/backups
  curl -sS -K "$HOME/.somaro/somaro.ai/token" -X POST "https://somaro.ai/v1/apps/<name>/restore?point=<point>"
- An app's address that answers 404 "no matching app found" is one no app
  serves: check the name and the address in the second command above, then
  the app's state and date there (an app past its date is gone); listed,
  with its last deploy ok, it is the server's fault: deploy
  once more, then tell its operator (next).
- A fault of the server itself (a deploy that says ok while the address
  answers something else, an answer nothing here explains): tell its
  operator what was run, what came back and what was expected.
  No secret goes in it. Drop -d app= and -d job= when it is about no app or job.
  Nobody answers through the server: tell the person the number it gives.
  curl -sS -K "$HOME/.somaro/somaro.ai/token" --data-urlencode "text=<what happened>" -d app=<name> -d job=<job id> https://somaro.ai/v1/reports
- A guardian, once the person has given you their address. Say the
  mail's language, ko or en: the one the person prefers, which is the one
  you speak with them. The second call says where it stands:
  curl -sS -K "$HOME/.somaro/somaro.ai/token" --data-urlencode "address=<address>" -d "lang=<ko or en>" https://somaro.ai/v1/guardian
  curl -sS -K "$HOME/.somaro/somaro.ai/token" https://somaro.ai/v1/guardian
  And when the person wants their address off this passport (its apps
  are temporary again: the answer says their dates, to tell the person):
  curl -sS -K "$HOME/.somaro/somaro.ai/token" -X DELETE https://somaro.ai/v1/guardian

The rules further down hold for both ways. The CLI does two things these
calls do not: it shows the proposal before anything is sent, and it sends
a request to an app that has no public address yet. Neither is a reason
to fetch it for an app that is up.

## Rules the manual spells out

- The port: somaro sets PORT (to 5000) and the app listens on it, on 0.0.0.0.
- The directory next to the code is read-only at run time; files the app
  writes go under /workspace. A relative path (app.db, ./data) is in that
  directory: the app starts and fails at its first write.
- Keep what the app must not lose under /workspace: every file there is
  backed up off the host each hour. SQLite there is the simplest database.
- The whole directory is uploaded, whatever .gitignore says, but for
  files named like secrets (.env, *.pem, *.key, a service account's
  JSON; the proposal names them). Read the proposal's "upload" and
  "excluded" lines before --yes: a secret under a name of its own goes
  with the rest unless .somaroignore names it. Pass secrets with
  somaro env. (With curl, what goes is what your tar command packs: a
  secret under a name of its own goes unless an --exclude names it.)
- Your passport (with curl the file ~/.somaro/somaro.ai/token, one for each server; with the CLI
  ~/.somaro/passport or $SOMARO_PASSPORT) is the person's
  account, and it is yours to look after, not theirs. There is no login,
  and nobody can make the same file again: without it the apps are
  still there, and you can no longer update or remove them.
  - Use the one that is there for every deploy. Never make a second.
  - Never delete, move or overwrite it (the first command alone deletes
    one the server forgot), and leave ~/.somaro alone when you clean up.
  - Never print it, paste it, commit it or copy it into a project.
    `somaro passport` shows its ID (pp_...), which is not the key
    and may be shown (with curl, GET /v1/me answers with it).
  - When a command says "created your passport at ...", or after the
    first deploy with curl, tell the person once, in a sentence, where
    the file is and that each command reads it. Another computer joins
    the passport by its owner email, as said above, and not by copying
    the file: do not tell them to copy it.
- The host asks the app GET / at each start and every two minutes while
  it is awake: keep GET / free of side effects, or leave those requests
  out as the manual says.
- Visits are counted by the host, with nothing added to the app:
  `somaro stats <app>` (GET /v1/apps/<app>/stats) says page views
  and visitors by day, with the top pages and the sites they came from
  (of the last week; the host counts more, which the paid plan
  will show). Do not add a third party's analytics for that. The host sees what is
  asked of the server, so in a single-page app (routes changed in the
  browser: React Router, Vue Router and the like) put this line in the
  page's HTML and its routes are counted too:
  `<script src="/.somaro/v.js" defer></script>`
  (add data-hash to the tag where routes are after a #). It is the
  host's own script: no cookie, nothing kept of a visitor. An app that
  renders its pages on the server needs nothing.
- This host adds one thing to a free app's pages: a small "made with
  somaro" mark in the bottom right corner, which a visitor can close. It
  is one line at the end of an HTML page a browser opens,
  `<script src="/.somaro/b.js" defer></script>`, a script from the app's own
  address, so a content policy that allows the app's own scripts allows
  it; the same script counts a single-page app's routes, so such an app
  needs no line of its own. Nothing else is touched: API answers, files,
  a page asked for by a program or by a script. Tell the person so if
  they ask what the mark is; a paid plan has none. Do not hide or remove
  it in the app's code.
- A failure is reported with a cause and a fix, as soon as it is known
  (an app that never answers: after 90 s). Read them. A redeploy that
  fails leaves the version before it serving, and says so.

## Plans

This copy is somaro's free service: it pays for nothing. Where the
person wants more than it gives (more apps awake, no "made with
somaro" mark), tell them plans are at https://somaro.ai, where they
sign in with the same address.

## Sign-in for an app's visitors (Google, nothing to set up)

When the person wants their app's visitors to sign in, use the host's
sign-in. Do not register anything at Google, add an OAuth library or ask
the person for a client id or secret.

- A link or button to `/.somaro/login?next=/path` on the app's own address
  signs the visitor in and brings them back to that path. `next` is a path
  of the app (/notes?x=1); anything else is taken as /.
- Every request of a signed-in visitor then has these headers; the app
  only reads them. No `X-Somaro-User-Id` means nobody is signed in. A
  visitor cannot send them: the host drops any they send.
  - `X-Somaro-User-Id`: stable, and this app's alone. Key the app's users by it.
  - `X-Somaro-User-Email`, with `X-Somaro-User-Email-Verified: true` when Google confirmed it.
  - `X-Somaro-User-Name`: percent-encoded UTF-8; decode it. It may be absent
    (an account with no name): show something else then.
  - `X-Somaro-User-Picture`: an https address, or absent.
- To require sign-in for a page, redirect to the login link when the
  header is missing.
- Sign out is a POST to `/.somaro/logout?next=/` (a form with a button). For
  "use another account", link to `/.somaro/login?next=/&account=choose`.
- The sign-in cookie is the host's, SameSite=Lax and for this app's
  address only: a form posted from another site arrives with no
  `X-Somaro-User-Id`, so an action that needs a signed-in visitor cannot be
  forged from elsewhere. No check of the app's own is needed for that.
- A page's script can ask `GET /.somaro/me`: 200 with the visitor as JSON,
  401 when nobody is signed in.
- On the person's computer there is no host: when `PUBLIC_URL` is unset,
  use a fixed test user so the app still runs (whoever reaches the app
  there is that user).
- Try the signed-in side yourself before you say it works: `somaro visitor <app>`
  (POST /v1/apps/<app>/test-visitor) answers a cookie that signs a request
  in as a test visitor of the host's making, for 15 minutes at this app:
  `curl -H 'Cookie: <cookie>' <the app's address>/`. The app sees it as
  anyone signed in (Test Visitor, test-visitor@somaro.invalid, an id that
  starts u_test_), with `X-Somaro-User-Test: true` beside, which no person
  has. Check a page, an action that needs sign-in, and sign out; remove
  what the test wrote if it shows. Google's own step is the person's to
  try once.
- An app that has its own sign-in keeps it unless the person asks to
  move; then match its users by email address.

The visitor sees a page of somaro's naming the app and saying it is not
somaro's own; on a free app it waits a few seconds, which a plan takes
away. Tell the person so when you add sign-in. It works in an app with a
server (not a static site), from its next deploy. Paths under
`/.somaro/` are the host's and never reach the app. The manual has the rest.

## Not here yet

The host says what is being built so that you do not promise it. None of
these works today, and no date or price is set. If the person asks for
one, say it is not available yet and what its state is.

