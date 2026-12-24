# Contributing

Thank you for helping. Readers use this list to decide what to build on, so an API gets in when
its free tier can be checked and is likely to still be there next month, not when its row is well
formed.

## How to Add an API

1. Fork this repo
2. Add the API to the correct category in `README.md`
3. Follow the existing table format
4. Submit a pull request, one provider per pull request

## Criteria

An API must meet **all** of these:

1. **A real free tier.** An allowance that renews daily or monthly, with no credit card.
   Credits granted once at signup count only if they do not expire within a few months and are
   enough to build and test an integration. A short trial does not count.
2. **It is an API**, with public documentation. A web UI alone does not count.
3. **It works.** The API is called before it is added, so say how to make a first call: a keyless
   endpoint, or a signup that needs no card.
4. **Track record.** The API and its free tier have been public for at least 30 days.
5. **Someone stands behind it.** A named company or maintainer and a way to contact them.
6. **Plain links.** No referral, invite, affiliate or tracking parameters, such as `utm_source`
   or `ref`.

Not accepted, whatever else is true:

- invite and referral codes, as issues, comments or entries. They are closed without review;
- requests for API keys. This list links to providers; it does not hand out keys.

**Submitting your own API is fine.** Say so in the pull request, and expect the same bar as
everyone else.

**Entries are not permanent.** A row is removed when its free tier ends or the row no longer
matches the provider's pricing page.

## Corrections

If a free tier has changed or ended, open a pull request or an issue with a link to the
provider's page that shows the current figure. A changed number without a source is not merged.

## Format

```markdown
| [API Name](https://url.com) | Brief description | Free tier details | `apiKey` or `None` | [Docs](https://docs.url.com) |
```

Keep the description factual and give the free tier as numbers, for example
`100K requests/month, no card`.

## Categories

If an API doesn't fit existing categories, propose a new one with at least 3 APIs.

## Counts and banners

The API counts and the section banners are drawn by `python scripts/build.py`. You don't have to run it
yourself; it is run after a pull request is merged.
