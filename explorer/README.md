# Explorer

A website for exploring the problem sets, and nothing else. It has the same
curriculum board as TutorRank's `/skills` page: a column per subject, a row per
level, a card per unit. Open a unit to see its sets, then pick a set to
practise it: a card opens over the board with a round of up to 20 of the set's
questions, one at a time. Pick a choice and check it; a wrong pick is named by
the mistake it stands for, and the hint shows how to think. The round ends with
a score and the mistakes made most, with buttons to try again, practise only
the missed questions, or move to the next set. The card's ⓘ shows where the set
came from, its curriculum codes, and a link to its code. You can search by name, topic,
key or indicator code, filter by subject, and switch the labels between Thai
and English. A link such as `/?set=math.polynomial_area_m2` opens that set.

`/contribute` shows the repository's `README.md`, rendered at build time, with
a copy button on every code block, including the set-up prompt contributors
paste into their agent. Edit the README, not the page.

Each set's card has a **Download worksheet PDF** button (⤓ in its header, and on the
round's summary). It lists the sets in the topic, all ticked; untick any, or keep
only this one. One click gives one PDF: a page of freshly drawn problems taken in
turn from the chosen sets, with the openthaiknowledge mark in the header, and a
page of answers.

Practice here is a quick try of a set, not a course: there are no accounts and
nothing is saved, so closing the card forgets the round. Progress, ranking and
real practice stay in TutorRank.

The site itself is plain files: `python -m otk.tools.explorer_data` writes
everything it shows into `static/data/` (git-ignored, about 170 MB; each set's file is loaded only when it is opened). The only
server is the one behind the PDF button, `python -m otk.tools.explorer_pdf
--serve`, which draws each sheet with otk's own renderer. It takes nothing but
set keys (`?key=A&key=B`, at most 60), draws one sheet at a time, and gives each
visitor one sheet every 10 seconds (by Cloudflare's `CF-Connecting-IP`, which nginx passes on); the button
counts the wait down.

## Develop

```bash
# from the repository root, with otk installed (uv pip install -e .)
python -m otk.tools.explorer_data     # catalog, examples and pictures -> explorer/static/data
cd explorer
npm ci
npm run dev                           # http://localhost:5173
npm run check
```

For the PDF button, run the sheets server beside `npm run dev`; the dev server
forwards `/api/` to it:

```bash
python -m otk.tools.explorer_pdf --serve           # http://127.0.0.1:8000
python -m otk.tools.explorer_pdf KEY sheet.pdf     # or one sheet straight to a file
python -m otk.tools.explorer_pdf KEY,KEY sheet.pdf # mixed from several sets
```

## Host it (Docker and Cloudflare Tunnel)

Compose runs two containers. `explorer` builds the data from the
checked-out release, builds the site, and serves it with nginx; it listens on
this machine only, at `127.0.0.1:8090`, so nothing is exposed until a tunnel
points at it. `sheets` draws the PDF sheets (with the TLWG Loma Thai font) and
has no port of its own: nginx forwards `/api/` to it. `deploy.sh` builds and
starts both.

On the machine that serves it (the Mac mini), once:

```bash
git clone https://github.com/KananatSSN/openthaiknowledge.git
```

Then, for each release:

```bash
openthaiknowledge/explorer/deploy.sh          # checks out the newest tag, builds, starts, waits until it answers
openthaiknowledge/explorer/deploy.sh v0.4.0   # or a given tag
openthaiknowledge/explorer/deploy.sh stop
```

Put it on the internet with the Cloudflare Tunnel TutorRank already runs on that
machine. In Cloudflare: **Zero Trust → Networks → Tunnels → your tunnel →
Public hostnames → Add**, with

| Field | Value |
|---|---|
| Subdomain / domain | e.g. `explore` . `yourdomain` |
| Service | `HTTP` · `host.docker.internal:8090` |

`host.docker.internal` is how the tunnel's container (Docker Desktop) reaches a
port on the Mac itself. TutorRank's own containers and configuration are not
touched, and the explorer keeps running when TutorRank is stopped. Only the
tunnel is shared. To give the explorer its own tunnel instead, run a
`cloudflare/cloudflared` container with that tunnel's token and the same
service URL.

Set `EXPLORER_PORT` to use another port; change the tunnel's service URL to
match.

## GitHub Pages

The `Explorer site` workflow can publish the same build to GitHub Pages
(`BASE_PATH=/openthaiknowledge npm run build`; Settings → Pages → Source:
GitHub Actions). It is disabled: the explorer is hosted through the tunnel
instead.
