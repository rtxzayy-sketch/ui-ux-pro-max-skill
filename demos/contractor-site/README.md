# Contractor demo site — by RTO ZAY

A finished, single-page website for a general contractor, built as a sales
demo. Show it to a prospect, then say "this is yours with your name, your
photos and your phone number on it."

**Northgate Contracting is a made-up company.** The licence number, address,
phone number, reviews and job costs are invented, and the estimate form sends
nothing. That is stated plainly in the footer so nobody can mistake it for a
real business.

## What's in it

Static. One HTML file, no build step, no dependencies.

- `index.html` — the whole site: markup, styles and behaviour
- `favicon.svg`
- `vercel.json` — security headers and caching

Everything works without JavaScript except the before/after slider and the
counters, and nothing is hidden behind JS that a reader would miss if it
failed.

## Deploy to Vercel

This lives in a subfolder of a bigger repository, so the one setting that
matters is the root directory — without it Vercel builds the repo root and
serves nothing.

Import `rtxzayy-sketch/ui-ux-pro-max-skill` at
[vercel.com/new](https://vercel.com/new) as a **new project**, then:

- **Root Directory:** `demos/contractor-site`
- **Framework preset:** Other
- **Build command:** leave empty
- **Output directory:** leave empty

Nothing to build — it is static.

From the CLI, run it from inside this folder so the root is implicit:

```bash
cd demos/contractor-site && npx vercel --prod
```

From the CLI instead:

```bash
npx vercel --prod
```

## Making it a real client's site

Everything a client changes lives in `index.html`:

| Change | Find |
|---|---|
| Company name | `Northgate` / `Contracting` in the header and footer |
| Phone number | search `9735550142` and `(973) 555-0142` |
| Colours | the `--safety` / `--blueprint` tokens at the top of the stylesheet |
| Services, prices, timelines | the `<article class="svc">` blocks |
| Jobs and photos | the `<article class="job">` blocks — swap each inline `<svg>` for an `<img>` |
| Reviews | the `<article class="say">` blocks |
| Towns served | the `<ul class="areas">` list |

The estimate form posts nowhere. Point it at Formspree, Resend, or your own
endpoint to make it live, and delete the demo notice in the footer.

## Colour and contrast

Every text pair clears WCAG AA in both light and dark themes. The brand orange
is split into three tokens because one value cannot be legible everywhere:
`--safety` for display type and fills (large, so 3:1 applies), `--safety-ui`
behind small white button text, and `--safety-text` for small orange words on
a pale ground. Both of the latter clear 4.5:1.
